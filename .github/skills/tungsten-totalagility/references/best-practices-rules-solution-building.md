# Best practices rules: Solution building

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Ch. 7 Solution building: general approach and System settings (session ID, timeouts, passwords, logons)
- Ch. 7 Solution building: System settings (calendar, emails, audit, archive, reporting, form cache, refresh, skill level)
- Ch. 7 Solution building: Exception handling, document conversion exceptions, Retention policies
- Ch. 7 Solution building: Developing a cloud-based solution (Azure / on-premise multi-tenant portability)
- Ch. 7 Solution building: Configuration management for team-based deployment
- Ch. 7 Solution building: Promote new releases to new environments (Packages)
- Ch. 7 Solution building: Resources (Access permissions, Activity allocation, Export resources)

## Ch. 7 Solution building: general approach and System settings (session ID, timeouts, passwords, logons)
Build non-UI parts (documents, processes, rules) first; TotalAgility can present data without forms, so flow can be played back and system-tested early, avoiding UX rework. Review all installed system defaults before production (see "System settings" in Advanced Studio Help).

| Rule | Why (as stated) | Applies to |
|---|---|---|
| System session ID: unique per install, allows any secure SDK call. Regenerate after a breach; or set it (e.g. same ID in dev and prod) | Security / environment moves | System settings |
| If you change the system session ID, update the Web.config files | Stated note | Deployment |
| Session timeout default 1 hour from last activity; set appropriately or disable the **Process Session Timeouts** system task | Balance security and usability | System settings |
| Batch session timeout default 30 minutes for Scanning, Validation, Verification, Document Review; set per user workload or disable the **Process Capture Timeouts** system task | Capture work intensity | Capture |
| Batch timeout runs independently and should be lower than session timeout | Stated | Capture |
| Password format is a regex controlling length and complexity; default length 10 characters; recommend at least eight characters with mixed character sets | Security | Accounts |
| Use the preconfigured Scrypt hashing algorithm, not SHA-1 | SHA-1 has known weaknesses; Scrypt is stronger | Accounts |
| Enable **Disable logon without password** after checking impact | Otherwise anyone with SDK knowledge can get a session with just a username; when on, session-acquiring APIs need a valid password and passwordless logon calls fail | Security, integrations |
| Reset password notification process: set the system process; users need valid emails and an SMTP server must be configured | Manual password authentication | Accounts |
| **Allow multiple user logon**: default is one active session per user (new logon ends the first). Enable only if needed | Each extra session uses a concurrent user license; disallowing reduces attack risk; closed browsers hold a license until timeout | Licensing, security |
| Account lockout policy: use system defaults | Stated recommendation | Accounts |
| **Maximum number of logon attempts**: keep above 4 and below 10 (default 5) | Balance user error against malicious attacks; depends on organization risk | Accounts |
| **Account lockout duration**: default 30 minutes; 0 means never auto-unlock, which the guide discourages | 0 raises admin unlock requests for accidental lockouts | Accounts |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Solution building: System settings (calendar, emails, audit, archive, reporting, form cache, refresh, skill level)
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Enable the business calendar if the app depends on dates or SLAs (off by default). When on, job durations and due dates are computed against working hours; resources can have personal calendars derived from the global one | Correct SLA date maths | SLAs |
| Business calendars only consider data for the past five years or next five years | Stated limit | SLAs |
| Duplicate email addresses across resources are fine in dev/UAT and for shared distribution addresses; disallow them if external users log in with email | Login identity | Resources |
| **Write to audit log** is on by default; clear it to shrink DB and speed up, or keep it and configure its retention policy to delete old entries | Audit data grows DB significantly | System settings |
| **Archive finished jobs** is selected by default: the **Archive jobs** system task moves completed jobs to archive tables; keep archived jobs in a separate database | Keep live job tables small | Jobs |
| If job history is not needed, clear **Record history** in Process properties > History, reporting and execution tab | DB size and performance | Process design |
| For Insight analytics, select **Include in analytics** per process | Data picked up by Insight | Reporting |
| Capture data lives in the Reporting database; set the **Reporting warehouse ETL agent** interval, ideally restricted to nightly hours | Avoid daytime performance impact | Reporting |
| Form cache (desktop forms only, on by default): keep on when users reuse forms. Default sizes Form 20, Document 6, Folder 10 (number of most recently used forms). Least recently accessed form is evicted when full | Faster loads; defaults balance performance and client storage | Forms |
| **Image refresh duration** and **Custom page refresh duration** both default to 120 minutes; set larger in production | Updated images/custom pages do not show until cache refresh | Forms |
| Skill level: server-based skill level is the default (System > System settings > Process > SLA and work assignment). Process-based skills need more maintenance and load the DB more. Not using skill level simplifies DB access and can increase performance | Performance vs control | Work assignment |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Solution building: Exception handling, document conversion exceptions, Retention policies
| Rule | Why (as stated) | Applies to |
|---|---|---|
| By default the system does not handle exceptions: on error the job is suspended and no notification is sent | Default behaviour to know | Error handling |
| Configure exception handling at system level (any source) or per process for high-value, time-critical or no-downtime use cases (e.g. what else should happen when a web service call fails) | Monitoring and remediation | Error handling |
| The exception handling process can simply notify, or use the initialization data passed to the map to customize remedial action per exception type | Avoid a notification on every suspension | Error handling |
| Handle document conversion exceptions: (1) enable the **Reject documents on exceptions** system setting; (2) add a decision after the Document conversion activity testing `FolderVariable.HasRejections`/`FolderVariable.Rejected` is true; (3) on true, add an Email node sending the rejected documents as attachments (optionally with the failure reason) | Unsupported formats are moved from Message Connector but never appear in TotalAgility, risking data loss | Capture import |
| No retention policies exist by default; all artifacts are kept forever unless removed. Define retention periods | Manage DB growth and performance | System, processes |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Solution building: Developing a cloud-based solution (Azure / on-premise multi-tenant portability)
Starting on-premise with a possible later move to Azure or on-premise multi-tenant: design for those restrictions from the start.

