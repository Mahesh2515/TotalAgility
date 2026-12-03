#!/usr/bin/env python3
"""ta.py - one-file command line tool for Tungsten TotalAgility (JSON SDK services).

Needs only Python 3 (standard library). Runs unchanged on Windows, macOS and Linux.
The command may be called python, python3 or py on your machine.

  python ta.py login <UserId> --base https://<your-tenant>   log on; type the password at the prompt
  python ta.py login --oauth --base https://<your-tenant>    OAuth client credentials (unverified, see below)
  python ta.py check                       is the saved session still valid?
  python ta.py list [text]                 list processes (optionally: name contains text)
  python ta.py new <Name> <Step> ...       write <Name>.xpdl with one manual step per <Step>
  python ta.py new --outline flow.json     write an XPDL file from an outline (roles, variables, gateways)
  python ta.py import <file.xpdl>          import a workflow; refuses if the names already exist
  python ta.py export <ProcessName>        save a process to <ProcessName>.xml
  python ta.py call <Service> <Method> --json '{...}'   any documented JSON SDK method
  python ta.py package export|import|deploy ...
  python ta.py process release <Name> --version 0.1
  python ta.py test plan <Process> | test suite <Suite>
  python ta.py job create <Process> [--var ID=VALUE] | job status <JobId>
  python ta.py logout                      end the session and delete the saved session file

SAFETY: every command that changes a tenant (import, package import, package deploy,
process release, test plan, test suite, job create, and call for any method that does not
start with Get and is not a known read-only method; GetBasicDocumentGroupForEditing
counts as changing because it locks the document group) only PRINTS the request (URL, method
and JSON body with the session ID hidden) and exits 0. Add --send to really send it.

Tenant address: --base https://<your-tenant> on login, or the TA_BASE environment variable.
There is no built-in address. Add --onprem for an on-premise server: URLs then become
<base>/TotalAgility/Services/Sdk/<Service>.svc/json/<Method> instead of the cloud shape
<base>/services/sdk/<Service>.svc/json/<Method>.

The password is only typed at the prompt: never an argument, never an environment variable,
never printed or stored. The session ID is kept in <home>/.config/totalagility/session.json
(override with TA_SESSION_FILE) and is never printed. On Windows that file is not limited
to your user account the way it is on macOS and Linux; keep your home folder private.

Status on a tenant (TotalAgility Cloud 2026.3):
  command              status
  check, list, export  run successfully inside this tool
  call (read-only)     run successfully for CategoryService.GetCategories
  new                  files written by `new --outline` were imported: manual steps, automatic
                       placeholders, exclusive gateways with a condition and a default branch,
                       backward loops, ten variables. Activity names of 43 and 44 characters
                       were refused by the tenant; `new` now stops at 40
  import --send        run successfully. One process with 26 steps and one with 4 steps were
                       created and read back by export. Automatic placeholders and gateways
                       both arrive as the same automatic node type, gateways with their
                       branching rules. Observed side effects: an import that fails can still
                       create the category; processes in one file succeed or fail one by one;
                       a package named like an existing category is added to that category
  parallel gateway and sub-process call   REFUSED once: a process that had both came back
                       with "The Activities could not be imported as it is invalid". Which of
                       the two caused it was not isolated
  login (password)     never run inside this tool. The same call (LogOnWithPassword2) worked
                       once from an earlier script
  logout               never run
  login --oauth        never run. /oauth/token was observed on a 2026.3 tenant's REST API
                       page, not in the 2026.4 documentation; the 2026.4 documentation does
                       not state that a token is accepted by Service.Method JSON calls
  call (changing), package *, process release, test *, job *   never run (documented methods only)
  Windows              never run on Windows

Exit codes: 0 ok (also a dry run), 1 the tenant call failed or the tool refused,
2 usage or configuration problem (no address, not logged on, bad input).

Written against the 2026.4 SDK documentation:
  https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/index.html
  .../help/AdvancedStudio/All_Shared/Import/c_importxpdlktamapping.html (XPDL mapping)
"""
import argparse
import base64
import copy
import getpass
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.dom.minidom
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

PLACEHOLDER_BASE = "https://<your-tenant>"
EXIT_FAIL = 1
EXIT_USAGE = 2
HIDDEN = "<hidden>"

# Methods that do not start with Get but only read (from the 2026.4 API index).
READ_ONLY_METHODS = {
    "ExportProcesses", "ExportPackageToBytes", "ExportPackageToBytes2", "ExportPackage2",
    "ExportBusinessCalendarDataAsXml", "IsWorkingDateTime", "IsWorkingDay", "DoesCaseExist",
    "IsAccessPermitted",
}

# Methods that start with Get but change something: the 2026.4 docs say this one
# "Locks the named document group for editing".
CHANGING_GET_METHODS = {"GetBasicDocumentGroupForEditing"}

# Property names of SpaPackageImportOptions3 and DeploymentImportOptions (2026.4 model index).
SPA_IMPORT_OPTIONS3 = {
    "ImportFormRoleMembers", "ImportFormSecurityRoles", "ImportFormSecurityTokens", "ImportFormWebServices",
    "OverwriteExistingDevices", "OverwriteExistingDeviceSettings", "OverwriteExistingDevicesProfiles",
    "OverwriteExistingTransformationSettings", "OverwriteFormGlobalVariables", "OverwriteGroupMembers",
    "OverwriteNonVersionedItems", "OverwriteServerVariables", "SpaPackageImportType",
}
DEPLOYMENT_IMPORT_OPTIONS = {
    "ImportRoleMembers", "ImportSecurityRoles", "ImportSecurityTokens", "IncludeExportConnectorMappings",
    "OverwriteExistingDeviceProfiles", "OverwriteExistingDevices", "OverwriteExistingDeviceSettings",
    "OverwriteExistingGlobalVariables", "OverwriteExistingRoles", "OverwriteExistingServerVariables",
    "OverwriteExistingTransformationSettings", "OverwriteGroupMembers", "OverwriteNonVersionedItems",
    "OverwriteWebServiceReferences",
}
# XPDL BasicType values accepted in an outline. The mapping page: Time and Reference import as String.
BASIC_TYPES = {"STRING", "FLOAT", "INTEGER", "BOOLEAN", "DATETIME", "DATE", "TIME", "REFERENCE"}


