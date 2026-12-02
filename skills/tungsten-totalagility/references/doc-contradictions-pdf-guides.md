# Documentation contradictions and gaps: pdf guides

Tungsten TotalAgility 2026.4. The "Gaps and oddities" notes of the audit lanes, word for word: places where the official pages disagree, are silent or look odd.

## Best Practices Guide

Source set: TungstenTotalAgilityBestPracticesGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf)

- Ch. 16 lists the package import APIs as `ExportPackageFromBytes()` and `ExportPackageToFile()` (the latter also listed for export). Almost certainly a documentation error; check the SDK reference.
- Ch. 8 says to set `EnableSynchronousCalls` to false if the Transformation Server should process non-push activities, while Ch. 3 says false stops a server processing push activities. Both can be true, but the Ch. 8 wording reads as if false is required for normal work; treat with care.
- Ch. 7 process performance: "Use activity triggers and preconditions to pause a job and only use them for very short waits" is ambiguous next to the recommendation to use process events for waiting.
- No naming convention for processes, forms, variables or packages beyond "clear display names" and descriptive capture field names; no version numbering scheme. Not stated in the docs.
- No mention of Git, GitHub or any source control other than Team Foundation Server as an example; TotalAgility has no direct integration with configuration management tools (stated).
- No numeric limits on activities or variables per process, loop counts or timeouts (only that on-premise allows more control over loop counts and activity timeouts). Not stated in the docs.
- No web service-specific guidance beyond the whitelist and exception handling for failed calls; nothing on retries or timeouts per web service.
- Custom code in Azure / multi-tenant is sandboxed and cannot call the TotalAgility SDK; assemblies must be fully merged with no external dependencies.
- Process-design figures (Figure 1, Figure 2, loan application screenshots) are images and are not in the text.
- Ch. 7 Retention policies says the system provides no retention policies by default, while Ch. 13 gives default values for two Reporting retention policies (document retention 3650 days; Unprocessed Incomplete Messages 30 days). The guide does not reconcile the two.
- Ch. 1 recommends dedicated servers for the Transformation Designer and the Reporting Server in the chapter introduction, but the high availability list says the Reporting and Transformation servers.
- Ch. 7 Reuse forms: the sentence behind "the system builds UI at runtime" literally begins "Once you generate a form, the system automatically creates the user interface for you at runtime"; the notes read it as applying when no form is generated, which fits the chapter introduction (data is presented without forms in most cases).
- No text addressed to an AI was found.

## Architecture, DocAI Studio administration, cloud security, specifications, prerequisites

Source set: TungstenTotalAgilityArchitectureGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf); TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf); TungstenTotalAgilityDocAIStudioAdministratorsGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityDocAIStudioAdministratorsGuide_EN.pdf); TungstenTotalAgilityTechnicalSpecifications_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTechnicalSpecifications_EN.pdf); TungstenTotalAgilityPrerequisitesGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityPrerequisitesGuide_EN.pdf)

