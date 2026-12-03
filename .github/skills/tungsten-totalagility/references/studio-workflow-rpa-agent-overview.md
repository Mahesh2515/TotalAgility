# TotalAgility Studio: Workflow, RPA and AI Agent apps, Overview

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Enable workflow solutions for TotalAgility Studio
- What TotalAgility Studio is and its applications
- Launching TotalAgility Studio and switching designers
- TotalAgility Studio user interface elements
- Tungsten Copilot: opening it and the Workflow designer
- Configure the Generative AI provider (from Copilot)
- Create a workflow using Generative AI (Copilot)
- Configure workflow (Workflow tab), Capture enablement, generated items
- Skins app (Quick Skins)
- Rules app (Quick Rules)
- TotalAgility Studio apps in this lane: how they relate to Advanced Studio
- Business Data app
- Import app (TotalAgility Studio packages)
- Settings (TotalAgility Studio)
- Ch. 13 TotalAgility Studio

## Enable workflow solutions for TotalAgility Studio
Chooses which Advanced Studio processes, business rules and custom services are offered to TotalAgility Studio solutions (DocAI, Workflow, RPA, AI Agent).
**Where:** **System** > **System settings** > **TotalAgility Studio** > **Enabled for use** (dialog **TotalAgility Studio solutions**)
Add: header add icon, pick on **Workflow** list, **Add**, **Save**. Edit: select, edit icon, choose another item, **OK**, **Save**. Delete: select, delete icon, confirm.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysquickcapture.html

## What TotalAgility Studio is and its applications
A suite of simplified web applications for citizen developers to configure processes and Capture items with little or no training. It sits next to Advanced Studio and DocAI Studio as one of three switchable design environments.

| Application | Purpose (per docs) |
|---|---|
| **Tungsten Copilot** | Generate a workflow solution (process plus forms) from a chat request to a Generative AI provider |
| **DocAI Studio** | Build intelligent document solutions: upload and train samples, classify, extract, validate, design workflow |
| **Classification** | Modify existing classification groups |
| **Workflow** | Create a workflow solution |
| **Skins** | Create and modify process skins (variants of a process template) |
| **Rules** | Modify decision table business rules |
| **RPA** | Orchestrate RPA robots in a dedicated workflow |
| **AI Agent** | Build a workflow that uses an AI provider |
| **Business Data** | Update key business data that drives business rule behaviour |
| **Import** | Import a TotalAgility Studio package |
| **Settings** | Create and maintain PDF profiles |

How it differs from Advanced Studio: these pages only say it targets citizen developers with little or no training and lists the apps above. A feature-by-feature comparison is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/c_introTAstudio.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/t_launchTAstudio.html

## Launching TotalAgility Studio and switching designers
Installed automatically with TotalAgility.
**Where:** Start menu **Start** > **All Programs** > **Tungsten TotalAgility** > **TotalAgility Studio**, or URL `http://<servername>/TotalAgility/apps` (user credentials or Windows authentication).
Prerequisites (access rights): **Advanced Studio**, **Process**, **Capture design** (Access control list), **Work type**. Creating a new resource inside Workflow or RPA also needs access to **Resources**. Opening the Advanced Studio or DocAI Studio link needs access permission to "Designer".
Home page cards/menus: **Tungsten Copilot**, **DocAI**, **Classification**, **Workflow**, **Skins**, **Rules**, **RPA**, **AI Agent**, **Business Data**, **Import** (the table describes Skins, Business Data and Import as menus and the others as menu/card). Tungsten Copilot requires an AI provider integration already configured in Advanced Studio, otherwise you are prompted to configure one.
Designer switcher (top right): **Advanced Studio**, **DocAI Studio**, **TotalAgility Studio**.
**Gotchas:**
- The most recently opened designer is saved in the database as the default designer; afterwards all designer links redirect to that designer's home page, and refreshing any open designer tab shows the default designer's home page.
- **Home** returns to the Home page from any page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/t_launchTAstudio.html

## TotalAgility Studio user interface elements
Common header and list controls across the Studio apps.

