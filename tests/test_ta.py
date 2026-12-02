"""Offline tests for scripts/ta.py against a local http.server stub. Never touches a tenant."""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import stat
import sys
import tempfile
import threading
import unittest
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "skills" / "tungsten-totalagility" / "scripts"
FIXTURES = HERE / "fixtures"
XPDL_NS = "{http://www.wfmc.org/2008/XPDL2.1}"

PASSWORD = "Pw-test-only-7731"
SESSION_ID = "SESSION-test-only-123456"
TOKEN = "TOKEN-test-only-456789"
CLIENT_SECRET = "CLIENT-SECRET-test-only-999"


def load(name):
    spec = importlib.util.spec_from_file_location(name, str(SCRIPTS / (name + ".py")))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ta = load("ta")


class Stub(object):
    """A local server that records every request and returns canned JSON."""

    def __init__(self):
        self.requests = []
        self.processes = [{"Name": "Existing Process", "Version": 1.0}]
        stub = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_POST(self):
                length = int(self.headers.get("Content-Length") or 0)
                raw = self.rfile.read(length).decode("utf-8")
                stub.requests.append({"path": self.path, "headers": dict(self.headers), "raw": raw})
                code, answer = stub.answer(self.path, raw)
                data = json.dumps(answer).encode("utf-8")
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.base = "http://127.0.0.1:%d" % self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
        self.thread.start()

    def answer(self, path, raw):
        if path.endswith("/oauth/token"):
            return 200, {"access_token": TOKEN, "token_type": "bearer"}
        method = path.rsplit("/", 1)[-1]
        if method == "LogOnWithPassword2":
            return 200, {"d": {"SessionId": SESSION_ID}}
        if method == "GetProcessesSummary":
            return 200, {"d": list(self.processes)}
        if method == "GetCategories":
            return 200, {"d": [{"Identity": {"Name": "Existing_Category", "Id": "C1"}}]}
        if method == "ImportXpdl":
            self.processes.append({"Name": "Fresh Process", "Version": 1.0})
            return 200, {"d": []}
        if method == "ExportProcesses":
            return 200, {"d": [{"Xml": "<Process/>"}]}
        if method == "GetJobState":
            return 200, {"d": "Active"}
        if method == "LogOff":
            return 200, {"d": None}
        if method == "GetBoom":
            return 500, {"Message": "invalid session %s" % SESSION_ID}
        return 200, {"d": {"echo": method}}

    def methods(self):
        return [r["path"].rsplit("/", 1)[-1] for r in self.requests]

    def stop(self):
        self.server.shutdown()
        self.server.server_close()


