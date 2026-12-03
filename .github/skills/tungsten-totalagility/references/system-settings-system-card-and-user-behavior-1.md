# System settings: System card and user behavior (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- System card (overview)
- General system settings
- Forms system settings
- Email server (SMTP)
- Thread pools
- System tasks
- Tungsten AI provider settings
- Chunking settings (AI Knowledge base)
- User behavior card (overview)
- Scan forms settings
- Activity forms settings

## System card (overview)
The **System** card groups the core platform settings: **General**, **Forms**, **Email server (SMTP)**, **Thread pools**, **Whitelist**, **System tasks**, **Secure secret storage**, **Security key**, **Tungsten AI**, **Chunking settings**, **System security prompt**.
**Where:** **System** > **System settings** > **System** > select the setting.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscardsystem.html

## General system settings
Platform-wide runtime behaviour. A user with read-only permission sees the dialog in editable mode but cannot save.
**Where:** **System** > **System settings** > **System** > **General**.

| Section | Setting | Default / range | Meaning |
|---|---|---|---|
| General | Use business calendar | not stated | Job durations and due dates computed with the business calendar chosen per scheduled job |
| General | Allow duplicate email addresses | not stated | If clear, you cannot create, edit or import a resource (individual, group, external) without a unique email |
| General | Enable multilingual processes | not stated | Opens the form in the browser's locale; if off, translated processes still show only the base language at runtime |
| General | Restrict job access | not stated | Uses the view job details functional access to block job properties, milestones, variables, states, roles, history, map; such jobs disappear from job search, but users can still create/restart jobs and take/complete activities |
| General | Heartbeat inactive interval | 60 min (1 min to 1 day) | Marks Core Worker / Transformation / Export service as inactive in Machine names table. Must be greater than the services' Activity reset timeout interval. Not in on-premise multi-tenancy and Azure |
| General | Inactive machine retention | 365 days (1 to 5000) | Deletes inactive machine rows. Not in on-premise multi-tenancy and Azure |
| General | Max number of activities to return | 50, hard cap 200 | Upgrade: values above 200 are clamped to 200 |
| General | Max number of jobs to return | 200, hard cap 500 | Set to 200 on upgrade |
| General | Max number of list items to return | 1000 | Page size for lists in Studio (e.g. resources), with paging |
| General | Hide duplicate activities | Clear | Shows an activity once even if assigned directly and via groups; combined with a low retrieval limit fewer rows may show |
| Transformation Server | Reject documents on exceptions | not stated | Selected: reject document/page on exception; clear: suspend the activity |
| DocAI Accelerators | Enable automatic document type improvement | not stated | Stores anonymized document copies to improve AI models |
| Core worker | Auto activity reset limit | 5 (Azure: 1) | Max reset attempts for an automatic activity |
| Core worker | Restrict looping in synchronous | not enabled; Maximum loop count default 1000 (Azure: read-only 10,000) | Page describes the setting as allowing the process to be synchronous (automatic activities only, no manual activities); when it is selected you cannot set maximum loop counts. When not enabled (the default) you define the Maximum loop count, which caps how many times an activity can be executed in a synchronous job or business rule; the job is suspended when the count is reached. Process-level max loop count overrides system |
| Core worker | Worker task retry count | 5 (max 100) | After max retries the worker task goes to error; failed worker tasks can be activated/deleted from Workspace |
| Capture data clean-up worker | Operation time limit | 2 Hrs | For deleting large binary data |
| Capture data clean-up worker | Chunk size | 500 binaries | Binaries deleted per chunk |
| Enable custom sorting | - | not stated | Column sorting in work queue, System and Job list queries |
| Appearance | Browser tab icon | default product icon | GIF, PNG or ICO; preferred 32x32; max 28.4 MB; also on multi-tenancy/Azure; clear browser cache if it does not appear |
| Application analytics | opt out of telemetry | Clear | |
| RTTS warm-up job | process + image | not stated | Starts a warm-up job at launch so the Transformation Server pulls and runs the project in advance |

**Gotchas:**
- When a retrieval limit is set both globally and via API (getjobs, getactivities, getworkqueues) the lower one wins.
- To exceed 50/200 (up to 32,767) run `UpdateIgnoreWQJobListMaxRows.sql`, which sets `IgnoreWQJobListMaxRows` to true in server_setting.xml (server_data table). The script is only available from Technical Support.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysgeneral.html

## Forms system settings
Defaults applied to new/generated forms plus runtime caching and Capture form behaviour.
**Where:** **System** > **System settings** > **System** > **Forms**.

| Group | Setting | Default | Notes |
|---|---|---|---|
| Layout | Form width mode | Percentage (Fixed after upgrade) | Applies to new forms, templates, auto-generated forms and Workspace custom forms; after changing it you must delete the deployed forms |
| Layout | Cell alignment | None | Center/Left/Right/None |
| Layout | Label alignment | Top | Top or Left |
| Layout | Cell padding | not stated | Left/right/top/bottom defaults for new cells |
| Cache | Use form cache | page says forms are cached on the client-side browser by default; default of each check box not stated (upgrade keeps old value) | Desktop forms only |
| Cache | Use document form cache / Use folder form cache | not stated | Document / Folder forms only |
| Cache | Form cache size / Document form cache size / Folder form cache size | not stated | Max forms per type cached in the browser; least requested evicted |
| Cache | Enable document pre-loading | off | Faster UI, higher server load |
| Cache | Minification type | Faster runtime | Or Faster deploy (bigger files, quicker first deploy) |
| Images | Base image URL | Images folder | Where Image controls load images |
| Images | Image refresh duration | 120 minutes | Re-download interval for DB-stored images |
| Images | Custom page refresh duration | 120 minutes | Same for custom pages |
| Capture | Confirm / Validate field with TAB key | Clear | Disable field navigation in Validation control takes precedence |
| Capture | Auto validate field after OCR lassoing | Clear | |
| Capture | Highlight entire capture field text on click | Clear | |
| Capture | Scroll image viewer with mouse wheel | not stated | Selected: wheel = vertical, Shift = horizontal, Shift+Alt = zoom; clear: wheel = zoom |
| Capture | Scroll across pages and documents | Clear | |
| Capture | Use alerts for field errors | Clear | Current Error panel layout ignored when on |
| Themes | Desktop | TotalAgilityWorkspace | Aria, Classic, Crisp, Crisp Touch, Gray, Neptune, Neptune Touch, TotalAgility Workspace, Triton |
| Themes | Touch | TotalAgilityWorkspace | iOS, Material, Neptune, TotalAgility Workspace, Triton |
| Gen AI chat style | Header color / Header font color / Apply gradient / Fade to color / Icon | #8D28E5 / White / Selected / #159BE5 / Copilot icon | Runtime Copilot chat window header only |
| File upload | Require session ID | Clear | When on, a session ID is mandatory in the File upload control |

**Gotchas:** TotalAgility auto-deploys a form when a new version is released and then accessed at runtime. A process with activities but no form gets a runtime-generated form following the alignment settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysforms.html

## Email server (SMTP)
Required for the email activity in processes to send at runtime.
**Where:** **System** > **System settings** > **System** > **Email server (SMTP)**.
Settings: **Host** URL; **Authentication**: **Windows authentication**, **User credentials** (username/password), **OAuth** (default: user name + an OAuth server that supports email activity, picked from all OAuth servers configured; the page points to the authorization code grant procedure for more information but does not state a required grant type); **Port**; **Use SSL** (Clear); **Support international characters** (Clear).
**Gotchas:** legacy server variable `SPP_SMTP_SERVER` (System category) is used only if no email system settings are defined; system settings take preference.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysemailserver.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysemail.html

## Thread pools
Pools of threads that run automatic activities (including sleep) and synchronous maps; one thread per running automatic activity, extra requests wait in the thread pool queue (TPQ), first come first served.
**Where:** **System** > **System settings** > **System** > **Thread pools**.
Built-in pools (name cannot be changed, cannot be deleted, other settings editable):

| Pool | Use | Threads |
|---|---|---|
| Default Thread Pool | non-capture automatic activities | 16 |
| Default Transformation Server Thread Pool | Capture automatic activities; dedicate TS instances to jobs | n/a |
| Knowledge Base Thread Pool | auto-assigned to new "Add to Knowledge Base" activities | 32 |

Add pool settings: thread pool size for **Process activities** (Default 20); **Name**; **Type** = **Automatic activity** (default) or **Transformation server**; **Size** (Default 16, Maximum 64); **Urgency** (Default 1, 1 to 32767, higher = more urgent); **Min threshold** (1 to 32767); **Max threshold**.
Urgency logic: when TPQ entries exceed the max threshold, lower-urgency pools are inactivated; when below the min threshold, they are reactivated. Min and max both 0: the pool cannot suspend lower pools but can be suspended.
**Gotchas:** Only on-premise supports thread pools; not on-premise multi-tenant or Azure. Size/Urgency/thresholds do not apply to Transformation Server pools. Use separate pools for long-running activities or to cap concurrency to a third-party limit (e.g. 10 for an email server). Job thread pool size: "Add custom job thread pools" in the Installation Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_systhreadpools.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_systhreadpooladd.html