| Element | Behaviour |
|---|---|
| Product name in header | Returns to Home |
| **Help** | Opens TotalAgility Studio Help |
| Logged-on user's name | **Profile**, **Logout** |
| **Refresh** | Redisplay new or changed items |
| Import button | Pick an existing workflow solution from Windows Explorer; only in DocAI Studio, Workflow, RPA and AI Agent |
| **New** | Create a solution; only in DocAI Studio, Workflow, RPA, AI Agent and Skins |
| Category list | Categories the user can access; working category preselected |
| Search field | Find by name; empty list when nothing matches; clearing shows all items of the working category |
| Open Workspace button | Opens TotalAgility Workspace in a new tab to process published items |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/c_userinterfaceTAstudio.html

## Tungsten Copilot: opening it and the Workflow designer
Copilot generates a Workflow solution (process and associated forms) from information given to an AI provider.
**Where:** **Tungsten Copilot** card on the Home page of Advanced Studio or TotalAgility Studio, or the **Tungsten Copilot** menu. Opens the Workflow designer with the **Chat with Copilot** floating window.
Designer elements: **Workflow tab** (design), **Generate button** (generate the workflow), **Properties panel**, **Chat with Copilot window** (type a request such as "Automate the loan application process", press Enter or the Return icon).
Prerequisite: AI provider integration configured in Advanced Studio; if missing you can configure it from Copilot (next topic).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Copilot/c_copilotinTotalAgilityStudio.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Copilot/t_copilotgetstarted.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Copilot/c_workflowdesignerinterface.html

## Configure the Generative AI provider (from Copilot)
Prompted on first opening Tungsten Copilot if no provider exists. Select **Configure** to open **New AI provider configuration**; choose a **Type**. The provider then appears in Advanced Studio under **Integration** menu > **Generative AI providers**; stored API keys are encrypted and only the last five digits are shown.
Standard model = no image input; Vision model = image input. If vision is not configured or the model cannot take images, an error appears.

OpenAI (default type):

