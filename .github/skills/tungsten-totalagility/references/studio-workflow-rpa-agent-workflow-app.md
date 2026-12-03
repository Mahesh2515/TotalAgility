# TotalAgility Studio: Workflow, RPA and AI Agent apps, Workflow app

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Workflow app (Quick Workflow): purpose, access, logon, list page
- Workflow designer: tabs, buttons, node editing
- Create a workflow (manual) and save/publish behaviour
- Create a workflow with Generative AI (Chat with Copilot)
- Workflow details tab: name, description, duration, image
- Workflow variables (Data)
- Workflow settings and access
- Workflow node: Task (manual activity)
- Workflow node: Rule (business rule)
- Workflow nodes: Condition and True/False Condition
- Workflow node: Sub Process
- Workflow node: Email
- Workflow node: Generative AI (including MCP servers)
- Workflow node: Loop
- Workflow node: Custom service
- Workflow node: RPA
- Workflow node: Design (placeholder for developer work)
- Workflow node: Expression
- Workflow node: Azure blob storage export (and Azure Storage connection)
- Workflow Capture activities: list, Classification, Extraction, Image processing, Delete documents
- Workflow Capture human activities: Validation and Document Review
- Workflow Capture human activities: Verification and Scan
- Workflow Capture activities: PDF generation and Document conversion
- Workflow Capture activity: Save to Local Drive/Share
- Workflow: End node, Key data, Collaboration notes
- Workflow: Try and Debug
- Workflow: Manage (modify, delete, lock/unlock, associations)
- Workflow: round-trip editing with Advanced Studio
- Workflow: Export and Import

## Workflow app (Quick Workflow): purpose, access, logon, list page
Low-training designer for workflow solutions using key data, business rules, processes and custom services. One-click
generation of process, supporting forms, work type, queries and a dashboard. Generated items are usable and editable in
Advanced Studio. IT must make processes, rules and custom services available for reuse in Workflow.
**Where:** TotalAgility Studio > **Workflow** card or menu; or `http://<TotalAgility server hostname or IP>/TotalAgility/Designer/#/quickworkflow`.
Permissions: Advanced Studio, Process, Work type; plus read and write Resource Access control list permissions to create resources while configuring manual Capture steps.
List page: **Create new workflow** (first time) or **New** next to **Refresh**; columns Name (link opens), Locked by, Last
modified by, Last modified date, Version; context menu **Edit**, **Delete** (confirm), **Unlock** (released workflows are
locked by default), **Associations** (impact of changes; empty if none).
**Gotchas:** the list page describes **New** as creating "a new RPA workflow" (copy slip from the RPA app).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/c_wfintro.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wflogon.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/c_wfhome.html

## Workflow designer: tabs, buttons, node editing
| Element | Purpose |
|---|---|
| **Workflow Details** tab | Details, variables, settings (open by default). |
| **Workflow** tab | Design canvas: tasks, conditions, custom services, sub-processes, etc. |
| **Key Data** tab | Key data shown on Job list and Work queue at runtime. |
| **Collaboration** tab | Notes, e.g. requests to IT. |
| **Save** | Minor version (e.g. 0.1). |
| **Publish** | Major version (e.g. 1.0); generates business process, "Create new job" form, work type, work queue, job queries. |
| **Try** | Only after the solution has been published at least once. |
| **Debug** | Only for users with Advanced Studio access. |
| **Close** | Closes without saving. |
Node handling: drag a node's connector to another node to connect; delete a connector via the satellite link delete icon;
insert a node after an activity (add icon) or between two nodes (add icon on the connector) via the **Add activity** dialog;
always add an end node, then save. Undo/redo available.
Red dot on any tab = configuration incomplete or invalid.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/c_wfdesigner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfworkwithelements.html