- No list of which TotalAgility components a cloud tenant can see or configure; the Architecture Guide only notes Azure specifics (thread pools not tenant-configurable, Safe Scripting cannot be turned off, storage-limit monitoring).
- No maximum document/file size, page count or upload limit is stated anywhere in these five guides; supported file formats appear only as AI test-set lists.
- InfoSec Primer gives conflicting upgrade cadences (six weeks after release; dev 30 days before test/prod; dev at +30 days then test/prod 60 days later; 20-30 business days apart) and conflicting backup figures (up to 35 days point-in-time vs every minute with 14 days).
- InfoSec Primer says the region failover goes to the "paired US Central region" even though the listed region pairs are different (US West/East, EU North/West, and so on).
- The primer says GRS copies data "synchronously" within the primary region and asynchronously to the secondary.
- DocAI Accelerators retention: model improvement applies "unless a customer selects" **Enable automatic document type improvement**, which reads as backwards; verify in the setting's help.
- DocAI Studio guide: "You can upgrade from 2026.2 to 2026.3" in the 2026.4 upgrade section looks like a stale line.
- Architecture Guide: Retention Policy System Task description repeats the capture batch timeout text (copy error). Custom thread pool example uses `ImportSystemTask`, `EvaluateJobsTask`, `ProcessStateActionsTask` which differ from the task names listed elsewhere (`IngestSystemTask`, `EvaluateJobTask`, `ProcessStateActionTask`), and the explanation of pool 3 mentions FTP ingestion.
- `MaximumNumberOfActivitiesToLock`: the Architecture Guide prints 16 as the default; the Administrator's Guide 2026.4 (Appendix H, Locked automatic activities counter) prints a factory value of 32. Neither guide explains the difference; check the value in the actual CoreWorker config before tuning.
- Prerequisites Guide mentions Hyper-V on Windows Server 2008 R2 while requiring Windows Server 2022+; duplicate Integration Server VM sentence.
- Responsibility matrix (InfoSec Primer Appendix A) lost its tick marks in conversion, so who owns each item is not readable.
- Primer lists Tungsten Hosted LLM model as `GPT-3-large` for embeddings (name as printed).
- Architecture Guide safe scripting: .NET node / .NET form action said to bypass security for the TotalAgility SDK DLL, while calling SDK APIs from custom code is listed as not allowed; unresolved contradiction.
- Safe scripting allowed/not-allowed lists are written for multi-tenant deployments; for Azure the guide states only that Safe Scripting cannot be turned off.
- DocAI Studio Administrator's Guide never defines DocAI Studio or says how it is enabled, licensed or sized.
- Canada residency for AI: tenants can be hosted in US, Canada, EU or Australia, but OpenAI geography and Tungsten Hosted LLM regions are listed as US, EU, Australia only, and Document Intelligence regions as US, EU, APAC; where a Canadian tenant's AI calls are processed is not stated (the AI services intro says same region as the tenant, including Canada).
- Several verbatim strings (tenant URL patterns, Integration Server Designer URL, install and log paths, Message Connector registry key) are line-wrapped in the converted PDF, so they are cited as fragments.
- No page text addressed an AI agent.

## Features Guide part 1/3

Source set: TungstenTotalAgilityFeaturesGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf)

- LOST IMAGE: Start node event types table - the "BPMN standard notation" column is empty (icons dropped).
- LOST IMAGE: Undo/redo text "using the Undo  or Redo  buttons on the Action bar" - icons dropped.
- LOST IMAGE: several Note/Important boxes lost their label icon (only bullets remain), e.g. Export activity
  limits, Image processing recommendations, Save to Local Drive/Share notes, Script activity notes, Retain
  indefinitely notes, Active Directory notes. Content is kept; the box type (Note vs Important) is unknown.
- LOST IMAGE: AI Knowledge Base activities "indicated by a lock icon ." - icon dropped.
- Figures referenced but absent: decision tree eligibility example, decision table risk example, Loan
  Approval dependents illustration, fixed role (Jake) illustration, Loan Application table placement.
- Activity defaults: "To change the default resource, perform the following steps." is followed by no steps.
- "Dynamic complex" sub-heading under Complex variable is empty; its text appears later as "Dynamic complex
  variable". XML variable and XML expression variable texts are identical.
