# Documentation contradictions and gaps: studio workspace clients tutorials (part 1)

Tungsten TotalAgility 2026.4. The "Gaps and oddities" notes of the audit lanes, word for word: places where the official pages disagree, are silent or look odd.

## TotalAgility Studio help part 1/3

Source set: 2026.4/TotalAgilityStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/)

- The introduction lists a **Settings** application (PDF profiles), but the Home page card table on the launch page does not include it.
- The Copilot page names "gpt-4-vision-preview" as the only supported vision model and gpt-3.5-turbo as an example model; these look dated, and current model support is Not stated in the docs.
- The launch page says the Tungsten Copilot card sends information "to OpenAI" although Azure OpenAI, Custom LLM and AI Agent provider types also exist.
- Document type name length: the user-defined page gives no limit; the predefined page says up to 50 characters. Solution names are limited to 40 characters.
- The Field validation rules page intro mentions "field and AI table column validators" but the inline multi-field page says table fields cannot be inputs; whether SF field validation rules can target AI table columns is not spelled out.
- The predefined business rule pages give names and examples only; rule parameters (pad character and length, age limits, substring values) are Not stated in the docs. `Format MaskPhone` example output "**7890" and `Format MaskCreditCard` output "3456" look inconsistent with their descriptions.
- Inline formatter/validator expression syntax: the pages point to Microsoft .NET formatting-types documentation and the Advanced Studio rule editor; the list of available functions (e.g. `IsNumericString`, `FormatDate`, `CountryCode`) is Not stated in these pages.
- Inline formatter page says one field can have only one formatter, while the conditional formatter page says one simple formatter "but multiple conditional formatters" (these are rules inside one conditional formatter).
- Training document counts conflict: sample documents and upload pages recommend 2 to 5 per type, while content classification says it requires 10 to 20 (layout classification 2 to 5).
- Technical field names: the page says lowercase is converted to uppercase, yet its own example gives "Account_Number" (mixed case).
- Fuzzy lookup source location: the fuzzy lookups concept page says Settings > Fuzzy Lookup Sources; the procedure and lookup pages say Settings > Processing > Fuzzy Lookup Sources.
- Inline formatter field-deletion text is truncated ("without breaking the f.").
- Content classification **Classify all pages at once** text says "merge the test of all pages" (typo for text).
- Classification accuracy calculation needs test documents "marked for classification accuracy testing", but no page in this lane says how to mark them (extraction accuracy uses **Use for extraction accuracy**).
- Calculate document type accuracy says "horizontal tabs"; the results page says "vertical tabs".
- Generative AI classification default provider is Tungsten; Standard tier supports Copilot for extraction and Generative AI activity with the Tungsten AI provider only.
- How TotalAgility Studio differs from Advanced Studio in capability terms is Not stated in the docs beyond audience and license-tier limits (Standard tier restrictions on activities, variables and SLA).
- No page in this lane contained text addressed to an AI agent.
- Close behaviour conflicts across pages: the ribbon page says Close prompts you to save unsaved changes, while the Close your solution page (studio-2) says all unsaved changes are lost.

## TotalAgility Studio help part 2/3

Source set: 2026.4/TotalAgilityStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/)

- Document conversion step default for its Yes/No toggle and the PDF Generation **Enable** default are not stated in the docs.
- Rescan page: the **Verification** checkbox is said to be available only when the Validation step is enabled; the Verification page "Add an additional validation step" row and "green check next to Validation" wording look copied from Validation.
- Delete retention: DocAI Studio **Delete after X days** max 180; Workflow Delete documents **Delete after** max 60 days. Not reconciled in the docs.
- Default "who can use": DocAI = Everyone; Workflow = only the creator.
- True/False Condition page describes "set the true path" twice; the false path procedure is implied, not stated.
- Workflow and RPA list pages both describe **New** as creating "a new RPA workflow" (Workflow page copy slip). Classification logon page refers to the "Business Data application".
- Skins create page contains two contradictory sentences about where .NET configuration is not accessible.
- Generative AI Workflow-from-image names "gpt-4-vision-preview" as the supported model; this may be stale.
- Workflow Save version is stated as 0.01 on create pages and 0.1 on the designer page.
- Save to Local Drive/Share activity: default for **On filename collision** is not stated (the DocAI export step says Overwrite).
- REST API import/export: the endpoint paths, payloads and authentication are shown only in the product UI tabs; not stated in the docs.
- Import a solution (whole solution) and Configure the Generative AI provider are referenced but are not in this lane.
- No page in this lane addressed an AI or contained instructions to an agent.
- Close behaviour conflicts across pages: the Close page says unsaved changes are lost, while the DocAI ribbon page (studio-1) says Close prompts you to save them.