## System tasks
Built-in routine background tasks. You cannot create or delete them; you can deactivate, change interval, timeout and operating time (needs permission).
**Where:** **System** > **System settings** > **System** > **System tasks** > select a task > **Edit system task**.
Edit fields: **Active** (default on); **Interval** (days/hours/minutes); **Timeout interval** (Default 5 Mins, Min 1 Min, Max 23 Hrs 59 Mins 59 Seconds; worker task reset after it); **Use start time** (date/time, for tasks like job scheduling); **Operating time** (start/end). **Refresh** reloads list.

| Task | What it does / notes |
|---|---|
| Abandoned Scan Sessions Retention | Retention of abandoned scan sessions |
| Archive/Delete Items | Moves archive jobs from live to archive DB |
| Capture Data Cleanup | Scans PendingBinariesToDelete, creates DeleteCaptureBinary worker tasks per chunk; default interval and timeout 10 Mins |
| Create Exceptions | Jobs on exception maps; triggers at process level |
| Create Jobs | Jobs configured on business events |
| Device Management Cleanup | Expired devices, old scan history; hourly by default |
| Evaluate Jobs | Core Worker evaluates jobs on creation and activity completion |
| Generative AI | Polls GenerativeAIProcessTask worker tasks for designer requests to generate processes; NOT used for the Generative AI activity; inactive by default (0 Mins), auto-enabled when a Generative AI provider is configured in Integration |
| Ingest | Email, Fax, FoIP, File ingestion into processes |
| Ingest Local Connectors | EWS, IMAP, MS Graph, POP3, Fax, File via Message Connectors in Advanced Studio; on-premise multi-tenant, Integration Server only |
| Ingest Shared Connectors | Via Message Connector pools in Tenant Management System; on-premise multi-tenant only; default and minimum 1 Minute |
| KM Files Fetch / Xerox FtpFetch | FTP jobs from Konica Minolta / Xerox devices |
| License Threshold Monitoring | Default 1 day |
| Management Console | Logged-on users and document volume for TMS; hourly |
| Monitor Reporting | Default 24 hours, timeout 5 minutes; watches WSA_MESSAGES, OBJECT_AUDIT_FACT, EVENT_DATA_DIM, DOC_SESS_SNAPSHOT_FACT, FIELD_ACCUM_FACT_TABLE (last 30 counts); starts a job on the escalation process when the WSA messages count exceeds the maximum daily threshold, the consecutive increase of WSA messages exceeds its threshold, the count of WSA messages older than the retention period minus 2 days is greater than 1, or pending ETL jobs outnumber the reporting servers running concurrently; active only if "Enable the Reporting feature" is on |
| Monitoring | DB checks, exceptions, triggers |
| OAuth Server Token Refresh | Every minute renews refresh tokens before expiry (if server supports it; skipped if never authorized); refresh token validity 0 = always valid |
| Online Learning | Automatic Online Learning on documents marked during validation |
| Perform Auto Activities | Runs automatic activities |
| Process Activities | Auto work allocation |
| Process Capture Timeouts / Process Session Timeouts | Expired capture sessions / forced logoff |
| Process MS Exchange Events / Process MS SharePoint Online Events | Poll for new events with stored state |
| Process State Actions | Restart / create new job actions on states |
| Reporting | ETL Staging to Warehouse |
| Reset Timed Out Non-System Tasks | On-premise multi-tenant and Azure only |
| Retention Policy | Default every seven days (minimum one hour); failures logged in Retention Policy Failures and cleared automatically at the next run; CPU intensive, schedule off-hours |
| Scheduling | Executes both job and deployment schedules |
| Telemetry | Sends changed data to Tungsten Automation every 24 hours |
| Transformation Server Execution | Extraction, Classification, PDF Generation, Image Processing, Composite; on-premise multi-tenant and Azure only (on-premise uses the TS service) |
| Upgrade Jobs | Upgrades jobs to requested process versions |

**Gotchas:** With start time plus operating time, the first run moves into the operating window (start 14:08, window 18:00-20:00 runs at 18:00). Date/time in the past gives an error. Clearing an operating time sets due time to now + 10 minutes. Worked next-due examples: 14:15, window 07:00-16:00, 1 h -> 15:15; 15:15 -> 07:00 next day; window 17:00-08:00 at 14:15 -> 17:00.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syssystemtasks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syssystemtasks.html