- C# script sample has typos (`{string}` casts, sp.OutputVariables"[fullname]", `FirstName((Process
  variable)`, firstname vs firstName); VB sample concatenates without a space. Do not copy verbatim.
- Image processing precondition printed as "[SCANNED[ >0" (mismatched brackets); exact syntax unverified.
- Email activity default SMTP port given as 30 (standard SMTP is 25); reported as written.
- Activity trigger example mixes 2012 and 2006 dates and has "27.00.2006".
- Retention: the guide says both that retention is set per process and that the retention policy can be
  configured only at the system level; not reconciled.
- "Crete new job form" typo in Access > Job creation form.
- Add to knowledge base use cases duplicate the delete use cases.
- "Process versus case" says the runtime instantiation of a case is a case fragment, which reads oddly
  against the fragment definition; reported as written.
- Preface: "Business Intelligence (BI) and Analytics, advanced data integration and e-signature" are
  paired "respectively" with four products (Insight, RPA, SignDoc, Communications Manager); the pairing
  does not line up.
- SLA example: activity "starts at 12:00:00 AM" with a 2-hour duration but "expected finish time is
  2:00:00 PM"; times are inconsistent (likely 12:00 PM intended, not confirmed).
- Bar code list shows "Code 32 -" with a trailing dash (text cut or lost symbol).
- Not stated in this part: how to configure Safe Scripting (points to On-Premise Multi-Tenant Installation
  Guide); Chunking settings, Thread pools, Archive finished jobs (referenced, not in this part).
- No text addressed to an AI was found.

## Features Guide part 2/3

Source set: TungstenTotalAgilityFeaturesGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf)

- LOST IMAGE: 2026.4/print/parts/TungstenTotalAgilityFeaturesGuide_EN.part02.txt, Note/Tip/Caution icons are dropped throughout, leaving a blank line where the box label stood (for example before the "10-20 actions" tip, the form events Loaded/Before render note, the Capture form regeneration note, Retention policy notes). The text of the boxes is present; only their type (Note vs Caution) is lost.
- LOST IMAGE: same file, Case health control says the state appears "as shown in the image below"; the image is missing. Checklist items worked example refers to an "example map" image; Work types refers to an image of the work queue; both missing.
- LOST IMAGE: same file, TotalAgility Studio "Enabled for use" Add/Edit/Delete a workflow steps say "select  on the header bar" with the icon missing; steps written without the icon.
- Security and skill levels: 1 is highest, yet the guide says resources with a level "equal to or greater than" the activity's level can perform it; it does not say whether this is numeric or by rank.
- SLA statuses: the guide says Green, Amber and Red are active by default "with the option to include Red, Black, and Purple"; Red appears twice, likely a doc error.
- ASCII regex table lists § as `\xxA7` (double x), likely a typo for `\xA7`; not copied as a name.
- Password format second example regex ends without `$` and its "valid" example pASS1234 has no special character, so it contradicts the rule; not copied.
- Several server variable names are split across lines in the PDF table (AD_EMAIL_ADMINISTRATOR, AD_EMAIL_CONTENT_CRITICAL, AD_EMAIL_CONTENT_ERRORS, AD_EMAIL_SUBJECT_CRITICAL, AD_EMAIL_SUBJECT_ERRORS, AD_USE_SECURED_CONNECTION, USE_DESIGNTIME_RESOURCES); reassembled and written without code formatting.
- Work queue maximum rows: the Process card says Work queue retrieval default 50, maximum 5000; the General card says Max number of activities to return default 50 and cannot exceed 200 (and up to 32,767 via a support SQL script). The two statements conflict or refer to different settings; not resolved in the guide.
- "Set Tungsten VRS Elite profile from scan profile name" and "Set Kofax VRS elite profile from scan profile name" both appear, describing the same setting (old and new brand name).
- Minification type note says "the firm is then accessed", a typo for form.
- Active Directory Synchronization points to "System processes", which is not in this part.
- Federated security is described only conceptually; no configuration steps, protocols or logon methods are stated in this part.
- Mobile capture row of the advanced-controls events table is scrambled in the PDF text (events Image captured, Image processed, Image uploaded; actions ShowRejectAndAcceptButtons, ShowDoneButton, All, interleaved); which action belongs to which event is unclear.
- Hotkey table oddities as printed: Previous Page "CTRL, SHIFT+B" (comma instead of "then"), Rotate Displayed Image Left "Ctrl then G" (lower case), Scan One Sheet CTRL then S vs Swap front and back sides CTRL then CTRL+S.
- No text addressed to an AI was found in this part, apart from the guide's own System security prompt example.

## Features Guide part 3/3

Source set: TungstenTotalAgilityFeaturesGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf)

- LOST IMAGE: 2026.4/print/parts/TungstenTotalAgilityFeaturesGuide_EN.part03.txt, OAuth servers says "The following image depicts the typical OAuth authorization grant flow"; the image is missing. Note/Tip icons before the Miscellaneous files list and other boxes are dropped (text present).
- KB Prompts: the defining paragraph is printed twice.
- Import settings: "For more information about supported input file formats and output file formats." is an incomplete sentence with no target.
- Generative AI intro says integration with "any custom LLM, and AI Agent"; what an AI Agent provider is is not explained here.
- The out-of-the-box TotalAgility MCP server is mentioned, but its tools and configuration are Not stated in the docs.
- GitHub integration setup (authentication, repository layout), the GitHub file manager's operations, and test plan/script mechanics are only named, not described.
- MCP consent wording differs between parts: part 3 says approve "once, for the session, or always"; part 2 (MCP tool approvals) says a single request for the current session, or permanently.
- Package "Items that can be included" list omits processes, forms and business rules although the overview names processes and forms; the guide's list appears incomplete.
- No text addressed to an AI was found.

## Administrator's Guide

Source set: TungstenTotalAgilityAdministratorsGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf)

- The whole guide is one corpus path, so every topic cites the same file; chapter titles in headings are the only locator.
- Licensing: the guide has no chapter on licence types, licence consumption, or volume/concurrent limits. Only the License Server logging switch (win.ini [KDB] section) and a note that third-party licences are not included in the Message Connector licence.
- Retention/archiving: no job or case retention policy, purge, or Job Clear Down description. Only: Reporting DB growth threshold SQL Agent job, Message Connector storage self-cleaning, import-message archive folders, and an Archive Jobs Worker that runs on a configurable schedule (schedule location not given).
- Moving configuration between environments, backup and restore: not covered. Upgrade notes are limited to import archive defaults when upgrading from 7.11.0 or higher.
- Background services named: Transformation Server, Core Worker, Export Service/Export Worker, Streaming Service, Reporting service (TAService and AzureETL configs), Message Connector, Document Converter, License Server, Web Capture Service. Export and Streaming services are named only for logging; their purpose is not described.
- Cloud (Azure): Document Converter utility defaults cannot be changed and only KFXConverter converts (no MS Office, Open Office, Total HTML Converter). Nothing else in the guide is marked as cloud-specific; most settings described are server-file edits that a hosted tenant user cannot make.
- Contradictions: Adobe Experience Manager minimum version 6.3 (Chapter 5) vs ES3 (Chapter 6). Service name typo `TungstenTransformationServerSerive` in the TS command table. MC storage folder named Processed > Failed in the table but Processed > Failures in the procedures. The MC-to-TotalAgility SSL procedure includes an unrelated step enabling XFA flattening. AD referral variable appears as both `sAD_CHASE_REFERRAL` and `AD_CHASE_REFERRAL`. Reporting log text says the default path is "ReportingLogTxt" (that is the listener name). Outbound Processed folder description duplicates the Active one.
- `MaximumNumberOfActivitiesToLock`: this guide (Appendix H) prints a factory value of 32; the Architecture Guide 2026.4 (Core Worker Service, Configuration example) prints 16 as the default. Neither guide explains the difference; check the value in the actual CoreWorker config before tuning.
- The guide recommends Internet Explorer for MC configuration UIs, which looks outdated.
- No text addressed to an AI was found.

## Integration Server Installation Guide

Source set: TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf)

- Not stated in the docs: how processes or nodes are designed to run on the IS (the setting name for "execute on Integration Server", which activity types qualify), how the IS and the cloud tenant communicate (direction, ports, polling, queueing), throughput limits, high availability, or what happens when the IS is offline. Chapter 1 only says LOB connector nodes can be set to execute on the Azure tenant or the IS. Linked servers (**Integrations** > **Linked servers**) appear only in Troubleshooting; their relation to the IS is not explained.
- Not stated: how the System Session ID used by the IS is rotated or what happens if it changes.
- Silent install table names the tenant URL parameter `TenantId`, but step 3 edits `<TenantServiceURL>`; the exact XML element is ambiguous.
- Docker run step 4a is labelled "without windows authentication" but its example sentence says "using Windows authentication with the credentials specified in the win.json file"; the command itself has no credentialspec. Example container name mismatch (ispdemo3 vs isdemo3). The docker info sample output shows Windows Server 2016 although Windows Server 2022 or higher is required. Step 1 of "Install Docker on the Windows server" says "type the relevant command" but gives no command.
- Encryption section heading says `TotalAgility.Encryption.exe` but the tool is `TotalAgility.EncryptConfig.exe`. Export Worker config file name varies: `Agility.Server.Core.ExportService.exe.config`, `Agility.Server.Core.ExportService.exe` (DPAPI step, missing .config) and `Agility.Server.Export.WorkerService.exe.config` (RSA/decrypt steps). Decrypt example uses DPAPIProtection only.
- AutoUpgrader naming varies (TotalAgility.AutoUpgrader.exe vs TotalAgility.AutoUpgrade.exe). The 2026.1-to-2026.4 AutoUpgrader example says the transferred file is TungstenTotalAgility-2026.1.0_IS.zip.
- App pool named "TotalAgility AppPool" in Troubleshooting but `TotalAgilityAppPool` in the Docker command table.
- Silent uninstall summary log is named TungstenTotalAgilitySilentInInstallLog.txt (likely typo). Silent upgrade error log is said to be on the desktop, whereas install error logs go to \\ProgramData\Tungsten\InstallationLogs.
- Anti-CSRF sample XML is malformed (mixed curly quotes, missing "/>" on TargetPortNo); step 2 "from the following directory (default):" has no path.
- Dynamics CRM chapter does not say where its installer is launched (starts at "Select Next"); the TCM chapter does not name the Web.config key.
- Wizard Credentials step says the user "must be an existing Integration Server user" (meaning unclear: Windows account vs TotalAgility user).
- LOST IMAGE: Preface (Help icon in "click the Help icon  in the application", twice); Note/Important icons before many notes throughout; Chapter 7 step 7 "For .NET Assembly Name, select  and browse" (browse button icon); Chapter 3 build notes start with an empty icon line.
- Preface documentation tables are generic to the whole product set and repeat across guides.
- No text addressing an AI was found.

## Reporting tables, reporting views and analytics tables part 1/2

Source set: TungstenTotalAgilityReportingTables_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingTables_EN.pdf); TungstenTotalAgilityReportingViews_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityReportingViews_EN.pdf)

- LOST IMAGE: 2026.4/print/TungstenTotalAgilityReportingTables_EN.txt: every column table has an empty "Icon" column (likely primary key / foreign key icons) and a note icon; which columns are keys cannot be read from the icons.
- LOST IMAGE: 2026.4/print/TungstenTotalAgilityReportingViews_EN.txt: the primary-key columns of each view are marked by underlining, which the text conversion lost; no view's primary key can be stated.
- Names rebuilt from a line-wrapped PDF, verify in the database (written in plain text above, never spelled whole in the source): last_proc_station_key, last_proc_user_key, last_proc_mod_key, initial_doc_class_key, is_processing_completed, is_attended_sess, field_confidence_perc, ta_classification_group_key, mods (`v_op_prod_by_batch_summary`). Confirmed because the source spells them whole elsewhere: `path_closest_subfolder`, `chars_recognized_num`.
- Column names in the tables guide are broken across lines or contain stray spaces in the PDF text (for example "create_date _key", "last_proc_statio / n_key"); exact spelling of those columns should be checked against the database.
- `field_recog_status_dim`: the note below the status table says values 1 to 4 all mean "extracted confidently and not changed", which contradicts the per-value descriptions.
- `time_dim` example says 12:35:15 gives 12003515; by the stated formula it would be 123515 (the views guide gives a 235959 maximum).
- `object_audit_fact.event_data_key` is typed uniqueidentifier, while `event_data_dim.event_data_key` is bigint. The event table refers to `[object_audit_fact].[comment]`, the column list calls it `comments`.
- `batch_sess_snapshot_fact` says its classification group key references "ta_classification_groups"; the documented table is `ta_classif_group_dim`.
- `batch_dim` export date is described as set "when the Export module closes batch with status Deleted" (likely a copy error).
- Event 20026 (document deleted by retention) and 10019 (redact page) appear in event lists but not in `object_action_dim`; the views guide labels 10012, 10013 and 20001 as TFS events while the tables guide says those codes are not used (10014 is labelled "Page annotate (TFS)" in the views guide but is an in-use code, page annotate, in the tables guide).
- The tables guide preface lists `doc_export_fact`, `tmp_delete_doc_dim`, `retention_stamp`, `etl_job_details` and staging tables without describing them.
- Views guide: `v_recog_acc_by_batch` describes `field_rejected_incorr_perc` as "valid and incorrect" (copy error). Several views say their date keys match `export_date_time` / `export_date_key`, a column they do not list.
- Sample queries are inconsistent with the view column lists: recognition timing and accuracy samples read `export_date_time`, `group_value_key` and `field_key`, which the listed view columns do not include; the extraction accuracy samples have trailing commas before `as` and `FROM`, and several month samples lack a closing parenthesis, so they will not run as printed.
- How long field detail data is retained is not stated in the docs.
- Reporting/analytics are on-premise only; nothing in these guides covers reporting data access for cloud (Azure) tenants.

## Reporting tables, reporting views and analytics tables part 2/2

Source set: TungstenTotalAgilityTables_EN.pdf (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf)

- LOST IMAGE: 2026.4/print/TungstenTotalAgilityTables_EN.txt: chapter 2 "Database schema diagram" is only a heading and one sentence; the diagram (which would show how the tables relate) did not survive. Key-column markers in the column tables (indented rows such as `JOB_ID`, `NODE_ID`) are probably lost key icons; primary keys above are inferred from those indents and descriptions, not stated in words.
- Names rebuilt from a line-wrapped PDF, verify in the database (written in plain text above; none is spelled whole anywhere in the source): ALLOCATION_ALGORITHM, ARCHIVE_FINISHED_JOBS (`BUSINESS_PROCESS`), ARCHIVE_FINISHED_JOB (`JOB`, printed singular), IS_CAPTURE_PROCESS, STRAIGHT_THROUGH, DESIGN_TIME_SETTINGS, FOLDER_STRUCTURE, ACTION_WHEN_CASE_COMPLETES, WORK_QUEUE_DEFINITION_ID, LAST_MODIFIED_DATE.
- `Work_QUEUE_DEFINITION_FIELD.FIELD_SCOPE` and `UPDATE_ID` descriptions conflict: FIELD_SCOPE says 0 = one value shared by the case definition and its fragments, 1 = each fragment has its own value; UPDATE_ID says scope 0 = process/case fragment scope (holds the fragment job ID) and scope 1 = case scope (holds the case job ID). The two read as opposites; confirm before relying on either.
- Many column names are broken across lines in the PDF text (for example "PARENT_CATEGO / RY_ID", "EMBEDDED_PRO / CESS_COUNT", "SLA_STATUS / 2_DATE"); they are written in plain text where the exact spelling could not be verified.
- Table name casing is inconsistent: `Work_QUEUE_DEFINITION` in headings, WORK_QUEUE_DEFINITION_FIELD in descriptions, and the field-position description points to a LIVE_WORKQUEUE_DEFINITION table; the real names should be checked in the database.
- The chapter 1 table list omits `AW_LOGGEDON_USER`, `AUDIT_LOG`, `FINISHED_JOB_META_DATA` and the three work type tables, which are nevertheless described.
- `AUDIT_LOG` is described as "all day log on details of each user" but has general audit columns; the `AUDIT_TYPE` lookup table and the `MACHINE_NAMES` table are referenced but not described.
- Data type oddities: `CATEGORY.DESCRIPTION` NChar(200) with max length 120; the category last-modified date Datetime with length 2; associated case process ID Binary with length 2; CNJ_FORM_ID has no type; `FINISHED_JOB` exception code length 14 vs 1414 on `JOB`; `RESET_TOKEN` length 2.
- `FINISHED_JOB.HOLD_TIME` says "It is NULL if there is only one site", a sentence that belongs to `LANGUAGE` (as on `JOB`).
- `JOB` SLA_STATUS4/5 descriptions compare the finish date/time (copied from the finished-job text) while the live activity table compares the current date/time.
- `BUSINESS_PROCESS` store-variable-history column description is garbled ("Indicates if all the changes should be to process variables").
- Typo in source: "Add Dcoument Type = 130" (written as Add Document Type above).
- The SLA header on `LIVE_ACTIVITY` lists a Purple status with no matching column.
- Nothing in this guide covers cloud (Azure) tenants; database access there is stated as not available.