## TotalAgility Studio help part 3/3

Source set: 2026.4/TotalAgilityStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/)

- Not stated in the docs: how Classification and Extraction activities in AI Agent pick their classification/extraction model or group, and what they output.
- Not stated in the docs: the JSON schema expected by **Dynamic configuration (JSON)** or the fields of the **AIDynamicConfig** data model.
- Not stated in my pages: the RPA app's start page and logon URL, and how RPA servers/robots are registered (these pages assume a configured RPA server).
- AI Agent publish result contradicts itself between t_aiagentcreateworkflow.md (version 1, form 'QAIagent1.form', listed under TotalAgility Studio > Enabled for use) and t_aiagentpublishsolution.md (version 1.0.0, 'QAIagent1CNJ.form', listed under System settings > Apps). Save version is 0.01 on one page and 0.1 on the designer page.
- True/False Condition pages (RPA and AI Agent) say "set the true path" twice; the second step is presumably the false path.
- t_rpasubprocess.md has stray duplicated steps (an E-Mail step and the Base process step twice). t_rpadocconversion.md opens with the PDF generation description. t_aiagentrpanode.md says a Start node and an RPA node are added by default, which contradicts the AI Agent configure page (Start node only).
- Several RPA pages (collaboration notes) mention "the process associated with the AI Agent": copied text between the two apps.
- The AI Agent details page calls the tab both Agent details and Workflow details tab. The Sub Process and Custom service pages give the Type default as Manual Task while others say Task.
- Generative AI Provider table lists "Tungsten process" as the provider type label (likely a formatting artefact for Tungsten).
- The AI Agent configure page lists no Task or Condition node, yet AI Agent pages use Type = Task for Go To targets, give (Default: Task) on the Type list, add End nodes from manual activities, and t_aiagentcondition.md documents a Condition node.
- Generative AI pages (both apps) mention form control, form variable or global variable for inputs and "searching the knowledge base" for the seed: text apparently carried over from form documentation; do not assume form controls can be mapped in a workflow activity.
- No page in this lane contains text addressed to an AI.

## Workspace help

Source set: 2026.4/Workspace help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/)

Missing icons or tick marks that make a step or table ambiguous (repair from the original page):
- c_gettingfamiliarwiththetotalagilityworkspaceinterface.md: header table Icon column empty; last row has no icon and no Name (profile / log out menu), so the control cannot be identified.
- c_commonlyusedbuttonsandicons.md: icon names repaired from the icon copy; many icons are still not named in the help. Activity SLA rows **Red**, **Amber**, **Black**, **Purple** have no Action text even in the icon copy (their images carry only the alternative text "Red status" and so on), so what each colour means is not in the help.
- t_sendingannotetoanotheruser.md: "the icon changes to ," and "displaying  read or  unread notes": read/unread icons missing.
- t_updatingtheuserprofile.md: step 1 "select , then Profile" (user menu icon) and step 4.2 "Select to open the Work Allocation Rules dialog box" (button missing).
- t_hidequerypane.md: "select  on the queries panel" to hide the panel: icon missing, no name.
- t_workqueuequery.md: "select n Add": stray character where the Add icon stood.
- t_viewingthejobdetailsofanactivity.md: step 3 "Select  to return to the work queue": back control missing.
- c_managejoblistquery.md: "Select  to clear the text" in the job/case search box: icon missing.
- t_viewingthepropertiesofajobandcasejob.md: Document Set rule status table Icon column empty (Passed / Not Run / Failed); names survive so only the visual mapping is lost.
- t_creatingagroup.md: Work Allocation Rule row "Select to open the Work Allocation Rule dialog box": button missing.
- t_quickapps.md, t_quickrpa.md, t_quickAIagent.md: card options table says "Select  to ..." for view dashboard, open Create new job form and add note; which card icon does what is lost.
- t_capturesolutions.md: step 3 "select  to open the Scan create new job form": icon missing.
- t_quickrpa.md: dashboard images carry wrong alt text "(image: Active)".