class Fail(Exception):
    def __init__(self, message, code=EXIT_FAIL):
        Exception.__init__(self, message)
        self.code = code


# Longest activity name `new` will write. Observed on a 2026.3 cloud tenant: ImportXpdl refused
# names of 43 and 44 characters and accepted names up to 38. The documentation states no limit.
MAX_ACTIVITY_NAME = 40

def die(message, code=EXIT_FAIL):
    raise Fail(message, code)


def note(message):
    print("ta: " + message, file=sys.stderr)


def emit(value):
    print(json.dumps(value, indent=2, ensure_ascii=False))


# ---------------------------------------------------------------- session file

def session_path():
    """<home>/.config/totalagility/session.json, or the TA_SESSION_FILE override."""
    override = os.environ.get("TA_SESSION_FILE")
    if override:
        return Path(override).expanduser()
    return Path.home() / ".config" / "totalagility" / "session.json"


def read_session():
    path = session_path()
    if not path.exists():
        return None
    with open(str(path), encoding="utf-8") as handle:
        return json.load(handle)


def write_session(path, data):
    """Write the session file. POSIX: folder 0700, file 0600. Windows: a one-line note instead."""
    path = str(path)
    folder = os.path.dirname(path)
    if os.name == "nt":
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as out:
            json.dump(data, out)
        note("on Windows the session file is not restricted to your user account: %s" % path)
        return
    if folder:
        os.makedirs(folder, mode=0o700, exist_ok=True)
    handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(handle, "w", encoding="utf-8") as out:
        json.dump(data, out)
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


# ---------------------------------------------------------------- HTTP

def service_url(base, service, method, onprem=False):
    """Documented JSON endpoint shape. Cloud: no /TotalAgility/ part (observed on a 2026.3 tenant)."""
    base = base.rstrip("/")
    if onprem:
        return "%s/TotalAgility/Services/Sdk/%s.svc/json/%s" % (base, service, method)
    return "%s/services/sdk/%s.svc/json/%s" % (base, service, method)


def scrub(text, secrets):
    for secret in secrets:
        if secret:
            text = text.replace(secret, HIDDEN)
    return text


def http_post(url, data, headers, secrets, label):
    request = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            raw = response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as error:
        text = scrub(error.read().decode("utf-8", errors="replace")[:1500], secrets)
        try:
            text = json.loads(text).get("Message") or text
        except (ValueError, AttributeError):
            pass
        die("%s failed (HTTP %s): %s" % (label, error.code, scrub(str(text), secrets)))
    except urllib.error.URLError as error:
        die("cannot reach %s: %s" % (url.split("/services/")[0].split("/TotalAgility/")[0], error.reason))
    return raw


def post_json(base, service, method, body, onprem=False, headers=None, secrets=()):
    """POST JSON and return the 'd' value of the answer."""
    all_headers = {"Content-Type": "application/json; charset=utf-8"}
    all_headers.update(headers or {})
    raw = http_post(service_url(base, service, method, onprem), json.dumps(body).encode("utf-8"),
                    all_headers, secrets, "%s.%s" % (service, method))
    try:
        out = json.loads(raw or "null")
    except ValueError:
        die("%s.%s answered with something that is not JSON" % (service, method))
    return out.get("d", out) if isinstance(out, dict) else out


def mask_body(body):
    shown = copy.deepcopy(body)
    if "sessionId" in shown:
        shown["sessionId"] = HIDDEN
    if isinstance(shown.get("packageData"), list):
        shown["packageData"] = "<%d bytes as a JSON number array>" % len(shown["packageData"])
    if isinstance(shown.get("xpdlToImport"), str) and len(shown["xpdlToImport"]) > 300:
        text = shown["xpdlToImport"]
        shown["xpdlToImport"] = text[:300] + "... (%d characters in all)" % len(text)
    return shown


class Client(object):
    """Where and how to call: the saved session, or for a dry run the best address known."""

    def __init__(self, args, need_session=True):
        session = read_session()
        if session is None and need_session:
            die("not logged on. Run: python ta.py login <UserId> --base https://<your-tenant>", EXIT_USAGE)
        session = session or {}
        self.base = session.get("base") or os.environ.get("TA_BASE") or PLACEHOLDER_BASE
        self.onprem = bool(getattr(args, "onprem", False) or session.get("onprem"))
        self.session_id = session.get("sessionId")
        self.token = session.get("accessToken")
        self.user = session.get("userId", "")
        self.logged_on = bool(session)

    def body(self, params):
        body = dict(params)
        if not self.token:
            body["sessionId"] = self.session_id if self.session_id else HIDDEN
        return body

    def headers(self):
        # UNVERIFIED: the 2026.3 tenant's REST API page says the Authorization header takes a
        # session ID or an OAuth access token. The scheme ("Bearer") and whether JSON SDK
        # Service.Method calls accept it are not in the 2026.4 documentation.
        if self.token:
            return {"Authorization": "Bearer " + self.token}
        return {}

    def send(self, service, method, **params):
        return post_json(self.base, service, method, self.body(params), self.onprem, self.headers(),
                         secrets=(self.session_id, self.token))

    def show(self, service, method, params):
        headers = {"Content-Type": "application/json; charset=utf-8"}
        if self.token:
            headers["Authorization"] = "Bearer " + HIDDEN
        emit({"dryRun": True, "httpMethod": "POST", "url": service_url(self.base, service, method, self.onprem),
              "headers": headers, "body": mask_body(self.body(params))})
        if not self.logged_on:
            note("not logged on: the address and session shown are placeholders")
        note("nothing was sent. Add --send to send this request.")

    def change(self, args, service, method, **params):
        """Send a changing call only with --send; otherwise print it. Returns (sent, result)."""
        if not getattr(args, "send", False):
            self.show(service, method, params)
            return False, None
        if not self.logged_on:
            die("not logged on. Run: python ta.py login <UserId> --base https://<your-tenant>", EXIT_USAGE)
        return True, self.send(service, method, **params)


def list_processes(client):
    return client.send("ProcessService", "GetProcessesSummary", processesSummaryFilter={"AccessType": 0}) or []


