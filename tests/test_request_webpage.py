"""Offline tests: synthetic SDK responses and a loopback-only webpage server."""

import contextlib
import hashlib
import http.client
import json
import sqlite3
import tempfile
import threading
import unittest
import uuid
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from webapp.server import AppError, Application, RequestServer, SubmissionStore, TotalAgility


PROCESS_ID = "A" * 32
FIELDS = {"name": "Example User", "email": "user@example.test", "details": "A synthetic request."}


class SdkFailure(Exception):
    code = 1


class FakeSdk:
    base = "https://example.invalid"
    token = None

    def __init__(self):
        self.calls = []
        self.notes = []
        self.fail_method = None
        self.fail_message = "Upstream echoed synthetic-credential-DO-NOT-EXPOSE"
        self.inputs = []
        self.create_result = {"Id": "synthetic-job-001"}
        self.hide_notes = False
        self.access_types = {0, 1}

    def send(self, service, method, **params):
        self.calls.append((service, method, params))
        if method == self.fail_method:
            raise SdkFailure(self.fail_message)
        if method == "GetProcessesSummary":
            if params["processesSummaryFilter"]["AccessType"] not in self.access_types:
                return []
            return [{"Id": PROCESS_ID, "Name": "Example request", "Version": 1}]
        if method == "GetProcessInitialization2":
            return {"InputVariables": self.inputs}
        if method == "CreateJob":
            return self.create_result
        if method == "AddJobNote":
            self.notes.append({"NoteText": params["noteInfo"]["NoteText"]})
            return None
        if method == "GetJobNotes":
            return [] if self.hide_notes else self.notes
        raise AssertionError("Unexpected SDK call: " + method)

    def count(self, method):
        return sum(call[1] == method for call in self.calls)


def example_app(folder, sdk=None, base="https://example.invalid"):
    sdk = sdk or FakeSdk()
    helper = SimpleNamespace(Client=lambda args: sdk, Fail=SdkFailure, EXIT_USAGE=2)
    gateway = TotalAgility(helper, PROCESS_ID, base)
    return Application(gateway, SubmissionStore(Path(folder) / "submissions.sqlite3")), sdk


@contextlib.contextmanager
def running_server(app):
    server = RequestServer(0, app)
    thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
    thread.start()
    try:
        yield server.server_address[1]
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)


class SubmissionTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.app, self.sdk = example_app(self.folder.name)

    def test_submit_persists_fields_in_verified_note_and_replays_after_restart(self):
        key = str(uuid.uuid4())
        first = self.app.submit(key, FIELDS)
        self.assertEqual(first, {"jobId": "synthetic-job-001", "noteSaved": True, "replayed": False})
        create = next(call[2] for call in self.sdk.calls if call[1] == "CreateJob")
        self.assertEqual(create, {"processIdentity": {"Id": PROCESS_ID}, "jobInitialization": None})
        note = next(call[2] for call in self.sdk.calls if call[1] == "AddJobNote")
        self.assertEqual(note["jobIdentity"], {"Id": "synthetic-job-001"})
        self.assertEqual(note["noteInfo"]["TypeId"], "")
        for value in [*FIELDS.values(), key]:
            self.assertIn(value, note["noteInfo"]["NoteText"])
        self.assertEqual(self.sdk.count("GetJobNotes"), 1)

        restarted, _ = example_app(self.folder.name, self.sdk)
        replay = restarted.submit(key, FIELDS)
        self.assertTrue(replay["replayed"])
        self.assertEqual(self.sdk.count("CreateJob"), 1)
        self.assertEqual(self.sdk.count("AddJobNote"), 1)
        with contextlib.closing(sqlite3.connect(self.app.store.path)) as connection:
            recorded = str(connection.execute("SELECT * FROM submissions").fetchall())
        for value in FIELDS.values():
            self.assertNotIn(value, recorded)

    def test_invalid_fields_do_not_call_sdk(self):
        for change in (
            {"email": "invalid"}, {"name": " \n "}, {"details": "x" * 2001},
            {"name": ["not a string"]}, {"email": "a\nb@example.test"},
            {"extra": "not permitted"},
        ):
            with self.subTest(change=change):
                with self.assertRaises(AppError) as caught:
                    self.app.submit(str(uuid.uuid4()), {**FIELDS, **change})
                self.assertEqual(caught.exception.status, 400)
        self.assertEqual(self.sdk.calls, [])

    def test_same_id_with_changed_body_is_rejected(self):
        key = str(uuid.uuid4())
        self.app.submit(key, FIELDS)
        with self.assertRaises(AppError) as caught:
            self.app.submit(key, {**FIELDS, "details": "Changed"})
        self.assertEqual(caught.exception.status, 409)
        self.assertIsNone(caught.exception.job_id)
        self.assertTrue(caught.exception.outcome_unknown)
        self.assertEqual(self.sdk.count("CreateJob"), 1)

    def test_creation_only_user_can_submit_but_maintenance_only_user_cannot(self):
        self.sdk.access_types = {1}
        self.assertTrue(self.app.submit(str(uuid.uuid4()), FIELDS)["noteSaved"])
        self.sdk.access_types = {0}
        with self.assertRaises(AppError) as caught:
            self.app.submit(str(uuid.uuid4()), FIELDS)
        self.assertEqual(caught.exception.status, 503)
        self.assertEqual(self.sdk.count("CreateJob"), 1)

    def test_explicit_target_rejects_unsafe_urls_and_matches_normalized_base(self):
        for base in (
            "http://example.invalid", "https://", "https://example.invalid:bad",
            "https://example.invalid:0", "https://user:example-only@example.invalid",
            "https://example.invalid?other=tenant", "https://example.invalid/#fragment",
        ):
            with self.subTest(base=base), self.assertRaises(ValueError):
                TotalAgility(self.app.gateway.helper, PROCESS_ID, base)
        gateway = TotalAgility(self.app.gateway.helper, PROCESS_ID, "https://EXAMPLE.INVALID/")
        self.assertEqual(gateway.ready()["processName"], "Example request")

    def test_submission_keeps_one_client_when_saved_login_changes_midflight(self):
        for switch_after in ("GetProcessInitialization2", "CreateJob"):
            with self.subTest(switch_after=switch_after), tempfile.TemporaryDirectory() as folder:
                app, original = example_app(folder)
                other = FakeSdk()
                other.base = "https://other.invalid"
                current = [original]
                factory = mock.Mock(side_effect=lambda args: current[0])
                app.gateway.helper.Client = factory
                send = original.send

                def changing_send(service, method, **params):
                    result = send(service, method, **params)
                    if method == switch_after:
                        current[0] = other
                    return result

                with mock.patch.object(original, "send", side_effect=changing_send):
                    result = app.submit(str(uuid.uuid4()), FIELDS)
                self.assertTrue(result["noteSaved"])
                self.assertEqual(original.count("CreateJob"), 1)
                self.assertEqual(original.count("AddJobNote"), 1)
                self.assertEqual(original.count("GetJobNotes"), 1)
                self.assertEqual(factory.call_count, 1)
                self.assertEqual(other.calls, [])

    def test_login_target_change_after_health_check_blocks_submission_before_sdk_calls(self):
        self.app.gateway.ready()
        other = FakeSdk()
        other.base = "https://other.invalid"
        self.app.gateway.helper.Client = lambda args: other
        with self.assertRaises(AppError) as caught:
            self.app.submit(str(uuid.uuid4()), FIELDS)
        self.assertEqual(caught.exception.status, 503)
        self.assertIn("different tenant", caught.exception.message)
        self.assertEqual(other.calls, [])
        self.assertEqual(self.sdk.count("CreateJob"), 0)
        with contextlib.closing(sqlite3.connect(self.app.store.path)) as connection:
            self.assertEqual(connection.execute("SELECT COUNT(*) FROM submissions").fetchone()[0], 0)

    def test_fresh_same_tenant_login_is_loaded_for_next_submission(self):
        refreshed = FakeSdk()
        factory = mock.Mock(side_effect=[self.sdk, refreshed])
        self.app.gateway.helper.Client = factory
        self.app.submit(str(uuid.uuid4()), FIELDS)
        self.app.submit(str(uuid.uuid4()), FIELDS)
        self.assertEqual(self.sdk.count("CreateJob"), 1)
        self.assertEqual(refreshed.count("CreateJob"), 1)
        self.assertEqual(factory.call_count, 2)

    def test_completed_job_cannot_replay_or_leak_into_another_tenant(self):
        key = str(uuid.uuid4())
        self.app.submit(key, FIELDS)
        other = FakeSdk()
        other.base = "https://other.invalid"
        app, _ = example_app(self.folder.name, other, base=other.base)
        with self.assertRaises(AppError) as caught:
            app.submit(key, FIELDS)
        self.assertEqual(caught.exception.status, 409)
        self.assertIsNone(caught.exception.job_id)
        self.assertNotIn("synthetic-job-001", caught.exception.message)
        self.assertTrue(caught.exception.outcome_unknown)
        self.assertEqual(other.count("CreateJob"), 0)

    def test_legacy_journal_entries_without_tenant_identity_block_replay(self):
        key = str(uuid.uuid4())
        digest = hashlib.sha256(
            json.dumps({"processId": PROCESS_ID, "fields": FIELDS}, sort_keys=True).encode("utf-8")
        ).hexdigest()
        self.app.store.begin(key, digest)
        self.app.store.mark(key, "complete", "legacy-job-id")
        with self.assertRaises(AppError) as caught:
            self.app.submit(key, FIELDS)
        self.assertEqual(caught.exception.status, 409)
        self.assertIsNone(caught.exception.job_id)
        self.assertTrue(caught.exception.outcome_unknown)
        self.assertEqual(self.sdk.count("CreateJob"), 0)

    def test_note_failure_reports_partial_creation_and_does_not_retry_job(self):
        key = str(uuid.uuid4())
        self.sdk.fail_method = "AddJobNote"
        with self.assertRaises(AppError) as caught:
            self.app.submit(key, FIELDS)
        self.assertEqual(caught.exception.job_id, "synthetic-job-001")
        self.assertTrue(caught.exception.outcome_unknown)
        self.assertNotIn("synthetic-credential", caught.exception.message)
        self.assertIn("Do not resubmit", caught.exception.message)
        self.sdk.fail_method = None
        with self.assertRaises(AppError) as retry:
            self.app.submit(key, FIELDS)
        self.assertEqual(retry.exception.status, 409)
        self.assertEqual(self.sdk.count("CreateJob"), 1)
        self.assertEqual(self.sdk.count("AddJobNote"), 1)

    def test_unconfirmed_creation_is_never_automatically_retried(self):
        key = str(uuid.uuid4())
        self.sdk.create_result = {}
        with self.assertRaises(AppError) as caught:
            self.app.submit(key, FIELDS)
        self.assertIsNone(caught.exception.job_id)
        self.assertTrue(caught.exception.outcome_unknown)
        with self.assertRaises(AppError):
            self.app.submit(key, FIELDS)
        self.assertEqual(self.sdk.count("CreateJob"), 1)
        self.assertEqual(self.sdk.count("AddJobNote"), 0)

    def test_note_must_be_read_back_before_success(self):
        self.sdk.hide_notes = True
        with self.assertRaises(AppError) as caught:
            self.app.submit(str(uuid.uuid4()), FIELDS)
        self.assertEqual(caught.exception.status, 502)
        self.assertEqual(caught.exception.job_id, "synthetic-job-001")
        self.assertEqual(self.sdk.count("GetJobNotes"), 1)

    def test_connection_or_initialization_error_prevents_creation(self):
        self.sdk.fail_method = "GetProcessesSummary"
        with self.assertRaises(AppError) as caught:
            self.app.submit(str(uuid.uuid4()), FIELDS)
        self.assertNotIn("synthetic-credential", caught.exception.message)
        self.sdk.fail_method = None
        self.sdk.inputs = [{"Id": "RequiredInput"}]
        with self.assertRaises(AppError) as caught:
            self.app.submit(str(uuid.uuid4()), FIELDS)
        self.assertEqual(caught.exception.status, 503)
        self.assertEqual(self.sdk.count("CreateJob"), 0)

    def test_concurrent_same_key_creates_at_most_one_job(self):
        key = str(uuid.uuid4())
        entered = threading.Event()
        release = threading.Event()
        create = self.app.gateway.create_job

        def delayed_create(client):
            entered.set()
            release.wait(timeout=3)
            return create(client)

        self.app.gateway.create_job = delayed_create
        outcome = []

        def first_request():
            outcome.append(self.app.submit(key, FIELDS))

        thread = threading.Thread(target=first_request)
        thread.start()
        try:
            self.assertTrue(entered.wait(timeout=3))
            with self.assertRaises(AppError) as caught:
                self.app.submit(key, FIELDS)
            self.assertEqual(caught.exception.status, 409)
        finally:
            release.set()
            thread.join(timeout=3)
        self.assertEqual(len(outcome), 1)
        self.assertEqual(self.sdk.count("CreateJob"), 1)

    def test_journal_failure_after_creation_exposes_known_job_id(self):
        with mock.patch.object(self.app.store, "mark", side_effect=sqlite3.OperationalError("disk unavailable")):
            with self.assertRaises(AppError) as caught:
                self.app.submit(str(uuid.uuid4()), FIELDS)
        self.assertEqual(caught.exception.status, 503)
        self.assertEqual(caught.exception.job_id, "synthetic-job-001")
        self.assertTrue(caught.exception.outcome_unknown)
        self.assertEqual(self.sdk.count("CreateJob"), 1)

    def test_journal_failure_during_error_handling_is_explicit(self):
        self.sdk.fail_method = "CreateJob"
        with mock.patch.object(self.app.store, "mark", side_effect=sqlite3.OperationalError("disk unavailable")):
            with self.assertRaises(AppError) as caught:
                self.app.submit(str(uuid.uuid4()), FIELDS)
        self.assertEqual(caught.exception.status, 503)
        self.assertIn("local tracking", caught.exception.message)
        self.assertTrue(caught.exception.outcome_unknown)


class HttpTests(unittest.TestCase):
    def test_http_success_health_assets_and_request_guards(self):
        with tempfile.TemporaryDirectory() as folder:
            app, sdk = example_app(folder)
            with running_server(app) as port:
                host = "127.0.0.1:%d" % port

                def request(method, path, body=None, headers=None):
                    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                    self.addCleanup(connection.close)
                    connection.request(method, path, body=body, headers=headers or {})
                    response = connection.getresponse()
                    return response.status, dict(response.getheaders()), response.read()

                status, _, body = request("GET", "/api/health")
                self.assertEqual(status, 200)
                self.assertEqual(json.loads(body)["processName"], "Example request")
                status, headers, body = request("GET", "/")
                self.assertEqual(status, 200)
                self.assertIn(b'id="request-form"', body)
                self.assertIn("frame-ancestors 'none'", headers["Content-Security-Policy"])
                self.assertEqual(headers["Cache-Control"], "no-store")
                self.assertNotIn(b"synthetic-credential", body)
                self.assertEqual(request("GET", "/../server.py")[0], 404)
                self.assertEqual(request("GET", "/", headers={"Host": "external.invalid"})[0], 403)

                headers = {
                    "Content-Type": "application/json",
                    "Origin": "http://" + host,
                    "X-Requested-With": "TotalAgilityRequestForm",
                    "Idempotency-Key": str(uuid.uuid4()),
                }
                body = json.dumps(FIELDS)
                for bad_headers, expected in (
                    ({**headers, "Origin": "https://external.invalid"}, 403),
                    ({**headers, "Content-Type": "text/plain"}, 415),
                    ({**headers, "Idempotency-Key": "not-a-uuid"}, 400),
                ):
                    self.assertEqual(request("POST", "/api/requests", body, bad_headers)[0], expected)
                self.assertEqual(request("POST", "/api/requests", "{", headers)[0], 400)
                self.assertEqual(request("POST", "/api/requests", "x" * 17000, headers)[0], 413)
                self.assertEqual(sdk.count("CreateJob"), 0)

                status, _, body = request("POST", "/api/requests", json.dumps(FIELDS), headers)
                self.assertEqual(status, 201)
                self.assertEqual(json.loads(body)["jobId"], "synthetic-job-001")
                self.assertEqual(request("POST", "/api/requests", json.dumps(FIELDS), headers)[0], 200)
                self.assertEqual(sdk.count("CreateJob"), 1)

    def test_missing_login_is_explicit_and_credentials_are_not_returned(self):
        with tempfile.TemporaryDirectory() as folder:
            app, sdk = example_app(folder)
            sdk.fail_method = "GetProcessesSummary"
            sdk.fail_message = "Invalid Session ID - synthetic-credential-DO-NOT-EXPOSE"
            with running_server(app) as port:
                connection = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
                self.addCleanup(connection.close)
                connection.request("GET", "/api/health")
                response = connection.getresponse()
                body = response.read().decode("utf-8")
                self.assertEqual(response.status, 503)
                self.assertIn("error", json.loads(body))
                self.assertIn("ta.py login", body)
                self.assertNotIn("synthetic-credential", body)
                self.assertNotIn("connected", json.loads(body))


if __name__ == "__main__":
    unittest.main()