Contradictions and errors:
- t_job_querymaintain.md: Cancel "return to the Work Queue page" on the Jobs page (copy from work queue page).
- t_mgmtconsoleprofileadd.md: **Archive delete retry interval (seconds)** description repeats the auto activities pool name description; real meaning not stated.
- c_managementconsole.md says Management Console is on-premise only (not on-premise multi-tenant, not Azure), but t_mgmtconsoleprofileadd.md lists settings "available only for a TotalAgility on-premise multi-tenant environment".
- Management Console pages say "On the Workspace menu, select Management Console", but the documented menus are To Do, Jobs, Resources, Administration, Apps; the actual menu location is not stated.
- t_viewingthewqsummary.md gives activity priority 1-100; t_workqueuequery.md and t_prioritizingworkusingworkallocationrules.md give activity priority 1-10 and job priority 1-100.
- c_querypanel.md / c_managejoblistquery.md say Personal queries are created in Advanced Studio; t_workqueuequery.md and t_creatingajoblistquery.md create them in Workspace.
- t_viewingtheperformanceofaprocess.md: "statistics display data only for jobs against which exceptions are raised" looks wrong or unclear for a general performance view; "Up to This Version" described as versions earlier than current (inclusive or not is unclear).
- t_viewingthepropertiesofajobandcasejob.md Associated jobs step 1 contains a stray sentence about unlocking documents.
- t_suspendingajob.md links "Manage columns in a JobList query" while the page title is "Manage columns in a job query".
- Lane scope: lane guidance expects chat and Copilot in the Workspace; the assigned pages contain no Workspace chat or Copilot topic beyond the AI Agent app (Generative AI chat control) and the profile's MCP Tool Permissions.

Not stated in the docs (builder needs):
- Which permissions / ACLs grant each Administration menu item (only audit log names Server ACL permissions; Remove Finished Jobs names DB owner/sysadmin for the service account).
- How users approve MCP tools in the first place (only revocation on the Profile page is described).
- Parameters, return values and authentication for `PerformAutoWorkAllocation()` on ActivityService.
- How to define or deploy the MonitorWorkload form URL; how `WORKQUEUE_FILTER` is populated.
- No text in any page addressed an AI agent.
Sources: 2026.4/Workspace/TotalAgility_workspace_help/c_commonlyusedbuttonsandicons.md

## API (SDK): concepts, examples, enumerations

Source set: 2026.4/SDK_Documentation help

- Logon methods: this lane shows only Windows authentication (`LogOnWithWindowsAuthentication2`), `LogOn2` with a user id and no password, `GetSession`, and JSON `LogOnWithPassword2`. Federated/SSO, OAuth, API keys and cloud-tenant logon are not described in these pages (sdk-index lists federated sign-in methods on UserService, outside this lane).
- Simple process map page says `GetSession` is a ResourceService method; the method index lists it on UserService.
- index.md says the custom-assembly-calls-SDK pattern is unsupported on OPMT and Azure, yet the custom dll page presents exactly that pattern for package import/export with no deployment warning.
- Reader's observation (not stated in the docs): the custom dll import sample reads the file into the array returned by `memstream.ToArray()` and passes a second `memstream.ToArray()` to ImportPackage3, so the file bytes may not reach the call as written.
- FormTypeIdentity: ids are 30 hex characters, and Capture Folder Scan and Capture Validation Activity share the id E7932EBE2594482913DF8829E486EE. Likely documentation errors.
- AuditEntryType lists 125 HoldJob out of numeric order.
- Skill Level examples conflict with "1 is highest": SkillLevelMax 7 yields 7-10 while SkillLevelMin 5 yields 1-5; the naming reads inverted. Verify behaviour before relying on it.
- vcperiodtype page is titled "Resource Type" though it describes time periods; its real enum name is not stated.
- JSON page heading says GetWorkqueue2 but the URL uses GetWorkQueue2; CompleteActivity struct omits sessionId in the template but sets it afterwards.
- The JSON samples load jQuery 1.7.1 from code.jquery.com over http and use `async: "false"` as a string; treat as illustrative only.
- Sample App targets .NET Framework 4.5.1 and Capture SDK samples Visual Studio 2013: dated.
- pages.md ("Related Pages") is an empty list page; identity.md has an empty Remarks section.
- No difference between streaming and normal services is explained beyond the Azure URL rule; which methods are on the streaming services is not stated in these pages.
- No text addressed to an AI agent was found in the lane.

## Capture client activities part 1/2