def list_category_names(client):
    categories = client.send("CategoryService", "GetCategories", categoryFilter={
        "CategoryLevel": 2, "ParentCategory": {"Id": "", "Name": ""}, "CheckAccess": True, "SearchText": ""}) or []
    return [(c.get("Identity") or {}).get("Name", "") for c in categories]


# ---------------------------------------------------------------- login, check, list, logout

def cmd_login(args):
    base = (args.base or os.environ.get("TA_BASE") or "").rstrip("/")
    if not base:
        die("no tenant address. Give --base https://<your-tenant> or set TA_BASE.", EXIT_USAGE)
    if not re.match(r"^https?://", base):
        die("the tenant address must start with https:// (got %r)" % base, EXIT_USAGE)
    path = session_path()
    if args.oauth:
        return login_oauth(args, base, path)
    if not args.user:
        die("give the user ID: python ta.py login <UserId> --base https://<your-tenant>", EXIT_USAGE)
    identity = {"UserId": args.user, "UnconditionalLogOn": True}
    if args.protocol is not None:
        identity["LogOnProtocol"] = args.protocol
    password = getpass.getpass("TotalAgility password for %s: " % args.user)
    identity["Password"] = password
    session = post_json(base, "UserService", "LogOnWithPassword2", {"userIdentityWithPassword": identity},
                        onprem=args.onprem, secrets=(password,))
    identity["Password"] = None
    session_id = (session or {}).get("SessionId") if isinstance(session, dict) else None
    if not session_id:
        die("logon answered without a session ID")
    write_session(path, {"base": base, "userId": args.user, "sessionId": session_id, "onprem": bool(args.onprem)})
    print("Logged on to %s as %s. Session saved in %s" % (base, args.user, path))
    return 0


def login_oauth(args, base, path):
    # UNVERIFIED. The <base>/oauth/token endpoint and its client credentials grant were
    # observed on a 2026.3 tenant's REST API page, not in the 2026.4 documentation.
    # Sending client_id and client_secret in the form body is an assumption.
    client_id = os.environ.get("TA_CLIENT_ID")
    secret = os.environ.get("TA_CLIENT_SECRET")
    if not client_id or not secret:
        die("set TA_CLIENT_ID and TA_CLIENT_SECRET for --oauth (from the TotalAgility OAuth clients page)", EXIT_USAGE)
    token_url = args.token_url or base + "/oauth/token"
    form = urllib.parse.urlencode({"grant_type": "client_credentials", "client_id": client_id,
                                   "client_secret": secret}).encode("utf-8")
    raw = http_post(token_url, form, {"Content-Type": "application/x-www-form-urlencoded"},
                    (secret,), "token request")
    try:
        answer = json.loads(raw)
    except ValueError:
        die("token endpoint answered with something that is not JSON")
    token = answer.get("access_token") if isinstance(answer, dict) else None
    if not token:
        die("token endpoint answered without an access_token")
    write_session(path, {"base": base, "userId": client_id, "accessToken": token, "auth": "oauth",
                         "onprem": bool(args.onprem)})
    print("Got an OAuth access token from %s for client %s. Saved in %s (unverified path: "
          "SDK calls will send it as an Authorization header)." % (token_url, client_id, path))
    return 0


def cmd_check(args):
    client = Client(args)
    count = len(list_processes(client))
    print("Session is valid: %s on %s (%d processes visible)." % (client.user, client.base, count))
    return 0


def cmd_list(args):
    client = Client(args)
    needle = (args.text or "").lower()
    rows = sorted((p.get("Name", ""), p.get("Version")) for p in list_processes(client)
                  if needle in p.get("Name", "").lower())
    for name, version in rows:
        print("%-60s v%s" % (name, version))
    print("%d process(es)." % len(rows))
    return 0


def cmd_logout(args):
    path = session_path()
    client = Client(args)
    try:
        if client.session_id:
            post_json(client.base, "UserService", "LogOff", {"sessionId": client.session_id},
                      onprem=client.onprem, secrets=(client.session_id,))
            print("Logged off.")
        else:
            print("OAuth token session: nothing to log off on the tenant.")
    finally:
        os.remove(str(path))
        print("Deleted %s" % path)
    return 0


# ---------------------------------------------------------------- import, export

def xpdl_names(path):
    """Return (package name, [process names]) from an XPDL file."""
    try:
        document = xml.dom.minidom.parse(str(path))
    except Exception as error:  # malformed XML
        die("%s is not valid XML: %s" % (path, error), EXIT_USAGE)
    package = document.documentElement
    if package.localName != "Package":
        die("%s is not an XPDL file (root element is <%s>, expected <Package>)" % (path, package.tagName), EXIT_USAGE)
    package_name = package.getAttribute("Name") or package.getAttribute("Id")
    processes = [p.getAttribute("Name") or p.getAttribute("Id")
                 for p in document.getElementsByTagNameNS("*", "WorkflowProcess")]
    if not processes:
        die("%s contains no <WorkflowProcess>" % path, EXIT_USAGE)
    return package_name, processes


def cmd_import(args):
    package_name, processes = xpdl_names(args.file)
    client = Client(args, need_session=args.send)
    if client.logged_on:
        existing = {p.get("Name", "").lower() for p in list_processes(client)}
        categories = {n.lower() for n in list_category_names(client)}
        clashes = ["process '%s'" % n for n in processes if n.lower() in existing]
        if package_name.lower() in categories:
            clashes.append("category '%s'" % package_name)
        if clashes and not args.force:
            die("already on the tenant: %s. Nothing was sent. Rename them in the file, "
                "or add --force to import anyway (seen once on a 2026.3 tenant: a package named like an "
                "existing category was added to that category; a process with an existing name was "
                "not tried)." % ", ".join(clashes))
    else:
        note("not logged on: the duplicate check was skipped")
    with open(str(args.file), encoding="utf-8") as handle:
        xpdl = handle.read()
    sent, problems = client.change(args, "ProcessService", "ImportXpdl", xpdlToImport=xpdl)
    if not sent:
        return 0
    for problem in problems or []:
        kind = "ERROR" if problem.get("Error") else "warning"
        print("%s at %s: %s" % (kind, problem.get("Element"), problem.get("Error") or problem.get("Warning")))
    after = {p.get("Name"): p.get("Version") for p in list_processes(client)}
    missing = [n for n in processes if n not in after]
    for name in processes:
        if name in after:
            print("Created: %s (version %s)" % (name, after[name]))
    if any(n in after for n in processes):
        if package_name.lower() in {n.lower() for n in list_category_names(client)}:
            print("Category confirmed on the tenant: %s" % package_name)
        else:
            print("Category NOT confirmed: '%s' is not in the tenant's category list. The processes "
                  "exist; open TotalAgility Designer to see where they landed." % package_name)
    if missing:
        die("import returned, but these are NOT on the tenant: %s" % ", ".join(missing))
    return 0


