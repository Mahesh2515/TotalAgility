# System settings: Database retention process

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- System settings: cards and search
- Database settings
- Retention policy
- Reporting server settings
- Utilities card and Archive finished jobs
- Protected items search
- Enable Copilot on forms (bulk)
- Process card and exception handling
- Process node colors and Auto arrange
- Scripting defaults (script activities)
- SLA and work assignment
- Ch. 11 System: System settings, Database, retention and reporting card (part 1)
- Ch. 11 System: Database settings, Archive mode
- Ch. 11 System: Retention policy (version, time and document based; execution)
- Ch. 11 System: Reporting server, Reporting tags, Solution rollback
- Ch. 11 System: Utilities card (Archive finished jobs, Protected items search, Enable Copilot on forms, MCP tool approvals)
- Ch. 11 System: Process card (Exceptions, Process node colors, Scripting, SLA and work assignment, Auto arrange)

## System settings: cards and search
**Where:** **System** > **System settings**. Cards: Database, retention and reporting; Utilities; Process; Logon and authentication; System; User behavior; License servers and statistics; Capture; TotalAgility Studio.
Search box finds settings by text (e.g. "Reactivate"); select a hit to open its dialog; **Save**.
**Gotchas:** Saved settings apply on an interval (default 300 seconds), not instantly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_systemsettings.html

## Database settings
**Where:** **System** > **System settings** > **Database, retention and reporting** (card holds Database settings, Retention policy, Reporting server, Solution rollback).
| Setting | Default / behaviour |
|---|---|
| **Database version** | Read-only |
| **Write to audit log** | Keeps audit log in DB; clearing reduces DB size and improves performance; if kept, set audit log retention |
| **Record license usage** | Clear (performance). When on: reports volume license consumption (Transformation, Imaging Page Count, Index Page Count) by process category, and concurrent user licenses per category per session |
| **Archive mode** | **Automatic** (default, periodic system task moves finished jobs to finished tables) or **Manual** (only via Archive finished jobs in Utilities). Upgrade keeps prior setting |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscarddatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysdbsetting.html

## Retention policy
Automatic cleanup of old versions, users, logs, documents. Changes are audited; upgrade keeps previous settings. See also "Retention policies" in the Best Practices Guide.
**Where:** **System** > **System settings** > **Database, retention and reporting** > **Retention policy** (tabs **Version**, **Time**, **Document**, **Execution**).
| Item | Default | Minimum / options |
|---|---|---|
| Versions of Forms, Processes (incl. skins), Business rules, Classification groups, Extraction groups, Folder types, Document/Activity variants, Data models, Packages, Test suites, TotalAgility Studio | Last 10 Versions (**Custom**) | Last 1 Version; **All** |
| Internal users | 1 Year | 1 Day; **Indefinitely** |
| External users | 6 Months | 1 Day |
| Audit log entries | 1 Month | 1 Day |
| TCM Packs | 1 Month | 1 Day |
| Benchmark test runs | 1 Month 7 Days | on-premise and Azure only |
| **Retain documents** | 6 Months | 1 Day; **Indefinitely** |
| **Specific document type retention** | 6 Months per type | mode **Date document last accessed** or **Date document marked as finished** |
| **Retention chunk size** | 250 | |
| **Maximum jobs that can be deleted per retention task execution** | 1000 for jobs (page gives "250 for documents and 1000 for jobs" after both settings) | |
Rules:
- A process version with any live or finished job cannot be deleted. Page says an extraction group "is not removed even if there are documents that reference it" and then that there is no need to check existing documents (ambiguous: read as deletion without a document check). Deleting a package or test suite leaves its items/processes. Activity variants are versioned with the document type variants and are deleted along with the document variant versions.
- Time-based document retention uses only `LastAccessedAt`, updated only when the document changes (read-only access does not update it). Changed in Capture Client: updated when you complete or cancel the activity; changed via an SDK call: updated when the changes are persisted.
- What each time-based period is measured against: internal and external users by end date; audit log entries by date logged; TCM packs by created date; benchmark test runs by execution date; documents and root folders by `LastAccessedAt`.
- A document type with its own retention setting is deleted according to the settings of the latest version of that document type; all other document types follow the general document retention period.
- Root folders are deleted when they hold no documents and are older than document retention and not locked; subfolders go with the root; Online Learning folders are never deleted.
- Per-process job purge: set on the process ("Retain indefinitely" under History, reporting and execution).
- The Retention Policy system task processes chunks; one system task has a five-minute limit, so lower the chunk size for big hierarchies.
**Gotchas:** Documents with "finished" retention mode are never deleted unless marked finished. On on-premise multi-tenant, the version based, time based, general document and retention process execution settings are not available in Advanced Studio; they are configured on the Tenant Management System "Create Tenant" page instead.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysretention.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysretention.html

