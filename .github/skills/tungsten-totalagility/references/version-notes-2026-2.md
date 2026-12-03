# Version notes: 2026 (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- 2026.2 Release overview, version strings and documentation
- 2026.2 Capture, IDP and DocAI Studio
- 2026.2 AI: knowledge base, MCP activity and AI performance
- 2026.2 Rules, workflow, forms and integration
- 2026.2 Administration, security and deployment
- 2026.2 Changes in behavior, resolved and known issues

## 2026.2 Release overview, version strings and documentation
2026.2 themes: advanced IDP, expanded knowledge base, MCP for agents and workflow, performance, UI accessibility. What's new lists: IDP enhancements, improved knowledge base search, AI performance and outbound control, MCP for agent and workflow, general enhancements.

| Item | Value |
|---|---|
| 2026.2 build | `2026.2.0.0.109` |
| Where to check build | **System** > **System settings**, bottom right; last three digits = build number |
| System requirements | Pointer to the **Technical Specifications** document on the 2026.2 Product Documentation page only |
| Security enhancements | Generic statement only |

Documentation page repeats the 2026.1 content (Workspace help needs the "Import system Workspace package" option on upgrade; offline zips `TotalAgilityDocumentation_2026.2_EN.zip` etc.; same offline steps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_aboutthisrelease.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_whatsnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_versioninformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_systemrequirementsRN.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/t_accessTAdocRN.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_securityenhancement.html

## 2026.2 Capture, IDP and DocAI Studio
| Feature | What it does |
|---|---|
| Fixed-table extraction | Copilot for Extraction can extract single fields from fixed tables (rows known in advance), e.g. one cell of a financial statement. Not meaningful for non-fixed tables such as invoice lines. |
| AI table fields (custom tables) | New **Add AI table field** tool in the document type toolbar (**Fields** menu). Describe each column and the table itself so AI picks the right table when several exist. Tabs: **Tables** (library-type tables and custom AI tables) and new **Auto Detected Tables** (tables found by **Enable table detection**). |
| AI Table Locator | New locator that uses descriptions to decide what to extract. |
| Fuzzy database matching | Define fuzzy search sources in a DocAI solution; new **Configure fuzzy lookups** icon in the **Fields** menu toolbar; fields populated from the closest record during extraction and validation; can be invoked manually on the validation form. New fields are created from the selected lookup fields. |
| Business rule formatters | Business rules created in the Advanced and Enterprise tiers can be consumed as formatters in DocAI Studio and assigned to fields; a set of predefined business rules ships with the deployment. |
| Skin support for export | Export connectors configurable per skin's document types, not just per process. Export Connector utility options **Skins with custom classification** and **All Skins**. Skin export settings move via mapping files or packages. Use case: one template process, per-client export destination. |
| Field management | All fields (including tables) in the **Field List** panel with type icons; add/delete/rename/properties and ellipsis menu there; **Add Copilot Auto Extract field** button moved from the image viewer to the Field List panel; recognition (OCR) engine chosen when creating a solution. |
| Content filter errors | Auto-extract locator shows an error description for fields when the provider's content filter triggers. |
| Correct split numbers | Previously script-only; now in Azure AI recognition, Clarity profile and OmniPage recognition UI. Default True for Azure AI and Clarity, False for OmniPage. |
**Gotchas:** Fixed-table field extraction is not for variable-row tables; use AI table fields there. Known issue 2234588: in DocAI Studio a web resource with Windows authentication can only be created if the database is on the same machine as the Transformation Server (no such limit in Transformation Designer).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_idpenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_knownissues.html

## 2026.2 AI: knowledge base, MCP activity and AI performance
- Semantic configurations: one or more per knowledge base index; a default one exists on new and upgraded indexes; used by activity and form-based searches.
- **Knowledge discovery agent** activity can retry once when the search response is empty and no error is returned.
- New MCP activity: invokes tools of a configured MCP server from within a process.
- **AI Provider Outbound HTTP Connection Limit** (Core Worker tab, Configuration Utility), default 2: caps simultaneous HTTP connections to AI providers; extra AI/Knowledge Base requests queue.
- **Use async** option for the Tungsten AI system setting: asynchronous proxy calls for Generative AI and Knowledge Base prompts so chats continue without waiting for long responses.
- Job-level and form-level token consumption logged for Generative AI activities, Knowledge Discovery and Generative AI chats.
- OpenID Connect in Federated Security: third-party MCP servers configured with the same OAuth server and used in Workspace AI chats authenticate automatically as the logged-on user.
- Default AI region can be set when creating a tenant in the Tenant Management System.
**Gotchas:** With the default limit of 2 outbound AI connections, parallel AI requests queue; the setting is changed in the Configuration Utility (deployment scope not stated).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_advancedchunkenrichments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_AIperformance.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_enhancedagentandworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html

## 2026.2 Rules, workflow, forms and integration
- Rule editor: toolbar with operands and keywords; single-select insert; library of predicates (true/false checks such as `IsInFuture`); out-of-the-box formatting functions; sort alphabetically or by group, filter by name, every function described.
- RESTful activity: map a process variable to a custom header value at runtime (same OAuth server); when a new OAuth token is generated the audit log records header name and value, for tracking by transaction ID.
- OAuth with mTLS: a client certificate passed in the OAuth flow when using **Client credentials** grant with the **Private key JWT** authentication method; separate client certificate for the API calls.
- RESTful web service reference: up to three server certificate thumbprints validated during the TLS handshake.
- PATCH verb for partial updates (send only changed fields).
- RESTful service activity available in the Integration Server (GET, POST, PUT).
- Document creation with a Word template containing a barcode MERGEFIELD fills it with the value.
- Work queue and Job queries: filter fields support =, >, >=, <, <=, IN, NOT IN, LIKE, NOT LIKE (wildcards for LIKE).
- New **Leave document** event on Capture Client controls (fires when navigating away from a document).
- Accessibility: a control with its label turned off still has a programmatic label; always give label text. SLA in Work queue, Workload and Job list shown as a badge with descriptive text from system settings.
- Message Connector: "Multiple instance" mode on by default for a mailbox (several Message Connectors poll one mailbox).
- Web Capture Service supports Unicode for image saving.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html

## 2026.2 Administration, security and deployment
| Feature | Detail |
|---|---|
| Core Worker service profile | **Auto Activity Thread Pool Queue Size**, **Job Thread Pool Queue Size**, **Process Activities Thread Pool Queue Size** added to the profile; existed before in Core Worker config / Configuration Utility, now renamed to include "Queue". |
| Graceful shutdown | Core Worker and Transformation Server have a configurable delay with no new work picked up while current work finishes; aimed at Azure auto-scaling (suspended/locked work otherwise waits, default 1 hour, before reset). |
| Groups within groups import | Nested group ownership preserved regardless of import order. |
| Federated login | Option to disable the existing-session override prompt (session overridden automatically). |
| Multi-tenant blob storage | Tenants/instances can use separate Azure Blob Storage when on-premise multi-tenant is configured for Azure Blob Storage. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html

## 2026.2 Changes in behavior, resolved and known issues
Changes in behavior:
- Predefined Document Type Locator (PDTL) hard-coded page limit raised from 20 to 50 pages.
- CMIS integration now uses "Property" objects with correct data types instead of only strings (check CMIS mappings that relied on strings).

Resolved issues: 29 listed. Ones a builder may have worked around:
- 2234256 **Get Source File** on the Validation toolbar disabled for Outlook .msg files.
- 2232159 Validation capture fields lost values when moving between documents.
- 2231110 RPA activity left "taken" (not suspended, not logged) when the RPA server timed out with multiple robots.
- 2230588 federated SAML Single Logout failed (ProtocolBinding attribute).
- 2228429 business rule from Integration Server REST call failed when Transformation Server was on a dedicated machine (missing `CoreIntegrationServicesLocation`); 2228253 Integration Server `CoreServicesLocation` pointed to a SaaS tenant.
- 2225114 reserve page counter thresholds checked against annual counters.
- 2223691 `CreateJobAndProgress()` failed when the process had a job duration trigger.
- 2223409 completed jobs visible in a work queue to users without visibility.
- 2223035 package export with **Include items associated with categories** failed after deleting an older form version that was site default.
- 2219812 Complete activity action went to the first queued activity instead of the work queue after upgrade.
- 2217777 Document review form failed to load with form caching on.
- 2217290 Validation form hung after a DeleteRow action from a Button control.
- 2212739 confirming one field set `ExtractionConfident=True` on manual confirmation fields.
The other 15 concern logging rollover, upgrades over encrypted DB connections, PDF text extraction, Generative AI timeouts, 7-Zip CVEs in Message Connector, reporting and separation.

Known issues:
| ID | Issue | Workaround |
|---|---|---|
| 2236252 | Offline TD help: F1 context help fails on some tabs | Search the TD Help |
| 2235223 | Auto Upgrader via FTP fails "Error occurred while transferring setup media file to target location." | Replace the 2026.1 `TotalAgilityAutoUpgrader.exe` and `TotalAgility.AutoUpgrader.exe.config` with the 2026.2 ones in C:\Program Files (x86)\Tungsten\TotalAgility\Transformation Designer |
| 2234588 | DocAI Studio web resource with Windows auth needs DB on the Transformation Server machine | Not stated (TD has no such limit) |
| 2210675 | Changing a Data object field type (e.g. number to date) breaks validation of an already-mapped field in the rule editor (Decision activity works) | Not stated |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_resolvedissues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_knownissues.html