class TaTestCase(unittest.TestCase):
    def setUp(self):
        self.stub = Stub()
        self.tmp = Path(tempfile.mkdtemp(prefix="ta-test-"))
        self.session_file = self.tmp / "cfg" / "session.json"
        env = {k: v for k, v in os.environ.items()
               if k not in ("TA_BASE", "TA_CLIENT_ID", "TA_CLIENT_SECRET", "TA_SESSION_FILE")}
        env["TA_SESSION_FILE"] = str(self.session_file)
        self.env = mock.patch.dict(os.environ, env, clear=True)
        self.env.start()
        self.cwd = os.getcwd()
        os.chdir(str(self.tmp))

    def tearDown(self):
        os.chdir(self.cwd)
        self.env.stop()
        self.stub.stop()
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def run_ta(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(ta.getpass, "getpass", return_value=PASSWORD):
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                try:
                    code = ta.main(list(argv))
                except SystemExit as error:
                    code = error.code
        out, err = out.getvalue(), err.getvalue()
        for secret in (PASSWORD, SESSION_ID, TOKEN, CLIENT_SECRET):
            self.assertNotIn(secret, out, "secret leaked to stdout")
            self.assertNotIn(secret, err, "secret leaked to stderr")
        return code, out, err

    def login(self, *extra):
        code, out, err = self.run_ta("login", "tester", "--base", self.stub.base, *extra)
        self.assertEqual(code, 0, err)
        self.stub.requests.clear()


class LoginTests(TaTestCase):
    def test_missing_base_exits_nonzero(self):
        code, out, err = self.run_ta("login", "tester")
        self.assertNotEqual(code, 0)
        self.assertIn("TA_BASE", err)
        self.assertEqual(self.stub.requests, [])
        self.assertFalse(self.session_file.exists())

    def test_ta_base_environment_variable(self):
        os.environ["TA_BASE"] = self.stub.base
        code, out, err = self.run_ta("login", "tester")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.stub.methods(), ["LogOnWithPassword2"])

    def test_login_cloud_url_and_secrets_hidden(self):
        code, out, err = self.run_ta("login", "tester", "--base", self.stub.base)
        self.assertEqual(code, 0, err)
        request = self.stub.requests[0]
        self.assertEqual(request["path"], "/services/sdk/UserService.svc/json/LogOnWithPassword2")
        body = json.loads(request["raw"])
        self.assertEqual(body["userIdentityWithPassword"]["Password"], PASSWORD)  # reached the stub
        self.assertEqual(body["userIdentityWithPassword"]["UserId"], "tester")
        saved = json.loads(self.session_file.read_text(encoding="utf-8"))
        self.assertEqual(saved["sessionId"], SESSION_ID)
        self.assertNotIn(PASSWORD, self.session_file.read_text(encoding="utf-8"))

    def test_onprem_url_shape_saved_at_login(self):
        code, out, err = self.run_ta("login", "tester", "--base", self.stub.base, "--onprem")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.stub.requests[0]["path"],
                         "/TotalAgility/Services/Sdk/UserService.svc/json/LogOnWithPassword2")
        self.stub.requests.clear()
        code, out, err = self.run_ta("list")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.stub.requests[0]["path"],
                         "/TotalAgility/Services/Sdk/ProcessService.svc/json/GetProcessesSummary")

    def test_oauth_login_and_header(self):
        os.environ["TA_CLIENT_ID"] = "client-one"
        os.environ["TA_CLIENT_SECRET"] = CLIENT_SECRET
        code, out, err = self.run_ta("login", "--oauth", "--base", self.stub.base)
        self.assertEqual(code, 0, err)
        token_request = self.stub.requests[0]
        self.assertEqual(token_request["path"], "/oauth/token")
        self.assertIn("grant_type=client_credentials", token_request["raw"])
        self.stub.requests.clear()
        code, out, err = self.run_ta("list")
        self.assertEqual(code, 0, err)
        request = self.stub.requests[0]
        self.assertEqual(request["headers"].get("Authorization"), "Bearer " + TOKEN)
        self.assertNotIn("sessionId", json.loads(request["raw"]))

    def test_oauth_needs_environment(self):
        code, out, err = self.run_ta("login", "--oauth", "--base", self.stub.base)
        self.assertEqual(code, 2)
        self.assertEqual(self.stub.requests, [])

    def test_logout_deletes_session(self):
        self.login()
        code, out, err = self.run_ta("logout")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.stub.methods(), ["LogOff"])
        self.assertFalse(self.session_file.exists())

    def test_not_logged_on(self):
        code, out, err = self.run_ta("list")
        self.assertEqual(code, 2)
        self.assertIn("not logged on", err)


class ReadTests(TaTestCase):
    def test_list_and_check(self):
        self.login()
        code, out, err = self.run_ta("list")
        self.assertEqual(code, 0, err)
        self.assertIn("Existing Process", out)
        body = json.loads(self.stub.requests[0]["raw"])
        self.assertEqual(body["sessionId"], SESSION_ID)
        self.assertEqual(self.stub.requests[0]["path"], "/services/sdk/ProcessService.svc/json/GetProcessesSummary")
        code, out, err = self.run_ta("check")
        self.assertEqual(code, 0, err)

    def test_export_writes_file(self):
        self.login()
        code, out, err = self.run_ta("export", "Existing Process")
        self.assertEqual(code, 0, err)
        self.assertEqual((self.tmp / "Existing_Process.xml").read_text(encoding="utf-8"), "<Process/>")

    def test_call_read_only_sends(self):
        self.login()
        code, out, err = self.run_ta("call", "JobService", "GetJobState", "--json", '{"jobIdentity": {"Id": "J1"}}')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.stub.requests[0]["path"], "/services/sdk/JobService.svc/json/GetJobState")
        self.assertEqual(json.loads(out), "Active")

    def test_call_locking_get_is_treated_as_changing(self):
        self.login()
        code, out, err = self.run_ta("call", "CaptureDesignService", "GetBasicDocumentGroupForEditing",
                                     "--json", '{"name": "G"}')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.stub.requests, [])
        self.assertTrue(json.loads(out)["dryRun"])

    def test_call_error_hides_session_id(self):
        self.login()
        code, out, err = self.run_ta("call", "ProcessService", "GetBoom")
        self.assertEqual(code, 1)
        self.assertIn("<hidden>", err)

    def test_job_status(self):
        self.login()
        code, out, err = self.run_ta("job", "status", "J42")
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(out)["state"], "Active")
        self.assertEqual(json.loads(self.stub.requests[0]["raw"])["jobIdentity"], {"Id": "J42"})