| Setting | Notes / default |
|---|---|
| **ID** | Unique ID |
| **Display name** | Name in lists |
| **Use legacy function syntax** | Default selected, read-only |
| **Copilot for development** | Read-only, selected; at least one provider must be the Copilot. Only one provider (OpenAI or Azure OpenAI) can be Copilot for development |
| **Copilot for extraction** | Default clear. Only one provider (OpenAI or Azure OpenAI) can be the extraction Copilot |
| Standard **API URL** | Provider URL |
| **Authentication** | **API key** or **OAuth** (an OAuth server configured in TotalAgility; access token fetched, put in Authorization header and refreshed per the OAuth server's refresh interval) |
| **Model** | e.g. gpt-3.5-turbo |
| **Temperature** | Default 0.5, min 0, max 2 |
| **Reasoning effort** | Optional. **Auto** (default), **None**, **Low**, **Medium**, **High**, **Extra High** |
| **Timeout in seconds** | Default 300, min 120, max 3600 |
| **Retry count** | Default 5, min 0, max 100 |
| Vision **Model** | Optional, e.g. gpt-4-vision-preview |
| **Token limit** (vision) | Default 3000 |
| Vision timeout / retry | Same defaults and ranges as standard |

Reasoning effort rules: OpenAI with Copilot for development (process or form creation) and MCP server interactions: set **None** when functions or tools are used. Azure OpenAI: parameter is excluded automatically whenever functions or tools are used (not allowed together). Non-reasoning models: use **Auto**.
Timeout and retry apply to Copilot, Copilot for extraction, dashboard insights, Copilot insights and vision usage.

**Azure OpenAI**: same settings as OpenAI; model is not needed (not used by Azure); an API version in the URL is ignored, TotalAgility picks the API version.

**Custom LLM**: **ID**, **Display name**, **Process** = a custom service or synchronous process with variables:

| Variable | Type | Initialization |
|---|---|---|
| Input Prompt (in) | String | Yes |
| Temperature (in) | Double | Yes |
| Output (out) | String | No |

**AI Agent** type: **ID**, **Display name**, **Process** with inputs Input Prompt (String), Seed (String), Temperature (Double), Use seed (Bool), all initialized; outputs Output (String), Error Raised (Bool), Status Code (Short), Error Message (String).
For both, **Create new process** auto-creates a synchronous process with the right variables.
**Gotchas:** a process configured as a Custom LLM or AI Agent provider cannot be deleted. Finish with **Save** then **OK**; you return to Copilot.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Copilot/t_copilotconfigGenAI.html

## Create a workflow using Generative AI (Copilot)
**Where:** **Workflows** page > **Create new workflow**, or the **Tungsten Copilot** card (opens the Workflows page in a new tab with the chat window).
Inputs to the chat:
- Plain text, e.g. "Approve expense claim".
- Images via the attachment icon: JPEG, PNG, JPG, GIF, WebP (image content passed to the provider; unsupported type gives an error). Only some models accept images; the stated supported model is "gpt-4-vision-preview".
- Files: .xml, .csv, .txt (the file text is passed; the vision model is not supported for file-based requests).
Output: a workflow on the Workflow tab plus a Workflow details tab (editable name, read-only data, default property values), and a chat prompt offering to generate the solution (forms, queries and more) or request changes.

| Action | How |
|---|---|
| Change the workflow | Type a change request (e.g. add a notification step) or attach another image to recreate it |
| Generate the solution | **Accept solution** in the chat or **Generate** on the ribbon; redirect after 5 seconds; solution opens locked in the Workflow designer and is edited/published like any workflow; an audit log entry records it was generated with Generative AI |
| Start again | **Clear & Start over** |
Close with **Close**; the solution appears on the Workflows list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Copilot/t_copilotcreateworkflow.html

## Configure workflow (Workflow tab), Capture enablement, generated items
Start node added by default (title **Start**, editable). Add nodes under it via the **Add activity** dialog. Node types:
Task, Rule, Condition, True/False Condition, Sub Process, Email, Generative AI, Loop, Custom service, RPA, Design,
Expression, Azure blob storage export, Capture activities, Classification, Validation, Extraction, Document Review,
Image processing, Delete documents, Verification, Scan, PDF generation. Add an end node.
Capture: select the process (not a node) > Properties > **Classification group** > **Initialize from scan**. Exactly one Document
or Folder variable must be an initialization variable, else save/publish error.
On **Publish**: "Create new job" form generated (or "Scan create new job" when Initialize from scan), shown in **Job creation
form** with **Open form**, **Regenerate**, **Clear**.
| Form option | Notes |
|---|---|
| **Open form** | Opens in Advanced Studio; needs Advanced Studio access. |
| **Regenerate** | Not offered if data object initialization parameters change or a data object variable is initialized; then clear and generate. Initialization data object variable: only Open form and Clear. |
| **Clear** | Yes deletes the form; No keeps it but clears the property (regenerate then needs a unique name, enter one and **Generate**). |
Items go into the category from settings. An activity form is generated for any task with a parent-level data object
variable as input or output. Generated processes become reusable in TotalAgility Studio and appear in the Workflow
solutions list in Advanced Studio (System > System settings > Apps > Enabled for use); a process with only one folder
initialization variable is added to the DocAI list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfconfig.html

## Skins app (Quick Skins)
Creates skins (variants) of process templates built in Advanced Studio.
**Where:** TotalAgility Studio > **Skins** menu; or `http://<server name>/TotalAgility/designer/#/quickskins/home`. Needs access to Advanced Studio and Process.
List: templates with Name, Locked by, Last modified by, Last modified date, Version, Action; expand for skins; filter by Type
(Business process, Case definition, Case fragment) or Category; search.
Create: **New** or template context menu **Create new skin** > **Name**, optional **Description**, **Template** (read-only if
started from a template), **Override duration** (Days/Hours/Minutes/Seconds; otherwise template duration), **Rule** +
**Validate**. Per activity (double-click or edit icon > Edit activity properties): name, target duration, resources for manual
activities, process for embedded process nodes; Generative AI activities: **Provider** and **Model** overridable, inline values only. **Save**.
Saving keeps properties not editable in this designer (e.g. .NET node configuration).
Manage: modify name, description, activity details (not the template); **Lock**/**Unlock**; **Delete** (confirm).
**Gotchas:** the create page has two contradictory sentences about .NET configuration (one says not accessible in this designer, the other "not accessible in the TotalAgility Advanced Studio").
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Skins/c_qshome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Skins/t_logonqskin.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Skins/t_createqskin.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Skins/t_quickskinsmanage.html

## Rules app (Quick Rules)
Edits and unlocks existing decision table and work queue automation business rules created in Advanced Studio; cannot create rules.
**Where:** **Rules** card or menu; or `http://<server name>/TotalAgility/designer/#/quickbusinessrule/home`. Needs Advanced Studio and Process access.
Steps: select the rule (opens in new tab) > **Business rules** tab: change conditions, include/exclude the else condition >
**Business data** tab: select item > Edit business data > change value (name and type are fixed) > **Update** > **Save**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Rules/c_quickrule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Rules/t_logonqrules.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Rules/t_managequickules.html

## TotalAgility Studio apps in this lane: how they relate to Advanced Studio
The RPA app and AI Agent app build a workflow solution in a guided designer. Publishing generates ordinary TotalAgility items (business process, create new job form, activity forms, work type, work queue queries, job queries) that open and can be extended in TotalAgility Advanced Studio via **Edit in advanced mode**; processes they create become reusable in TotalAgility Studio. Business Data, Import and Settings are smaller apps of TotalAgility Studio. Many settings defer to Advanced Studio Help. A general comparison of TotalAgility Studio versus Advanced Studio is not stated in my pages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpaworkflowconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/AIAgent/t_aiagentcreateworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/RPA/t_rpamodifywfsol.html

## Business Data app
Lets business users change business data values (business parameters, e.g. a loan interest rate) of rules built in Advanced Studio without editing the rule.
**Prerequisites:** access to Advanced Studio and Process (see "Access control list").
**Where:** **Start** > **All Programs** > **Tungsten TotalAgility** > **TotalAgility Studio** > **Business Data** card or navigation menu; or URL `http://<server name>/TotalAgility/designer/#/quickbusinessdata/home` (user credentials or Windows authentication).
- The list shows business data from Advanced Studio for business rules, decision trees, decision tables and work queue automation: Name, Locked by, Last modified by, Last modified date, Version, Action. Selecting an item opens its business data in a new tab.
- Modify: select item (e.g. a Flow rule) > context menu of the business data > **Edit** > **Edit business data** dialog > change value > **Save**.
**Gotchas:** you cannot create business data here, only change values. Editing works without Designer or Business Rule access control list permissions. Saving changes only the value and does not change the business rule version. If the rule is locked by someone else: "The business rule is locked by another resource; it will be opened read-only."
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Businessdata/c_businessdata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Businessdata/t_logonbusinessdata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Businessdata/t_managebusinessdata.html

## Import app (TotalAgility Studio packages)
Imports TotalAgility Studio package zip files between installations.
**Where:** **Start** > **All Programs** > **Tungsten TotalAgility** > **TotalAgility Studio** > **Import** in the navigation menu; or URL `http://<server name>/TotalAgility/designer/#/quickimport/home`
1. **Browse** to the package zip (or drag it onto the Import field). The solution type is detected. Tabs: **Main view** (the main solution) and **Overview** (selected items plus associated items to import).
2. **Import**.
**Gotchas:** non-Studio packages are rejected with "This package cannot be imported via TotalAgility Studio." Re-importing an existing package: "The solution already exists and was not imported." No overwrite or merge option is described.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Import/c_import.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Import/t_logontotalagilityimport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Import/t_importtaappspackage.html

## Settings (TotalAgility Studio)
Create, modify, copy and delete PDF profiles used in solutions (e.g. by the PDF generation activity). Details are deferred to Advanced Studio Help; nothing else is stated.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/c_settings.html

## Ch. 13 TotalAgility Studio
In TotalAgility Studio you can deploy a Studio solution to another server and compare a solution before deploying it. (Which solutions are available in Studio is set under System settings > TotalAgility Studio, in part 2.)
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