def safe_file_name(name, extension):
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name) + extension


def check_target(target, force):
    if os.path.exists(str(target)) and not force:
        die("%s already exists. Add --force to overwrite, or -o <other file>." % target, EXIT_USAGE)


def cmd_export(args):
    client = Client(args)
    exported = client.send("ProcessService", "ExportProcesses",
                           processesToExport=[{"Name": args.name}], exportOptions={})
    if not exported or not exported[0].get("Xml"):
        die("nothing was exported for '%s'" % args.name)
    target = args.output or safe_file_name(args.name, ".xml")
    check_target(target, args.force)
    with open(str(target), "w", encoding="utf-8") as out:
        out.write(exported[0]["Xml"])
    print("Saved %s (%d characters). This is TotalAgility's own export format: import it with "
          "Advanced Studio > Import. It holds tenant content, so treat it as confidential."
          % (target, len(exported[0]["Xml"])))
    return 0


# ---------------------------------------------------------------- generic call

def load_json_arg(value):
    if value is None:
        return {}
    text = value.strip()
    if not text.startswith(("{", "[")):
        try:
            with open(value, encoding="utf-8") as handle:
                text = handle.read()
        except OSError as error:
            die("cannot read JSON file %s: %s" % (value, error), EXIT_USAGE)
    try:
        return json.loads(text)
    except ValueError as error:
        die("not valid JSON: %s" % error, EXIT_USAGE)


def is_read_only(method):
    if method in CHANGING_GET_METHODS:
        return False
    return method.startswith("Get") or method in READ_ONLY_METHODS


def cmd_call(args):
    params = load_json_arg(args.json)
    if not isinstance(params, dict):
        die("--json must be a JSON object with one key per parameter name", EXIT_USAGE)
    params.pop("sessionId", None)
    for name in (args.service, args.method):
        if not re.match(r"^[A-Za-z][A-Za-z0-9]*$", name):
            die("service and method names are letters and digits only (got %r)" % name, EXIT_USAGE)
    if is_read_only(args.method):
        emit(Client(args).send(args.service, args.method, **params))
        return 0
    client = Client(args, need_session=args.send)
    sent, result = client.change(args, args.service, args.method, **params)
    if sent:
        emit(result)
    return 0


# ---------------------------------------------------------------- shortcuts (documented methods)

def identity(name=None, ident=None, version=None):
    out = {}
    if ident:
        out["Id"] = ident
    if name:
        out["Name"] = name
    if version is not None:
        out["Version"] = version
    return out


def bytes_from_answer(answer):
    if isinstance(answer, list):
        return bytes(bytearray(answer))
    if isinstance(answer, str):
        return base64.b64decode(answer)
    die("the answer is not a byte array (got %s)" % type(answer).__name__)


def cmd_package_export(args):
    # PackageService.ExportPackageToBytes / ExportPackageToBytes2 (2026.4). Unverified on a tenant.
    if not (args.name or args.id):
        die("give the package --name or --id", EXIT_USAGE)
    client = Client(args)
    package = identity(args.name, args.id, args.version)
    if args.deployment_name or args.deployment_id:
        answer = client.send("PackageService", "ExportPackageToBytes2", packageIdentity=package,
                             deploymentIdentity=identity(args.deployment_name, args.deployment_id))
    else:
        answer = client.send("PackageService", "ExportPackageToBytes", packageIdentity=package)
    data = bytes_from_answer(answer)
    target = args.output or safe_file_name(args.name or args.id, ".zip")
    check_target(target, args.force)
    with open(str(target), "wb") as out:
        out.write(data)
    print("Saved %s (%d bytes). It holds tenant content, so treat it as confidential." % (target, len(data)))
    return 0


def checked_options(value, allowed, label):
    options = load_json_arg(value)
    if not isinstance(options, dict):
        die("%s must be a JSON object" % label, EXIT_USAGE)
    unknown = sorted(set(options) - allowed)
    if unknown:
        die("%s has names that are not documented properties: %s" % (label, ", ".join(unknown)), EXIT_USAGE)
    return options


def cmd_package_import(args):
    # PackageService.ImportPackageFromBytes(sessionId, packageData, importOptions) (2026.4).
    # byte[] is sent as a plain JSON number array (the docs' JSON sample does this for document
    # data). Unverified on a tenant.
    options = checked_options(args.options, SPA_IMPORT_OPTIONS3, "--options (SpaPackageImportOptions3)")
    with open(str(args.file), "rb") as handle:
        data = list(bytearray(handle.read()))
    client = Client(args, need_session=args.send)
    sent, result = client.change(args, "PackageService", "ImportPackageFromBytes",
                                 packageData=data, importOptions=options)
    if sent:
        emit(result)
    return 0


def cmd_package_deploy(args):
    # PackageService.DeployPackage(sessionId, deployment) (2026.4). Unverified on a tenant.
    if not (args.package_name or args.package_id):
        die("give --package-name or --package-id", EXIT_USAGE)
    if not (args.deployment_name or args.deployment_id):
        die("give --deployment-name or --deployment-id", EXIT_USAGE)
    deployment = {
        "PackageIdentity": identity(args.package_name, args.package_id, args.package_version),
        "PackageDeploymentIdentity": identity(args.deployment_name, args.deployment_id),
        "ExecuteTestCases": bool(args.execute_tests),
    }
    if args.server_name or args.server_id:
        deployment["DeploymentServerIdentity"] = identity(args.server_name, args.server_id)
    if args.options:
        deployment["ImportOptions"] = checked_options(args.options, DEPLOYMENT_IMPORT_OPTIONS,
                                                      "--options (DeploymentImportOptions)")
    client = Client(args, need_session=args.send)
    sent, result = client.change(args, "PackageService", "DeployPackage", deployment=deployment)
    if sent:
        emit(result)
    return 0