class ChangeSafetyTests(TaTestCase):
    def changing_commands(self, xpdl, package):
        return [
            ("import", str(xpdl)),
            ("package", "import", str(package), "--options", '{"OverwriteNonVersionedItems": false}'),
            ("package", "deploy", "--package-name", "Pkg", "--deployment-name", "Dev"),
            ("process", "release", "Existing Process", "--version", "0.1"),
            ("test", "plan", "Existing Process"),
            ("test", "suite", "Suite One"),
            ("job", "create", "Existing Process", "--var", "Amount=5"),
            ("call", "ProcessService", "ReleaseProcess", "--json", '{"processIdentity": {"Name": "X", "Version": 0.1}}'),
        ]

    def write_xpdl(self, process_name):
        code, out, err = self.run_ta("new", process_name, "One", "Two", "-o", str(self.tmp / "flow.xpdl"))
        self.assertEqual(code, 0, err)
        return self.tmp / "flow.xpdl"

    def test_changing_commands_send_nothing_without_send(self):
        self.login()
        xpdl = self.write_xpdl("Fresh Process")
        for argv in self.changing_commands(xpdl, FIXTURES / "package_ok.zip"):
            self.stub.requests.clear()
            code, out, err = self.run_ta(*argv)
            self.assertEqual(code, 0, "%s: %s" % (argv, err))
            changing = [m for m in self.stub.methods() if not m.startswith("Get")]
            self.assertEqual(changing, [], "%s sent a changing request" % (argv,))
            shown = json.loads(out)
            self.assertTrue(shown["dryRun"])
            self.assertTrue(shown["url"].startswith(self.stub.base + "/services/sdk/"))
            self.assertEqual(shown["body"].get("sessionId"), "<hidden>")
            self.assertIn("--send", err)

    def test_dry_run_without_login_uses_placeholder(self):
        code, out, err = self.run_ta("process", "release", "X", "--version", "1")
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(out)["url"],
                         "https://<your-tenant>/services/sdk/ProcessService.svc/json/ReleaseProcess")
        self.assertEqual(self.stub.requests, [])

    def test_dry_run_onprem_url(self):
        self.login()
        code, out, err = self.run_ta("test", "plan", "P", "--onprem")
        self.assertEqual(json.loads(out)["url"],
                         self.stub.base + "/TotalAgility/Services/Sdk/ProcessTestService.svc/json/ExecuteTestPlan")

    def test_import_refuses_duplicate_with_send(self):
        self.login()
        xpdl = self.write_xpdl("Existing Process")
        code, out, err = self.run_ta("import", str(xpdl), "--send")
        self.assertEqual(code, 1)
        self.assertIn("already on the tenant", err)
        self.assertNotIn("ImportXpdl", self.stub.methods())

    def test_import_sends_with_send(self):
        self.login()
        xpdl = self.write_xpdl("Fresh Process")
        code, out, err = self.run_ta("import", str(xpdl), "--send")
        self.assertEqual(code, 0, err)
        self.assertIn("ImportXpdl", self.stub.methods())
        self.assertIn("Created: Fresh Process", out)

    def test_send_requires_login(self):
        code, out, err = self.run_ta("job", "create", "P", "--send")
        self.assertEqual(code, 2)
        self.assertEqual(self.stub.requests, [])

    def test_job_create_body(self):
        self.login()
        code, out, err = self.run_ta("job", "create", "P", "--var", "A=1", "--send")
        self.assertEqual(code, 0, err)
        body = json.loads(self.stub.requests[0]["raw"])
        self.assertEqual(body["processIdentity"], {"Name": "P"})
        self.assertEqual(body["jobInitialization"], {"InputVariables": [{"Id": "A", "Value": "1"}]})

    def test_start_date_needs_id(self):
        code, out, err = self.run_ta("job", "create", "P", "--start-date", "2026-01-01")
        self.assertEqual(code, 2)

    def test_package_import_rejects_undocumented_option(self):
        code, out, err = self.run_ta("package", "import", str(FIXTURES / "package_ok.zip"),
                                     "--options", '{"MadeUpOption": true}')
        self.assertEqual(code, 2)


