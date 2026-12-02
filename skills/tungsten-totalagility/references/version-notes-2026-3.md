# Version notes: 2026 (part 3)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- 2026.3 Release overview and version strings
- 2026.3 Capture, IDP, DocAI Studio and Transformation Designer
- 2026.3 AI: agentic infrastructure, MCP and knowledge discovery
- 2026.3 Integration, .NET assemblies and workflow
- 2026.3 Administration, Workspace usability and accessibility
- 2026.3 Documentation set changes
- 2026.3 Changes in behavior, deprecations, resolved and known issues

## 2026.3 Release overview and version strings
2026.3 themes: IDP, agentic infrastructure with expanded MCP, knowledge discovery, performance, UI accessibility. What's new lists: IDP enhancements, improved agentic infrastructure, knowledge discovery enhancements, general enhancements, usability enhancements.

| Item | Value |
|---|---|
| 2026.3 build | `2026.3.0.0.89` |
| Where to check build | **System** > **System settings**, bottom right; this page says the last two digits are the build number |
| System requirements | Pointer to the **Technical Specifications** document on the 2026.3 Product Documentation page |
| Upgrade path | To reach 2026.3 from an earlier version, first upgrade to base version 2026.1, then 2026.1 to 2026.3 |
| Visual C++ | Supports Microsoft Visual C++ Redistributable versions 2017 - 2026 |
| Security enhancements | Generic statement only |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_aboutthisrelease.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_whatsnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_versioninformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_systemrequirementsRN.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalmore.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_securityenhancement.html

## 2026.3 Capture, IDP, DocAI Studio and Transformation Designer
| Feature | What it does |
|---|---|
| Extraction accuracy | Calculate accuracy per document type or whole solution from selected documents (expected vs extracted). Per-field overview in the **Extraction Accuracy Details** window; solution-level score and last-calculated timestamp on the **Manage Solutions** page. |
| Business rules in validators | Single and multi-field validators that use business rules; new **Field validation rules** button on the **Fields** tab header toolbar. More rules can be built in Advanced Studio. |
| Generative AI confidence | Generative AI classification and Copilot for Extraction return meaningful confidence. New **Minimum confidence** setting. Set in TD: **Project Settings** > **Classification** tab; in DocAI Studio: **Settings** > **Processing** > **Classification** group. |
| File import | On-premise: Import settings under the **Settings** menu in DocAI Studio, runs locally. Tenant (cloud): needs Integration Server and Message Connector to bring files from the local network. |
| Document conversion option | DocAI solutions can add a Document Conversion activity for multi-page import; preconfigured profiles **Default - PDF** and **Default - TIFF**; more profiles in Advanced Studio. |
| DocAI SDK | Create a solution, document types, training/test samples, LLM-based classification, Auto Extract fields and descriptions; no other field types. `IDocAISolutionService` (non-streaming: folders, saving solutions) and `IDocAISolutionStreamingService` (streaming: uploading training documents). Package `Agility.Sdk.Model.DocAI`. Solution is then published and maintained in DocAI Studio. |
| OCR zones | Validation activity highlighting improved so overlapping zones (row + header/footer data from prompt extraction) keep the image readable. |
| Online Learning async | On completing Document review or Validation, documents for Online Learning can be copied to a new root folder and sent asynchronously (see Online learning copy activity). |
| **Force OCR** | OCR activity property: OCR even when pages already have a text layer. |
| Lasso to mini viewer | New `SelectedFieldName` property on Capture composite controls, with the `LassoDrawn` event and `UpdateDocumentFieldPosition` SDK method, updates a field's mini viewer from a snippet. |
| Download names | **Save document source file with** option saves downloads with source file names instead of document ID. |
| Rejection reason | **Allow empty rejection reason** property on the Document review form; if cleared, a reason is required. |
| Folder expansion | Capture activity folders collapsed by default; **Expand folders by default** in the **Customize layout** menu. |
| Undocked viewer | Main window and undocked Image Viewer stay in sync; multi-screen undock with manual movement works in Chrome and Edge, not Opera or Firefox ("Undock on other monitor" property). |
| GetDocument API | Returns field bounding boxes for the processed image, page number, page size and DPI in one response. |
| TD Auto Extract Locator | Search filters subfields on the **General** tab; warning when more than one Auto Extract Locator is added to a document type (major performance impact). |
| Excel to PDF | New **Country** option in KFXConverter "Excel to PDF" settings of a Document conversion profile (regional date format). |
| Canon imageFORCE | Supported models: 520, 610, 710; 6155, 6160, 6170; 8105, 8195, 8186; C3150; C331, C431, C521, C611; C5140, C5150, C5160, C5170; C7165. |
**Gotchas:** DocAI SDK supports only Auto Extract fields. More than one Auto Extract Locator per document type has a major performance cost.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_idpenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_captureenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalmore.html