## Create a workflow (manual) and save/publish behaviour
Steps: **Create new workflow** (opens new tab) > provide details > create variables > update settings > configure the
workflow > add key data > add collaboration note > **Save** or **Publish** > **Close**.
| Action | Result |
|---|---|
| **Save** | Saved in the current user's working category, version 0.01. |
| **Publish** | Major version 1.0.0; business process released; "Create new job" form, work type, work queue queries and job queries generated, named as the workflow name plus an item suffix (e.g. `QW1CNJ.form` for workflow QW1). Name clash with an existing process/form/work type/query requires a different name. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_createworkflows.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfcreate.html

## Create a workflow with Generative AI (Chat with Copilot)
Generates a workflow from a natural-language request or uploaded image/file in the Workflow designer (no need for the
Copilot card on the Studio home page).
**Where:** new workflow > **Chat with Copilot** icon (bottom right). Prerequisite: a Generative AI provider configured (you are prompted to set one up if not).
Inputs:
| Input | Notes |
|---|---|
| Plain text | e.g. "Automate the process for applying for a home loan." |
| Image | JPEG, PNG, JPG, GIF, WebP; image content passed to the provider. Only vision models; stated supported model "gpt-4-vision-preview". |
| File | .xml, .csv, .txt; text passed to provider; vision model not supported for file input. |
Outputs: a workflow on the **Workflow** tab plus editable name and default properties on the Workflow details tab.
Then: request changes in chat; **Accept solution** (or **Generate** on the ribbon) to generate forms, queries etc. (redirect
after 5 seconds, solution opens locked, audit log entry records GenAI generation); or **Clear & Start over**.
**Gotchas:** if a workflow is not yet saved/released you can keep using GenAI, but the solution is replaced once you save or release.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfcreategenai.html

## Workflow details tab: name, description, duration, image
| Field | Notes |
|---|---|
| **Name** | Unique; used for generated business process, "Create new job" form, work type, work queue query, job query (a work queue query and job query may share a name). |
| **Description** | Default provided; up to 150 characters. |
| **Expected duration** | Optional; on publish, job amber threshold = 50% of it (only updated on publish). |
| **Image** | Pick from database or **New** > Upload images (**Category**, **Browse**, **Overwrite existing files**, optional **Description**, **Save**, **Finish**); shown next to title in Workspace. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfdetails.html

