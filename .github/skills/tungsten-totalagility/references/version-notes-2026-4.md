# Version notes: 2026 (part 4)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- 2026.4 Release overview and version strings
- 2026.4 Capture, IDP, DocAI Studio and Transformation Designer
- 2026.4 AI: MCP server, consent, benchmarking and model overrides
- 2026.4 Workflow, data, forms and integration
- 2026.4 Administration, Tenant Management System and Import Connector
- 2026.4 Documentation set changes
- 2026.4 Changes in behavior, resolved and known issues

## 2026.4 Release overview and version strings
2026.4 themes: classification benchmarking, inline validation rules, export to local drive/share, expanded MCP, AI benchmarking, Generative AI provider/model overrides, JSON-driven data models, security, accessibility, usability. What's new lists: IDP enhancements, improved agentic infrastructure, general enhancements, Transformation Designer enhancements, usability enhancements.

| Item | Value |
|---|---|
| 2026.4 build | `2026.4.0.0.88` |
| Where to check build | **System** > **System settings**, bottom right; page says the last two digits are the build number |
| System requirements | Pointer to the **Technical Specifications** document on the 2026.4 Product Documentation page |
| Security enhancements | Generic statement only |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_aboutthisrelease.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_whatsnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_versioninformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_systemrequirementsRN.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_securityenhancement.html

## 2026.4 Capture, IDP, DocAI Studio and Transformation Designer
| Feature | What it does |
|---|---|
| Classification benchmarking | Upload test documents to the correct class; DocAI Studio shows accuracy with a confusion matrix; solutions overview lists the latest classification score per solution as one f1-score. |
| Save to Local Drive/Share activity | New automatic activity in the **Capture** group of the activity palette (Advanced Studio and TotalAgility Studio) that writes processed documents and extracted OCR data to a local drive or network share. In DocAI Studio a new **Local Drive / Share** export channel in the Document Export step (next to None, Download, Azure Blob Storage, REST API). |
| Inline rules for validation and formatting | In-context editor on a document field or document type in DocAI Studio; no reusable business rule needed. Standard-tier users' only rule-authoring option; reusable/advanced rules stay in Advanced Studio. Also available in an Extraction group in Advanced Studio. |
| Microsoft layout data in Copilot for Extraction | Table detection for AI Table extraction can use the proprietary model (conservative, no false positives) or Azure AI Document Intelligence Layout models, via a DocAI Studio setting; useful when lists must be extracted as tables. |
| TD table extraction using layout data | With Azure AI Document Intelligence (prebuilt-read model) as recognition provider, the table returned by that model can be used for table detection. |
| TD session lock | UI locks after a configurable inactivity period; re-authenticate to resume with state restored. |
| TD knowledge base encryption | Faster project load. Projects from before 2026.4: extraction.dat is upgraded automatically on first open; save the project before editing. New **Upgrade All** button on the **Knowledge Base** tab of trainable group locators (Amount Group Locator, Invoice Group Locator, Order Group Locator, Trainable Group Locator) upgrades all knowledge bases in the project at once. |
| Separation profile bar codes | New **Advanced** tab for Code 39 and Data Matrix settings as a JSON string. |
| Scanner timeout | **Scanner timeout connection** setting on the Scan/VRS profile: wait time for a busy or initializing scanner. |
| SDK page images | `GetPageImageByIndex` (Stream) and `GetPageImageByIndexAsBase64` (String) return a page image by page index instead of page ID. |
| DocAI Studio usability | Modal dialogs that need the document viewer are movable and resizable; multiple fields can be selected and deleted at once. |
**Gotchas:** In a tenant (cloud) environment the Save to Local Drive/Share activity runs on Integration Server, the only valid execution target, because the cloud server cannot reach on-premises file systems. Open and save older TD projects once before editing so the upgraded knowledge base is stored.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_idpenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_TDenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_generalmore.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_usabilityenhancements.html

## 2026.4 AI: MCP server, consent, benchmarking and model overrides
- TotalAgility MCP Server: a default MCP Server within integrations where processes and agents are exposed as tools; the LLM chooses them by process name and description, so write clear names and descriptions.
- MCP added to the Generative AI activity and the Knowledge Discovery Agent activity.
- MCP user consent: per tool deny, approve once, approve the session, or approve always; users manage permissions in their Workspace profile settings; administrators monitor and revoke approval per server, tool and user; all consent decisions and tool executions are logged.
- MCP tool selection when overriding tools at design time (Generative AI chat control, AI Knowledge Base, Copilot): **Search tools** box, All/Allowed list per server, combinable filters.
- AI benchmarking: test prompts across AI models for quality (relevance, accuracy, coherence) and speed (response time). See Benchmarking.
- Override provider and model of a Generative AI activity in the process without republishing; same override (dropdown or inline value) for Generative AI chat control, Copilot control and form action; skins can override the model on a template's Generative AI activity.
- Generative AI Chat control exposes **Prompt** and **Conversation** properties when "Persist conversation" is enabled.
- Azure OpenAI Generative AI integration no longer needs an API version in the URL (ignored if given); API version and URLs applied automatically for all providers.
- Tungsten AI provider with OAuth server authentication can send custom headers (for proxies).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_improvedagenticinfrastructure.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html

