# Product map: Advanced studio basics

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Advanced Studio orientation and logon
- Home page and design environment switcher
- Recent items
- Edit profile (working category, GitHub working folder)
- List pages and locating items
- Lock, unlock, open, modify, delete, close
- Tags
- Restarting TotalAgility services
- Common icons and Copilot chat
- Name conventions and maximum lengths
- Licensing tiers
- References index and third-party OCR samples
- Data access and getting help

## Advanced Studio orientation and logon
Advanced Studio is the main design environment for capture-enabled process solutions. The help's top-level areas: basics, Workflow, User Interface, Capture, Resources, Import, Export, Translation, Queries, Monitoring, System data, Integration, Packages, TotalAgility Studio, System, Testing, Insight. Built-in integrations named in the intro: Generative AI (OpenAI-hosted GPT models generate workflows and their forms from a description), AI Knowledge Base (uploaded content stored in Azure Search, queried by an LLM), SharePoint, OpenText Content Manager, Exchange, RPA, OAuth servers, SignDoc, CMIS, Dynamics CRM.
Logon and sessions (Windows Authentication):
- Each Studio session gets an ID.
- If **Allow multiple user logons** is on (**System › System settings › Logon and authentication › Password and logon**), a second logon opens a second session and both keep working.
- If it is off, you may overwrite your session; the old one becomes invalid.
- After the session timeout the Studio prompts you on your next action.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_introduction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_ta_logon.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_getstart.html

## Home page and design environment switcher
**Where:** default page after logon; Tungsten logo or **Home** returns to it.
| Element | What it does |
|---|---|
| Header bar | Logo, app name, user menu (**Profile**, **Logout**), help icon |
| Navigation bar | Left vertical menus to design, import/export and manage items |
| Cards | **Get started with Copilot** (Generative AI generates Workflow solutions; needs access permissions for TotalAgility Studio in system settings), **DocAI Studio**, **Design a process**, **Design a case**, **Design a business rule**, **Design a form**, **Design an extraction group** |
| Design environment list (top right) | Switch between **TotalAgility Advanced Studio**, **DocAI Studio**, **TotalAgility Studio** |
| **View recent items** | Opens Recent items |
| **Don't show this page next time** | Lands you on Recent items at Home and on every logon; saved to your profile |
**Gotchas:** The last designer you switch to becomes your default designer. Opening TotalAgility Studio needs access permission to "Advanced Studio" (Access control list in Access settings).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_home.html

## Recent items
List of items the logged-on user recently opened; maximum 30 items. Sort by name, type, last accessed; **Filter** by **Name**, **Type**, **Last accessed**; open directly; **Refresh**; **Clear** empties the list. Design environment list is also on this page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_recentitems.html

## Edit profile (working category, GitHub working folder)
**Where:** header bar › user name › **Profile** (opens **Edit profile**).
| Setting | Notes |
|---|---|
| **Display name**, **Working category** | Working category is the default category filter on every list page |
| **GitHub working folder** | Only for a resource configured to a GitHub repository. Lists working folders added to GitHub; defaults to the folder of the latest package added to GitHub; empty if none was set when adding the package. Can also be set in resource properties (both places stay in sync) |
| **Show recent items on logon** | Max 30 items |
| **Change password** | |
| Profile picture (**Browse** / **Remove**) | Shown in the title bar and at runtime in Work queue **Assigned To**, Job **Creator** and **Owner**, Workload **Assigned To**. Standard image shown if none, if the resource is a group, or if data is in the archived database |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_editprofile.html

## List pages and locating items
Every navigation menu opens a list page: **New**, the item list (name, type, locked by, last modified by, last modified date, template, version; alphabetical by default, sort by any column), **Refresh** (needed when several users work in the same menu), **Category** filter, **Search** by name, per-item context menu, loading indicator.
- **Category** shows only categories you can access; your working category is preselected; **All** lists everything but is not offered when creating or modifying an artifact.
- Clearing Search then refreshing returns the working-category list.
- Nested lists (case definitions, fragments, form variants, document/activity variants, field zoom settings): search returns matches at every level; a child's tooltip shows its parent name.
- Example, **Workflow > Business processes**: **Type** filter (business process, case definition, case fragment). Context menu: **Copy**, **Delete**, **Versions**, **Lock/Unlock**, **Debug**, **Generate CNJ form**, **Generate scan CNJ form**, **Generate device CNJ form**, **Generate activity forms**, **Generate multiview activity forms**, **Compare**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_list.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_locateitem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_commonprocedures.html