def cmd_process_release(args):
    # ProcessService.ReleaseProcess(sessionId, processIdentity); Version is required (2026.4).
    client = Client(args, need_session=args.send)
    sent, result = client.change(args, "ProcessService", "ReleaseProcess",
                                 processIdentity=identity(args.name, args.id, args.version))
    if sent:
        print("Released %s." % (args.name or args.id))
    return 0


def cmd_test_plan(args):
    # ProcessTestService.ExecuteTestPlan(sessionId, processIdentity) (2026.4).
    client = Client(args, need_session=args.send)
    sent, result = client.change(args, "ProcessTestService", "ExecuteTestPlan",
                                 processIdentity=identity(args.name, args.id))
    if sent:
        emit(result)
    return 0


def cmd_test_suite(args):
    # ProcessTestService.ExecuteTestSuite(sessionId, testSuiteIdentity) (2026.4).
    client = Client(args, need_session=args.send)
    sent, result = client.change(args, "ProcessTestService", "ExecuteTestSuite",
                                 testSuiteIdentity=identity(args.name, args.id, args.version))
    if sent:
        emit(result)
    return 0


def cmd_job_create(args):
    # JobService.CreateJob(sessionId, processIdentity, jobInitialization) (2026.4).
    # The docs: with a start date, supply the process Id rather than the Name.
    if args.start_date and not args.id:
        die("--start-date needs the process --id (the docs: supply Id rather than Name with a start date)",
            EXIT_USAGE)
    variables = []
    for item in args.var or []:
        if "=" not in item:
            die("--var takes ID=VALUE (got %r)" % item, EXIT_USAGE)
        key, value = item.split("=", 1)
        variables.append({"Id": key, "Value": value})
    init = None
    if variables or args.start_date:
        init = {"InputVariables": variables}
        if args.start_date:
            init["StartDate"] = args.start_date
    client = Client(args, need_session=args.send)
    sent, result = client.change(args, "JobService", "CreateJob",
                                 processIdentity=identity(args.name, args.id), jobInitialization=init)
    if sent:
        emit(result)
    return 0


def cmd_job_status(args):
    # JobService.GetJobState / GetJobInfo (2026.4). Read-only.
    client = Client(args)
    if args.info:
        emit(client.send("JobService", "GetJobInfo", jobIdentity={"Id": args.job_id},
                         filter={"AssociatedJobs": False}))
    else:
        emit({"jobId": args.job_id, "state": client.send("JobService", "GetJobState",
                                                          jobIdentity={"Id": args.job_id})})
    return 0


# ---------------------------------------------------------------- new: XPDL writer

ID_PATTERN = re.compile(r"^[A-Za-z_][A-Za-z0-9_.-]*$")


def check_id(value, what):
    if not isinstance(value, str) or not ID_PATTERN.match(value):
        die("%s %r is not a valid id: use letters, digits, _ . - and start with a letter or _"
            % (what, value), EXIT_USAGE)
    return value


def make_id(text):
    ident = re.sub(r"[^A-Za-z0-9_]+", "_", text.strip()).strip("_")
    if not ident or not ident[0].isalpha():
        ident = "N_" + ident
    return ident


def positional_outline(args):
    steps = [{"id": "Step%d" % i, "name": step, "role": args.role} for i, step in enumerate(args.steps, 1)]
    return {"name": args.name, "category": args.category, "description": args.description,
            "roles": [args.role], "steps": steps}


def graphics(x, y, w=120, h=60):
    return ('<NodeGraphicsInfos><NodeGraphicsInfo Height="%d" Width="%d"><Coordinates XCoordinate="%d" '
            'YCoordinate="%d"/></NodeGraphicsInfo></NodeGraphicsInfos>' % (h, w, x, y))


