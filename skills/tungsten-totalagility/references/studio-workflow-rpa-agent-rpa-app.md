# TotalAgility Studio: Workflow, RPA and AI Agent apps, RPA app

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- RPA app (Quick RPA): purpose, access, UI, designer
- RPA: create an RPA workflow and workflow details
- RPA: variables
- RPA app: workflow settings (category, landing page, access)
- RPA app: configure the RPA workflow and the RPA node
- RPA app: Task activity (manual task)
- RPA app: Rule, Sub Process, E-mail, Design, Expression activities
- RPA app: Condition and True/False Condition
- RPA app: Generative AI activity
- RPA app: Loop activity
- Azure blob storage export activity and Azure Storage connection (RPA app and shared)
- RPA app: PDF generation and Document conversion activities
- RPA app: End node
- RPA app: Key data
- RPA app: Collaboration notes
- RPA app: Try a workflow solution
- RPA app: Debug a workflow solution
- RPA app: manage workflows (modify, delete, lock/unlock, associations)
- RPA app: round trip with Advanced Studio (Edit in advanced mode)
- RPA and AI Agent apps: export and import a workflow (.zip)
- AI Agent app: Rule, True/False Condition, Sub Process, Email, Generative AI, Loop, RPA, Design activities

## RPA app (Quick RPA): purpose, access, UI, designer
Orchestrates RPA robots in a dedicated workflow; same designer model as the Workflow app.
**Where:** **RPA** card or menu; or `http://<TotalAgility server hostname or IP>/TotalAgility/Designer/#/quickrpa`.
Permissions: Advanced Studio, Process, Work type; Read write on Resources to create resources.
List page: **Create new RPA workflow** (first time) or **New** by **Refresh**; columns and context menu (**Edit**, **Delete**,
**Unlock** (released RPA workflows locked by default), **Associations**) as in Workflow.
Designer tabs/buttons: **Workflow Details**, **Workflow** (manual tasks, rules, conditions, custom services, sub-processes, email,
RPA node), **Key Data**, **Collaboration**, **Save** (minor), **Publish** (major; business process, Create new job form, work
type, work queue queries, job queries), **Try** (after first publish), **Debug** (Advanced Studio access), **Close**.
Insertable nodes per the RPA elements page: Manual task, rule, condition, True/False condition, sub process, Email, Generative AI, Loop, RPA; add an end node.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/c_rpaintro.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpalogon.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/c_rpahome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/c_rpadesigner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaworkwithelements.html

## RPA: create an RPA workflow and workflow details
Steps: **Create new RPA workflow** (or **New**) > details > variables > settings > configure RPA workflow > key data >
collaboration note > **Save** (working category, 0.01) or **Publish** (1.0.0; artifacts named workflow name + suffix, e.g.
`QRPA1CNJ.form`; name clashes need a new name) > **Close**. Red dot on a tab = incomplete/invalid.
Details tab fields identical to Workflow: unique **Name** (used for generated artifacts), **Description** (max 150
characters), **Expected duration** (amber threshold 50%, updated on publish), **Image** (pick or upload).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpacreateworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpadetails.html

## RPA: variables
Identical to Workflow variables (same types Bool, Data object, Date, Decimal, Document, Folder, Numeric, String; same display
properties and defaults; **Initialization**, **Set display order**, **Outputs**; Folder/Document rules and Special_scan /
Create new job / Activity form generation with a File upload control). See the Workflow variables topic.
**Gotchas:** you cannot create a data model within RPA (Workflow notes that data models can be created in Advanced Studio and then used).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpacreatevariables.html

## RPA app: workflow settings (category, landing page, access)
Workflow-level settings edited from the Workflow details page, so you do not need Advanced Studio for them.
**Where:** RPA > **Workflow details** page > settings icon > **Workflow settings** dialog
| Setting | Meaning | Default |
|---|---|---|
| **Category** | Category where the workflow and its generated artifacts are stored | **Working category** |
| **Landing page** | Alternative form used as landing page in Workspace for this solution | Not stated in the docs |
| **Who can modify this solution** | Maintenance access (individuals/groups) | **Everyone** group can modify |
| **Who can use this solution** | Runtime access to the solution | Only the user creating the solution |