## Lock, unlock, open, modify, delete, close
- A new item is locked automatically to its creator. Others open it read-only (properties visible) and must unlock it to edit, which needs access permissions (Access control list). Lockable: processes, forms, extraction groups, folder types, classification groups, packages and more.
- Unlock/lock: list page › item context menu › **Unlock** / **Lock**; or **Close and unlock** on the Modeling bar.
- Track locks with Lock status search (by item name, type, locking resource).
- Read-only happens when you have only Read access, the item is locked by another user, or it is open but not locked.
- Opening an item from a list opens it in a new browser tab.
- Delete: context menu › **Delete** › **Yes**. Deleting a process deletes all its lower versions.
- Close a dialog with **Cancel** or Esc; unsaved changes prompt a save.
- Invalid field values are highlighted red; tabs holding invalid fields have highlighted headers.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_lockorunlockanitem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_openmodifyitem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_deleteitem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_closedialog.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_errorhandling.html

## Tags
Free-text labels that make items easier to find.
**Where:** open the item › **File > Info** › **Tags** › **Create new** or **Add** (then **Add all**, **Done**).
Taggable: processes (all types), skins, business rules, forms, form templates, extraction groups, classification groups, folder types, data models.
**Gotchas:**
- Only saved or released items can be tagged; multiple tags per item.
- **Tag text** is unique system-wide, max 30 characters, spaces allowed.
- Tags apply to all versions; adding or removing a tag does not change the version number.
- Tags cannot be renamed; they can be deleted, but not while in use.
- Read-only items show tags but cannot change them.
- Exporting or importing a tag (alone or in a package) automatically exports or imports the tagged items. If the tag already exists on the target, it is not imported.
- GitHub: tagging a process, business flow rule, decision tree, decision table, custom service, extraction group or classification group that is in GitHub but not checked out (or checked out by someone else) shows a warning; **OK** creates the tag without a version increase.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_taganitem.html

## Restarting TotalAgility services
Some changes only apply after restarting services (via `services.msc`).
| Service | Does |
|---|---|
| **Tungsten TotalAgility Core Worker service** | Automatic activities, message import, job creation, scheduled tasks |
| **Tungsten TotalAgility Streaming service** | Import/export of large data volumes |
| Application pool | Restart with `iisreset` |
Starting the Core Worker, Transformation and Export services writes a row per service in the Machine Names table (Machine ID, Machine Name, Service Type) with status "active"; stopping sets "inactive", as does exceeding the **Heartbeat inactive interval** (System settings > System > General).
**Gotchas:** Windows-server procedure; relevance to cloud tenants is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_startandstoptaservice.html

## Common icons and Copilot chat
| Name | Icon | Notes |
|---|---|---|
| **Add** | icon not named in the help | Adds an item such as milestones, states |
| **Delete** | icon not named in the help | Deletes the selected item |
| **Search** | view | Searches for an item |
| **Undo** | icon not named in the help | Reverts the most recent change |
| **Redo** | icon not named in the help | Restores a change reverted by Undo |
| **Refresh** | icon not named in the help | Refreshes the window and shows newly added items |
| **Edit / Update** | icon not named in the help | Edits or updates an item |
| **Zoom in** | zoom in | Close-up view of a process or form |
| **Zoom out** | zoom out | Broader view of a process or form |
| **Chat with Copilot** | purple | Bottom right of the designer; available for processes, cases, case fragments, custom services, flow rules, decision trees, data models and forms |
| **Image** | accent-blue | Upload an image as Copilot input, in the Chat with Copilot input box; processes, cases, case fragments and forms only |
| **Return** | accent-blue | Submits the request, in the Chat with Copilot input box |
| **AI** | mark ai | Marks AI features, often with a Learn more about the use of AI link (responsible-AI statement) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_commonicons.html