class NewTests(TaTestCase):
    def parse(self, path):
        root = ET.parse(str(path)).getroot()
        self.assertEqual(root.tag, XPDL_NS + "Package")
        return root

    def test_positional(self):
        code, out, err = self.run_ta("new", "Intake Demo", "Check request", "Approve")
        self.assertEqual(code, 0, err)
        root = self.parse(self.tmp / "Intake_Demo.xpdl")
        proc = root.find(".//%sWorkflowProcess" % XPDL_NS)
        ids = [a.get("Id") for a in proc.iter(XPDL_NS + "Activity")]
        self.assertEqual(ids, ["Start", "Step1", "Step2", "End"])
        links = [(t.get("From"), t.get("To")) for t in proc.iter(XPDL_NS + "Transition")]
        self.assertEqual(links, [("Start", "Step1"), ("Step1", "Step2"), ("Step2", "End")])
        performers = [p.text for p in proc.iter(XPDL_NS + "Performer")]
        self.assertEqual(performers, ["Reviewer", "Reviewer"])
        self.assertEqual(root.get("Name"), "Intake_Demo")
        self.assertEqual(self.stub.requests, [])

    def test_outline_with_gateways_and_subprocess(self):
        code, out, err = self.run_ta("new", "--outline", str(FIXTURES / "outline_gateway.json"), "-o", "o.xpdl")
        self.assertEqual(code, 0, err)
        root = self.parse(self.tmp / "o.xpdl")
        procs = {p.get("Id"): p for p in root.iter(XPDL_NS + "WorkflowProcess")}
        self.assertEqual(set(procs), {"Request_Review", "Archive_Request"})
        main = procs["Request_Review"]
        acts = {a.get("Id"): a for a in main.iter(XPDL_NS + "Activity")}
        self.assertEqual(set(acts), {"Start", "Check", "Decide", "Approve", "Reject", "Split",
                                     "Notify", "Archive", "Join", "End"})
        self.assertEqual(acts["Decide"].find(XPDL_NS + "Route").get("GatewayType"), "XOR")
        self.assertEqual(acts["Split"].find(XPDL_NS + "Route").get("GatewayType"), "AND")
        self.assertIsNotNone(acts["Join"].find(".//%sJoin" % XPDL_NS))
        sub = acts["Archive"].find(".//%sSubFlow" % XPDL_NS)
        self.assertEqual((sub.get("Id"), sub.get("Execution")), ("Archive_Request", "SYNCHR"))
        trans = {t.get("Id"): t for t in main.iter(XPDL_NS + "Transition")}
        links = {(t.get("From"), t.get("To")) for t in trans.values()}
        self.assertTrue({("Start", "Check"), ("Check", "Decide"), ("Decide", "Approve"), ("Decide", "Reject"),
                         ("Approve", "Split"), ("Reject", "End"), ("Split", "Notify"), ("Split", "Archive"),
                         ("Notify", "Join"), ("Archive", "Join"), ("Join", "End")} == links)
        conditions = {(t.get("From"), t.get("To")): t.find(XPDL_NS + "Condition") for t in trans.values()}
        self.assertEqual(conditions[("Decide", "Approve")].get("Type"), "CONDITION")
        self.assertEqual(conditions[("Decide", "Approve")].find(XPDL_NS + "Expression").text, "Approved = true")
        self.assertEqual(conditions[("Decide", "Reject")].get("Type"), "OTHERWISE")
        split_refs = [r.get("Id") for r in acts["Decide"].iter(XPDL_NS + "TransitionRef")]
        self.assertEqual(sorted(split_refs), sorted(t for t, v in trans.items() if v.get("From") == "Decide"))
        fields = [d.get("Id") for d in main.iter(XPDL_NS + "DataField")]
        self.assertEqual(fields, ["Approved", "Comment"])
        roles = [p.get("Id") for p in main.iter(XPDL_NS + "Participant")]
        self.assertEqual(roles, ["Reviewer", "Approver"])
        # roles stay at process level: no package-level Participants
        self.assertIsNone(root.find(XPDL_NS + "Participants"))

    def test_subprocess_missing_target_warns(self):
        outline = {"name": "Solo", "roles": ["R"], "steps": [{"id": "Call", "subprocess": "Elsewhere"}]}
        code, out, err = self.run_ta("new", "--outline", json.dumps(outline), "-o", "s.xpdl")
        self.assertEqual(code, 0, err)
        self.assertIn("Synchronization node", err)

    def test_bad_ids_and_branches_are_errors(self):
        bad = [
            {"name": "Bad", "roles": ["R"], "steps": [{"id": "A", "next": 'x" y'}]},
            {"name": "Bad", "roles": ["R"], "steps": [{"id": "A&B"}]},
            {"name": "Bad", "roles": ["R"], "steps": [{"id": "G", "gateway": "exclusive", "branches": ["A"]}]},
        ]
        for outline in bad:
            code, out, err = self.run_ta("new", "--outline", json.dumps(outline), "-o", "b.xpdl", "--force")
            self.assertEqual(code, 2, outline)
            self.assertNotIn("Traceback", err)

    def test_join_and_split_in_one_restrictions_element(self):
        outline = {"name": "P", "roles": ["R"], "steps": [
            {"id": "S", "gateway": "parallel", "branches": [{"to": "A"}, {"to": "B"}]},
            {"id": "A", "next": "G"}, {"id": "B", "next": "G"},
            {"id": "G", "gateway": "parallel", "join": True, "branches": [{"to": "C"}, {"to": "D"}]},
            {"id": "C", "next": "End"}, {"id": "D", "next": "End"}]}
        code, out, err = self.run_ta("new", "--outline", json.dumps(outline), "-o", "j.xpdl")
        self.assertEqual(code, 0, err)
        root = ET.parse(str(self.tmp / "j.xpdl")).getroot()
        gate = [a for a in root.iter(XPDL_NS + "Activity") if a.get("Id") == "G"][0]
        self.assertEqual(len(gate.findall(XPDL_NS + "TransitionRestrictions")), 1)
        self.assertIsNotNone(gate.find(".//%sJoin" % XPDL_NS))
        self.assertIsNotNone(gate.find(".//%sSplit" % XPDL_NS))

    def test_unknown_target_is_error(self):
        outline = {"name": "Bad", "roles": ["R"], "steps": [{"id": "A", "next": "Nowhere"}]}
        code, out, err = self.run_ta("new", "--outline", json.dumps(outline), "-o", "b.xpdl")
        self.assertEqual(code, 2)