Access types for **Who can modify this solution** (picked on the **Type** list after choosing a **Name**):
| Type | Rights |
|---|---|
| **Full control** | Create/modify the solution and change access permissions |
| **Read write** | Create/modify, cannot change permissions |
| **Read** | View only |
- **New Group** creates a group inline (name, **Add** members, **Done**, **Save**); the same flow is used for **Who can use this solution**.
**Gotchas:** maintenance access is applied to all supported items generated on publish. Without permission the solution does not appear in the solutions list and cannot be opened. Deleting a solution needs Read write or Full control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaeditwfsettings.html

## RPA app: configure the RPA workflow and the RPA node
The **Workflow** tab is the designer. A new RPA workflow starts with a **Start** node and an **RPA node**; the RPA node cannot be deleted.
**Where:** **Tungsten TotalAgility RPA** page > **Workflow** tab > select node > **Activity properties** panel
RPA node properties (same set when added later as an **RPA node** activity):
| Property | Notes |
|---|---|
| **Type** | Read-only, shows RPA node |
| **Title** | Editable |
| **Server** | Configured RPA server |
| **Project** | Projects on that RPA server; drives the **Robot** list |
| **Robot** | Robot; **Robot description** is read-only text from the robot config |
| Input data | Single Object (default), **All objects**, **First object**, **Last object**. With all objects as input, RPA calls the robot once per list entry |
| Output data | **Multiple Objects** (default) or Single Object |
| **Name** / **Value** | Input/output mapping; Name read-only, Value = process or server variable; filled automatically when a robot is selected |
| **State** | State set when the workflow reaches this point |
| **Activities to complete before this one** | Only appears when two paths lead into the node |
- Auto-mapping: an existing data object variable of the robot's input/output type is mapped automatically; otherwise a local data model is created and a data object variable must be created and mapped (variables appear on the data list).
- Only top-level data object variables can be mapped, not a child of the variable.
- Add further nodes with the add icon below a node > **Add activity** dialog: **Task**, **Rule**, **Condition**, **True/False Condition**, **Sub Process**, **E-mail**, **Generative AI**, **Loop**, **RPA Node**, **Design**, **Expression** (also Azure blob storage export, PDF generation, Document conversion have their own pages). Undo/redo is available. Finish with an end node, then **Publish** on the ribbon.
- Publish generates a **Create new job** form, shown in the read-only **Job creation form** box with **Open form** (opens in Advanced Studio if you have access permissions for TotalAgility Studio there). The form is re-created on every publish.
**Gotchas:** robot signature limit: only robots with a single object as input (no list) and a single object as output (flat or list) are selectable; changing a robot to break that signature after configuration gives a runtime error. Generated items go in the category from the app settings. An activity form is generated for any task that uses a parent-level data object variable as input or output. Processes created by an RPA workflow become reusable in TotalAgility Studio. Removing an RPA node removes its unused variables.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaworkflowconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpanode.html

## RPA app: Task activity (manual task)
Human task with resources, display/requested data, state, due time and an optional generated activity form.
**Where:** **Workflow** tab > add icon below a node > **Add activity** > **Type** = **Task** (default type)
| Setting | Notes / default |
|---|---|
| **Title** | Default "Task" |
| **Due in** | Days/Hours/Minutes, default 0/0/0. On publish the amber threshold is set to 50% of this; changes apply only on publish |
| **How to assign task** | **Select users / groups** or **Automatically assign** (clears static resources after a **Yes** confirm) |
| **Assign to** (auto) | **Person who completed previous activity**, **Job creator**, **Job creator's supervisor**, **Job owner**, **Person from a specific activity**, **Supervisor from a specific activity** (the last two need an earlier activity with usable resources; pick it on **Activity**) |
| **Who will perform the task** | **Add** existing groups/individuals or **New Group** |
| **Display data** / **Requested data** | **Add** > **Add variables** dialog; select or create variables; reorderable in properties panel |
| **State** | e.g. ORDER CONFIRMED; same state can be reused; dashboard shows a state chart when states are used |
| **Associated form** | **Generate** creates an activity form; then **Open form**, **Regenerate**, **Clear** |
| Dependents | With two incoming paths, choose tasks that must complete first; **Only if active** uses a dependent only when its path is active |
| **Advanced options** | Multi-resource rules (see below); a green tick shows when in use |

**Advanced options** (set **More than one person must perform the task** to Yes; default No):
- **How should the activity be accessed**: **Concurrent** (any order or simultaneously), **Single** (any order, one at a time), **Sequential** (in specified order).
- **How many people should perform the task**: **All**, **Specific number** (default 1; cannot exceed assigned resources), **Dynamic** (process/server variable).
- Completion condition: right-click the rule editor, build with process/server variables, **Validate**, **OK**.
**Gotchas:** **Generate** only works after the solution is published once, otherwise "Please publish the solution before generating the form." With a data model variable in the task only **Open form** is offered. **Open form** needs Advanced Studio access; users with only "Has access"/"Full control" for TotalAgility Studio do not see it. **Clear** with **Yes** deletes the form; with **No** only the property is cleared and regenerating then fails with "A form already exists with the generated name, please provide a unique name." (enter a new name and **Generate**). **Advanced options** link is hidden when assignment is **Automatically assign** or there is no resource.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpamanualtask.html

## RPA app: Rule, Sub Process, E-mail, Design, Expression activities
Smaller activity types, all added from the **Add activity** dialog and edited later in the properties panel.
| Activity | Key settings | Gotchas |
|---|---|---|
| **Rule** (Title default "Rule") | **Business rule** list; map **Input** and **Output** parameters to process/server variables or static values; dependents with **Only if active** | Mapping follows Advanced Studio business rule parameters |
| **Sub Process** (Title default "Sub Process") | **Base process**; **Static** (subjob on base process; recommended for backward compatibility on upgrade) or **Dynamic** with **Override process** by **ID** or **Name** supplied at runtime; map Input/Output; **State** | Override process must have the same input/output variables as base. No ID/Name at runtime: base process used. Wrong ID/name: no subjob is created |
| **Email** (Title default "e-mail") | **To** (inline value or variable); **Subject** and **Body** mix text and variables | Cannot be added unless an SMTP server is pre-configured |
| **Design** (Title default "Design") | **Implementation note**; **Display data** / **Requested data**; **State** | A request for design changes to be implemented in Advanced Studio |
| **Expression** (Title default "Expression") | After **Add**, add expressions in properties panel: **Target variable** (process/server), optional **Description**, expression in rule editor using process/server variables and Math, Text, Date functions; **Validate**; optional **Test** > **Execute test** | **Test** is not available in on-premise multi-tenant and Azure environments |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rparule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpasubprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaemail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpadesign.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaexpression.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentexpression.html

## RPA app: Condition and True/False Condition
Branching. **Condition** holds several rule-based paths; **True/False Condition** (Title default "Decision") holds one rule with a true and a false path.
**Where:** **Add activity** > **Type** = Condition / **True/False Condition**
Steps (Condition): add icon for **Conditions** > **New condition** dialog > right-click rule editor, build rule with process/server variables > **Validate** > choose path target: **New Activity** (in **Go To**: **Type** = Task, **Name**, optional **Description**) or **Existing Activity** (**Activity** list) > **Add**. Paths show in **Go To** and **Description** columns; edit by double-click; delete from properties panel or the delete icon on the connector.
**Gotchas:** the first node is the default path, taken when no condition is met. Branching is OR: one, several or all outgoing paths may be taken; in Advanced Studio the node shows **Use exclusive OR(XOR)** = false. A Synchronization node added in Advanced Studio shows as a condition in the RPA designer and publishes without error even with no branching rules. Adding a path from the properties panel auto-adds the target as a task. The True/False page repeats "set the true path" twice; the second step is presumably the false path.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpacondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpatrueflasecondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentcondition.html

## RPA app: Generative AI activity
Calls a configured Generative AI provider from the workflow; also usable when configuring a true/false condition and a loop.
**Where:** **Add activity** > **Type** = **Generative AI**. Prerequisite: provider configured (in TotalAgility Studio, or Advanced Studio Integration); a message appears if none.
| Setting | Options / default |
|---|---|
| **Configuration mode** | **Static** (default, fixed values) or **Dynamic**: pick a String or Data object variable on **Dynamic configuration (JSON)**. String must hold valid JSON (else runtime error); data object can use the **AIDynamicConfig** data model in the System category |
| **Provider** | Providers from Integration, e.g. OpenAI, AI Agent, Custom LLM, Azure OpenAI. Selecting one shows standard and added input variables and output variables (static or variable). Inline value or process/server/case variable allowed |
| Model | Depends on provider type (table below) |
| **Source** | **None** (default; text/variables), **Image** (single-page only; **Document** variable = base64, or String with **Mapping type** **Instance ID** (default) or **Data as base64 string**; **Mime type** GIF, JPEG, PNG (default)), **Text** (String or Document (default) variable holding document instance ID; TIFF, JPEG, PNG, PDF; uses the standard model) |
| **Use seed** / **Seed** | Default clear; seed default 0, max 32,767; can be dynamic |
| **Use MCP servers** | Default clear; **Add** > **New MCP server** > choose preconfigured server; all its tools become available; **Override tools** limits tools for this activity only (design time only); **Search tools** box |
| **Temperature** | Default 0.5, min 0, max 2 |
| **Response** | Variable (e.g. String) that receives the response |
| **State** | State at this point |

Model property by provider type:
| Provider type | Model property |
|---|---|
| Tungsten | **Model** list, set to **Default** = model in **System** > **System settings** > **System** > **Tungsten AI** > **Model**; or choose a model; or inline/String/server variable |
| OpenAI Compatible | **Override model** text; empty = integration-level model; can be a String variable |
| Azure OpenAI | Not available; model is part of the provider URL |
| Custom LLM or AI Agent | Not available |
**Gotchas:** provider names are user-chosen, check the real type in **Integration** > **Generative AI** > **Type**. An inline provider forces an inline model. The model you set overrides the vision model when sending an image, else the standard model. Missing/invalid model is not validated at design or publish; it fails at runtime. On upgrade/import, Tungsten-provider components get **Default**; source **Inline image** becomes **Image**. Adding MCP servers is consent for their tools to run at runtime. An audit entry records each execution with provider and actual model. After export/import the target must have a provider with the same name.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpagenerativeAI.html

## RPA app: Loop activity
Iterates rows of a list in a data object variable.
**Where:** **Add activity** > Loop (Title default "Loop")
- Adding a loop also auto-creates and maps index and row-found variables, and adds a decision with a true path (task for found item, looped back to Loop) and a false path (task when no more items).
| Setting | Options |
|---|---|
| **Data object** | Data object variable (or create; the docs suggest names like LoopIndex, LoopRowFound) |
| **Return** | **Field(s)** (default; map individual fields) or **Object** (map a data object variable to get all data for the found instance) |
| **Go to when an item is found** | **Type** = Task, **Name**, optional **Description** |
| **Go to when no item is found** | Same |
**Gotchas:** removing a Loop node removes unused variables in it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaloopp.html

## Azure blob storage export activity and Azure Storage connection (RPA app and shared)
Exports documents from a document or folder variable to an Azure blob container.
**Where:** **Add activity** > **Type** = **Azure blob storage export**
| Setting | Options / default |
|---|---|
| **Input document/folder** | Document variable (then also a **Mime type**) or folder variable |
| **Azure storage** | Storage integration from TotalAgility Integration, or **Create new** link |
| **Container name** | Dynamic (process/server variable) or static |
| **Export mode** (folder input) | **Folder** (default; merged, compressed file) or **Document** (individual documents) |
| **Export data format** | **CSV file with extracted fields** (default) or **JSON with extracted fields and raw OCR results**; in Folder mode JSON adds output type **Merged file containing all documents** (default) or **Separate file for each document** |
| **Blob name** | Variable or static; in Document mode **Filename** (default) or **Document ID** |
| **Blob URL** | String variable receiving the new blob path |
| **State** | |

**New Azure Storage configuration** dialog: **ID** (not editable after save), **Display name**, **Authorization type**: **Account access key** (default; **Storage account name** + **Account access key**, primary or secondary) or **Shared access signature** (**Blob service SAS URL**; needs Allowed services Blob, resource types Container and Object, permissions Read, Write, Delete, List). **Test connection**, **Save**. Multiple integrations allowed.
**Gotchas:** the Azure storage integration name must match on exporting and importing machines. Access keys grant full control of the storage account.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaazureblobstorageexport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/All_Shared/TAStudio/t_shared_azureblobstorageexport.html

## RPA app: PDF generation and Document conversion activities
| Activity | Settings | Notes |
|---|---|---|
| **PDF generation** | **Input document/folder** (folder = runtime source folder for multiple files), **PDF generation profile**, **State** | Produces PDF output per profile |
| **Document conversion** | **Input document/folder**, **Conversion profile**, **State** (e.g. DOCUMENT CONVERTED) | Recommended only when using file import in a DocAI Studio solution. Its intro sentence wrongly repeats the PDF generation text |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpapdfgeneration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpadocconversion.html

## RPA app: End node
Added from any manual activity: select the activity > on the **Satellite** select the End node > set **Title** (default "End") and **State** > save.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaendnode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentendnode.html

## RPA app: Key data
Variables shown as columns in Job list and Work queue at runtime.
**Where:** **Key Data** tab > **Add** for **Data** > **Add key data** dialog > pick variables on **Data** > toggles **Show in Work queue** / **Show in Jobs** > **Add another** or **Add**; reorder with the handle.
On publish, fields are added as display columns to the work type, work queue queries and job queries.
**Gotchas:** after publishing with key data you cannot remove or reorder existing fields; you can add new ones and reorder those.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpakeydata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentkeydata.html

## RPA app: Collaboration notes
Multi-line notes between citizen and technical developers, shared with Advanced Studio (visible on the **Notes** tab of the business process Modeling bar).
**Where:** **Collaboration** tab > **Add** > **Add collaboration note** > **Note** > **Add**. To action: select note > **Edit collaboration note** > **Actioned** + **Comment** > **Update**.
- List shows text, creator, date; for actioned notes also who/when/comment. An indicator flags unactioned notes; saving/publishing is not blocked by them.
**Gotchas:** notes can only be added/actioned after the solution has been saved or published once. Notes save immediately without a new version. The page mentions "the process associated with the AI Agent", text shared with the AI Agent app.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpacollaborationote.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentcollaborationote.html

## RPA app: Try a workflow solution
**Try** on the ribbon opens the dashboard in a new browser tab in TotalAgility Workspace, without a manual Workspace logon (works even without a valid Workspace session). Return to the designer to change things.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpatryaworkflowsol.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagenttryaworkflowsol.html

## RPA app: Debug a workflow solution
Runs a job of the solution in a debug view with breakpoints.
**Where:** open an RPA solution > **Debug** on the ribbon > **Debug** page
1. Enter initialization variable values. Folder/document initialization variables: **New** (**Browse**; a document variable takes one document as a new instance, a folder variable creates a new folder for multiple documents) or **Existing** (give a document/folder ID or leave empty, which creates an empty folder or a default empty document). Data object initialization variables show controls per field.
2. **Start** opens the workflow in debug mode in a new tab.
3. Select an activity > **Set breakpoint** (red square) / **Remove breakpoint**. Run; execution stops at the next breakpoint; the job only progresses when all dependents are met.
4. At a breakpoint select a node > **Restart next** (execute current node, stop at next) or **Restart here**.
5. Job history: node name, status, resource, date, time spent, cost. **Close** exits.
Debug toolbar (icons, unlabelled in the docs): debug/run, job history, variables (edit values; per-activity inputs/outputs via **Show variables**), milestones (change target/actual date), states (change current state), events (raise an event), job summary (Job ID, primary map name/version, creator, dates, status, activity info), **Re-evaluate Skin** dialog, **Edit Expected Finish Time**, **Edit Floating Role Resources**, **Add Process Design Notes**, zoom, overview panel, fit to screen, vertical orientation, status colour legend, refresh, previous solution.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpadebugwfsol.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentdebugsol.html

## RPA app: manage workflows (modify, delete, lock/unlock, associations)
**Where:** **RPA Workflows** list > context menu of a workflow
| Action | Notes |
|---|---|
| **Edit** (or select the workflow) | Change and save; can also be modified in Advanced Studio |
| **Delete** | Not allowed while the workflow has live jobs. Deleting also removes the process from Advanced Studio System settings |
| **Unlock** / **Lock** | Applies to the workflow, its form (if published) and the business process only, not to work types, work queue queries or job queries. Published workflows are locked by default |
| **Associations** | Unpublished: only business processes. Published: also form, work type, extraction group, classification group, work queue, job queries and forms associated with the application |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpamanagewf.html

## RPA app: round trip with Advanced Studio (Edit in advanced mode)
**Where:** RPA designer > **Edit in advanced mode** (saves the workflow and opens the business process in Advanced Studio); back with **Edit in TotalAgility Studio** in Advanced Studio (saves the process and reopens the RPA designer). Prerequisite: Advanced Studio access.
What survives the round trip:
- Any node type can be added in Advanced Studio and saved/released without breaking the solution; unsupported nodes are read-only in the RPA designer.
- Work type changes are applied automatically on reopen, with the message "The work type associated with the process has been modified since the process was last saved, the process is automatically being updated to reflect these changes." New work type fields are added to key data; removed ones are removed.
- Work type variables appear in RPA; unsupported variable types are read-only.
- States added in Advanced Studio are usable, but you must know their exact names.
- Data models created in Advanced Studio can be used; notes work in both designers.
- Document sets, roles, milestones and process events are not usable in the RPA designer, but those configured in Advanced Studio are retained on re-publish.
- Generated items are listed as hyperlinks in the solution associations and open in Advanced Studio.
**Gotchas:** the switch back to the RPA designer is not offered when editing a standard process.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpamodifywfsol.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentmodifywfsol.html

## RPA and AI Agent apps: export and import a workflow (.zip)
Moves a workflow solution between environments as a .zip package.
**Where:** export from the workflow list > context menu > **Export** > confirm **Yes** > download the .zip. Exports a copy of the latest published version.
Package contents (as applicable): workflow, form, process, category, RPA, create new job form, associated take activity forms, landing page, work type, work queue and job queries, any items used in the process.
Import: **Import** > browse to the .zip. Imports with the process/custom service/business rule exposed for TotalAgility Studio; editable/deletable afterwards.
**Gotchas:** **Export** only exists for workflows with a major version (published, e.g. 1). Workflow .zip files can be imported only through the Studio app, not through Advanced Studio. Import fails if a workflow with the same name or ID exists (names must be unique even with a different ID); an existing item with the same name (e.g. work type) also produces an error.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaexportworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaimportworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentexportworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentimportworkflow.html

## AI Agent app: Rule, True/False Condition, Sub Process, Email, Generative AI, Loop, RPA, Design activities
Same settings and gotchas as the RPA app topics above (Rule, True/False Condition, Sub Process **Static**/**Dynamic** with **Override process**, Email needing SMTP, Generative AI with **Configuration mode**, Model, **Source**, seed, MCP servers, **Temperature**, Loop with **Return**, RPA node robot signature limit, Design with **Implementation note**). Differences: nodes are added below the Start node; the Sub Process page gives the Type default as Manual Task. The AI Agent RPA activity page still says a Start node and an RPA node are added by default (copied from RPA app).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentrule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagenttrueflasecondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentsubprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentemail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentgenerativeAI.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentloop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentrpanode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentdesign.html