## Reporting server settings
Controls Capture data sent to the Reporting database.
**Where:** **System** > **System settings** > **Database, retention and reporting** > Reporting server.
| Setting | Default / notes |
|---|---|
| **Enable Reporting** | Clear (all reporting settings off). Clearing after enabling asks to delete unprocessed staging data: **Yes** deletes permanently, **No** keeps it |
| **Retention** | Runs at 00:00; **Run each day** at a UTC time (Hours, Minutes, Seconds) |
| **Reporting warehouse ETL agent** | Transform and Load window 0 Hrs 0 Mins to 23 Hrs 59 Mins; per installation on-premise, per tenant on multi-tenant and Azure (tasks per tenant one minute apart) |
| **Data retention period** | Documents 30 days; Unprocessed incomplete messages 30 days |
| **Reporting escalation** | **Maximum single increase** 50,000 (min 10000); **Consecutive increase** 3 (min 1); **Escalation process** |
Escalation process initialization parameters (created automatically for a new process): `ESCALATION_REASON` (String), `MAX_SINGLE_INCREASE` (Long), `CONSECUTIVE_INCREASES` (Long), `NO_OF_WSA_MESSAGES` (Long), `NO_OF_ETL_JOBS` (Long).
**Gotchas:** On on-premise multi-tenant, Enable Reporting and retention periods are set on the Tenant Management System "Create Tenant" page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysreportingserver.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscarddatabase.html

## Utilities card and Archive finished jobs
**Where:** **System** > **System settings** > **Utilities**: Archive finished jobs, Protected items search, Enable Copilot on forms, MCP tool approvals.
Archive finished jobs moves completed/terminated job details from live to finished tables. Manual archiving only works when **Archive mode** is Manual. Failures appear as "Archive job failed" in the Workspace audit log with details in the event log; rerun to retry.
- Page states "Archive finished jobs" is selected by default and the "Archive jobs" system task moves completed jobs.
- Clear "Record history" on a process (Process properties > History, reporting, and execution) if history is not needed.
- "Clear on archive" variables are cleared at archive: String to empty string; Nullable string to Null; Data object to Null; Dynamic complex rows deleted, structure kept; tracked change history also cleared.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscardutilities.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysarchivefinjob.html

## Protected items search
Finds protected items on a system that imported them (they cannot be viewed in Studio) and shows where they are used.
**Where:** **System** > **System settings** > **Utilities** > Protected items search.
- Search by name or type: Process, form, business rule, extraction group, classification group, folder, form template, custom service.
- Uses the highest version only (v1 protected, v2 not: not returned).
- Associations not shown for extraction groups, classification groups, folders, form templates, but associated forms are shown.
- Can delete an item from here, one at a time; a protected item in use cannot be deleted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysearchprotected.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscardutilities.html