## 2026.3 AI: agentic infrastructure, MCP and knowledge discovery
MCP:
- **Allow all tools** property in MCP server integration: all tools enabled by default; deactivate unwanted tools; only enabled tools available at runtime.
- When **Use MCP servers** is enabled in chat for Generative AI, AI Knowledge Base and Copilot, all tools of the selected servers are available by default; **Override tools** sets the runtime tool list per chat.
- **Show tool progress** shows the tool name during response generation.
- With **Audit conversation** on, every MCP tool use in chat is written to the audit log.

Models and prompts:
- Tungsten AI: choose a supported model per feature: Copilot for development text, Copilot for development vision, Copilot for extraction, Knowledge Base search. If the chosen model is dropped from the proxy, the default model is used.
- **System security prompt** system setting: organization-wide prompt applied to every AI call, not overridable by users; does not apply to "Capture for extraction".
- Tungsten AI **Region URL** shown read-only in System settings based on selected region.

Knowledge discovery:
- Knowledge base benchmarking: user prompts with reference answers, automated scoring; create tests, run against a knowledge base, compare two runs. Export/import via the main Import/Export menu. Retention policy **Benchmark test runs** on the **Time** tab. System process **System Benchmark Evaluate Response** (System category) customizes scoring. Prerequisite: knowledge base already populated with a suitable chunking strategy.
- Calls split between Azure AI Search and LLMs; new **Search only** mode in the **Knowledge discovery agent** activity returns references with no LLM call (lower token cost).
- Skins on a template with a Knowledge discovery agent activity can override provider and index; skins on a template with a Generative AI activity can override the provider.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_improvedagenticinfrastructure.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_knowledgediscoveryenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html

## 2026.3 Integration, .NET assemblies and workflow
- OAuth access token requests: retries now also on HTTP 408, 429, 5XX and unknown errors (before only ConnectFailure, NameResolutionFailure, TimeoutConnectionClosed). Default codes hard-coded; a custom comma-delimited list of status codes can be set in the OAuth Server configuration. All failed and successful token requests are audited.
- RESTful activity and form action support `multipart/form-data` requests.
- Web service and RESTful service activity timeout behavior is configurable (see Web service activity timeout behavior).
- Data models: heading says field name character limit, body says data model names; the limit rose from 40 to 60 characters (previously truncated).
- Microsoft Azure File Share and Microsoft Azure Blob Storage Cloud File import sources support OAuth via an OAuth server.
- .NET assemblies: .NET Core assemblies can be integrated and executed; a primary assembly plus dependencies can be uploaded as one ZIP to Store assemblies (.NET Core and .NET Framework); Store assemblies usable as process references for script activities (not only Local), which matters on multi-tenant/Azure where only Store assemblies exist.
- Job clear down deletes jobs in batches.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalnetassemblies.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalmore.html

## 2026.3 Administration, Workspace usability and accessibility
- On-premise multi-tenant/Azure: reset of timed-out non-system worker tasks runs in its own system task **Reset Timed Out Non-System Tasks**, interval defaulting to `CoreWorkerResetTaskIntervalInSeconds`.
- Reporting retention runs at 00:00 by default; configurable **Run each day at** a UTC time.
- Management console throughput pages faster; ALL option removed from filters.
- Procedure documented for moving a tenant to a new Tenant Management System (On-Premise Multi-Tenant Installation Guide).
- Work queue, Job list and Workload controls in Workspace: "My Queries"/"Shared Queries" renamed "Personal"/"Shared"; resizable query panel; advanced criteria collapsed; Metadata hidden until a work type is chosen; Revert active only with unsaved changes; toast notifications replace modal confirmations; Global Search above results (Enter searches); Filter panel becomes a vertical side panel; full keyboard navigation, improved ARIA, usable at 200% zoom.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_captureenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalmore.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_usabilityenhancements.html

## 2026.3 Documentation set changes
- New guide in the documentation set: **DocAI Studio Administrator's Guide**, for Standard-tier DocAI administrators setting up DocAI Studio to import files from the on-premise local network on any deployment type (on-premise, on-premise multi-tenant, Azure).
- TotalAgility Studio Help now lists "DocAI Studio" (was "DocAI") among its applications; Tables for Analytics now says "Tungsten Analytics for TotalAgility".
- Offline steps unchanged (zips `TotalAgilityDocumentation_2026.3_EN.zip` etc.); Workspace help still needs the "Import system Workspace package" option on upgrade.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/t_accessTAdocRN.html

## 2026.3 Changes in behavior, deprecations, resolved and known issues
Changes in behavior:
| Change | Impact on existing solutions |
|---|---|
| Bulk add of Copilot fields in DocAI Studio | Add Copilot fields in one action via a grid or proposed fields (name + description per document type); the **Add Copilot Auto Extract fields** window can float. Fewer background extraction calls. |
| Copilot Auto Extract field confidence calculation changes | Applies to existing and new solutions. After upgrading to 2026.3, extracted results may no longer all have high confidence; some may need manual validation. Does not change LLM-based classification confidence, but for upgraded solutions the default classification confidence threshold is set to 0. |
| Salience-based NLP locators deprecated | **Sentiment Locator**, **Themes Locator**, **Named Entity Locator**, **Summary Locator** in Transformation Designer and Project Builder: kept but will stop returning results in a future release. Do not build new solutions on them; move to Copilot for Extraction or other LLM features. |

Resolved issues: 29 listed. Ones a builder may have worked around:
- 2239871 behavior change: onTextChanged actions are no longer fired when a field is changed programmatically (fixes recursive firing on Validation form load).
- 2236950 Copilot for Extraction now applies the temperature configured in the AI provider (before it ignored it; BYOL Azure OpenAI models that only accept temperature 1 failed).
- 2238003 on TotalAgility Azure, `GetDocumentAsFile` returns the file name only in multi-tenant (before full path).
- 2235013 PDF text extraction on the Transformation Server now matches Transformation Designer (locators could return different values at runtime).
- 2235016 key-value pairs on a page are removed when the page has no text representation (e.g. rotated in Document review after Classification), avoiding FoX exception 8 suspensions.
- 2235208 Generative AI activity suspended when `MaxSyncProcessingDurationInSeconds` was breached; line detection sped up.
- 2244006 in 2026.2 the installer pointed the Generative AI activity at a wrong AI Proxy endpoint URL.
- 2242025 Data access activity failed at runtime on Azure worker role (Azure.Identity binding).
- 2244384 Data access search criteria "contains" changed to "ends with" after save.
- 224820 (ID as printed): process set in a job query not saved after editing.
- 2245244 TD Table Locator saved a different start/end input locator than selected.
- 2242496 training commands auto-saved the project to the database after upgrade.
- 2239202 display rules hiding table columns errored (`getWidth`).
- 2239071 umlauts became "?" in `GetWorkerResource2` and DataObject.
- 2238046 after 2026.1.2.24177.204, normal merge fields got barcode merge logic.
- 2236757 child folder field names not inherited from parent.
- 2236155 Capture Client forms ignored **Maximum binary chunk size** (**System** > **System settings** > **Scan forms** > **File upload**).
- 2233795 shared Workspace job queries showed under Personal and vice versa.
The other 11 cover PDF to TIFF over 2 GB, multi-tenant Windows-auth connection strings, eVRS barcodes, Kodak flatbed, Web Capture large uploads, ATL classify failures, upload progress, reporting duplicates and audit names for Restart Next.

Known issues:
| ID | Issue | Workaround |
|---|---|---|
| 2247638 / 2247635 | Prerequisite Utility does not check .NET 8 for the Reporting Server; Prerequisites Guide lacks it | Install .NET 8 for the Reporting Server |
| 2242563 | Formatters and validators on bar code fields in a DocAI Studio solution are accepted but never executed (test or production) | Not stated |
| 2235223 | Auto Upgrader via FTP fails transferring setup media | Replace `TotalAgilityAutoUpgrader.exe` and `TotalAgility.AutoUpgrader.exe.config` with the 2026.3 versions in C:\Program Files (x86)\Tungsten\TotalAgility\Transformation Designer |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_resolvedissues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_knownissues.html
