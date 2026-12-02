# Best practices rules: Operations

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Ch. 8 Troubleshooting: Business process management (Forms, Processes, Business rules, Performance, General)
- Ch. 8 Troubleshooting: Capture and Transformation Server
- Ch. 8 Troubleshooting: VRS
- Ch. 9 PDF handling
- Ch. 10 Extraction and Classification Group design
- Ch. 11 Validation and formatter implementation: Formatting and Field formatters
- Ch. 11 Validation and formatter implementation: C# activity, Visual Studio editor, Validation, Capture table input
- Ch. 12 Folder and document locks (Deleting objects, input variables, Web Capture control)
- Ch. 13 Handle document retention (Reporting database)
- Ch. 14 Image quality in the Capture Client image viewer
- Ch. 15 Online learning (administration, system task, classification, extraction, intervals)
- Ch. 16 Automated export and import of packages (SDK)
- Ch. 17 Monitor TotalAgility operating performance; Ch. 18 Monitor linked servers

## Ch. 8 Troubleshooting: Business process management (Forms, Processes, Business rules, Performance, General)
| Symptom / task | What to do (as stated) |
|---|---|
| Form displays wrongly | Use "preview", or deploy and test in the deployed environment |
| Form action/control misbehaves | Disable all unrelated actions to isolate |
| Need to see hidden data (form variables) | Temporary debug panel filled by Same Page actions; remove afterwards |
| Building a synchronous process | Build it asynchronous first to prove behaviour |
| Debug synchronous process | Check event log; turn Record history on to see path and final variable values in job viewer; add XOR decisions/branching rules with end nodes as breakpoints; copy isolated node into a test process |
| Debug asynchronous process | Check job notes; turn Record history on; add manual activities as breakpoints to inspect and set variables; "Restart at" to jump to the breakpoint |
| Work missing from work queue | Use Job Viewer to find job location and assignee; check: activity not removed on a non-dependent path (watch loops); group/role members correct; no blocking preconditions; no blocking dependents (each dependent path in a loop must run the same number of times); not already taken (Reset Taken Activity screen); you are not an excluded resource; exit rules not met |
| Business rule wrong | Test in Advanced Studio with sample input/output; then follow synchronous debugging |
| Slow process | Read durations in process history; use **Time Pending (in secs)** in Job History DB data to see whether polling leaves activities pending too long |
| System tasks (job evaluation, retention, archiving, monitoring) not running | Check execution interval and that the core worker service is started |
| Automatic activities not running though core worker runs and no log errors | Check for looping activities taking precedence over other scheduled activities |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 8 Troubleshooting: Capture and Transformation Server
| Symptom | What to do (as stated) |
|---|---|
| Classification/extraction differs between Transformation Designer and runtime | Usually the runtime image differs. Add a temporary dummy activity before classification/extraction, find the document in Repository Browser, export it via context menu, load it in Transformation Designer and compare |
| Transformation Server not picking up activities | Check: server running; service account has "run as a service" in Windows local policy; `EnableSynchronousCalls` set to false in its config if you expect non-push activities (as worded); no unmet precondition on capture activities; polling idle interval can be shortened with `PollingTimeout` in the config file |
| PollingTimeout | Not supported on production systems |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 8 Troubleshooting: VRS
| Symptom | What to do (as stated) |
|---|---|
| After importing a process or package containing a Scan/VRS profile, scanning a new job fails with "The selected VRS Profiles(s) could not be found" (action ScanControlLoadBatchAction) | Restart IIS so the imported Scan/VRS profile settings reach the client |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 9 PDF handling
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Convert files to TIFF with the Document conversion activity | Uses newer libraries; more efficient | Capture processes |
| Use the PDF generation activity to turn image files (GIF, JPEG, PNG, HEIF, HEIC, BMP, JFIF) into PDF; also to recreate a PDF if the business process needs one | Stated | Capture processes |
| Image processing is legacy; if used on PDFs, disable algorithms that change page dimensions (auto crop, auto rotate, deskew, etc.) | Matters when PDF text layers are used for extraction or dimensions would differ from PDFs in Transformation Designer | Capture processes |
| Place Image processing as early as possible, before Transformation and Validation activities | Online learning must run on the same image as Transformation and Validation | Capture processes |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 10 Extraction and Classification Group design
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Create classification and extraction groups initially in Advanced Studio; then edit partly in Transformation Designer, partly in Advanced Studio | Stated workflow | Capture projects |
| Create extraction groups first | A classification group needs at least one extraction group before it can be saved or released | Capture projects |
| A new Transformation Designer project (or a Transformation project imported from the file system) is a shared project: classification and extraction in one project, no separate groups | Definition | Capture projects |
| Rearrange project structure (shared project, classification group or extraction group) only in Advanced Studio | Stated | Capture projects |
| Prefer groups when several designers must work in parallel (e.g. CG with EG_AB for types A and B and EG_C for type C lets three designers work at once) | Main advantage of groups | Team capture work |
| With groups, changing CG structure means changing each linked EG structure too, one at a time (edit CG, close, open EG; move classes with the class Parent property); WinWrap scripts may need duplicating across groups | Disadvantage of groups | Capture projects |
| Formatting, validation configuration and validation form design are always configured in Advanced Studio | Either project model | Capture projects |
| Use strong descriptive field names, e.g. PatientTelephoneNumber and InsuranceTelephoneNumber, not PatTelNum and InsTelNum | Field names become WinWrap script variable names; helps hand-over and mapping to formatting/validation rules (see "Name conventions" in Advanced Studio Help) | Naming |
| Plan each class's fields and their order (including auxiliary/dummy fields) completely before first save/release | After save, new fields go into a new field group (e.g. Field1a added between Field1 and Field2 lands in FieldGroup2 and reappears after Field2); fields cannot be moved between field groups in Advanced Studio | Capture fields |
| When adding/removing document type fields, regenerate and re-release the document form: overwrite if no active documents; create a new form if active documents exist (new form for new docs, old form for existing) | Live documents keep working | Versioning |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 11 Validation and formatter implementation: Formatting and Field formatters
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Define field formatting in Advanced Studio; formatting methods exist in Transformation Designer because some locators (e.g. Invoice Group) use them | Stated | Capture fields |
| Use the Transformation Designer date formatter for dates like "January 13, 2016" (e.g. invoices) | The TotalAgility extraction group date formatter lacks the month replacement dictionary and fails on such dates | Capture fields |
| Optionally clean extracted values with a Transformation Designer formatting rule before TotalAgility formatting/validation | Stated advantage | Capture fields |
| Test extraction without formatting/validation to improve extraction; with them for benchmarking golden files | Golden files are usually formatted and validated | Testing |
| Field formatters (Capture > Field formatters): standard Date, Amount, Percentage; non-standard Business rule | Options | Capture fields |
| A formatting business rule needs case-sensitive variables in this order: input `FieldText` (string); outputs `IsValid` (boolean), `ErrorMessage` (string), `FormattedText` (string), `FormattedValue` (string) | Rule will not work otherwise | Business rules |
| Use the Expression activity for formatting with set variables such as Uppercase, Lowercase, Trim, Left, Mid, Right, Replace | Simple formatting | Business rules |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 11 Validation and formatter implementation: C# activity, Visual Studio editor, Validation, Capture table input
| Rule | Why (as stated) | Applies to |
|---|---|---|
| C# activity gives better testing and overview than a business rule; needs basic Visual Studio C# knowledge | Stated | Custom code |
| Write, edit and test C# in Visual Studio, then paste into the C# activity Configuration tab, validate, test, then save and release the rule | The in-product code box is small, no syntax highlighting, IntelliSense or testing | Custom code |
| In Visual Studio reference Agility.Server.Scripting.dll (default C:\Program Files\Tungsten\TotalAgility\CoreWorkerService) and use the skeleton's `ScriptParameters` parameter; mark the entry method with `StartMethodAttribute` (the IBAN example writes it as [StartMethod]); read inputs from `InputVariables` by name (e.g. `FieldText`; the IBAN validator reads its field by the field's own name, Iban) and write outputs to `OutputVariables` with bracketed names (e.g. [FormattedText], [IsValid], [ErrorMessage]) | Pattern from the guide's SSN formatter (ddd-dd-dddd) and IBAN validator examples | Custom code |
| Standard class-level validation methods in an extraction group: Date, Regular Expression, Standard (single-field only). Business rule is non-standard, for single- or more commonly multi-field rules | Options | Validation |
| A validation business rule: inputs are the fields used (string each, one if single field); outputs case-sensitive in order `IsValid` (boolean), `ErrorMessage` (string) | Rule will not work otherwise | Validation |
| Simple rule that fits one screen without scrolling (e.g. Amount1 + Amount = Total: one decision, two expressions): use the C# activity Configuration tab. Complex rule needing scrolling: use the Visual Studio C# editor. Very complex logic: build a custom DLL and use it via the TotalAgility store in a .NET activity (example: IBAN validation) | Readability and maintenance | Custom code |
| You can validate a whole table, not just cells (e.g. mark an empty table invalid to block Validation completion); a validation rule accepts a table column or a whole table field | Capability | Capture tables |
| If rules cover both the table field and its columns, put all logic in one multi-field validation business rule; do not mix single-field column rules with a separate multi-field rule taking the same table | A multi-field rule setting the table valid/invalid marks all rows so, overriding cell results | Capture tables |
| The above does not apply if the multi-field rule has no table input or no single-field rule is on any column | Exception | Capture tables |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 12 Folder and document locks (Deleting objects, input variables, Web Capture control)
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Folder exclusive lock: change anything in the folder hierarchy (propagates down). Document exclusive lock: update only; delete, split or move needs the containing folder's lock | Lock semantics | Capture design |
| Scan Create New Job (SCNJ) creates and locks a folder when the form loads; attended and unattended capture activities also need locks | Know where locks come from | Capture design |
| Deleting an object needs an exclusive lock on the folder directly above it (to delete folder C you need a lock on folder B) | Lock semantics | Capture design |
| Parallel sub-processes on sub-folders with a Delete activity: put Delete in a thread pool of size one (serial deletes), or delete the parent folder from the parent process after all sub-processes finish | Delete locks the parent of the deleted sub-folder | Sub-processes |
| Document-as-input (e.g. Partial Completion creating a job per classified document) needs an exclusive document lock; folder-locked vs document-locked collisions give errors ("The Document cannot be locked since one of its parent folders is already locked", action DocumentReviewControlLoadBatchAction; "The Folder cannot be locked since its hierarchy contains already locked objects", action ValidationControlLoadbatchAction) | Lock collisions | Capture design |
| Loops or any design acting on documents directly can collide too; use preconditions to wait for conflicting jobs/activities | Avoid locking collisions | Loops |
| Web Capture control locks the folder on scan/upload and releases it on the toolbar Save button; if Save is hidden, call the control's Save action before users touch folder content outside the control and before later capture activities | Release locks | Ad hoc capture forms |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 13 Handle document retention (Reporting database)
Document retention affects these TotalAgility_Reporting tables: batch_accum_fact, batch_class_dim, batch_dim, batch_field_fact, batch_sess_snapshot_fact, doc_accum_fact, doc_class_dim, doc_dim, doc_export_fact, doc_sess_snapshot_fact, event_data_dim, field_accum_fact, field_changes_fact, field_column_dim, field_dim, group_value_dim, machine_dim, mod_dim, object_audit_fact, page_dim, path_dim, product_dim, reject_note_dim, station_dim, ta_categories_dim, ta_classif_group_dim, tsf_class_dim, user_dim. Main table is `doc_dim`; purge deletes associated data except data still used by users, machines or other documents. In TotalAgility_Reporting_Staging only `wsa_messages` is affected (by the Unprocessed Incomplete Messages policy).