## 2026.4 Workflow, data, forms and integration
| Feature | Detail |
|---|---|
| Centralized certificate management | Upload certificates to a central repository and reference them by name in RESTful service activities using JSON Web Signature Token custom headers. Exported packages carry only certificate names: upload certificates to the target before importing. |
| Data model from sample JSON | **Populate defaults from sample JSON** fills default values for Text, Number, Date, Boolean fields when creating a global or local data model from JSON. |
| Data list bulk operations | Explicit **All** option for **Delete rows**, **Update field values**, **Get rows**. Existing configurations with empty search criteria are converted to **All** automatically. |
| File upload control security | Upload settings no longer sent as HTTP request parameters; read from a server-side repository. |
| DAS multiple schemas | Data activity / form action lists database schemas (based on the connection string user) to pick from. |
| **Clear on archive** | Variable property for Strings, Nullable Strings, Data Objects, Dynamic Complex variables: values cleared when jobs are archived (storage/cost, especially cloud). |
| Package import | When importing a package with a deployment type, Transformation Server settings in the deployment configuration can be overwritten; default: not overwritten, only new settings added. |
| Case reference | Max length raised from 40 to 50 characters. |
| Form designer | Integrated accessibility check report; all Workspace forms reviewed against it. Resource tree control and resource/category selectors fully keyboard operable. |
| Recent items page | Design environment list available there to switch designers. |
**Gotchas:** Certificates do not travel in packages. Data list activities that relied on empty criteria are now explicitly **All**; check that this is intended.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_usabilityenhancements.html

## 2026.4 Administration, Tenant Management System and Import Connector
- Tenant Management System: Standard user permissions updated for database management, data center management and tenant actions; trace logging gets maximum file size and maximum number of log files.
- Import Connector: import emails from Google Cloud Storage; memory optimization for PDFs of 1500+ pages; automatic email to the administrator listing affected Message Connectors when one goes down.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_generalmore.html

## 2026.4 Documentation set changes
- New entry in the online-only documentation: **DocAI Accelerators**: pre-trained models (document types) for AI extraction, supported in DocAI Studio and Transformation Designer, running as cloud services hosted separately from TotalAgility; infrastructure certified PCI DSS 3.2 compliant by a Qualified Security Assessor.
- Offline documentation is now described as a single documentation.zip with help and print folders and EN folders only; the per-language zip list of earlier releases is gone.
- Workspace help still needs the "Import system Workspace package" option on upgrade (or import the WorkspaceHeader form).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/t_accessTAdocRN.html

## 2026.4 Changes in behavior, resolved and known issues
Changes in behavior:
- Generative AI integration and provider configurations: "OpenAI" is now "OpenAI Compatible" (any OpenAI-API-compatible provider, including OpenAI).
- Document Library renamed DocAI Accelerators.