Source set: 2026.4/CaptureClient/ScanActivity help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/); 2026.4/CaptureClient/ScanCreateNewJobForm help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/); 2026.4/CaptureClient/DocumentReviewActivity help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/); 2026.4/CaptureClient/ValidationActivity help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/)

- LOST IMAGE: the table toolbar icons (c_workingwithdataintables.md in Scan, Scan create new job; ValidationActivity c_tabletoolbar.md), the Hide and Show button icons on c_scanclientcurrenterrorpanel.md (Scan, Scan create new job), and the session Delete button icon in t_scanningdocuments.md (Scan, Scan create new job).
- Toolbar pages (ScanActivity c_scanactivitytoolbar.md, ScanCreateNewJobForm c_scanclienttoolbar.md, DocumentReviewActivity c_toolbar.md, ValidationActivity c_toolbar.md): Button column repaired from the icon copy (see toolbar topic). Still missing: many icons are not named in the help (Scan One Document, Scan All Documents, Display Annotations, Pan Image, the fit buttons, Force Valid, Download Selected, Swap, Customize Layout, Collapse/Expand, Undock, Settings and others), and the source-image marker on ValidationActivity c_toolbar.md is an icon not named in the help. On the Scan activity page the view-rotation icon names sit one row below where the other pages put them.
- Shortcut tables contradict the toolbar tables for the same command in every activity: Next/Previous Document (CTRL, P / CTRL, SHIFT+P on toolbars vs CTRL+SHIFT+PAGE DOWN / PAGE UP on shortcut pages), Next/Previous Page (CTRL, B / CTRL, SHIFT+B vs CTRL+SHIFT+END / HOME), Merge (CTRL, SHIFT+M vs CTRL+SHIFT+M), Split (CTRL, D vs CTRL+D), view rotation (CTRL, SHIFT+arrow vs SHIFT+arrow). Which is right is not stated; administrators can also remap keys.
- Move Document to the Beginning and Move Page to the Beginning share ALT+SHIFT+HOME (and End shares ALT+SHIFT+END); presumably context-dependent, not stated.
- Scan create new job toolbar says View or Change Scan Settings, Scan One Document and Scan All Documents have no shortcut, while its shortcut page lists CTRL, SHIFT+E, CTRL, S and CTRL, O, plus Complete Activity / Complete and Take Next keys although the form's toolbar has Create Job instead.
- Document Review toolbar gives CTRL, SHIFT+T to both Confirm Change Document Type and Settings; Validation toolbar gives Settings CTRL, SHIFT+S. Document Review Restore Problem printed "CTRL. SHIFT+W".
- Validation toolbar: Lasso Zoom "CTRL, L  CTRL, B", Rotate view 180 degrees "SHIFT+UP ARROW", Complete and Take Next "CNTRL, Y"; shortcut page merges Complete Activity and Complete and Take Next Activity on one CTRL, C row.
- Import Files (CTRL, CTRL+O) and Swap Front and Back Sides (CTRL, CTRL+S) notation is unusual and unexplained.
- Scan activity t_scanningdocuments.md tells the operator to open the Scan Create New Job form, and import/scan procedures name buttons Scan One Sheet / Scan All Sheets, which do not match the toolbar labels (Scan One Document / Scan All Documents). Import procedures name the tab "Scan Settings tab" while the window tab is Scanner Settings.
- Permanent redaction page says redaction "only works via the Web Capture Control" and describes a custom activity making redactions permanent, while the toolbar pages offer Apply Permanent Redactions saving on the server directly; relationship not stated.
- Image Viewer page in the Scan create new job help says ALT+click scroll to table rows is not supported in Scan create new job, Document review and Verification (so it applies to Scan and Validation only).
- Not stated in the docs (these pages): where the Expand folders by default option, dynamic name templates, predefined rejection reasons, InPlace Editor, Web Capture Service compatibility mode and custom shortcut keys are set beyond "Advanced Studio" / "System settings" / "when you design the form"; which "related configuration options" decide queue vs next activity after auto-complete.
- Web Capture Service backward-compatibility example names the 2025.2 service and servers 8.1, 8.0 and 7.11 (an older example; no 2026.4 figures given).
- Document Review c_batchediting.md omits the sentence listing the PDF restrictions (no page delete, split, merge) that the Scan and Scan create new job copies contain.
- No page in this lane addresses an AI or contains instructions to the reader.

## Capture client activities part 2/2