| In Azure and on-premise multi-tenant | On-premise (single tenant) |
|---|---|
| Some integration nodes/connectors (e.g. Dynamics CRM, SharePoint, Exchange) are disabled in Advanced Studio; configure them through an on-premises Integration Server | Full support for all integration nodes |
| Thread pools are fixed | Extra thread pools can be created |
| .NET assemblies, user scripts and form actions are sandboxed; .NET assemblies must be added to the TotalAgility Store and fully merged with no external dependencies | Local and store-based .NET assemblies; no sandbox restrictions on assemblies, user scripts, form actions |
| The TotalAgility SDK cannot be invoked from custom code in activities or form actions | Not stated in the docs |
| Less control over system settings | More granular control of settings such as loop counts and activity timeouts |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Solution building: Configuration management for team-based deployment
TotalAgility has no direct integration with configuration management tools. Two approaches; the guide recommends standalone (most productive, least downtime from check-in conflicts).

| Approach | Description | Pros / cons as stated |
|---|---|---|
| Shared deployment environment | One central dev server; developers use built-in locking on forms, processes, business rules | Fewer environments. But a broken activity delays everyone; only one version of custom .NET code can run, so testing affects others; all tied to one server's availability; needs strong discipline |
| Standalone deployment environment (recommended) | Each developer installs TotalAgility locally (unlimited machines) | More flexibility to change and test |

Standalone change-tracking process:
1. Use product Export to create a separate ZIP file per item (process, form, etc.).
2. Store ZIPs in a configuration management tool, e.g. Team Foundation Server.
3. Appoint a Build Master who owns: updating ZIPs, global variables, theme and CSS, navigation menus and more.
4. Developers send the Build Master an exported ZIP with only changed elements plus a note of what changed.
5. Daily, developers check out ZIPs, change, and check in.
6. Daily at minimum the Build Master imports latest ZIPs, updates and exports the package, and alerts developers and QA that a working package is available.

**Gotchas:** Git/GitHub is not mentioned; Team Foundation Server is the only example tool.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Solution building: Promote new releases to new environments (Packages)
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Move dev to test to production with the Packages functionality | Quickly exports everything; ensures no item is overlooked | Releases |
| Use auto-include of items associated with a process, a form, or a category | Completeness | Packages |
| Include packages in packages; a separate package can hold items changed in a later release | Incremental releases | Packages |
| Compare the package with items on the system; search for recently modified items | Completeness | Packages |
| On import to the target, update global and server variable values (e.g. connection strings) for that environment | Environment-specific config | Deployment |
| Assign access permissions on each package | Prevent unnecessary changes by others | Packages |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Solution building: Resources (Access permissions, Activity allocation, Export resources)
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Restrict access to Advanced Studio areas via system settings; the guide warns that allowing access to "everyone" could result in incorrect changes. Default: only Administrators group has access | Prevents incorrect changes to processes, forms, system settings | Security |
| Protect sensitive processes with the process's maintenance access; since only one resource can hold maintenance access, assign a group | Changes released only after test and approval | Process security |
| Prefer automatic work allocation | No manual intervention; work reaches the right resource when pending | Work allocation |
| Manual allocation: select the **Allocate** property on the activity; activity is not pending until a supervisor allocates it | Supervisor-controlled work | Work allocation |
| Scheduled allocation: schedule the **SYSTEM Perform Auto Work Allocation** map (System category) with the Job Scheduler; it can be modified | Automate allocation at intervals | Work allocation |
| Use static assignment when the group/person is known in advance (e.g. HR group for hiring), otherwise dynamic | Fit | Resource assignment |
| Assign to groups or roles (fixed or floating) rather than individuals; use rules for complex assignment | Runtime control and flexibility | Resource assignment |
| Use roles when the performer is unknown or changes often; roles can change per job whereas groups are system-wide; changing role properties needs no process re-release (version does not increase) | Flexibility | Resource assignment |
| External participants (e.g. a loan applicant): external resources with floating roles; limited Workspace and no Advanced Studio access. For creating jobs/cases or viewing progress, use the limited user session with the limited user license | Restricted, managed access | External users |
| Export groups only, not individuals; include members only where individuals must be exported | Resources differ between Dev, Test and Production | Packages |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf
