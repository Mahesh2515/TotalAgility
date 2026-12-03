# System settings: System card and user behavior (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Ch. 11 System: System card, General system settings
- Ch. 11 System: Forms settings
- Ch. 11 System: Email server (SMTP), Thread pools, Whitelist
- Ch. 11 System: System tasks
- Ch. 11 System: Chunking settings, System security prompt
- Ch. 11 System: User behavior card, Scan forms
- Ch. 11 System: User behavior card, Activity forms
- Ch. 11 System: User behavior card, Capture configurable keys
- Ch. 11 System: User behavior card, Capture operations and Query default

## Ch. 11 System: System card, General system settings
System card: General, Forms, Email server (SMTP), Thread pools, Whitelist, System tasks, Secure secret storage, Security key, Tungsten AI, Chunking settings, System security prompt.
| Setting | Facts (default) |
|---|---|
| Use business calendar | Job durations and due dates use the business calendar selected per scheduled job. |
| Allow duplicate email addresses | If clear, you cannot create, edit or import a resource without a unique email. |
| Enable multilingual processes | Opens the form in the browser's locale; if off, translated processes show only in the base language. |
| Restrict job access | Restricts access to job properties, milestones, variables, states, roles, history and map details at process level via view job details functional access; such jobs do not appear in job search, but users can still create and restart jobs, view the work type, and take and complete activities. |
| Heartbeat inactive interval | After this inactivity of Core Worker, Transformation or Export services the Machine names entry is marked "inactive" (60 minutes; 1 minute to 1 day). Should be greater than the "Activity reset timeout interval" of those services. Not available on multi-tenant and Azure. |
| Inactive machine retention | Inactive machine entries deleted from the Machines table after this (365 days; 1 to 5000 days). Not available on multi-tenant and Azure. |
| Max number of activities to return | 50; cannot exceed 200. On upgrade values above 200 become 200, lower values kept. |
| Max number of jobs to return | 200; cannot exceed 500. On upgrade set to 200. |
| Max number of list items to return | Items per page in lists (1000); more items via page numbers. |
| Hide duplicate activities | Show an activity once even if assigned directly and via groups (Clear). With a low retrieval limit fewer items may show (duplicates are removed after the limit is applied). |
| Reject documents on exceptions (Transformation Server) | Selected: reject the document or page on exception; clear: suspend the activity. |
| Enable automatic document type improvement (DocAI Accelerators) | Securely store anonymized document copies to improve AI models and extraction accuracy. |
| Auto activity reset limit (Core worker) | Max reset attempts for an automatic activity (5; Azure default 1). |
| Restrict looping in synchronous | Synchronous process with only automatic activities; when selected you cannot set maximum loop counts. **Maximum loop count** limits executions of an activity in a synchronous job or business rule; reaching it suspends the synchronous job. |
| Worker task retry count | Max retries before a worker task goes to error state (5, max 100); failed worker tasks can be activated or deleted from Workspace. |
| Capture data clean-up worker | Operation time limit (2 Hrs); Chunk size (500 binaries). |
| Enable custom sorting | Column sorting in work queue, System and Job list queries. |
| Appearance | Browser tab icon for Advanced Studio and Workspace (also multi-tenant and Azure) to tell environments apart. Preferred 32x32 pixels, max file size 28.4 MB, GIF, PNG or ICO only; default Tungsten icon; clear browser cache if not shown. |
| Application analytics | Opt out of telemetry (Clear). |
| RTTS warm-up job | Choose a warm-up process and upload an image; a warm-up job runs at launch so the Transformation Server pulls and executes the project and is ready. |
**Gotchas:** when a retrieval limit is set globally and locally (APIs such as getjobs, getactivities, getworkqueues), the lowest wins. To return up to 32,767 activities/jobs, run `UpdateIgnoreWQJobListMaxRows.sql` (sets `IgnoreWQJobListMaxRows` to true in server_setting.xml in the server_data table); the script is provided by Technical Support on request.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Forms settings
| Setting | Facts (default) |
|---|---|
| Form width mode | Fixed or Percentage (default); applies to new, template and generated forms and Workspace custom forms. If you change it you must delete the deployed forms. |
| Cell alignment | Center/Left/Right or None (None). |
| Label alignment | Top or Left (Top). Cell and label alignment apply to new blank, built and regenerated forms and to runtime-generated forms for activities with no form. |
| Cell padding | Default left/right/top/bottom padding for new cells; editable per cell. |
| Use form cache | Client-side caching of most-used forms; applies only to Desktop forms. |
| Use document form cache / Use folder form cache | Only Document / Folder forms; faster when revisiting a type in the session. |
| Form cache size / Document form cache size / Folder form cache size | Max forms per type cached in the browser; least requested removed when exceeded; more memory used as size grows. |
| Enable document pre-loading | Off by default; on improves UI responsiveness but raises server load. |
| Minification type | Faster runtime (default: smaller file, slower first deploy) or Faster deploy. Forms deploy automatically when a new version is released and accessed. |
| Base image URL | Alternative image location (default Images folder); Image controls use it. |
| Image refresh duration / Custom page refresh duration | 120 minutes; images and custom pages are assets downloaded from the database and refreshed after the duration. |
| Confirm / Validate field with TAB key | Tab confirms and moves to next Capture field unless Disable field navigation is active (Clear: ENTER then TAB). |
| Auto validate field after OCR lassoing | Fills and confirms the lassoed field (Clear). |
| Highlight entire capture field text on click | (Clear) |
| Scroll image viewer with mouse wheel | Mouse wheel scrolling in Capture image viewer. |
| Scroll across pages and documents | (Clear) |
| Use alerts for field errors | Floating alerts at the bottom of the fields panel (Clear); when used, the "Current Error" panel layout is ignored. |
| Default design themes | Default theme for desktop/mobile touch and non-touch forms. |
| Generative AI chat control style | Copilot chat window header: Header color (#8D28E5), Header font color (White), Apply gradient (Selected), Fade to color (#159BE5), Icon (Copilot icon or uploaded). Changes apply only to the runtime chat window header. |
| File upload: Require session ID | (Clear) When enabled, a session ID is mandatory in a File upload control before upload. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Email server (SMTP), Thread pools, Whitelist
- Email server (SMTP): needed for the email activity to work at runtime.
- Thread pools run automatic activities (including sleep); one thread per activity; can be associated with synchronous maps. Out of the box: Default Thread Pool (non-capture automatic activities, 16 threads; extra activities wait in the thread pool queue first-come first-served), Default Transformation Server Thread Pool (Capture automatic activities; assign specific Transformation Server instances to jobs), Knowledge Base Thread Pool (auto-assigned to new "Add to Knowledge Base" activities, 32 threads). Default pools cannot be renamed or deleted, other settings can change. Extra pools isolate long-running activities and cap concurrent calls (example: 10 threads for an email server that handles 10 concurrent calls).
- Whitelist: web service URLs and database connection strings TotalAgility may use for web service calls or SQL queries, preventing connections to arbitrary hosts or ports.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: System tasks
Routine tasks; you cannot create or delete them; you can deactivate, change interval, timeout interval and operating time (needs permissions).
| Task | Does (defaults, deployment) |
|---|---|
| Abandoned Scan Sessions Retention | Retention of abandoned scan sessions |
| Archive/Delete Items | Moves archive jobs from live to archive database |
| Capture Data Cleanup | Scans PendingBinariesToDelete, creates a DeleteCaptureBinary worker task per chunk (interval and timeout 10 Mins) |
| Create Exceptions | Jobs on exception maps and on process-level triggers (exceptions at server or process level) |
| Create Jobs | Jobs configured on business events |
| Device Management Cleanup | Expired devices, old scan history (hourly) |
| Evaluate Jobs | Core Worker evaluates jobs on creation and activity completion |
| Generative AI | Polls GenerativeAIProcessTask worker tasks for designer requests to generate processes; not used to execute the Generative AI activity. Inactive by default (0 Mins); enabled automatically when a Generative AI provider is configured on the Integration menu, disabled when removed |
| Ingest | Ingests from Email, Fax, FoIP, File and creates processes |
| Ingest Local Connectors | EWS, IMAP, MS Graph, POP3, Fax, File via Message Connectors in Advanced Studio; on-premise multi-tenant, only used for the Integration Server |
| Ingest Shared Connectors | EWS, IMAP, MS Graph, File via Message Connector pools in Tenant Management System; only on-premise multi-tenant (default and minimum 1 Minute) |
| KM Files Fetch / Xerox FtpFetch | Jobs from Konica Minolta / Xerox devices via FTP |
| License Threshold Monitoring | License threshold exceptions (1 day) |
| Management Console | Records logged-on user count and document volume per tenant for the TMS Management Console (hourly) |
| Monitor Reporting | Records row counts of WSA_MESSAGES, OBJECT_AUDIT_FACT, EVENT_DATA_DIM, DOC_SESS_SNAPSHOT_FACT, FIELD_ACCUM_FACT_TABLE for the last 30 runs and starts the escalation process on thresholds (daily max, consecutive increases, WSA messages older than retention minus 2 days greater than 1, pending ETL jobs more than reporting servers). 24 hours, timeout 5 minutes. Only active if Enable the Reporting feature is selected |
| Monitoring | Database checks, for example to fire exceptions or triggers |
| OAuth Server Token Refresh | Every minute renews each OAuth server's refresh token before expiry (only if the server supports it; skipped if no refresh token, for example never authorized). Refresh token validity duration 0 = always valid |
| Online Learning | Automatic Online Learning on documents marked during validation |
| Perform Auto Activities | Automatic activities at a set time |
| Process Activities | Auto work allocation by selected algorithm |
| Process Capture Timeouts | Cleans expired capture sessions in Workspace |
| Process MS Exchange Events / Process MS SharePoint Online Events | Polls servers for new events, tracking state |
| Process Session Timeouts | Logs users off on session timeout |
| Process State Actions | Restart / Create new job actions on states |
| Reporting | ETL from Staging to Warehouse database |
| Reset Timed Out Non-System Tasks | Resets timed-out non-system worker tasks; only on-premise multi-tenant and Azure |
| Retention Policy | Marks and deletes expired items; every seven days by default, minimum interval one hour; failures recorded in the Retention Policy Failures table and cleared on next run |
| Scheduling | Job and deployment schedules |
| Telemetry | Sends changed data to Tungsten Automation every 24 hours by default |
| Transformation Server Execution | Extraction, Classification, PDF Generation, Image Processing, Composite; only on-premise multi-tenant and Azure (on-premise uses the continuously running Transformation Server service) |
| Upgrade Jobs | Upgrades jobs for requested process versions |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Chunking settings, System security prompt
- Chunking settings: default preferences for splitting documents into chunks (paragraph, section, sentence, depending on method) when adding them to the AI Knowledge base. Smaller chunk sizes increase upload time for very large documents; make sure the activity expected duration is set correctly to avoid timeouts.
- System security prompt: plain-text system-level instruction enforcing organization-wide security guidelines on all AI interactions; users cannot modify or override it. In the guide's example (system prompt forbids sensitive data, user asks for customer account details) the final request sent is the system prompt.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: User behavior card, Scan forms
Cards: Scan forms, Activity forms, Capture configurable keys, Capture operations, Query default. Scan forms display scan errors reported by the VRS scan source. File upload settings can be disabled in Advanced Studio instead of editing Web.config.
| Setting | Facts (default) |
|---|---|
| Maximum binary chunk size | Max size of one page of an image or imported file sent from the scan form; smaller pages sent whole, larger split (10240 Kilobytes). Not used with File System storage. Amazon S3: minimum chunk 5MB (lower values reset to 5MB with a popup). Windows Azure Blob Storage: maximum chunk 100MB. |
| Maximum number of upload requests | Concurrent upload requests (2; min 1; max 2147483647). More requests increase performance; chunked upload is slower than whole-image upload at the same count. |
| Set Tungsten VRS Elite profile from scan profile name | On by default: the Scan Client selects the VRS Elite profile whose name matches the assigned Scan/VRS profile. Only "Scan create new job" and "Scan activity" forms, not Web Capture forms. Only the name links them; settings are not copied. If no matching VRS Elite profile exists or selection fails, scanning continues without it; an already selected VRS Elite profile stays. A second entry "Set Kofax VRS elite profile from scan profile name" describes the same behaviour. |
| Abandoned scan sessions | **Enable saving abandoned sessions** selected by default; **Delete scan sessions older than day(s)** set to three. A "Resume an abandoned session" pop-up lists sessions (form name, time stamp, document count) when a Scan create new job form opens. Only applies to a "Scan create new job" form. |
**Gotchas:** the HTTP response and SQL Server file limit is 2GB, but errors can occur below 2GB due to system load and WCF memory handling. Maximum binary chunk size and Maximum number of upload requests can be set per tenant.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: User behavior card, Activity forms
| Setting | Facts (default) |
|---|---|
| Allow save | "Save" button on taken activity (saves changes to your work queue). Only for system-generated generic take activity forms. |
| Allow complete and next | "Complete and next" button. Only for system-generated generic take activity forms. |
| Allow request automation rule | "Request Automation Rule" button when taking an activity without an associated form; only for system-generated generic take activity forms. |
| Display in action bar | Cancel, Save, Complete and Next, Complete, Request Automation Rule (the last only if Allow request automation rule is selected). Shown whether or not the activity has a form; Save and Complete and next appear only if selected when generating the form. |
| Enable work queue automation | Enables rule evaluation (Clear). |
| Show activity settings | Activity settings dialog button on Document Review, Verification and Validation forms. |
| End of activity | Keep the activity open; Prompt before automatically completing (default); Automatically complete without prompting. |
| Preserve OCR data on rotate | Rotate a page without losing its OCR and field data. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: User behavior card, Capture configurable keys
Customise hotkeys for Capture Client control commands (Scan, Validation, Verification, Document review forms). Commands cannot be deleted or renamed. Key types: single key (CTRL/ALT/SHIFT combination + key, for example CTRL+ALT+S); double key (CTRL then combination + key); pop-up window shortcut key (only one combination allowed). Browser-defined hotkeys such as CTRL+C are not supported.
Default hotkeys (as printed):
| Command | Hotkey | Command | Hotkey |
|---|---|---|---|
| Activity Settings | CTRL then SHIFT+S | Next Page | CTRL then B |
| Add Row | CTRL then SHIFT+D | Next Problem | CTRL then Q |
| Best Fit | CTRL then 1 | Next Rejected Document/Page | CTRL then ALT+P |
| Cancel Activity | CTRL then X | Next Tab | CTRL then CTRL+K |
| Change Document type | CTRL then T | Online Learning | CTRL then SHIFT+L |
| Collapse/Expand the Bottom Panel | CTRL then UP ARROW | Override Problem | CTRL then W |
| Collapse/Expand the Current Error Panel | CTRL then DOWN ARROW | Previous Document | CTRL then SHIFT+P |
| Collapse/Expand the Left Side Panel | CTRL then LEFT ARROW | Previous Folder | CTRL then SHIFT+K |
| Collapse/Expand the Right Side Panel | CTRL then RIGHT ARROW | Previous Page | CTRL, SHIFT+B (as printed) |
| Complete Activity | CTRL then C | Previous Problem | CTRL then SHIFT+Q |
| Complete and Take Next Activity | CTRL then Y | Previous Rejected Document/Page | CTRL then ALT+SHIFT+P |
| Confirm Document Type | CTRL then SHIFT+T | Previous Tab | CTRL then CTRL+J |
| Create Job | CTRL then SHIFT+C | Print | CTRL then ALT+I |
| Display Annotations | CTRL then E | Reject Document | CTRL then R |
| Download | CTRL then ALT+S | Reject Page | CTRL then SHIFT+R |
| First Document | CTRL then F | Replace Page | CTRL then U |
| First Folder | CTRL then J | Restore Problem | CTRL then SHIFT+W |
| First Page | CTRL then A | Revert View | CTRL then SHIFT+DOWN ARROW |
| Fit Page to Height | CTRL then 3 | Rotate Displayed Image 180 | CTRL then M |
| Fit Page to Width | CTRL then 2 | Rotate Displayed Image Left | Ctrl then G |
| Force Valid | CTRL then V | Rotate Displayed Image Right | CTRL then SHIFT+G |
| Get Source File (not enabled for upgraded forms) | CTRL then SHIFT+O | Rotate View 180 | CTRL then SHIFT+UP ARROW |
| Go to Document Type | CTRL then 7 | Rotate View Left | CTRL then SHIFT+LEFT ARROW |
| Go to Fields Panel | CTRL then 6 | Rotate View Right | CTRL then SHIFT+RIGHT ARROW |
| Go to Image | CTRL then 8 | Scan All Sheets/Import Files | CTRL then O |
| Go to Navigator | CTRL then 9 | Scan One Sheet | CTRL then S |
| Go to Thumbnails | CTRL then 0 | Select All Rows | CTRL then SHIFT+H |
| Help | CTRL then H | Set Field To Not Verified | CTRL then SHIFT+V |
| Import Files | CTRL then CTRL+O | Show Page Source Image | CTRL then ALT+0 |
| Insert Pages | CTRL then I | Show Rendition Image 1 to 5 | CTRL then ALT+1 to ALT+5 |
| Insert Row | CTRL then SHIFT+I | Split Document | CTRL then D |
| Lasso Zoom | CTRL then L | Swap front and back sides | CTRL then CTRL+S |
| Lasso Zoom Lock Mode | CTRL then ALT+L | Toggle to/from Virtual Field | CTRL then = |
| Last Document | CTRL then SHIFT+F | View Or Change Scan Settings | CTRL then SHIFT+E |
| Last Folder | CTRL then SHIFT+J | Zoom In | CTRL then + |
| Last Page | CTRL then SHIFT+A | Zoom Out | CTRL then - |
| Merge Document | CTRL then SHIFT+M | Next Invalid Field | CTRL then N |
| Next Document | CTRL then P | Next Not Verified Field | CTRL then SHIFT+N |
| Next Folder | CTRL then K | | |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: User behavior card, Capture operations and Query default
Capture operations: permissions per resource or group for each Capture action in a Capture composite control.
| Group | Action | Notes |
|---|---|---|
| Documents | Reject documents, Delete documents, Change document type, Split documents, Split on back page, Merge documents | Changing document type loses masking based on fields (field group and activity variant masking depend on type); changing back does not restore it; image masks clear only when the image is next retrieved. Splitting needs permission; duplex front/back are kept together. On upgrade, "Merge documents" is only enabled if "All other batch-editing operations" was selected. |
| Pages | Reject pages, Delete pages, Rotate pages (permanent) | |
| Folders | Add folder, Delete folders | |
| Other | Annotations, Online learning (Validation activity only; trained content goes to a dynamic knowledge base until reviewed and published to a static one), Override problems, All other batch editing operations (moving pages, documents, folders), Mask and redact images (Web capture control, Capture activity forms, Scan create new job form; Administrators have it by default) | |
| SDK only | Create documents and pages, Modify/Read document, Confirm fields, Mask and redact images (SDK) | Via the CaptureDocumentService SDK. Mask methods: `AddPageMaskForField`, `AddPageMaskForRegion` (removes obscured words), `GetAllMaskedWords`, `GetAllPageMasks`, `RemoveAllMasks`, `RemovePageMasks`. |
Query default: default job list and work queue query, set automatically for new users only (existing users unaffected); users can change their own default only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