Source set: 2026.4/CaptureClient/ValidationActivity help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/); 2026.4/CaptureClient/VerificationActivity help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/); 2026.4/WebCaptureControl help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/WebCaptureControl/)

- LOST IMAGE: the Hide and Show button icons on VerificationActivity c_currenterrorpanel.md, and the table toolbar icons on ValidationActivity c_workingwithdataintables.md.
- VerificationActivity c_toolbar.md and WebCaptureControl c_webcapturecontrol.md: icon columns repaired from the icon copy. Still missing: several icons are not named in the help (Verification: Reject Page, Draw Permanent Redaction, Set Field to Not Verified, Settings and others; Web Capture: Scan, Full Size, Fit To Width, Undock, Download). Oddities as printed: on the Verification page the icon names from Reject Page to Draw Permanent Redaction look shifted one row; on the Web Capture page Add Sticky Note carries file_import, the same icon name as File Import.
- Verification shortcut page reverses Next Document (CTRL+SHIFT+PAGE UP) and Previous Document (CTRL+SHIFT+PAGE DOWN) relative to all other activities; toolbar pages everywhere give CTRL, P / CTRL, SHIFT+P instead.
- Verification toolbar "Complete and Take Next activity" printed `CNTRL, Y`; shortcut page puts Complete Activity and Complete and Take Next Activity on one CTRL, C row.
- Online learning control named three ways: Mark for Online Learning (procedure), Mark for Specific Training (toolbar), Online Learning (shortcut page and c_onlinelearning.md, "If the Online Learning button is visible").
- Validating documents: the administrator can let documents with invalid fields be completed, but the setting name and location are not stated. Same for the automatic online learning settings on the document group (only the field property name Monitor for Automatic Online Learning is given).
- Web Capture control: which Advanced Studio settings show or hide each toolbar button, and how to set the document ID or custom source, are not stated on this page. The page says the control "does not let you replace the document", while lane capclient-1's Replace page option exists in capture forms.
- Verification Navigator panel page is shorter than the other activities' copies (no drag-and-drop, context menu or upload-status sections); whether those features exist in Verification is not stated.
- No page in this lane addresses an AI or contains instructions to the reader.

## Tutorials part 1/2

Source set: 2026.4/TutorialQuickWorkflow help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/); 2026.4/TutorialCaseManagement help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaseManagement/); 2026.4/TutorialDataObjects help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialDataObjects/); 2026.4/TutorialCaptureStarterPack help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaptureStarterPack/); 2026.4/TutorialOnlineLearning help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/); 2026.4/TutorialFederatedSecurity help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/)