class PortabilityTests(TaTestCase):
    def test_default_session_path_under_home(self):
        del os.environ["TA_SESSION_FILE"]
        with mock.patch.object(ta.Path, "home", return_value=self.tmp / "home"):
            path = ta.session_path()
        self.assertEqual(path.parts[-3:], (".config", "totalagility", "session.json"))
        self.assertEqual(path, self.tmp / "home" / ".config" / "totalagility" / "session.json")

    def test_session_file_override(self):
        os.environ["TA_SESSION_FILE"] = str(self.tmp / "elsewhere" / "s.json")
        self.assertEqual(ta.session_path(), self.tmp / "elsewhere" / "s.json")
        self.login()
        self.assertTrue((self.tmp / "elsewhere" / "s.json").exists())

    def test_windows_permission_fallback(self):
        target = str(self.tmp / "win" / "session.json")
        err = io.StringIO()
        with mock.patch.object(ta.os, "name", "nt"), contextlib.redirect_stderr(err):
            ta.write_session(target, {"base": "x", "sessionId": "abc"})
        self.assertIn("not restricted", err.getvalue())
        with open(target, encoding="utf-8") as handle:
            self.assertEqual(json.load(handle)["sessionId"], "abc")

    @unittest.skipIf(os.name == "nt", "POSIX permissions")
    def test_posix_permissions(self):
        target = self.tmp / "posix" / "session.json"
        ta.write_session(target, {"a": 1})
        self.assertEqual(stat.S_IMODE(target.stat().st_mode), 0o600)

    def test_url_shapes(self):
        self.assertEqual(ta.service_url("https://h/", "UserService", "LogOff"),
                         "https://h/services/sdk/UserService.svc/json/LogOff")
        self.assertEqual(ta.service_url("https://h", "UserService", "LogOff", onprem=True),
                         "https://h/TotalAgility/Services/Sdk/UserService.svc/json/LogOff")

    def test_help(self):
        code, out, err = self.run_ta("--help")
        self.assertEqual(code, 0)
        self.assertIn("python ta.py", out)
        self.assertIn("https://<your-tenant>", out)

    def test_help_of_every_subcommand(self):
        commands = [["login"], ["check"], ["list"], ["new"], ["import"], ["export"], ["call"], ["logout"],
                    ["package", "export"], ["package", "import"], ["package", "deploy"], ["process", "release"],
                    ["test", "plan"], ["test", "suite"], ["job", "create"], ["job", "status"]]
        for argv in commands:
            code, out, err = self.run_ta(*(argv + ["--help"]))
            self.assertEqual(code, 0, argv)
            self.assertIn("usage:", out)

    def test_clean_errors_not_tracebacks(self):
        code, out, err = self.run_ta("package", "import", str(self.tmp / "missing.zip"), "--options", "{}")
        self.assertEqual(code, 2)
        self.assertNotIn("Traceback", err)
        self.session_file.parent.mkdir(parents=True)
        self.session_file.write_text("not json", encoding="utf-8")
        code, out, err = self.run_ta("list")
        self.assertEqual(code, 2)
        self.assertNotIn("Traceback", err)

    def test_no_subprocess_in_portable_scripts(self):
        for name in ("ta.py", "tta_find.py", "package_inspect.py"):
            text = (SCRIPTS / name).read_text(encoding="utf-8")
            self.assertNotIn("import subprocess", text, name)
            self.assertNotIn("os.system", text, name)