## Workflow variables (Data)
**Where:** **Workflow Details** tab > **New** next to Data.
Types: Bool, Data object, Date, Decimal, Document, Folder, Numeric, String. Names must be unique across types; unique
identifier defaults to the name. **Initialization** marks a variable as job-creation input. On publish, process variables
(including initialization ones) are created.
| Type | Display properties (defaults) |
|---|---|
| Bool, Date, Decimal, Numeric, String (not Data object; Document and Folder have no display properties) | **Label text** (defaults to name) |
| Data object | Value from a server or local data model |
| Date | **Value is optional** (nullable date; cannot switch after publish), **Show time**, **Min date**/**Max date** (calendar or fx with `@Today` macro, e.g. `@Today+5`) |
| Decimal | **Min value**/**Max value** (-900719925474 / 900719925474), **Decimal precision** (2) |
| Numeric | **Min value**/**Max value** (-2147483648 / 2147483647) |
| String | **Input type**: **Single line**, **Multi line**, **Drop down** (data source **Lookup** or **Custom** values with **Default**), **Email**; **Max length** (10,000); **Mandatory** |
**Set display order** reorders initialization variables (takes effect after first publish). **Outputs** link: new variables are
outputs by default; clear **Output** to exclude or reorder.
Folder/Document variables: Document value defaults to "Default Document"; cannot be used as key data or in a condition node.
On publish: with **Initialize from scan** a Special_scan form is generated; without it a Create new job or Activity form with a
File upload control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfcreatevariables.html

## Workflow settings and access
**Where:** **Workflow Details** tab > settings icon > Workflow settings dialog.
| Setting | Notes |
|---|---|
| **Category** | Where workflow and artifacts are stored. Default Working category. |
| **Landing page** | Alternative form used in Workspace. |
| **Who can modify this solution** | Default Everyone. **Full control**, **Read write**, **Read**. Maintenance access applied to all supported generated items on publish. Without permission the solution is hidden from the list; delete needs Read write or Full control. **New Group** available. |
| **Who can use this solution** | Default: only the creator. On publish, functional access (create, suspend, terminate, restart, place on hold, view job details, change scan/VRS profile, change separation settings) is granted only to these resources, who also get maintenance access; generated queries are no longer visible to everyone. Others do not see the Workflow card in Workspace. |
**Gotchas:** default "use" differs from DocAI (DocAI default is Everyone; Workflow default is the creator).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfeditsettings.html

## Workflow node: Task (manual activity)
**Where:** Workflow tab > add icon > **Add activity** > Type **Task** (default).
| Setting | Default / notes |
|---|---|
| **Title** | "Task" |
| **Due in** | 0 Days, 0 Hours, 0 Minutes; activity amber threshold = 50% on publish. |
| **How to assign task** | **Select users / groups** (Who will perform the task: **Add** / **New Group**) or **Automatically assign** (clears static resources). |
| **Assign to** (auto) | **Person who completed previous activity**, **Job creator**, **Job creator's supervisor**, **Job owner**, **Person from a specific activity**, **Supervisor from a specific activity** (needs earlier activities with usable resources). |
| **Display data** / **Requested data** | Variables shown read-only / entered by user; create variables inline; reorder in properties panel. |
| **State** | Applied when task is available/pending (e.g. ORDER CONFIRMED); reusable across activities; dashboard state chart at runtime. |
| **Associated form** | **Generate** only after first publish (else "Please publish the solution before generating the form."). Open form / Regenerate / Clear; **Clear** > **Yes** deletes the form, **No** clears only the property (regenerating then needs a unique form name); data model variable = Open form only. Open form needs Advanced Studio access. |
| Dependents | For nodes with two incoming paths: tasks that must complete first; **Only if active** limits to active paths. |
| **Advanced options** | Advanced resource rules. Not available with Automatically assign or no resource. |
| **More than one person must perform the task** | Default No. **How should the activity be accessed**: **Concurrent**, **Single**, **Sequential**. **How many people should perform the task**: **All**, **Specific number** (default 1, not above assigned count), **Dynamic** (process/server variable). Completion condition in rule editor, **Validate**, **OK**; green tick on Advanced options when in use. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfmanualtask.html

## Workflow node: Rule (business rule)
Calls a business rule made available by IT in Advanced Studio.
**Where:** **Add activity** > Rule; title default "Rule".
| Setting | Notes |
|---|---|
| **Business rule** | Rule available for use in Workflow. Its input/output parameters appear. |
| **Input** / **Output** parameters | Map to process or server variables or static values; create a variable inline if missing. |
| Dependents / **Only if active** | As for tasks. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfrule.html

## Workflow nodes: Condition and True/False Condition
**Condition:** multiple outgoing paths, each with a rule-editor expression on process and server variables.
**Where:** **Add activity** > Condition; add a path with the add icon for **Conditions** > New condition dialog.
Steps per path: right-click rule editor, define rule, **Validate**; choose **New Activity** (Go To: Type **Task**, Name,
optional **Description**) or **Existing Activity** (Go To: **Activity** list); **Add**. Edit a path by double-clicking its Go To
entry (**Update**); delete via the properties panel or the connector delete icon. Paths added from the properties panel
are auto-added as tasks.
Semantics: first node is the default path, taken when no condition is met. OR branching: one, several or all outgoing paths
whose conditions are true can be taken. In Advanced Studio the node shows "Use exclusive OR(XOR)" = false.
Example: conditions `Age <=5`, `Age >5`, `Age >20`, `Age =21-30`; value 3 takes path 1; value 21 makes paths 2, 3 and 4 eligible.
A Synchronization node added in Advanced Studio shows as a condition in the Workflow designer and publishes without branching rules.
**True/False Condition:** single expression with a true path and a false path; type **True/False Condition**, default title
"Decision"; same New Activity / Existing Activity choices.
**Gotchas:** the True/False page lists "set the true path" twice; the second step is presumably the false path (doc slip).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfcondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfegcondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wftrueflasecondition.html

## Workflow node: Sub Process
Creates a subjob on another process made available for Workflow.
| Setting | Notes |
|---|---|
| **Base process** | Process to call. |
| **Static** | Subjob on the base process; recommended for backward compatibility when upgrading. |
| **Dynamic** | Override process at runtime by **ID** or **Name**. Override must have the same input/output variables. No ID/name at runtime = subjob on base process; wrong ID/name = no subjob created. |
| Input / Output | Map to process or server variables. |
| **State** | Set when task becomes available. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfsubprocess.html

## Workflow node: Email
Sends an email. Requires a pre-configured SMTP server; otherwise the Email activity cannot be added.
Fields: title default "e-mail"; **To** (inline value or variable); **Subject** and **Body** (plain text mixed with variables).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfemail.html

## Workflow node: Generative AI (including MCP servers)
Calls a configured Generative AI provider from a workflow. Also available inside true/false conditions and loops.
Prerequisite: provider configured in TotalAgility Studio or in Advanced Studio Integration.
| Setting | Default / limits | Notes |
|---|---|---|
| **Configuration mode** | **Static** | **Dynamic**: **Dynamic configuration (JSON)** from a String or Data object variable; String must hold valid JSON (runtime error otherwise); Data object can use the `AIDynamicConfig` data model (System category). |
| **Provider** | - | Providers from Advanced Studio Integration, e.g. OpenAI, AI Agent, Custom LLM, Azure OpenAI. Standard + added input variables and output variables appear; the standard output feeds the chat control response. Inline value or process/server/case variable allowed. |
| **Model** / **Override model** | **Default** | Tungsten: list; Default uses System > System settings > System > Tungsten AI > Model, or pick a model or inline/variable. OpenAI Compatible: **Override model** text (empty = integration model). Azure OpenAI: not available (model in URL). Custom LLM / AI Agent: not available. |
| **Source** | **None** | **Image**: single-page only; **Document** variable (base64) or String with **Mapping type** **Instance ID** (default) / **Data as base64 string**; **Mime type** GIF, JPEG, PNG (default). **Text**: document text (TIFF, JPEG, PNG, PDF), uses the standard model. |
| **Use seed** / **Seed** | cleared / 0, max 32,767 | Improves consistency, not guaranteed. |
| **Use MCP servers** | cleared | **Add** > New MCP server dialog > pick a preconfigured server (configured in Advanced Studio, "Configure MCP server connection"); all tools exposed by it become available. **Override tools** restricts tools for this activity only (design time only, not runtime); **Search tools**. **Save**. |
| **Temperature** | 0.5 (0 to 2) | Higher = more varied output. |
| **Response** | - | Variable (e.g. String) receiving the answer. |
| **State** | - | |
Runtime: passes inputs, populates mapped variable, applies seed, executes MCP tools as needed, writes an audit entry with provider and actual model.
**Gotchas:** enabling MCP servers is consent for their tools to execute at runtime. Provider names are arbitrary; check the
Type in Integration > Generative AI. Inline provider forces inline model. The model you set overrides the vision model when
sending an image and the standard model otherwise. Removed/invalid models fail only at runtime (names are not validated).
Upgrade/import: Tungsten-provider components get Model = Default; others keep the integration model; Source "Inline image"
becomes **Image**. Export/import works only if the target server has a provider with the same name.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfgenerativeAI.html

## Workflow node: Loop
Iterates documents in a folder or items in a data object list.
Auto-created: index and row-found variables (mapped), a decision on row found, true path to the "item found" task looping
back, false path to the "no more items" task.
| Setting | Notes |
|---|---|
| **Data object** | Data object variable; tip: name helper variables with "Loop" (e.g. LoopIndex, LoopRowFound). |
| **Return** | **Field(s)** (default; map individual fields) or **Object** (map whole instance to a data object variable). |
| **Go to when an item is found** | Type **Task**, Name, optional Description. |
| **Go to when no item is found** | Same. |
Removing a Loop node removes its unused variables.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfloopp.html

## Workflow node: Custom service
Prerequisites in Advanced Studio: custom service groups, custom services, image (custom service properties).
**Where:** **Add activity** > Type = the custom service group (title defaults to group name) > **Custom service** > map inputs/outputs to process or server variables > **State** > **Add**.
Advanced Studio associations for the custom service list the generated Workflow process.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfcustomservice.html

## Workflow node: RPA
Runs an RPA robot.
| Setting | Notes |
|---|---|
| **Server** | Configured RPA server. |
| **Project** | Project on that server. |
| **Robot** | Robots from the project; description shown read-only. |
| Input data | **Single object** (default), **All objects** (robot called once per list entry), **First object**, **Last object**. |
| **Output data** | **Multiple Objects** (default) or **Single object**. |
| **State** | |
**Gotchas:** only robots with a single object input (no list) and a single object output (flat or list) are selectable; if the
robot signature changes later, a runtime error occurs. Removing the node removes its unused variables.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfrpanode.html

## Workflow node: Design (placeholder for developer work)
Captures a design change request to be implemented in Advanced Studio. Fields: title "Design", **Implementation note**,
**Display data**, **Requested data**, **State**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfdesign.html

## Workflow node: Expression
Basic data functions. After adding the node, add expressions in the properties panel: **Target variable** (process/server),
optional **Description**, rule-editor expression using Process variables, Server variables and functions (Math, Text, Date),
**Validate**, optional **Test** > **Execute test** (edit values, retest), **Add**; then save or release.
**Gotchas:** **Test** is not available in on-premise multi-tenant and Azure environments.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfexpression.html

## Workflow node: Azure blob storage export (and Azure Storage connection)
Exports documents from a folder/document variable to an Azure blob container.
| Setting | Notes |
|---|---|
| **Input document/folder** | Document variable requires a **Mime type**. |
| **Azure storage** | Integration connection (or **Create new**). Integration name must match on importing and exporting machines. |
| **Container name** | Static or process/server variable. |
| **Export mode** | Folder input only: **Folder** (default; merged compressed file) or **Document**. |
| **Export data format** | **CSV file with extracted fields** (default) or **JSON with extracted fields and raw OCR results**; Folder mode JSON adds **JSON output type** (**Merged file containing all documents** default / **Separate file for each document**). |
| **Blob name** | Static or variable; Document mode: **Filename** (default) or **Document ID**. |
| **Blob URL** | String variable receiving the new blob path. |
New Azure Storage configuration: **ID** (not editable after save), **Display name**, **Authorization type** **Account access key**
(default; **Storage account name** + primary/secondary key, grants full control, safeguard it) or **Shared access signature**
(**Blob service SAS URL**; needs Allowed services Blob, resource types Container and Object, permissions Read, Write, Delete,
List); **Test connection**; **Save**. Several integrations allowed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfazureblobstorageexport.html

## Workflow Capture activities: list, Classification, Extraction, Image processing, Delete documents
Capture nodes: Classification, Validation, Extraction, Document review, Image processing, Delete documents, Verification,
Scan, PDF generation, Document conversion, Save to Local Drive/Share.
Common: **Input document/folder** must be a document or folder variable (error "An input folder or document variable must be
selected."); **State**. A classification group must be selected at workflow (process) level or publish fails; in Advanced
Studio the activity's Configuration tab defaults to inheriting from the process.
| Node | Extra settings |
|---|---|
| Classification | none |
| Extraction | Folder/Document variable must exist first. |
| Image processing | Input folder is the runtime source folder for images. |
| Delete documents | **Delete after** days (default 0, maximum 60). |
**Gotchas:** Workflow's Delete documents max is 60 days, while DocAI Studio's Delete step allows up to 180 days.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfcaptureactivities.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfclassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfextraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfimageprocessing.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfdeletedocuments.html

## Workflow Capture human activities: Validation and Document Review
Manual capture activities with resource assignment like a Task.
| Setting | Notes |
|---|---|
| **Input document/folder** | Required. |
| **How to assign task** | **Select users/groups** (Validation default: Everyone; **Add** with Group and Individual tabs, **Add all**, **New Group**) or **Automatically assign** (same **Assign to** options as Task). |
| **Due in** | Default 0 Days, 0 Hours, 0 Minutes. |
| **Display data** / **Requested data** | e.g. date and Job ID / a comment. |
| **State** | |
| **Advanced options** | **More than one person must perform the task**; **Concurrent** / **Single** / **Sequential**; **All** / **Specific number** (1) / **Dynamic**; completion condition. Not available with Automatically assign. |
On publish, a manual validation (or document review) activity form is generated automatically into **Associated form**, even
without data object variables; Generate > Open form / Regenerate / Clear, only after first publish. Classification group at
workflow level is mandatory. In Advanced Studio the activity's Configuration tab has "Inherit settings from process" selected.
**Gotchas:** **Clear** > **Yes** deletes the generated form and clears **Associated form**; **No** keeps the form but clears the
property, and regenerating then fails with "A form already exists with the generated name" until you enter a unique form name.
With a data model variable only **Open form** is offered. **Open form** needs Designer access in Advanced Studio.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfvalidation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfdocreview.html

## Workflow Capture human activities: Verification and Scan
Same assignment model as Validation: **How to assign task** (**Select users/groups (Default)** with Everyone preselected, or
**Automatically assign**), **Due in** (0/0/0), **Display data**, **Requested data**, **State**, **Advanced options**
(not with Automatically assign). Input document/folder required. Classification group must be selected at workflow/process
level or publish fails. On publish a manual Verification / Scan activity form is generated into **Associated form** (Generate >
Open form / Regenerate / Clear; only after first publish). **Clear** > **Yes** deletes the generated form; **No** only clears
**Associated form** (regenerating then needs a unique form name). With a data model variable only **Open form** is offered;
**Open form** needs Designer access in Advanced Studio.
In Advanced Studio: Verification inherits the folder variable and associated form, other settings at defaults; Scan inherits
the same and its Options is set to "Add documents/pages to existing folder".
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfverification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfscan.html

## Workflow Capture activities: PDF generation and Document conversion
| Node | Settings |
|---|---|
| PDF generation | **Input document/folder** (runtime source folder for multiple files), **PDF generation profile**, **State**. |
| Document conversion | **Input document/folder**, **Conversion profile**, **State** (e.g. DOCUMENT CONVERTED). Recommended only when using file import in a DocAI Studio solution. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfpdfgeneration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfdocconversion.html

## Workflow Capture activity: Save to Local Drive/Share
Saves documents plus extracted OCR data to a local drive or network share without export connectors.
**Where:** **Add activity** > Type Capture > **Save to Local Drive/Share**.
| Property | Options / default | Notes |
|---|---|---|
| **Input source** | **Folder** / **Document** | Folder variable or document variable. |
| **Destination path** | - | Static path or variable; secure server variables supported; no credentials stored; must be writable by the Core Worker Service account; missing path or no permission suspends the job. |
| **Output format** | **CSV** / **JSON** | CSV: header row, first column Document ID then field names/values. JSON: extracted fields plus raw OCR. |
| **Output type** | **Merged** / **Separate** | JSON only. Merged: one file named by Job GUID. Separate: one file per document named by Document ID; clashes get `{docId}_1`, `{docId}_2`. |
| **Unzip on save** | **No** (default) / **Yes** | Yes extracts then deletes the ZIP. |
| **On filename collision** | **Overwrite** / **Rename** / **Suspend** | Rename appends `{guid}_1.zip`, `{guid}_2.zip`. Default not stated on this page (DocAI step page says Overwrite). |
**Gotchas:** for tenant deployments, run the activity on the Integration Server and give the Core Worker Service account write access.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfsavetolocaldriveorshare.html

## Workflow: End node, Key data, Collaboration notes
**End node:** select a manual activity > satellite **End** icon; title "End"; **State** set when reached; save.
**Key Data** tab: **Add** for Data > Add key data dialog > pick variables; toggles **Show in Work queue** and **Show in Jobs**;
**Add another** / Add and close; reorder. On publish, fields become display columns on the work type, work queue queries
and job queries (visible on the dashboard). After publishing with key data you cannot remove or reorder existing fields,
only add and reorder new ones.
**Collaboration** tab: notes between citizen and technical developers. Requires the solution saved or published at least once.
**Add** > **Note** > **Add**; saved immediately without a version bump. List shows text, creator, date and, for actioned notes,
who/when/comment; indicator on the tab for unactioned notes (does not block save/publish). Update: select note > edit >
**Actioned** > **Comment** > **Update**. Notes also appear in Advanced Studio (business process Modeling bar **Notes** tab) and
can be added from Workspace (Job viewer or dashboard).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfendnode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfkeydata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfcollaborationote.html

## Workflow: Try and Debug
**Try** (ribbon): opens the dashboard in Workspace in a new tab; no manual logon needed, even without a valid Workspace session.
**Debug** (ribbon; needs Advanced Studio access): Debug page > enter initialization values. Document/folder init variable:
**New** (Browse; document = one file, folder = several) or **Existing** (ID, or empty = empty folder / default empty document).
Data object init variable: field controls. **Start** opens the job in debug mode in a new tab.
Debug toolbar functions: run/continue, job history (node, status, performer, date, time spent, cost), variables (edit; per
activity **Show variables**), milestones (edit target/actual dates), states (change current state), events (raise), job summary,
Re-evaluate Skin, Edit Expected Finish Time, Edit Floating Role Resources, Add Process Design Notes, zoom, overview, fit,
vertical orientation, status colour legend, refresh, previous solution.
Breakpoints: select activity > **Set breakpoint** (red square) / **Remove breakpoint**. Execution stops at breakpoints; job only
progresses when all dependents are met. **Restart next** (run current node, stop at next) or **Restart here**. **Close** exits.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wftryaworkflowsol.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfdebugsol.html

## Workflow: Manage (modify, delete, lock/unlock, associations)
| Action | Notes |
|---|---|
| Modify | Select workflow or **Edit**; save. |
| **Delete** | Not allowed with live jobs; also removes the process from Advanced Studio System settings. |
| **Lock** / **Unlock** | Applies to the workflow, its form (if published) and business process only; not to work types, work queue queries, job queries. Published workflows are locked by default. |
| **Associations** | Unpublished: business processes only. Published: also form, work type, extraction group, classification group, work queue, job queries, other forms. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfmanage.html

## Workflow: round-trip editing with Advanced Studio
**Edit in advanced mode** link in the Workflow designer saves and opens the business process in Advanced Studio; **Edit in
TotalAgility Studio** there saves and switches back (not offered for standard processes). Needs Advanced Studio access.
Allowed in Advanced Studio without breaking the solution: add any node type (unsupported ones show read-only in Workflow
designer); modify the work type (key data and variables sync on reopen; unsupported variable types read-only); add states
(use exact names in Workflow); add notes; create data models for use in Workflow. Document sets, roles, milestones and process
events cannot be used in the Workflow designer but are retained on republish if configured in Advanced Studio.
Contrast: editing a DocAI solution in Advanced Studio is one-way (see DocAI handoff topic).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfmodifysol.html

## Workflow: Export and Import
**Export:** list page context menu **Export** (only for a major version, e.g. 1) > **Yes**; exports latest published version as a
.zip containing, as applicable: workflow, form, process, category, RPA, Create new job form, associated activity forms,
landing page, work type, work queue and job queries, items used in the process.
**Import:** list page **Import** > select .zip; imports with the process/custom service/business rule exposed for Studio use.
**Gotchas:** workflow .zip files can be imported only through Workflow, not Advanced Studio. Import fails if a workflow with the
same name or ID exists (names must be unique even with a different ID), or if items such as the work type already exist with the same name.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfexport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfimport.html
