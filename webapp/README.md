# Local TotalAgility request webpage

A standalone input page and Python backend. This is **not** a native Studio form.
It binds only to `127.0.0.1` and uses the existing `ta.py` saved login on the server.
No SDK session ID, password, or token is sent to the browser.

## What Submit does

1. Validates Name, Email, and Request details.
2. Checks the explicitly configured tenant, workflow ID and creation access, and confirms
   the workflow has no initialization inputs.
3. Calls `JobService.CreateJob` for that ID.
4. Calls `JobService.AddJobNote` with the submitted fields and a submission ID.
5. Calls `JobService.GetJobNotes` to verify the note before reporting success.

This design supports the existing example workflow without modifying its variables.
The fields are **job notes, not process variables**; workflow activities cannot treat them
as initialization inputs. Role membership, activity forms, and workflow execution still
need to be configured separately in Studio.

The existing example was imported into a new same-name category, not the original
category. Use its exact process ID; this app does not import, move, or repair categories.
Check the chosen workflow and permissions before clicking Submit: it creates a real job.

## Run on your own workstation

Python 3 and the installed skill are required. No packages need installing.
From the workspace root, log in if necessary:

```powershell
python ".\.github\skills\tungsten-totalagility\scripts\ta.py" login "YOUR_USER_ID" --base "https://YOUR_TENANT_HOST"
```

Enter the password only at the hidden terminal prompt. The helper manages its saved
session; do not copy credentials into JavaScript, source files, command arguments, or
`.env`. The root `.env` file is not automatically loaded by this app.

Then explicitly confirm the intended tenant base URL and existing workflow's
32-character ID when starting the backend:

```powershell
python ".\webapp\server.py" --base "https://YOUR_TENANT_HOST" --process-id "YOUR_32_CHARACTER_WORKFLOW_ID"
```

Open <http://127.0.0.1:8765>. To choose a different loopback port, add `--port 8766`.
The helper location can be overridden with `--helper "C:\path\to\ta.py"`.
Stop a foreground server with Ctrl+C.

If the session expires, run the login command again in another terminal and click
**Check again** on the page. The backend reloads the saved session once per health check
or submission, and reuses that client/session for every SDK call in the operation.
It rejects a saved login for a different tenant before any SDK call. Logging into
another tenant during a submission does not redirect that in-flight operation.
To change the app's target, stop it and restart with an explicitly confirmed `--base`;
changing the helper's login alone never retargets the app.
The prototype accepts the helper's password-login session, not its unverified OAuth route.

## Retry and partial-failure behavior

The browser sends an idempotency ID, retained in that tab's session storage. A SQLite
journal outside the repository records only request IDs, content hashes, states, and job
IDs. It does not record submitted names, emails, request text, or SDK credentials.

On Windows the journal is under `%LOCALAPPDATA%\TotalAgilityRequestWebpage\submissions.sqlite3`
(or the user home folder when `LOCALAPPDATA` is unset). Keep that local folder private.

- A completed request with the same ID, tenant base URL, workflow and fields returns
  the original job ID. The journal digest includes the tenant base URL.
- A changed body or target under the same ID is rejected without disclosing the
  previous job ID.
- Older journal entries without tenant identity cannot be safely matched. They are
  blocked for manual inspection, not automatically migrated or retried. Do not delete
  the journal or start a new submission to bypass that block.
- A pending or uncertain request is blocked rather than automatically retried.
- If job creation succeeds but the note fails, the page displays the known job ID.
- If the upstream response is lost, a job may have been created. The app does not claim
  otherwise and does not create another one automatically.
- Restarting the backend preserves the journal. Do not delete it to retry a request.
  Closing the browser tab loses its session storage; inspect the tenant before restarting
  a submission whose outcome was uncertain.

The job-creation and note-writing APIs are separate operations, not a transaction. A
partial failure needs an operator to inspect the job and, if necessary, add the missing
note through an approved procedure. The form does not retain the user input after reload.

## Safety and scope

- Local, trusted-workstation demonstration only. Do not expose it through a proxy, tunnel,
  LAN binding, or public hosting.
- It has no application-user authentication. Submissions use the saved SDK user's
  permissions and attribution, not an independently authenticated submitter.
- Other users on a shared computer may be able to reach loopback services. Run this only
  where your workstation/session is private; stop it when finished.
- The server checks Host and Origin, rejects cross-origin submissions, limits request size,
  and serves only a fixed asset list. It does not serve the session file or the journal.
- Request contents and raw SDK error bodies are not logged. Errors shown in the browser
  exclude SDK credentials and the helper's local session path.
- App limits (not claimed TotalAgility limits): Name 100 characters, Email 254 characters,
  Request details 2,000 characters, HTTP body 16,384 bytes.
- This has not been validated as a public or production service. Team/public use requires
  a separately designed authentication/authorization layer, hosting, secret storage,
  privacy/retention policy, and operational handling of partial submissions.

## Validation

```powershell
python -m unittest tests.test_request_webpage
```

The tests use an offline SDK stub and synthetic form data, never a tenant session.
Desktop/mobile browser layout was checked against that offline stub. Automated browser
submission was blocked by the execution permission gate and was not retried.
Real tenant connectivity can be checked read-only with:

```powershell
python ".\.github\skills\tungsten-totalagility\scripts\ta.py" check
```

An actual tenant submission is intentionally left to the operator. Offline success
does not prove that the configured user can create jobs or add notes on every tenant.

## Sources

The integration follows the checked TotalAgility 2026.4 SDK; the tenant's actual version
and licence tier must be confirmed before production use.

- [JobService: CreateJob, AddJobNote, GetJobNotes](https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_job_service.html)
- [NoteInfo: NoteText and TypeId; an empty TypeId uses Default](https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_model_1_1_server_1_1_note_info.html)
- [ProcessService: GetProcessesSummary and GetProcessInitialization2](https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_process_service.html)
- [AccessType: CreationAccess is 1; MaintenanceAccess is 0](https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/accesstype.html)