if __name__ == "__main__":
    unittest.main()


class AutomaticStepTests(unittest.TestCase):
    """An automatic placeholder step has no performer and needs no role."""

    def test_automatic_step_has_no_performer(self):
        import importlib.util, json, tempfile, pathlib, subprocess, sys, xml.dom.minidom
        script = pathlib.Path(__file__).resolve().parents[1] / "skills" / "tungsten-totalagility" / "scripts" / "ta.py"
        with tempfile.TemporaryDirectory() as tmp:
            outline = {"name": "Auto Demo", "category": "Auto_Demo", "roles": ["Owner"], "steps": [
                {"id": "Ask", "name": "Ask", "role": "Owner"},
                {"id": "Call", "name": "LLM: Do work", "automatic": True},
                {"id": "Sign", "name": "Sign off", "role": "Owner"}]}
            src = pathlib.Path(tmp) / "o.json"
            src.write_text(json.dumps(outline), encoding="utf-8")
            out = pathlib.Path(tmp) / "o.xpdl"
            r = subprocess.run([sys.executable, str(script), "new", "--outline", str(src), "-o", str(out)],
                               capture_output=True, text=True, cwd=tmp)
            self.assertEqual(r.returncode, 0, r.stderr)
            doc = xml.dom.minidom.parse(str(out))
            acts = {a.getAttribute("Id"): a for a in doc.getElementsByTagNameNS("*", "Activity")}
            self.assertEqual(len(acts["Call"].getElementsByTagNameNS("*", "Performer")), 0)
            self.assertEqual(len(acts["Ask"].getElementsByTagNameNS("*", "Performer")), 1)

    def test_long_activity_name_is_refused(self):
        import json, tempfile, pathlib, subprocess, sys
        script = pathlib.Path(__file__).resolve().parents[1] / "skills" / "tungsten-totalagility" / "scripts" / "ta.py"
        with tempfile.TemporaryDirectory() as tmp:
            outline = {"name": "Long Demo", "roles": ["Owner"], "steps": [
                {"id": "A", "name": "x" * 41, "role": "Owner"}]}
            src = pathlib.Path(tmp) / "o.json"
            src.write_text(json.dumps(outline), encoding="utf-8")
            r = subprocess.run([sys.executable, str(script), "new", "--outline", str(src), "-o",
                                str(pathlib.Path(tmp) / "o.xpdl")], capture_output=True, text=True, cwd=tmp)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("41 characters", r.stderr)