| Rule / fact | Detail (as stated) |
|---|---|
| Frequency | Reporting Service purges once a day, tracked in `retention_stamp`; each ETL cycle checks whether a day has passed |
| Purge conditions | Document deleted (explicitly, by merge, or by documents DB retention: `is_deleted`) or completed (`is_processing_completed`); AND either in a range Tungsten Analytics for TotalAgility marked processed (`etl_job` table, `etl_status` = -1) or `dt_last_proc_datetime` older than the policy days |
| Order | Retention runs before all ETL and blocks ETL until done; schedule the Reporting service outside peak hours so the first purge does not overload the system |
| Failure | Warning written, ETL continues, retry next day |
| Default / recommendation | Default 3650 days (10 years); recommended lower, e.g. 30 days; lower still under heavy load once data is surely loaded and not needed |
| Lower bound | Not lower than the lag shown by the latest dt_end_datetime / dt_last_sess / dt_action_time (ETL from wsa_messages can lag) |
| Too high | Heaviest tables (doc_sess_snapshot_fact, field_accum_fact, object_audit_fact, field_changes_fact) overload; ETL cycles slow or time out |
| Unprocessed Incomplete Messages policy | Controls how long orphaned incomplete wsa_messages remain (after abnormal termination or network issues); keep default 30 days |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 14 Image quality in the Capture Client image viewer
| Rule | Why (as stated) | Applies to |
|---|---|---|
| If image display quality matters, use Chrome | The viewer uses each browser's own scaling algorithm, so quality varies and is outside TotalAgility's control; Chrome downscales better | Capture Client users |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 15 Online learning (administration, system task, classification, extraction, intervals)
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Delete unused accumulated training samples from the Production database, but not directly in Production: download New Samples to Test/UAT via Transformation Designer (Document Sets > **Download New Samples**, then **Import** into the Extraction training set), resolve conflicts, delete unused, train, test, export package, import into Production | Samples grow the Production DB | Environments |
| On importing the updated package, the system discards the previous Dynamic Specific Knowledge Base (SKB) state and uses the new one | Gotcha | Deployment |
| Run the **Online Learning** system task at most once per hour; once a day is usually enough (especially invoices); never every minute | Each run makes a new knowledge base file; benefit only shows when a similar new document arrives | System tasks |
| Ensure enough space on the install drive (typically C:) if running it more than once a day | Knowledge base files are stored there and old ones are kept while jobs may need them | Infrastructure |
| Classification Online Learning is configured in Transformation Designer **Advanced Online Learning Options** and needs a Classification Group; with separation enabled it becomes Separation & Classification online learning | Prerequisite | Capture |
| Use dynamic classifiers; import training documents and retrain classification at set intervals | Without Dynamic Classifiers, collected docs help only after import and retrain | Capture |
| Extraction Online Learning works only for trainable locators. Recommended: use dynamic knowledge bases, enable **Automatic training after validation**, set each trainable field to **Show in training dialog** and **Monitor for automatic learning**, use only clean documents with all trainable fields, import and retrain regularly | Quality | Capture |
| If the scheduled task runs after the next scan, that new activity does not benefit from documents since the last run | Timing gotcha | Capture |
| Retrain regularly: Dynamic Extraction Knowledge Base is used only when other methods fail, and a growing dynamic KB (and growing dynamic classifiers) slows the project / Transformation Server | Performance | Capture |
| Example import intervals: 1, 2, 3, 4 weeks, 2, 3, 6 months, 1 year; adjust to volume; after one year retrain about every six months | Most training docs arrive early in production | Capture |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 16 Automated export and import of packages (SDK)
| Purpose | API (as written in the guide) | Note |
|---|---|---|
| Export, recommended | PackageService `ExportPackageToBytes()` | Byte array returned from server to caller |
| Export | PackageService `ExportPackageToFile()` | File must be accessible from the server |
| Import, recommended | PackageService `ExportPackageFromBytes()` | Byte array passed from caller to server |
| Import | PackageService `ExportPackageToFile()` | File must be accessible to the server |

