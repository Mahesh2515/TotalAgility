"""Loopback-only request form; SDK authentication stays in the Python backend."""

import argparse
import hashlib
import importlib.util
import json
import logging
import os
import re
import sqlite3
import sys
import uuid
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parent
DEFAULT_HELPER = ROOT.parent / ".github" / "skills" / "tungsten-totalagility" / "scripts" / "ta.py"
LOGGER = logging.getLogger("request_webpage")
MAX_BODY = 16384


class AppError(Exception):
    def __init__(self, status, message, *, job_id=None, outcome_unknown=False):
        super().__init__(message)
        self.status = status
        self.message = message
        self.job_id = job_id
        self.outcome_unknown = outcome_unknown

    def body(self):
        return {
            "error": self.message,
            "jobId": self.job_id,
            "outcomeUnknown": self.outcome_unknown,
        }


def validate_request(value):
    if not isinstance(value, dict) or set(value) != {"name", "email", "details"}:
        raise AppError(400, "Provide exactly name, email, and details.")
    limits = {"name": 100, "email": 254, "details": 2000}
    result = {}
    for field, limit in limits.items():
        text = value[field]
        if not isinstance(text, str) or not text.strip() or len(text.strip()) > limit:
            raise AppError(400, "%s is required and must be at most %d characters." % (field, limit))
        text = text.strip()
        if any(ord(char) < 32 and (field != "details" or char not in "\r\n\t") for char in text):
            raise AppError(400, "%s contains an unsupported control character." % field)
        result[field] = text
    if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", result["email"]):
        raise AppError(400, "Enter a valid email address.")
    return result


def load_helper(path):
    spec = importlib.util.spec_from_file_location("request_webpage_ta", path)
    if spec is None or spec.loader is None:
        raise ValueError("Cannot load the TotalAgility helper.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tenant_base(value):
    parsed = urlsplit(value)
    if (
        parsed.scheme != "https" or not parsed.hostname or parsed.port == 0
        or parsed.username is not None or parsed.password is not None
        or parsed.query or parsed.fragment or any(char.isspace() for char in value)
    ):
        raise ValueError("Provide an HTTPS tenant base URL without credentials, query or fragment.")
    return parsed._replace(netloc=parsed.netloc.lower(), path=parsed.path.rstrip("/")).geturl()


class TotalAgility:
    def __init__(self, helper, process_id, base):
        self.helper = helper
        self.process_id = process_id.upper()
        self.base = tenant_base(base)

    def connect(self):
        try:
            client = self.helper.Client(argparse.Namespace(onprem=False))
            if client.token:
                raise AppError(503, "This app requires the helper's password-login session, not OAuth.")
            if tenant_base(client.base) != self.base:
                raise AppError(
                    503, "The saved login targets a different tenant. Log in to the configured "
                    "tenant, or stop the app and explicitly configure the intended target."
                )
            return client
        except self.helper.Fail:
            LOGGER.warning("TotalAgility saved login is unavailable")
            raise AppError(
                503, "TotalAgility login is missing or expired. Run ta.py login in your terminal, "
                "then check the connection again."
            ) from None
        except (OSError, ValueError, TypeError, KeyError) as error:
            LOGGER.warning("TotalAgility connection/configuration failed (%s)", type(error).__name__)
            raise AppError(503, "Cannot read the saved login or tenant target. Check the server setup.") from None

    def call(self, client, service, method, **params):
        try:
            return client.send(service, method, **params)
        except self.helper.Fail as error:
            LOGGER.warning("TotalAgility %s.%s failed", service, method)
            if error.code == self.helper.EXIT_USAGE or "invalid session" in str(error).lower():
                raise AppError(
                    503, "TotalAgility login is missing or expired. Run ta.py login in your terminal, "
                    "then check the connection again."
                ) from None
            raise AppError(502, "TotalAgility rejected or could not complete %s. Check the tenant." % method) from None
        except (OSError, ValueError, TypeError, KeyError) as error:
            LOGGER.warning("TotalAgility connection/configuration failed (%s)", type(error).__name__)
            raise AppError(503, "Cannot read the saved login or contact TotalAgility. Check the server setup.") from None

    def ready(self, client=None):
        if client is None:
            client = self.connect()
        processes = self.call(
            client, "ProcessService", "GetProcessesSummary", processesSummaryFilter={"AccessType": 1}
        )
        if not isinstance(processes, list):
            raise AppError(502, "TotalAgility returned an invalid process list.")
        matches = [p for p in processes if isinstance(p, dict) and p.get("Id") == self.process_id]
        if len(matches) != 1:
            raise AppError(503, "The configured workflow ID is not uniquely visible to the saved user.")
        if not isinstance(matches[0].get("Name"), str) or not isinstance(matches[0].get("Version"), (int, float)):
            raise AppError(502, "TotalAgility returned invalid workflow metadata.")
        initialization = self.call(
            client, "ProcessService", "GetProcessInitialization2",
            processIdentity={"Id": self.process_id},
            initializationOptions={"EvaluateXmlExpressions": False, "IncludeSavedVersion": False},
        )
        if not isinstance(initialization, dict) or not isinstance(initialization.get("InputVariables"), list):
            raise AppError(502, "TotalAgility returned an invalid initialization contract.")
        if initialization["InputVariables"]:
            raise AppError(503, "This notes-based demo requires a workflow without initialization inputs.")
        return {"processName": matches[0]["Name"], "version": matches[0]["Version"]}

    def create_job(self, client):
        result = self.call(
            client, "JobService", "CreateJob",
            processIdentity={"Id": self.process_id}, jobInitialization=None,
        )
        if not isinstance(result, dict) or not isinstance(result.get("Id"), str) or not result["Id"]:
            raise AppError(502, "CreateJob returned no usable job ID. Inspect TotalAgility before retrying.")
        return result["Id"]

    def save_note(self, client, job_id, note):
        self.call(
            client, "JobService", "AddJobNote",
            jobIdentity={"Id": job_id}, noteInfo={"NoteText": note, "TypeId": ""},
        )
        notes = self.call(
            client, "JobService", "GetJobNotes", jobIdentity={"Id": job_id}, jobNoteFilter={}
        )
        if not isinstance(notes, list) or not any(
            isinstance(item, dict) and item.get("NoteText") == note for item in notes
        ):
            raise AppError(502, "The job exists, but its submitted note could not be verified.")


class SubmissionStore:
    """Keep request hashes and outcomes, never form contents or SDK credentials."""

    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.path)) as connection, connection:
            connection.execute(
                "CREATE TABLE IF NOT EXISTS submissions ("
                "request_id TEXT PRIMARY KEY, digest TEXT NOT NULL, state TEXT NOT NULL, job_id TEXT)"
            )

    def begin(self, request_id, digest):
        with closing(sqlite3.connect(self.path)) as connection, connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT digest, state, job_id FROM submissions WHERE request_id = ?", (request_id,)
            ).fetchone()
            if row:
                if row[0] != digest:
                    raise AppError(
                        409, "This request ID was already used with different input or a different "
                        "tenant target. Do not resubmit; inspect the original submission.",
                        outcome_unknown=True,
                    )
                if row[1] == "complete":
                    return row[2]
                raise AppError(
                    409, "This submission is pending or needs review. Do not submit it again; "
                    "inspect TotalAgility first.", job_id=row[2], outcome_unknown=True,
                )
            connection.execute(
                "INSERT INTO submissions VALUES (?, ?, 'started', NULL)", (request_id, digest)
            )
        return None

    def mark(self, request_id, state, job_id):
        with closing(sqlite3.connect(self.path)) as connection, connection:
            connection.execute(
                "UPDATE submissions SET state = ?, job_id = ? WHERE request_id = ?",
                (state, job_id, request_id),
            )


class Application:
    def __init__(self, gateway, store):
        self.gateway = gateway
        self.store = store

    def submit(self, request_id, value):
        try:
            parsed = uuid.UUID(request_id)
        except (ValueError, AttributeError):
            raise AppError(400, "A valid Idempotency-Key UUID is required.") from None
        if str(parsed) != request_id or parsed.version != 4:
            raise AppError(400, "Idempotency-Key must be a canonical UUID version 4.")
        fields = validate_request(value)
        client = self.gateway.connect()
        digest = hashlib.sha256(
            json.dumps(
                {"tenantBase": self.gateway.base, "processId": self.gateway.process_id, "fields": fields},
                sort_keys=True,
            ).encode("utf-8")
        ).hexdigest()
        # Validate access and the input contract without making tenant changes.
        self.gateway.ready(client)
        job_id = None
        started = False
        try:
            previous = self.store.begin(request_id, digest)
            if previous:
                return {"jobId": previous, "noteSaved": True, "replayed": True}
            started = True
            job_id = self.gateway.create_job(client)
            self.store.mark(request_id, "job_created", job_id)
            note = (
                "Web request\nSubmission: %s\nName: %s\nEmail: %s\n\nRequest details:\n%s"
                % (request_id, fields["name"], fields["email"], fields["details"])
            )
            self.gateway.save_note(client, job_id, note)
            self.store.mark(request_id, "complete", job_id)
            return {"jobId": job_id, "noteSaved": True, "replayed": False}
        except AppError as error:
            if not started:
                raise
            try:
                self.store.mark(request_id, "needs_review", job_id)
            except sqlite3.Error:
                LOGGER.error("The submission failed and its journal could not be updated")
                raise AppError(
                    503, "The submission and its local tracking need review. Do not resubmit; "
                    "inspect TotalAgility.", job_id=job_id, outcome_unknown=True,
                ) from None
            message = (
                "Job %s was created, but saving/verifying its note did not finish. "
                "Do not resubmit. Review this job in TotalAgility." % job_id
                if job_id else
                "Job creation did not return a confirmed result. A job may exist. "
                "Do not resubmit; inspect TotalAgility. " + error.message
            )
            raise AppError(error.status, message, job_id=job_id, outcome_unknown=True) from None
        except sqlite3.Error:
            LOGGER.error("The local submission journal could not be updated")
            raise AppError(
                503, (
                    "The submission journal failed. Do not resubmit; inspect TotalAgility before trying again."
                    if started else "The local submission journal is unavailable. Nothing was submitted."
                ), job_id=job_id, outcome_unknown=started,
            ) from None


class RequestServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port, app):
        self.app = app
        super().__init__(("127.0.0.1", port), Handler)


class Handler(BaseHTTPRequestHandler):
    server_version = "LocalRequestForm"
    sys_version = ""

    def log_message(self, format_string, *args):
        LOGGER.info("HTTP %s", self.command)

    def reply(self, status, content, content_type="application/json; charset=utf-8"):
        if isinstance(content, dict):
            content = json.dumps(content).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; "
            "frame-ancestors 'none'; base-uri 'none'; form-action 'none'",
        )
        self.end_headers()
        self.wfile.write(content)

    def trusted_request(self, mutation=False):
        port = self.server.server_address[1]
        hosts = {"127.0.0.1:%d" % port, "localhost:%d" % port}
        host = self.headers.get("Host", "")
        if host not in hosts:
            raise AppError(403, "Use this app through its local loopback address.")
        if mutation:
            if self.headers.get("Origin") != "http://" + host:
                raise AppError(403, "Cross-origin submissions are not allowed.")
            if self.headers.get("X-Requested-With") != "TotalAgilityRequestForm":
                raise AppError(403, "Use the request form to submit data.")
            if self.headers.get("Sec-Fetch-Site") == "cross-site":
                raise AppError(403, "Cross-site submissions are not allowed.")

    def do_GET(self):
        try:
            self.trusted_request()
            path = urlsplit(self.path).path
            if path == "/api/health":
                self.reply(200, {"connected": True, **self.server.app.gateway.ready()})
                return
            assets = {
                "/": ("index.html", "text/html; charset=utf-8"),
                "/app.js": ("app.js", "text/javascript; charset=utf-8"),
                "/styles.css": ("styles.css", "text/css; charset=utf-8"),
            }
            if path not in assets:
                raise AppError(404, "Not found.")
            filename, content_type = assets[path]
            self.reply(200, (ROOT / "static" / filename).read_bytes(), content_type)
        except AppError as error:
            self.reply(error.status, error.body())
        except OSError:
            LOGGER.error("A webpage asset could not be read")
            self.reply(500, {"error": "A webpage asset could not be read. Check the installation."})

    def do_POST(self):
        try:
            self.trusted_request(mutation=True)
            if urlsplit(self.path).path != "/api/requests":
                raise AppError(404, "Not found.")
            if self.headers.get_content_type() != "application/json":
                raise AppError(415, "Content-Type must be application/json.")
            if self.headers.get("Transfer-Encoding"):
                raise AppError(400, "Transfer-Encoding is not supported.")
            try:
                size = int(self.headers.get("Content-Length", ""))
            except ValueError:
                raise AppError(411, "Content-Length is required.") from None
            if not 0 < size <= MAX_BODY:
                raise AppError(413, "Request body must be between 1 and %d bytes." % MAX_BODY)
            try:
                value = json.loads(self.rfile.read(size).decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                raise AppError(400, "Request body must be valid UTF-8 JSON.") from None
            result = self.server.app.submit(self.headers.get("Idempotency-Key", ""), value)
            self.reply(200 if result["replayed"] else 201, result)
        except AppError as error:
            LOGGER.warning("Submission returned HTTP %d", error.status)
            self.reply(error.status, error.body())

    def do_OPTIONS(self):
        self.reply(405, {"error": "Cross-origin access is not supported."})


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, type=tenant_base,
                        help="Explicitly confirmed HTTPS tenant base URL; must match the saved login")
    parser.add_argument("--process-id", required=True, help="Exact existing workflow ID, not a category ID")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--helper", type=Path, default=DEFAULT_HELPER)
    args = parser.parse_args(argv)
    if not re.fullmatch(r"[0-9A-Fa-f]{32}", args.process_id):
        parser.error("--process-id must be a 32-character hexadecimal workflow ID")
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    try:
        helper = load_helper(args.helper)
        folder = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "TotalAgilityRequestWebpage"
        store = SubmissionStore(folder / "submissions.sqlite3")
        server = RequestServer(args.port, Application(TotalAgility(helper, args.process_id, args.base), store))
    except (OSError, ValueError, sqlite3.Error) as error:
        LOGGER.error("Cannot start the app (%s). Check paths, journal permissions, and port.", type(error).__name__)
        return 1
    LOGGER.info("Local prototype: http://127.0.0.1:%d (not for shared/public hosting)", args.port)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        LOGGER.info("Stopping the local request form")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