- LOST IMAGE: 2026.4/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_definedata.md (add-option icon).
- LOST IMAGE: 2026.4/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_conditions_determineproduct.md (add activity / add condition icons).
- LOST IMAGE: 2026.4/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_conditions_determineaction.md (add activity / add condition icons).
- LOST IMAGE: 2026.4/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_configurereviewtasks.md (remove-group icon).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_initialsetup_workqueue.md (column order arrows).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_initialsetup_completionprocess.md (order arrow).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_initialsetup_keybusinessmetric.md (add field icon).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_case_sla.md (add SLA row icon).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_case_triggers.md (add trigger icon).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_case_milestones.md (add trigger / alert icons).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_case_configactivities.md (add expression and add business event icons).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_fragone_configactivity_updateissue.md (add expression icon).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_fragtwo_configactivity_updateissue.md (add expression icon).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_fragone_configactivity_environmentagencyneeded.md (entire decision configuration is an image).
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_skins.md ("resource to ." and garbled "Hours to A Team12").
- LOST IMAGE: 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_workwiththesecondIncidentCase.md (terminate icon).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_createaformaction.md (Response add icon).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_createactiontodisplaydata.md (Get Fields mapping table).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_addandconfigact.md (Loop activity settings; Response and expression add icons).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_updateform.md (rule input/output mapping).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_updatebusinessrule.md (Create new job initialization mapping).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_designaprocess.md (document template placeholder mapping).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_addactivitytocreateuser.md (Response add icon).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_addactivitytoupdateuser.md (Response add icon).
- LOST IMAGE: 2026.4/TutorialDataObjects/TotalAgility_Tutorial_DataObjects/t_testyoursolutiion.md (step 11 search icon ("paste the JobID and select .")).
- LOST IMAGE: 2026.4/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_configMFPset.md (download icon).
- LOST IMAGE: 2026.4/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_configKICconnset.md (add import source icon).
- LOST IMAGE: 2026.4/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_configKECset.md (sequence arrows).
- LOST IMAGE: 2026.4/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_exceptionhandling.md (branching rules dialog).
- LOST IMAGE: 2026.4/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_projsetforonlinelearn.md (document type and field level settings).
- LOST IMAGE: 2026.4/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_createprojclassify.md (names of the five document types).
- LOST IMAGE: 2026.4/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_trainingsetsandknowbase.md (execution order diagram).
- LOST IMAGE: 2026.4/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_createprocessclassify.md (process map).
- LOST IMAGE: 2026.4/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_createprocessextract.md (process map).
- Workflow tutorial: Status drop-down options are Approved / Rejected / More Info Requested but the Determine Action condition tests "Accepted" (t_definedata.md vs t_conditions_determineaction.md). t_definedata.md says six String variables, but ID is Numeric.
- Case Management: process event named IssuesAddressed on some pages and IssueAddressed on others; case variable Issues Raised vs Issue Raised; JOBID vs JobID. Skin step reads "set Hours to A Team12" (t_skins.md). Test milestone targets (Triage 1 min, Resolved 3 min in t_test_viewlivejobs.md) contradict the setup (3 and 5 min). Cases 2 to 4 use external users User2 to User4 that are never created. t_test_createcases.md says "you will create jobs, but not the cases". Business alert says "daily" while the use case says "in a week"; the alert threshold setting is never shown. Set Case Ref says Day(Now()) is the day of the week.
- Data Objects: variable created as Licence_Plate but selected as License_Plate (t_addandconfigact.md). Part 2 release page claims POST, GET and PUT but no GET is built. The tutorials depend on public third-party services (vehicle-search.co.uk / dvlasearch.appspot.com, reqres.in) and demo API keys; availability is not guaranteed by the docs. Prerequisites still say TotalAgility 7.11.0 or later (Workflow tutorial: 8.0.0 or later).
- Capture Starter Pack: two different install paths given (c_captstartpackoverview.md vs c_importcapstartpack.md). Navigation Scan > New target spelled CaptureStartersPack_Scan while the form is CaptureStarterPack_Scan (c_workspace.md). Export Connector download examples name TotalAgility 8.1.0 zips (t_configKECset.md), stale for 2026.4. Verification field called CheckMO in c_extractgrp.md and CheckMoneyOrder elsewhere.
- Online Learning: extraction tutorial uses "Invoice Group Locator" while the tools table lists "Invoice Specific Locator" and "Trainable Group Locator"; which locator is meant is not stated. c_downloadsamples.md says the maximum sample count is on the General tab, c_projsetforonlinelearn.md puts it in Advanced Online Learning Options. c_downloadsamples.md repeats the screening sentence twice.
- Federated Security: scenario titles inconsistent (scenario 3 and 5); scenarios 8 and 9 reference Azure ACS without any deprecation note. Where to enable just-in-time provisioning and how claims map to user fields: Not stated in the docs (this lane).
- Source strings left without code formatting because the checker could not match them (curly quotes or brackets in the source): the condition expressions Product = "Brand1" / "Brand2" and Status = "Accepted" / "Rejected" / "More Info Requested" (2026.4/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_conditions_determineproduct.md, t_conditions_determineaction.md), Resolved =false / =true (2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_fragone_configactivity_environagencyupdate.md), [SCANNED] (2026.4/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/c_forms.md), [TotalAgility].[dbo].[AUTH_PROVIDER] (2026.4/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_fedsecurity_overview.md). They are verbatim source names.
- 2026.4/TutorialCaptureStarterPack/TotalAgility_Tutorial_CaptureStarterPack/t_configKICconnset.md step 2 says to select Capture Starter Pack_DeviceScan on a Main Menu in the middle of the Import Connector procedure; which application's menu is meant is not stated.
- 2026.4/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_createprocessclassify.md generates a Validation activity form although the classification process described uses Classification and Document Review; the process map itself is an image.
- 2026.4/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_initialsetup_extresource.md prints a sample password for the external resource.
- No page in this lane addressed an AI or contained instructions to the reader.

## Tutorials part 2/2

Source set: 2026.4/TutorialFederatedSecurity help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/)