def process_xml(proc, process_ids, warnings):
    """Return the <WorkflowProcess> XML text for one process outline."""
    name = proc.get("name")
    if not name:
        die("every process in the outline needs a name", EXIT_USAGE)
    pid = check_id(proc.get("id") or make_id(name), "process id")
    roles = list(proc.get("roles") or [])
    default_role = proc.get("default_role") or (roles[0] if roles else None)
    steps = proc.get("steps") or []
    if not steps:
        die("process %s has no steps" % name, EXIT_USAGE)
    ids = []
    for step in steps:
        if not isinstance(step, dict):
            die("each step is a JSON object (process %s)" % name, EXIT_USAGE)
        step["id"] = check_id(step.get("id") or make_id(step.get("name", "")), "step id")
        if step["id"] in ("Start", "End") or step["id"] in ids:
            die("step id %s is reserved or used twice" % step["id"], EXIT_USAGE)
        ids.append(step["id"])
    targets = set(ids) | {"End"}
    # roles used by steps are added at process level (package-level participants would become worker groups)
    for step in steps:
        if not step.get("gateway") and not step.get("subprocess") and not step.get("automatic"):
            role = step.get("role") or default_role
            if not role:
                die("step %s has no role; without a performer it would import as a Synchronization node"
                    % step["id"], EXIT_USAGE)
            step["role"] = role
            if role not in roles:
                roles.append(role)

    transitions = []  # (id, from, to, condition-xml)

    def add(src, dst, cond=""):
        check_id(dst, "target of step %s:" % src)
        if dst not in targets:
            die("step %s points to unknown step %s" % (src, dst), EXIT_USAGE)
        tid = "T%d" % (len(transitions) + 1)
        transitions.append((tid, src, dst, cond))
        return tid

    add("Start", ids[0])
    split_refs = {}
    for index, step in enumerate(steps):
        following = ids[index + 1] if index + 1 < len(ids) else "End"
        gateway = (step.get("gateway") or "").lower()
        if gateway and gateway not in ("exclusive", "parallel"):
            die("gateway of %s must be exclusive or parallel" % step["id"], EXIT_USAGE)
        if gateway and step.get("branches"):
            refs = []
            if not isinstance(step["branches"], list):
                die("branches of %s must be a list" % step["id"], EXIT_USAGE)
            for branch in step["branches"]:
                if not isinstance(branch, dict):
                    die("each branch of %s is a JSON object with \"to\"" % step["id"], EXIT_USAGE)
                cond = ""
                if gateway == "exclusive":
                    if branch.get("default"):
                        cond = '<Condition Type="OTHERWISE"/>'
                    elif branch.get("condition"):
                        cond = '<Condition Type="CONDITION"><Expression>%s</Expression></Condition>' % escape(
                            str(branch["condition"]))
                refs.append(add(step["id"], branch.get("to", ""), cond))
            split_refs[step["id"]] = refs
        else:
            nxt = step.get("next", following)
            if isinstance(nxt, list):
                die("only a gateway can have several next steps (step %s): use branches" % step["id"], EXIT_USAGE)
            add(step["id"], nxt)

    out = ['    <WorkflowProcess Id=%s Name=%s>' % (quoteattr(pid), quoteattr(name)),
           '      <ProcessHeader><Description>%s</Description></ProcessHeader>' % escape(
               proc.get("description") or "Created with ta.py")]
    out.append('      <Participants>')
    for role in roles:
        out.append('        <Participant Id=%s Name=%s><ParticipantType Type="ROLE"/></Participant>'
                   % (quoteattr(make_id(role) if role != make_id(role) else role), quoteattr(role)))
    out.append('      </Participants>')
    variables = proc.get("variables") or []
    if variables:
        out.append('      <DataFields>')
        for var in variables:
            if isinstance(var, str):
                var = {"id": var}
            vid = check_id(var.get("id") or make_id(var.get("name", "")), "variable id")
            vtype = (var.get("type") or "STRING").upper()
            if vtype not in BASIC_TYPES:
                die("variable %s: type must be one of %s" % (vid, ", ".join(sorted(BASIC_TYPES))), EXIT_USAGE)
            out.append('        <DataField Id=%s Name=%s IsArray="FALSE">\n          <DataType><BasicType Type="%s"/>'
                       '</DataType>\n        </DataField>' % (quoteattr(vid), quoteattr(var.get("name") or vid), vtype))
        out.append('      </DataFields>')
    out.append('      <Activities>')
    out.append('        <Activity Id="Start" Name="Start">\n          <Event><StartEvent Trigger="None"/></Event>\n'
               '          %s\n        </Activity>' % graphics(80, 150, 40, 40))
    for index, step in enumerate(steps, 1):
        x = 80 + 200 * index
        label = step.get("name") or step["id"]
        if len(label) > MAX_ACTIVITY_NAME:
            die("activity name is %d characters, the tool allows %d: %r. An import on a 2026.3 cloud "
                "tenant refused names of 43 and 44 characters (\"The Activity is blank or exceed ...\"); "
                "the exact limit is not stated in the documentation." % (len(label), MAX_ACTIVITY_NAME, label),
                EXIT_USAGE)
        head = '        <Activity Id=%s Name=%s>' % (quoteattr(step["id"]), quoteattr(label))
        body = []
        if step.get("description"):
            body.append('          <Description>%s</Description>' % escape(step["description"]))
        gateway = (step.get("gateway") or "").lower()
        if gateway:
            # The mapping page names the XPDL gateway types XOR, OR and AND; XPDL 2.1 still accepts them.
            kind = "XOR" if gateway == "exclusive" else "AND"
            body.append('          <Route GatewayType="%s"/>' % kind)
            restrictions = []
            incoming = [t[0] for t in transitions if t[2] == step["id"]]
            if step.get("join") and incoming:
                refs = "".join('<TransitionRef Id="%s"/>' % r for r in incoming)
                restrictions.append('<TransitionRestriction><Join Type="%s"><TransitionRefs>%s</TransitionRefs>'
                                    '</Join></TransitionRestriction>' % (kind, refs))
            if step["id"] in split_refs:
                refs = "".join('<TransitionRef Id="%s"/>' % r for r in split_refs[step["id"]])
                restrictions.append('<TransitionRestriction><Split Type="%s"><TransitionRefs>%s</TransitionRefs>'
                                    '</Split></TransitionRestriction>' % (kind, refs))
            if restrictions:
                body.append('          <TransitionRestrictions>%s</TransitionRestrictions>' % "".join(restrictions))
            body.append('          %s' % graphics(x, 150, 40, 40))
        elif step.get("subprocess"):
            target = check_id(step["subprocess"], "sub-process target of %s:" % step["id"])
            execution = (step.get("execution") or "SYNCHR").upper()
            if execution not in ("SYNCHR", "ASYNCHR"):
                die("execution of %s must be SYNCHR or ASYNCHR" % step["id"], EXIT_USAGE)
            if target == pid:
                die("sub-process step %s refers to its own process (it would import as a "
                    "Synchronization node)" % step["id"], EXIT_USAGE)
            if target not in process_ids:
                warnings.append("sub-process step %s refers to %s, which is not in this file; the mapping "
                                "page says incomplete references import as a Synchronization node"
                                % (step["id"], target))
            body.append('          <Implementation><SubFlow Id=%s Execution="%s"/></Implementation>'
                        % (quoteattr(target), execution))
            body.append('          %s' % graphics(x, 140))
        elif step.get("automatic"):
            # No performer on purpose: the mapping page says an activity without a performer is
            # imported as a Synchronization node. It is a placeholder to turn into the real
            # automatic activity type (for example Generative AI) in Advanced Studio.
            body.append('          <Implementation><No/></Implementation>')
            body.append('          %s' % graphics(x, 140))
        else:
            body.append('          <Implementation><No/></Implementation>')
            body.append('          <Performers><Performer>%s</Performer></Performers>' % escape(
                make_id(step["role"]) if step["role"] != make_id(step["role"]) else step["role"]))
            body.append('          %s' % graphics(x, 140))
        out.append(head + "\n" + "\n".join(body) + "\n        </Activity>")
    out.append('        <Activity Id="End" Name="End">\n          <Event><EndEvent Result="None"/></Event>\n'
               '          %s\n        </Activity>' % graphics(80 + 200 * (len(steps) + 1), 150, 40, 40))
    out.append('      </Activities>')
    out.append('      <Transitions>')
    for tid, src, dst, cond in transitions:
        if cond:
            out.append('        <Transition Id="%s" From="%s" To="%s">%s</Transition>' % (tid, src, dst, cond))
        else:
            out.append('        <Transition Id="%s" From="%s" To="%s"/>' % (tid, src, dst))
    out.append('      </Transitions>')
    out.append('    </WorkflowProcess>')
    return pid, "\n".join(out), len(steps), len(transitions)


def build_xpdl(outline):
    """Return (xml text, category, summary rows, warnings) for an outline dict."""
    processes = outline.get("processes") if isinstance(outline.get("processes"), list) else [outline]
    if not processes:
        die("the outline has no processes", EXIT_USAGE)
    category = outline.get("category") or make_id(processes[0].get("name") or "Category")
    process_ids = set(p.get("id") or make_id(p.get("name") or "") for p in processes)
    warnings, parts, summary = [], [], []
    for proc in processes:
        pid, text, nsteps, ntrans = process_xml(proc, process_ids, warnings)
        parts.append(text)
        summary.append((pid, nsteps, ntrans))
    text = """<?xml version="1.0" encoding="UTF-8"?>
<!-- Made by ta.py new. XPDL 2.1, SIMPLE conformance class. The Package becomes a category,
     each WorkflowProcess a process map, each Activity with a Performer a manual activity.
     Roles are process-level participants (package-level ones would become worker groups).
     Exclusive gateways were imported on a 2026.3 tenant; a parallel gateway with a sub-process call was refused. -->
<Package xmlns="http://www.wfmc.org/2008/XPDL2.1" Id=%s Name=%s>
  <PackageHeader>
    <XPDLVersion>2.1</XPDLVersion>
    <Vendor>ta.py</Vendor>
    <Created>2026-01-01T00:00:00</Created>
  </PackageHeader>
  <ConformanceClass GraphConformance="NON_BLOCKED" BPMNModelPortabilityConformance="SIMPLE"/>
  <WorkflowProcesses>
%s
  </WorkflowProcesses>
</Package>
""" % (quoteattr(category), quoteattr(category), "\n".join(parts))
    return text, category, summary, warnings


def cmd_new(args):
    if args.outline:
        outline = load_json_arg(args.outline)
        if not isinstance(outline, dict):
            die("the outline must be a JSON object", EXIT_USAGE)
        if args.category:
            outline["category"] = args.category
        first = (outline.get("processes") or [outline])[0]
        base_name = outline.get("category") or first.get("name") or "process"
    else:
        if not args.name or not args.steps:
            die("give a name and at least one step, or --outline <file.json>", EXIT_USAGE)
        if not re.match(r"^[A-Za-z][A-Za-z0-9_ -]*$", args.name):
            die("use letters, digits, spaces, _ and - in the name, starting with a letter", EXIT_USAGE)
        outline = positional_outline(args)
        outline["category"] = args.category or args.name.replace(" ", "_")
        base_name = args.name
    text, category, summary, warnings = build_xpdl(outline)
    target = args.output or (base_name.replace(" ", "_") + ".xpdl")
    if os.path.exists(str(target)) and not args.force:
        die("%s already exists. Add --force to overwrite." % target, EXIT_USAGE)
    with open(str(target), "w", encoding="utf-8") as out:
        out.write(text)
    for warning in warnings:
        note("warning: " + warning)
    for pid, nsteps, ntrans in summary:
        print("Process %s: %d step(s), %d transition(s)." % (pid, nsteps, ntrans))
    print("Wrote %s (category %s). Next: python ta.py import %s" % (target, category, target))
    return 0


# ---------------------------------------------------------------- argument parsing

NEW_EPILOG = """Outline file (JSON), one process or {"category": ..., "processes": [...]}:
  {"name": "Intake", "category": "Intake_Demo", "roles": ["Reviewer"],
   "variables": [{"id": "Approved", "type": "BOOLEAN"}, "Comment"],
   "steps": [
     {"id": "Check", "name": "Check request", "role": "Reviewer"},
     {"id": "Decide", "gateway": "exclusive", "branches": [
        {"to": "Approve", "condition": "Approved = true"}, {"to": "Reject", "default": true}]},
     {"id": "Approve", "name": "Approve", "next": "End"},
     {"id": "Reject", "name": "Reject", "next": "End"}]}
Each step goes to the next step in the list unless it has "next" ("End" ends the map).
Step kinds: manual (role), automatic placeholder ("automatic": true, no performer: the
mapping page says it imports as a Synchronization node, which you then change to the real
activity type in Advanced Studio), gateway ("exclusive" or "parallel", "branches" to split,
"join": true to join), sub-process ("subprocess": <process id in this file>,
"execution": "SYNCHR" or "ASYNCHR"). Variable types: STRING, FLOAT, INTEGER, BOOLEAN,
DATETIME, DATE, TIME, REFERENCE (Time and Reference import as String).
Seen on a 2026.3 cloud tenant: exclusive gateways, loops and automatic placeholders import;
a process with a parallel gateway and a sub-process call was refused; names over 40
characters are not written because the tenant refused 43 and 44."""