Resolved issues: 85 rows (2252646 appears twice). Ones a builder may have worked around or that change behavior:
| ID | Was | Now |
|---|---|---|
| 2257499 | GPT-5.4: `max_tokens` not supported | New **Use Legacy Max Tokens Syntax** checkbox in the AI Provider configuration: on (default) sends `max_tokens`; off sends `max_completion_tokens`; value 0 sends neither. OpenAI and Azure OpenAI only; Tungsten provider token limit stays 0. |
| 2264540 | AEL (2026.3 confidence levels) failed when the model returned "0" | Unsupported values become Very Low. Supported: Very High, High, Medium, Low, Very Low. |
| 2264553 | 2026.3.0: Expression node updating a nullable Data object field failed "Value cannot be null" (API/JSON jobs) | Fixed. |
| 2259616 | After 2026.2.1.0.140, Generative AI response mapped to a Data object suspended the job | Fixed; jobs may still fail if document + prompt exceed the model token limit ("The response received from AI is incomplete..."); use a larger model or smaller input. |
| 2251926 | **Async** on Tungsten AI provider left the mapped Data Object blank | Fixed. |
| 2257651 | Failed automatic activity could be taken twice before suspend (e.g. document exported twice by a Web Service activity) | Cancelled activity goes to Pending, not Locked. |
| 2264305, 2263002 | 2026.2.3 Transformation Server locking halved throughput (single tenant) | Worker task completed before locking when "Noisy neighbor" is not enabled. |
| 2265689 | Multi-tenant combined DB used RepeatableRead (blocking, timeouts) | ReadCommitted when no transaction is in progress. |
| 2264388, 2260602 | DAS: Booleans/non-string values corrupted (only strings were Base64-encoded) | All data types serialized and Base64-encoded. |
| 2250392 | DAS could not set a data model Date to NULL | Field IDs passed and set to NULL. |
| 2253414 | DAS (Oracle) config empty after upgrade when the connection string used a server variable | Fixed. |
| 2265711 | Deleting rows from Dynamic complex variables failed the process | Delete row works. |
| 2263895 | Dynamic Complex variable from 7.11 showed initial value ("") not ["",""] after upgrade | Works as designed. |
| 2238714 | Complex variable activity adding a row to a Capture table failed intermittently | Column type taken from the table. |
| 2255340 | Branching rule without a valid condition threw an object reference error at runtime | Branch path always followed. |
| 2253561 / 2250474 | Firefox inserted zero-width spaces; rule/condition validation failed | Fixed. |
| 2261992 | Incomplete condition text gave "Condition text is invalid" | Clearer incomplete-condition error. |
| 2254352 | REST HTTP 400 suspended with a .NET FormatException | 4xx/5xx suspend with a clear error. |
| 2262514 | Process Debug failed on asynchronous RPA activities | Debug waits for the robot; outputs such as `LSTATUSCODE` populated. |
| 2262696 | .NET Store DLLs failed after cloud 2026.3.1 when a class was an input parameter | Fixed. |
| 2256315 | Package import with same-name, different-ID category inserted orphaned .NET references ("Reference path already exists") | Such references are skipped and reported. |
| 2246405 | Document conversion profile could be deleted while used by a process | Deletion skipped if in use. |
| 2260967 | Document creation produced corrupt Word (duplicate xml:space) | Fixed. |
| 2261451 | DeviceTextField controls (e.g. OPIDENT, RESULT) not offered for Business rule action mapping on "Device create new job" forms | Available for input/output mapping. |
| 2259277 | EXP0038 exception process from failed PDF generation/Document conversion had empty NODENAME | NODENAME populated. |
| 2261649 | After a cancelled Create New Job (validation errors), field validation rules stopped firing | Fixed for Create New Job, Complete Activity, Complete, Take Next cancellations. |
| 2252495, 2252138 | Popup in a custom validation form gave SESSION_NOT_VALID; closing a Redirect popup from Document review hid the Image Viewer | Fixed. |
| 2251444 | Generative AI classification returned nothing with only first-page OCR | Completes with available OCR. |
| 2253411 | "Complete and Take Next" with `WORKQUEUE_FILTER` in `TakeNextActivity2` took the wrong activity | Filter saved in the session variable. |
| 2254502 | 2026.2.x Validation: Complete Activity refused unconfirmed edits ("Please confirm all changed fields before continuing") | Corrected. |
| 2247721 | Adding a table row marked unconfirmed cells valid despite manual confirmation | Fixed. |
| 2254670 | Read-only (display rule) Free Content Combo Box could be overwritten | Fixed. |
| 2259499 | Due Date dialog showed one day early (UTC read) | Local time used. |
| 2263464 | API calls did not reset session timers after timeout warning | They reset timers. |
| 2249580 | ~320 MB uploads failed although the max is 2 GB | Fixed. |
| 2251558, 2251523, 2255553, 2256090, 2247055 | Workspace query operator, column and filter retention issues | Fixed; string metadata fields get standard operators. |
| 2245735 | Query editor showed items outside the user's scope | Process maps, categories, resources and work types in Edit Query are restricted to the user's roles/permissions. |
| 2261656 | Profile form: any user could read another resource via `RESOURCE_ID` | `GetWorkerResource` checks the caller is the resource or has explicit permission. |
| 2261193 | Login messages allowed username enumeration | "Account is locked" only with valid credentials; otherwise "Incorrect username or password". |
| 2262537, 2262081, 2263984, 2261236 | Internal API GUID exposed client-side; unauthenticated config access; stored XSS in query names; denial message leaked query names | Fixed. |
| 2249529 | API docs omitted it | `GetResources2` requires Resource ACL permissions. |
| 2249018 | Replay Protection blocked Transformation Designer login | Fixed. |
| 2252143 | XML Export Connector split table values containing the delimiter | Row Separator matches the document type delimiter. |
| 2213639 | SharePoint export failed loading Microsoft.IdentityModel.Abstractions | Binding added to the ExportWorker config. |
| 2247638, 2247635 | Reporting Server .NET 8 prerequisite not checked/documented (2026.3 known issue) | .NET 8 is a Reporting Server prerequisite. |
| 2247060 | TotalAgility Studio workflow export failed with some Japanese titles | Fixed. |
The other 27 rows cover OmniPage barcode errors (engine upgraded to OmniPage 2025.1.5, DLL 22.3.26329.1100), Kodak flatbed, Edge 150/151 scan-source delay, PDF text order in AcroForms, EML conversion, Search and Matching Server 6.10 ODBC nulls, RTTS licensing, reporting, Tenant Management System login and session storage fixes.

Known issues:
| ID | Issue | Workaround |
|---|---|---|
| 2235223 | Auto Upgrader via FTP fails transferring setup media (open since 2026.2) | Replace `TotalAgilityAutoUpgrader.exe` and `TotalAgility.AutoUpgrader.exe.config` with the 2026.4 versions in C:\Program Files (x86)\Tungsten\TotalAgility\Transformation Designer |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_resolvedissues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_knownissues.html