- LOST IMAGE: 2026.4/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/t_setupauthprov.md: the add icon under **Custom user rules** is missing ("Select  under"), and the four custom rule dialogs, the claims rules tab, and all tab screenshots exist only as images (the exact fields of **Add custom user rule** are not in the text).
- t_setupauthprov.md: skip reasons for Signature settings ("as we do need a certificate") and Response decryption ("as we need a assertion certificate") contradict the decision to skip.
- Menu path inconsistency: provider setup uses **System** > **Additional settings** > **Logon and authentication**; recovery uses **System** > **System settings** > **Logon and authentication** > **User sessions**.
- The sample use case says the Users group and defaults are assigned, but the tab text never names the exact fields on the User claims rules tab (image only).
- Not stated in the docs (this lane): how the Groups claim name in the use case relates to the claim type URI `http://schemas.xmlsoap.org/claims/Groups` used in the rules; what values **Authentication context** offers.
- No page in this lane addressed an AI or contained instructions to the reader.

## Connectors and tools

Source set: 2026.4/MessageConnector help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/); 2026.4/ExportConnector help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/); 2026.4/DocumentConverter help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/); 2026.4/XDocBrowser help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/); 2026.4/RepositoryBrowser help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/); 2026.4/Transformation_Converter help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/)

- LOST IMAGE: 2026.4/ExportConnector/TotalAgility_exportconnector_help/t_manageexportconnectors.md - step 7 "select the connector and then select ." (delete button icon missing).
- LOST IMAGE: 2026.4/ExportConnector/TotalAgility_exportconnector_help/t_setupexportconnector.md - step 14 "Use  and  to change the sequence" (move up/down icons missing).
- LOST IMAGE: 2026.4/DocumentConverter/TotalAgility_documentconverterhelp/c_get_started.md - screenshot of the configuration window with numbered callouts (table refers to numbers 1-3).
- LOST IMAGE: 2026.4/MessageConnector/IC_mc_help/monitor/c_statusmonitor.md - **Commands** "Click the icon" (icon not shown).
- The Storage Mode page (c_storagemode.md) refers to a setting "Keep Active" while the General tab setting is **Keep failed**; likely the same setting.
- LOST IMAGE: 2026.4/MessageConnector/IC_mc_help/config/c_documentconversiontab.md - XML to PDF note says "ensure the following options are selected in File import mode in Capture Plug-In" and is followed by nothing; probably a dropped screenshot.
- Transformation Converter 2026.4/Transformation_Converter/Transformation_Converter_help/r_WebserviceConnection.md reads "leave the and Password fields blank" for Windows authentication; "leave both blank" in my notes is a reconstruction.
- Bracketed option labels (SSL/TLS config options, RightFax options, [Deny], mc[xx] folders, [Activate test mode]) are copied verbatim but left in quotes rather than code/bold because the checker strips square brackets from source text.
- Message Connector vs Document Converter differ: MC **Image to PDF** default ImageMagick-32Bit and PDF/A default "Standard"; Document Converter **Image to TIFF** default ImageMagick-64Bit and PDF/A default "Tungsten Integrated". MC Open Office list includes ODG; Document Converter's does not. MC **MS Office user** needed on "Windows Server 2008, Windows Vista, or later"; Document Converter says Windows Server 2016, Windows 10 or higher. Document Converter's Interactive user text mentions "the Message Connector computer" (copy-paste).
- Export Connector overview says documents are exported "through the connector to the database"; the storage page describes export to a folder. Connector-specific.
- Export Connector Manage page says to browse for ".ink or .msi" files while the same page says connectors are added as INF files; ".ink" may be a typo for ".inf". Not resolved by the docs.
- Export Connector **Remain loaded**: page says do not set it to "Yes" while values are shown as True/False.
- Repository Browser: menu lists **Load root files**, procedures say **Load root folders**. Context menu lists **Save source files as** (document) and **Save source file as** (page).
- Repository Browser connection: "If you clear the 'Don't show again' checkbox, the data is saved" reads inverted; not clarified. How to obtain the System Session ID is not stated in this lane.
- Repository Browser troubleshooting: config file name/location not stated; `Kofax.CEBPM.DataLayer.Imaging` is listed but not in the sample XML.
- MC Cluster monitor page (c_mccluster.md) gives **State** and **Error** the same description.
- No Message Connector page in this lane documents how individual import sources (email accounts, folders, fax, MS Graph mailboxes) are configured in TotalAgility; that lives in TotalAgility import source configuration (other lanes). Failure handling is covered only through operator forwarding, **Keep failed**, retry settings and the storage folders.
- No text addressed to an AI was found in the lane pages.