## Tungsten AI provider settings
Out-of-the-box Tungsten AI provider used by Copilot, extraction, OCR and generative AI, with optional fallback provider.
**Where:** **System** > **System settings** > **System** > **Tungsten AI**.
- **Region**: APAC, EU, US (default), APAC NVT, EU NVT, US NVT; **Region URL** read-only (whitelisting URLs in Administrator's Guide).
- **Secondary AI provider** (e.g. OpenAI, AzureOpenAI): used for the region when Tungsten AI tokens are exhausted.
- **Use async** (Clear): asynchronous API calls for Generative AI or Knowledge Base.
- **Model Selection** per feature: Copilot for development (Model for text, Model for vision), Copilot for extraction (Model for extraction, Model for classification), Knowledge Base search (Model). Unsupported or empty -> default model.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_systungstenAI.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_systungstenAI.html

## Chunking settings (AI Knowledge base)
Default document chunking used by the **Add to knowledge base** activity.
**Where:** **System** > **System settings** > **System** > **Chunking settings**.

| Scope | Chunk type | Chunk size | Overlap chunk |
|---|---|---|---|
| TotalAgility documents (Capture data) | Section, Page, Fixed size | Fixed size only: default 2000 characters, min 200 | Section/Page 20%, Fixed size 10%; 0 = none |
| TotalAgility documents, Microsoft Word | Section (default), Fixed size | Fixed size only: 2000 / min 200 | 20% Section, 10% Fixed |
| Non TotalAgility documents | Fixed size only | 2000 / min 200 | 10% |
| Specific document type | per Capture document type (from the extraction group) | as above | as above |

Chunk types: Section = one chunk per section, heading or subheading (keeps context); Page = one chunk per page (when page format matters); Fixed size = chunks of a specified size regardless of content structure. Overlap is a percentage of the number of characters in the chunk. The Microsoft Word rows sit in the TotalAgility documents table, but the page's chunk size row there speaks of "non TotalAgility Microsoft Word documents".
Order: a document type override applies first, otherwise TotalAgility document defaults; non-TotalAgility documents use their defaults.
**Gotchas:** Smaller chunks on very large documents lengthen upload; set the activity expected duration to avoid timeouts.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syschunking.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syschunking.html

## User behavior card (overview)
Contains **Scan forms**, **Activity forms**, **Capture configurable keys**, **Capture operations**, **Query default**.
**Where:** **System** > **System settings** > **User behavior**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscarduserbehavior.html

## Scan forms settings
Scan form upload, VRS profile linking and abandoned session recovery. Scan forms show errors reported by the VRS scan source.

| Setting | Default | Notes |
|---|---|---|
| Maximum binary chunk size | 10240 Kilobytes | Page larger than this is split. Not used with File System storage. Amazon S3: minimum 5MB enforced. Azure Blob Storage: maximum 100MB enforced. Per tenant |
| Maximum number of upload requests | 2 (1 to 2147483647) | Concurrent upload requests; per tenant |
| Set Tungsten VRS Elite profile from scan profile name / Set Kofax VRS elite profile from scan profile name | on by default | VRS Elite profile on the client chosen by matching name of the Scan/VRS profile; only Scan create new job and Scan activity forms, not Web Capture. Only the name links them; settings are not copied; missing profile is ignored |
| Enable saving abandoned sessions | Selected | Scan create new job form only; runtime "Resume an abandoned session" pop-up |
| Delete scan sessions older than day(s) | 3 | Purged by Abandoned Scan Sessions Retention system task |

**Gotchas:** HTTP response and SQL Server file limit is 2GB, but WCF memory handling can fail on smaller files. Setting these here avoids editing Web.config.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscanform.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syssystemtasks.html

## Activity forms settings
Behaviour of system-generated generic take-activity forms and Capture activity end.
**Where:** **System** > **System settings** > **User behavior** > **Activity forms**.

| Setting | Default | Meaning |
|---|---|---|
| Allow save | not stated | Shows Save button (generic generated forms only) |
| Allow complete and next | not stated | Shows Complete and next button (generic generated forms only) |
| Allow request automation rule | not stated | Shows Request Automation Rule button for activities without a form |
| Display in action bar | not stated | Cancel, Save, Complete and Next, Complete, Request Automation Rule on the action bar (shown even when the activity has a form). Save and Complete and next only appear if they were selected when generating the form; Request Automation Rule only if Allow request automation rule is selected |
| Enable work queue automation | Clear | Enables rule evaluation |
| Show activity settings | not stated | Activity settings button on Document Review, Verification, Validation forms |
| End of activity | prompt before auto-complete | Keep open / prompt (default) / auto-complete without prompt |
| Preserve OCR data on rotate | not stated | Rotate a page without losing OCR and field data |

Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysactivityform.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscarduserbehavior.html