## Name conventions and maximum lengths
| Item | Rule |
|---|---|
| Form name | Cannot contain \ ? / : * " < > \| % # & ( ) + $ £ € ^ - { } [ ] @ ~ _ , ! ¬ ` ; cannot be a reserved Windows name (AUX, COM1-COM9, CON, CLOCK$, LPT1-LPT9) |
| Document type name | Max 80 characters when the document form is generated at runtime; for longer names create the document form manually and assign it to the extraction group |
| Display name of folder/document type fields | Not empty, duplicates allowed, may start with a number, special characters allowed, max 50 |
| Process/server variable ID | Not empty, must not match a system variable ID, may contain _ and GUIDs, no special characters (including . and '), max 40 |
| Process/server variable display name | Not empty, must not match a system variable, special characters allowed, max 50 |
| Form variable display name | Not empty, letters/numbers/underscores, no max; form variables have no ID |
| Variable label text | Max 255 |
| Resource username and display name | Max 256 (but the individual resource page says username max 56) |
| Case reference | Max 50 |
| Transformation Designer item names (classes, folders, training folders, fields, formatters, locators and subfields, Document Review scripted and validation rules) | Only A-Z, a-z, 0-9, _, and listed accented letters (incl. äöüÄÖÜß); cannot start with a number; no spaces or \ / : * ? < > \| |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_nameconvention.html

## Licensing tiers
| Tier | Includes |
|---|---|
| Standard | DocAI (classify, extract, validate, export documents); in a tenant environment also Integration Server for importing files from on-premise systems |
| Advanced | Standard plus the full TotalAgility suite (process orchestration and automation) |
| Enterprise | Advanced plus knowledge base capabilities |
Log out: title bar › username › **Logout**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_tieredlicensing.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_logoutTA.html

## References index and third-party OCR samples
The References section lists: sample processes for external extraction, email conversion use cases, normalization and conversion formats, Document Converter and Message Connector formats, PDF output formats, conversion error codes, bar code identifiers, MIME types.
Third-party extraction samples show how to set document fields from an external OCR service's JSON instead of Transformation Server. Packages are in the install files at `\\TotalAgilityInstall\Sample Processes\Third Party Data Extraction`.
| Package | Contents |
|---|---|
| Azure AI Document Intelligence Package.zip | Category Data Extraction > Azure AI Document Intelligence; processes Azure AI Receipt and AzureAI Driving License (prebuilt-receipt and prebuilt-idDocument, API 3.1) plus supporting processes; extraction group ThirdPartyExtraction; classification group ThirdPartyExtractionCG; Scan/VRS profile Third Party Data Extraction Profile; global data models AzureAIReceipt_Global, AzureAIDriverLicense_Global, DocumentFields; scan and validation forms |
| Google Cloud Document AI Package.zip | Category Data Extraction > Google Document AI; processes GoogleDocumentAI Payslip and GoogleDocumentAI Receipt; same extraction/classification group and profile; data model GoogleDocumentAI_Extraction_Global |
Sample flow: extraction activity sets a data object from canned JSON (real use would call the service) › Process Receipt Extraction Results populates document fields › Clear down raw data › Validate. Google responses are generic entity lists, so the process keeps an entity-name to field-name mapping.
**Gotchas:** The samples only work with their bundled images (coffee-chain-receipt-sample.jpg, laura-wilson-driving-license-sample.jpg, googlePaySlip.png); they do not call the services.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_references.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_sample_thirdpartydataextraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_sample_thirdparty_azureaidocint.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_sample_thirdparty_googleclouddocai.html

## Data access and getting help
Your solution data and artifacts (processes, forms, DLLs, resources, business monitoring, system values) can be exported at any time with Packages. Professional Services handle data-export engagements (contact given on the page). Knowledge Portal: https://knowledge.tungstenautomation.com/ (search, documentation, release news, links to Community, Customer Portal, Partner Portal, support policies).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/c_accessyourdata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/c_gettinghelp.html