**Gotchas:** The guide names the import APIs with "Export" in them (and reuses `ExportPackageToFile()` for import); this looks like a documentation error. Verify the real import method names in the SDK reference before coding.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 17 Monitor TotalAgility operating performance; Ch. 18 Monitor linked servers
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Track TotalAgility Windows Performance Counters with Tungsten Monitor and alert on out-of-range values | Measure key indicators of critical services | Operations |
| For linked servers, use Tungsten Monitor's Distributed Server feature with a remote monitor at each location | Proactive monitoring at every linked location, viewed centrally | Operations |

TotalAgility exposes Windows Performance Counters (see Administrator's Guide "Performance Counter usage"); Tungsten Monitor can track them and alert on out-of-range values.

Steps (Ch. 17): ensure the WMI Performance Adapter service runs on the TotalAgility machine; verify remote WMI from the Monitor server with wbemtest; in Tungsten Monitor Admin Console, File > New Monitor, choose the TotalAgility Wizard, then the Performance component; create tests for: Check KTA Core Worker Worker Tasks Taken, Check KTA Core Worker Threads Active, Check KTA Core Worker Items in Thread Pool, Check KTA Core Worker System Tasks Taken, Check KTA Core Worker Locked Activities, Check KTA Search and Matching Server, Check KTA Export Service; enable the metric with thresholds, assign a schedule and notification, build a dashboard.

Linked servers (Ch. 18): a two-way link between two TotalAgility installations to move documents. Tungsten Monitor's Distributed Server feature runs monitors at each linked location and sends results over encrypted web services (optional SSL) to master servers. Steps: install Tungsten Monitor at each location; create TotalAgility monitors with the wizard; on the remote server Admin Console, File > Distributed Server Configuration, File > New Master Server, define and save; the connection stays disabled until enabled on the master (User Console Administration > Remote Servers, enable, save); verify with Test Connection.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf
