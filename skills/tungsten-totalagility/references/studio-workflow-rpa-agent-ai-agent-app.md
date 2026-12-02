# TotalAgility Studio: Workflow, RPA and AI Agent apps, AI agent app

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- AI Agent app: what it is, prerequisites, logon, home page
- AI Agent app: designer tabs, buttons and element editing
- AI Agent app: create, save and publish an AI Agent workflow
- AI Agent app: Agent details
- Create variables (AI Agent app, shared TotalAgility Studio page)
- AI Agent app: workflow settings
- AI Agent app: Classification and Extraction activities
- AI Agent app: Custom service activity
- AI Agent app: manage workflows and publish result

## AI Agent app: what it is, prerequisites, logon, home page
AI Agent builds an AI agent as a dedicated workflow that uses an AI provider, working like a Custom LLM but fully customizable. Installed automatically with TotalAgility under TotalAgility Studio.
**Prerequisites:** permission to create an AI Agent workflow; **Read write** on the Resources area to create resources; access to Advanced Studio and to the process and work type areas (see "Access control list" in Advanced Studio Help).
**Where:** **Start** > **All Programs** > **Tungsten TotalAgility** > **TotalAgility Studio** > **AI Agent** card or menu; or URL `http://<TotalAgility server hostname or IP>/TotalAgility/Designer/#/quickaigent` (user credentials or Windows authentication).
Home list columns: **Name** (link opens it), **Locked by**, **Last modified by**, **Last modified date**, **Version**. Context menu: **Edit**, **Delete** (with confirmation), **Unlock** (released agents are locked by default), **Associations** (empty if none). **Create new AI Agent** becomes **New** (beside **Refresh**) once agents exist. The logo returns to Home.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/c_aiagentintro.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentlogon.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/c_aiagentuserInterface.html

## AI Agent app: designer tabs, buttons and element editing
| Tab / button | Purpose |
|---|---|
| **Agent details tab** | Agent details, variables, workflow settings |
| **Workflow tab** | Design the flow |
| **Key Data tab** | Columns for Job list and Work queue |
| **Collaboration tab** | Notes to other developers |
| **Save button** | Saves as minor version (e.g. 0.1) |
| **Publish button** | Releases as major version (e.g. 1) |
| **Try button** | Only shown when modifying a solution published at least once |
| **Debug button** | Only shown with Advanced Studio access |
| **Close button** | Closes without saving |
Editing elements: drag a node's connector icon onto another node to connect; delete a connector via the delete icon on its Satellite link; insert after a node with the add icon, or between two nodes with the add icon on the connector. Insertable: Rule, True/False condition, Sub process, Email, Generative AI, Loop, RPA, Design, Classification, Extraction, Expression, Custom service; then an end node; save.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/c_aiagentdesigner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentworkwithelements.html

## AI Agent app: create, save and publish an AI Agent workflow
**Where:** AI Agents page > **Create new AI Agent** (opens in a new tab) or **New**
Order: Agent details > variables > workflow settings > workflow > key data > collaboration note > save/publish. A red dot on a tab marks incomplete or invalid configuration.
- **Save**: stored in the current user's working category as version 0.01 (minor).
- **Publish** creates and releases: the solution (major version 1); the AI Agent business process plus work type, work queue queries and job queries; a form with a Generative AI chat control (header and provider set to the solution name, search type Generative AI); in Advanced Studio the AI provider under **Integration** > **Generative AI**, and the process listed under **System** > **System settings** > **TotalAgility Studio** > **Enabled for use** (TotalAgility Studio solutions dialog under DocAI, Workflow, RPA and AI Agent); an audit log entry.
- Artifacts are named after the agent plus the item name (e.g. QAIagent1 gives 'QAIagent1.form').
**Gotchas:** if a process, form, work type, work queue query or job query already has the name, you must choose another. In the workflow designer a new agent starts with only a Start node (no RPA node, unlike the RPA app); its configure page lists Classification, Extraction and Custom Service but omits Task and Condition, while other AI Agent pages still refer to both (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentcreateworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentconfigworkflow.html

## AI Agent app: Agent details
**Where:** **Agent details** tab (the page also calls it Workflow details tab)
| Field | Notes |
|---|---|
| **Name** | Unique; also names generated business process, form, work type, work queue query, job query (a work queue query and a job query may share a name) |
| **Description** | Prefilled; up to 150 characters |
| **Expected duration** | Optional; amber threshold = 50% on publish, updated only on publish |
| **Image** | Pick existing or **New** > **Upload images** (**Category**, **Browse** or drag, **Overwrite existing files**, **Description**, **Save**, **Finish**). Shown next to the title in Workspace |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentdetails.html

## Create variables (AI Agent app, shared TotalAgility Studio page)
**Where:** **Agent Details** tab > **New** next to **Data** > **New** dialog (shared page: Workflow details tab)
- **Name** (unique identifier defaults to the name, editable). Names must be unique across types.
- **Description** (shared page only; optional): explains the variable's purpose; useful when the process is exposed as a tool on the TotalAgility MCP Server, where it tells the LLM what data is required. Variables from versions before the upgrade have empty descriptions.
- **Type**: **Bool**, **Data object**, **Date**, **Decimal**, **Document**, **Folder**, **Numeric**, **String**.
- Date: **Value is optional** checkbox: selected = nullable date variable on publish; cleared = date variable with current default. Cannot switch after publishing.
- **Value**, **Initialization** (makes it an initialization variable, i.e. data needed to submit a new request).
Display properties (Bool, Data object, Date, Decimal, Numeric, String): **Label text** (not for Data object), plus:
| Type | Properties / defaults |
|---|---|
| Data object | **Value** = server or local data model |
| Date | **Show time**; **Min date** / **Max date** via calendar or fx with `@Today` macro (e.g. @Today+5) |
| Decimal | **Min value** / **Max value** (defaults -900719925474 / 900719925474); **Decimal precision** (default 2) |
| Numeric | **Min value** / **Max value** (defaults -2147483648 / 2147483647) |
| String | **Input type**: **Single line**, **Multi line**, **Drop down** (**Data source**: **Lookup** or **Custom** values with **Default**), **Email**; **Max length** (default 10,000); **Mandatory** |
- **Add another** / **Add and close**. **Set display order** > **Display order** dialog reorders initialization variables (effective after first publish). New variables are also outputs: **Outputs** > **Output variables** dialog to reorder or clear **Output** to exclude.
- When an AI Agent is created from the Advanced Studio quick link, standard input/output variables are created automatically; their names are editable but order is fixed; added variables go to the end and can be reordered.
- Folder/Document variables: Document defaults to **Default Document**; a process with them gets a **File upload** control on its form.
**Gotchas:** on publish, process variables are created plus those marked as initialization variables. Folder and document variables cannot be used as key data or in a condition node.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentcreatevariables.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/All_Shared/TAStudio/t_shared_createvariables.html

## AI Agent app: workflow settings
Identical to the RPA app settings (see "RPA app: workflow settings"): **Category** (default **Working category**), **Landing page**, **Who can modify this solution** (**Full control** / **Read write** / **Read**, default **Everyone**), **Who can use this solution** (default creator), **New Group**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagenteditsettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/All_Shared/TAStudio/t_shared_editqwsettings.html

## AI Agent app: Classification and Extraction activities
| Activity | Required input | Error if missing | Other |
|---|---|---|---|
| **Classification** (Title default "Classification") | **Input folder** (folder variable) | "An input folder variable must be selected." | **State** |
| **Extraction** (Title default "Extraction") | **Input document/folder** (folder or document variable) | "An input folder or document variable must be selected." | **State** |
**Gotchas:** the pages do not say which classification/extraction model or group is used or how it is chosen: Not stated in the docs. (Published workflow associations do list extraction group and classification group.)
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentclassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentextraction.html

## AI Agent app: Custom service activity
Calls a custom service defined in Advanced Studio.
**Prerequisites:** in Advanced Studio, custom service groups, custom services, and the image (see "Create a custom service group", "Create a custom service", "Properties of a custom service" in Advanced Studio Help).
**Where:** add icon below the Start node or another node > **Add activity** > **Type** = the custom service group (Title defaults to the group name)
- **Custom service**: the service to run.
- Map input and output variables to process or server variables (or create new ones).
- **State**: e.g. ORDER CONFIRMED; reusable; dashboard shows state chart.
**Gotchas:** Advanced Studio associations for the custom service list the process generated by the workflow.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentcustomservice.html

## AI Agent app: manage workflows and publish result
**Where:** **AI Agents** workflow list > context menu: **Edit**, **Delete**, **Unlock** / **Lock**, **Associations**. Same rules as the RPA app (no delete with live jobs; delete also removes the process from Advanced Studio System settings; lock applies to workflow, form, business process only; published = locked).
- **Associations** lists process, form, work type, work queue query, job query and Generative AI provider; select an item to edit it. The generated form opens in the designer with Copilot insights settings:
| Setting | Value |
|---|---|
| Insights type | Generative AI |
| Provider | AI Agent |
| Source | Text |
| Document | Web capture control |
- **Publish** (dedicated page): solution released as major version 1.0.0; business process released; work type, work queue queries, job queries generated; a new job form with a Generative AI chat control (header and provider = solution name, search type Generative AI); provider added under **Integration** > **Generative AI**; audit log entry.
**Gotchas:** the publish page and the create page disagree: publish page says the process is listed under **System** > **System settings** > **Apps** in the Workflow/RPA solutions application and the job form is named 'QAIagent1CNJ.form'; the create page says **System** > **System settings** > **TotalAgility Studio** > **Enabled for use** and 'QAIagent1.form'. Name clashes with existing process, form, work type, work queue query or job query must be resolved by renaming.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentmanage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentpublishsolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentcreateworkflow.html