## Enable Copilot on forms (bulk)
Turns on Copilot for many forms at once.
**Where:** **System** > **System settings** > **Utilities** > **Enable Copilot on forms**.
| Setting | Notes |
|---|---|
| **Insights type** | **Dashboard** or **Generative AI** |
| **Header label** | Display name of the dashboard or Generative AI panel |
| **Provider** | Generative AI providers configured in **Integration** > **Generative AI** |
Select forms (or header check box) > **Release**: forms are updated and released.
**Gotchas:** No model property here. Tungsten provider sets each form's Model to Default (the model in **System** > **System settings** > **System** > **Tungsten AI** > **Model Selection**); other providers get no model value, so configure per form for a specific model. Dashboard type is skipped for forms with no Charts, Tiles, Tables, Work queue, Job list or Workload control. Existing per-form Copilot settings are overridden.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_enablecopilotonforms.html

## Process card and exception handling
**Where:** **System** > **System settings** > **Process**: Exceptions, Process node colors, Scripting, SLA and work assignment, Auto arrange.
Exceptions escalate unusual situations to a process map assigned per exception code. Server-level assignment is the default for every process; a process can override it. Categories: workload exception maps (business tolerance, e.g. overrun) and system fail exception maps (component failure). See "Business calendar" in Best Practices Guide.
Configure: **System** > **System settings** > **Process** > **Exceptions** (**Process exceptions** dialog) > pick a **Process** per exception, or create one (**Create new process**, **Process name**, **OK**, **Save**: creates a map with correct initialization parameters and a synchronization node) > **Save**.
Initialization parameters must be added individually and in this order, or values are not populated:
| Code | Name | Initialization parameters (type) |
|---|---|---|
| `EXP0001` | Resource Inactive | `RESOURCEID` (String) |
| `EXP0004` | Job Cost Overrun | `JOBID` (String) |
| `EXP0005` | Job Duration Overrun | `JOBID` (String) |
| `EXP0006` | Activity Overrun | `NODENAME` (String), `JOBID` (String), `RESOURCEID` (String), `NODEID` (Short), EMBEDDED PROCESS COUNT (Short), `SUBJOBID` (String) |
| `EXP0009` | Script Object Failed | EMBEDDED PROCESS COUNT (Short), `NODEID` (Short), `JOBID`, `SUBJOBID`, `NODENAME` (String) |
| `EXP0010` | Process Stalled | `JOBID` (String) |
| `EXP0013` | Activity Due | `NODENAME` (String), `NODEID` (Short), EMBEDDED PROCESS COUNT (Short), `JOBID`, `SUBJOBID` (String), `RESOURCEASSIGNED` (Dynamic Complex) |
| `EXP0017` | Synchronous Processing Failed | `JOBID` (String) |
| `EXP0018`, `EXP0019`, `EXP0020`, `EXP0022`, `EXP0023`, `EXP0025`, `EXP0036`, `EXP0038` | No Usable Resources, .NET Object Failed, Web Service Failed, C# Script Activity Failed, VB .Net Script Activity Failed, Data Access Activity Failed, Transfer Activity Failed, Automatic Activity Failed | EMBEDDED PROCESS COUNT (Short), `NODEID` (Short), `JOBID`, `SUBJOBID`, `NODENAME` (String) |
| `EXP0035` | License/Volume Threshold Alert | `LICENSE_TYPE` (Short), `REMAININGLICENSECOUNT` (Long), `THRESHOLDVALUE` (Long), `SERVERNAME` (String), `SERIALNUMBER` (String) |
| `EXP0039` | License Expiry Alert | `EXPIRY` (Date), `NAME` (String), `TOTALUNITS` (Long), `UNITSEXPIRING` (Long) |
- `EXP0010` fires when no live usable resource is available, or after activity completion an active job has no live activity.
- `EXP0013` fires when a pending, suspended, awaiting allocation, awaiting event or saved activity passes its due date untaken.
- `EXP0038` is overridden by an activity-specific exception when configured.
- For EXP0009, 18, 19, 20, 22, 23, 25, 36, 38 the Node Name can be supplied as an initialization parameter at the end of the list and shows under Initialization Data at runtime.
**Gotchas:** No exceptions for synchronous jobs (moved straight to archive when archiving and record history are on); Job Cost/Duration Overrun not recorded for synchronous jobs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscardprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysexceptions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysexception.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysexceptionmaps.html