def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--onprem", action="store_true",
                        help="on-premise URL shape <base>/TotalAgility/Services/Sdk/... (saved at login)")
    sender = argparse.ArgumentParser(add_help=False)
    sender.add_argument("--send", action="store_true", help="really send the request (default: print it only)")

    parser = argparse.ArgumentParser(prog="ta.py", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command")
    sub.required = True

    p = sub.add_parser("login", parents=[common], help="log on and save a session ID")
    p.add_argument("user", nargs="?", help="user ID (not used with --oauth)")
    p.add_argument("--base", help="tenant address, for example https://<your-tenant> (or set TA_BASE)")
    p.add_argument("--protocol", type=int, help="LogOnProtocol value, only if logon asks for it")
    p.add_argument("--oauth", action="store_true",
                   help="client credentials grant with TA_CLIENT_ID and TA_CLIENT_SECRET. Observed on a 2026.3 "
                        "tenant's REST API page, not in the 2026.4 documentation; unverified. The 2026.4 "
                        "documentation does not state that a token is accepted by Service.Method JSON calls")
    p.add_argument("--token-url", help="token endpoint, default <base>/oauth/token (unverified)")
    p.set_defaults(run=cmd_login)

    sub.add_parser("check", parents=[common], help="check the saved session").set_defaults(run=cmd_check)

    p = sub.add_parser("list", parents=[common], help="list processes")
    p.add_argument("text", nargs="?")
    p.set_defaults(run=cmd_list)

    p = sub.add_parser("new", parents=[common], help="write an XPDL file (steps, or an outline file)",
                       epilog=NEW_EPILOG, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("name", nargs="?")
    p.add_argument("steps", nargs="*", metavar="step")
    p.add_argument("--outline", help="outline JSON file (or inline JSON); see below")
    p.add_argument("--role", default="Reviewer", help="process role that gets every step (positional form)")
    p.add_argument("--category", help="category name, default: the process name")
    p.add_argument("--description")
    p.add_argument("-o", "--output")
    p.add_argument("--force", action="store_true")
    p.set_defaults(run=cmd_new)

    p = sub.add_parser("import", parents=[common, sender], help="import an XPDL workflow (prints only without --send)")
    p.add_argument("file")
    p.add_argument("--force", action="store_true", help="import even if the names exist")
    p.set_defaults(run=cmd_import)

    p = sub.add_parser("export", parents=[common], help="export a process to a file")
    p.add_argument("name")
    p.add_argument("-o", "--output")
    p.add_argument("--force", action="store_true")
    p.set_defaults(run=cmd_export)

    p = sub.add_parser("call", parents=[common, sender],
                       help="call any documented <Service> <Method>; changing methods print only without --send")
    p.add_argument("service", help="for example ProcessService")
    p.add_argument("method", help="for example GetProcessesSummary")
    p.add_argument("--json", help="parameters as a JSON file or inline JSON object (sessionId is added)")
    p.set_defaults(run=cmd_call)

    p = sub.add_parser("package", help="package export, import, deploy (unverified on a tenant)")
    psub = p.add_subparsers(dest="action")
    psub.required = True
    q = psub.add_parser("export", parents=[common], help="PackageService.ExportPackageToBytes[2] to a ZIP file")
    q.add_argument("--name"); q.add_argument("--id"); q.add_argument("--version", type=float)
    q.add_argument("--deployment-name"); q.add_argument("--deployment-id")
    q.add_argument("-o", "--output"); q.add_argument("--force", action="store_true")
    q.set_defaults(run=cmd_package_export)
    q = psub.add_parser("import", parents=[common, sender], help="PackageService.ImportPackageFromBytes")
    q.add_argument("file", help="package ZIP")
    q.add_argument("--options", required=True,
                   help="SpaPackageImportOptions3 as JSON (file or inline); no defaults are assumed")
    q.set_defaults(run=cmd_package_import)
    q = psub.add_parser("deploy", parents=[common, sender], help="PackageService.DeployPackage")
    q.add_argument("--package-name"); q.add_argument("--package-id"); q.add_argument("--package-version", type=float)
    q.add_argument("--deployment-name"); q.add_argument("--deployment-id")
    q.add_argument("--server-name"); q.add_argument("--server-id")
    q.add_argument("--execute-tests", action="store_true", help="Deployment.ExecuteTestCases")
    q.add_argument("--options", help="DeploymentImportOptions as JSON (file or inline)")
    q.set_defaults(run=cmd_package_deploy)

    p = sub.add_parser("process", help="process release")
    psub = p.add_subparsers(dest="action")
    psub.required = True
    q = psub.add_parser("release", parents=[common, sender], help="ProcessService.ReleaseProcess")
    q.add_argument("name", nargs="?"); q.add_argument("--id")
    q.add_argument("--version", type=float, required=True, help="process version (required by the docs)")
    q.set_defaults(run=cmd_process_release)

    p = sub.add_parser("test", help="run a test plan or test suite")
    psub = p.add_subparsers(dest="action")
    psub.required = True
    q = psub.add_parser("plan", parents=[common, sender], help="ProcessTestService.ExecuteTestPlan")
    q.add_argument("name", nargs="?", help="process name"); q.add_argument("--id")
    q.set_defaults(run=cmd_test_plan)
    q = psub.add_parser("suite", parents=[common, sender], help="ProcessTestService.ExecuteTestSuite")
    q.add_argument("name", nargs="?", help="test suite name"); q.add_argument("--id")
    q.add_argument("--version", type=float, help="default: latest version")
    q.set_defaults(run=cmd_test_suite)

    p = sub.add_parser("job", help="create a job or read its state")
    psub = p.add_subparsers(dest="action")
    psub.required = True
    q = psub.add_parser("create", parents=[common, sender], help="JobService.CreateJob")
    q.add_argument("name", nargs="?", help="process name"); q.add_argument("--id", help="process id")
    q.add_argument("--var", action="append", metavar="ID=VALUE", help="input variable (repeatable)")
    q.add_argument("--start-date", help="ISO date; needs --id")
    q.set_defaults(run=cmd_job_create)
    q = psub.add_parser("status", parents=[common], help="JobService.GetJobState (or GetJobInfo with --info)")
    q.add_argument("job_id"); q.add_argument("--info", action="store_true")
    q.set_defaults(run=cmd_job_status)

    sub.add_parser("logout", parents=[common], help="log off and delete the saved session").set_defaults(run=cmd_logout)
    return parser


def configure_streams():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv=None):
    configure_streams()
    args = build_parser().parse_args(argv)
    if getattr(args, "run", None) in (cmd_process_release, cmd_test_plan, cmd_test_suite, cmd_job_create) \
            and not (args.name or args.id):
        print("ta: give the name or --id", file=sys.stderr)
        return EXIT_USAGE
    try:
        return args.run(args) or 0
    except Fail as error:
        print("ta: %s" % error, file=sys.stderr)
        return error.code
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as error:
        print("ta: %s: %s" % (type(error).__name__, error), file=sys.stderr)
        return EXIT_USAGE
    except KeyboardInterrupt:
        print("ta: interrupted", file=sys.stderr)
        return EXIT_FAIL


if __name__ == "__main__":
    sys.exit(main())