## Process node colors and Auto arrange
Node colors per group; default for manual, automatic, integration and miscellaneous is blue (HEX #E3EDF3, R 227, G 237, B 243, A 100). Change via selector arrow > color > **Apply**.
| Group | Type | Activities |
|---|---|---|
| Manual | General | Ordinary activities |
| Manual | Capture | Document review, Scan, Validation, Verification |
| Automatic | General | CMIS, Complex variable, Create new job, Create subjob, Data access, Data list, Job owner, Job variable, Ready for review, Resource info, Script, Sleep, Synchronization, XML |
| Automatic | Capture | Bar code and patch code detection, Classification, Composite, Document conversion, Export, Extraction, Image processing, Image quality analysis, OCR, PDF generation, Transfer |
| Automatic | .Net | .NET, Business Rule, Delete, Document creation, Email, Expression, Loop, Mark Finished, Ready for review, RESTful Service, Supporting info |
| Automatic | Web services | Web service activity |
| Integration | Microsoft, RPA, SignDoc, TCM, Content Manager, ControlSuite | Respective activities |
| Miscellaneous | Other | Embedded process |
**Auto arrange**: rearranges process layout on adding/connecting nodes. Default Clear.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysnodecolors.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syslayout.html

## Scripting defaults (script activities)
Script activities run VBSCRIPT, C# or VB.NET when the activity becomes active. VBSCRIPT is not supported on on-premise multi-tenant.
**Where:** **System** > **System settings** > **Process** > **Scripting**.
| Setting | Default / notes |
|---|---|
| **Language** | VBSCRIPT (default for new script activities) |
| **Script languages** > **Name** (CSHARP, VBNET, VBSCRIPT) > edit (**Update script**) | **Data exchange script** (CSHARP, VBNET); **Template script** loaded by default for CSHARP and VBNET; can add one for VBSCRIPT; **Script name** read-only |
| **Preload and run data exchange function** | Selected; ticked for each new script activity; runs the data exchange script before the activity script |
**Gotchas:** To use SParms in a script activity, use **Preload and run data exchange function**, or preload manually at the start of the script. The text of the default data exchange and template scripts is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscript.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syscripting.html

## SLA and work assignment
**Where:** **System** > **System settings** > **Process** > **SLA and work assignment**.
| Setting | Default / options |
|---|---|
| **Active SLA statuses** | 3 (Green, Amber, Red). 1 Green; 2 +Amber; 4 +Black; 5 +Purple. Max five, server level |
| **SLA status names** | Renamable (e.g. Green to Blue); colors fixed |
| **Skill level** (Activity assignment) | Server (resource skill), Process (process skill), Not used (any) |
| Work queue max rows retrieved | 50, maximum 5000 |
**Gotchas:** Restart TotalAgility services after saving.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syssla.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysslaandwork.html

## Ch. 11 System: System settings, Database, retention and reporting card (part 1)
System settings cards: Database, retention and reporting; Utilities; Process; Logon and authentication; System; User behavior; License servers and statistics; Capture; TotalAgility Studio.
Database, retention and reporting card: Database settings, Retention policy, Reporting server, Solution rollback.
Database settings (need sufficient access permissions):
| Setting | Facts |
|---|---|
| Database version | Read-only |
| Write to audit log | Keeps an audit log in the database. Audit data can grow the database significantly; clear it to reduce size and improve performance, or keep it and configure the retention policy to delete old entries. |
| Record license usage | Clear by default (keeping it on impacts performance). When on, reports volume license consumption (Transformation, Imaging Page Count, Index Page Count) by process category for a time span, and concurrent user license consumption by category (entry at logon, updated at logoff or timeout). |
| Archive mode | Continues in next bundle. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Database settings, Archive mode
When a job completes (naturally or by termination) its details can be archived from the live tables to the finished tables to improve performance.
- Automatic (default): a periodic system task archives from live to finished tables.
- Manual: archived only when you select **Archive finished jobs** under Utilities; otherwise jobs stay in the live jobs table.
**Gotchas:** you can switch between automatic and manual, but it may impact performance. On upgrade, the "Archive finished jobs" property keeps its previous setting.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Retention policy (version, time and document based; execution)
Removes old and unused items to limit database growth. Retention policy changes are recorded in the audit log; on upgrade, retention settings stay as before.
**Version based retention**: default keeps the last ten versions, minimum 1; optionally all versions. Applies to major versions of forms, processes (including skins), business rules, classification groups, extraction groups, Folder types, Document/Activity variants, Data models, Packages, Test suites, and TotalAgility Studio.
- A process version cannot be deleted while any job (live or finished) is based on it.
- An extraction group is not removed even if documents reference it (no need to check documents).
- Deleting a package leaves its items in the system; deleting a test suite leaves its business processes.
- Activity variants are versioned by the document type variants and deleted with them.
**Time based retention**: custom retention period by default (days, months or years), or retain indefinitely; expired items are removed automatically. Items: internal users and external users (end date older than period), audit log entries (date logged), documents (`LastAccessedAt`; after deletion, an empty root folder is also deleted), folders (root folder `LastAccessedAt`, uses the document period, only if the hierarchy has no documents and no locked folders), TCM packs (created date), benchmark test runs (execution date). A retention period can be set for a specific process so its jobs are purged by the Retention Policy system task.
- `LastAccessedAt` changes only when the document is changed, not on read-only access (Capture Client: on completing or cancelling the activity; SDK: when changes are persisted).
- Subfolders are not deleted separately, only with their matching root folder. The retention policy does not delete Online Learning folders or their subfolders.
**Document based retention**: default document retention period six months, or indefinitely. Document types without specific settings use "Last Access Time" and the system period; types set to "Last Access Time" or "Finished Time" are deleted per the settings of the latest version of that document type. A root folder with no documents (even with empty subfolders) and "Last Access Time" older than the general period is deleted.
**Retention process execution**: the Retention Policy system task deletes all documents ready for deletion in chunks of the "Retention chunk size" (default 250 documents), one system task per chunk, because a single system task is limited to five minutes. Lower the chunk size for huge hierarchies (more tasks are created).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Reporting server, Reporting tags, Solution rollback
Capture data is stored in a Reporting database.
| Setting | Facts (default) |
|---|---|
| Enable Reporting | Clear by default (all reporting settings off). Enables sending data to the Reporting component and processing Reporting messages. Clearing it later prompts: Yes deletes unprocessed reporting data in staging (unrecoverable), No keeps it. |
| Retention | Reporting retention runs at 00:00 by default; set **Run each day at** a time in hours, minutes, seconds (UTC). On multi-tenant and Azure this lets tenants align with their regional window. |
| Reporting warehouse ETL agent | Window in which the Reporting service does Transform and Load; default 0 Hrs 0 Mins to 23 Hrs 59 Mins. Configured once per installation on-premise, per tenant on multi-tenant and Azure (per-tenant system tasks, one-minute apart, one Staging/Warehouse pair per task). Use it to restrict Warehouse processing to tenants' nightly hours. |
| Data retention period | Documents (30 days); Unprocessed incomplete messages (30 days). |
| Reporting escalation | Maximum single increase (50,000; minimum 10000); Consecutive increase (3; minimum 1); Escalation process (choose, or create one with the given name). |

A generated escalation process gets initialization parameters `ESCALATION_REASON` (String; reasons like "Daily threshold value is exceeded", "Data loss imminent", ETL processing issue), `MAX_SINGLE_INCREASE` (Long), `CONSECUTIVE_INCREASES` (Long), `NO_OF_WSA_MESSAGES` (Long), `NO_OF_ETL_JOBS` (Long).
**Reporting tags**: added to a process so Tungsten Analytics for TotalAgility can apply a custom report filter; name at most 50 characters; can be updated or deleted.
**Solution rollback**: **Allow solution rollback** rolls back a solution if an error occurs on package import.
**Gotchas:** in an on-premise multi-tenant environment, "Enable Reporting" and the Data retention period settings (for documents and unprocessed incomplete messages) are not in Advanced Studio (System setting > Reporting Server); they are on the "Create Tenant" page of the Tenant Management System.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Utilities card (Archive finished jobs, Protected items search, Enable Copilot on forms, MCP tool approvals)
- Archive finished jobs: moves finished job details from live to finished tables; only possible when Archive mode is Manual.
- Protected items search: items can be protected when creating a package; on the importing system protected items cannot be viewed in Studio, so this search shows them and their associations. Search by name or type: Process, form, business rule, extraction group, classification group, folder, form template, custom service. You can delete an item directly, one at a time; a protected item in use cannot be deleted.
- Enable Copilot on forms: enable Copilot on many forms at once.
- MCP tool approvals: an approval is permission for an AI assistant to use a specific tool exposed by an MCP server; users approve for the current session or permanently, depending on available options. Administrators view and manage approvals on the "MCP tool approvals" page in System settings, filter by MCP server, revoke a user's approval for one tool or all of a user's tool approvals.
**Gotchas:** protected items search uses the highest version of an item (if v1 is protected but v2 is not, the item is not returned). Associations are not available for extraction groups, classification groups, folders and form templates, but forms associated with them are shown.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Process card (Exceptions, Process node colors, Scripting, SLA and work assignment, Auto arrange)
**Exceptions**: escalate when a situation arises during a process (cannot reach a remote server, no resource available). Assign a process map as escalation process. Predefined exception-handling codes are placeholders for exception process maps; you must create the map that runs when the code is called (example: EXP0001, a resource inactive for an excessive period).
**Process node colors**: default node colour for manual, automatic, integration and miscellaneous activities is blue (HEX #E3EDF3, R 227, G 237, B 243, A 100). Change per node colour group with the selector arrow, select colour, **Apply**. Groups:
| Group | Type | Activities |
|---|---|---|
| Manual | General | Ordinary activities |
| Manual | Capture | Document review, Scan, Validation, Verification |
| Automatic | General | CMIS, Complex variable, Create new job, Create subjob, Data access, Data list, Job owner, Job variable, Ready for review, Resource info, Script, Sleep, Synchronization, XML |
| Automatic | Capture | Bar code and patch code detection, Classification, Composite, Document conversion, Export, Extraction, Image processing, Image quality analysis, OCR, PDF generation, Transfer |
| Automatic | .Net | .NET, Business Rule, Delete, Document creation, Email, Expression, Loop, Mark Finished, Ready for review, RESTful Service, Supporting info |
| Automatic | Web services | Web service activity |
| Integration | Microsoft, RPA, SignDoc, TCM, Content Manager, ControlSuite | All Microsoft activities, RPA, SignDoc, all TCM, all OpenText Content Manager, ControlSuite |
| Miscellaneous | Other | Embedded process |
**Scripting**: VBSCRIPT, C# and VBNET scripts can be associated with an activity and run when it becomes active. A data exchange script can be entered for CSHARP and VBNET script activities, run either before the activity script or as part of it. To use SParms in the script text you must use the **Preload and run data exchange function** option (runs the data exchange script first); otherwise preload the text manually at the start of the script.
**SLA**: visual threshold status of jobs and activities on job lists and work queues. Up to five statuses defined at server level; Green, Amber and Red active by default, with the option to include Red, Black and Purple (as printed). Status names can be changed, colours cannot.
**Activity assignment**: by the resource's skill level, the process-level skill level, or any skill level.
**Work queue**: maximum activity rows retrieved at a time (Default: 50, Maximum: 5000).
**Auto arrange**: rearranges the process layout when you add or reconnect a node (Default: Clear).
**Gotchas:** VBSCRIPT is not supported in an on-premise multi-tenant environment.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
