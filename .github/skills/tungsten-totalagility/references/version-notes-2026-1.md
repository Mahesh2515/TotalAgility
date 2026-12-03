# Version notes: 2026 (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- 2026.1 Release overview, version strings and documentation
- 2026.1 Capture, IDP and DocAI Studio
- 2026.1 Capture Client and Import Connector
- 2026.1 AI: Knowledge Base, MCP, transparency and generative AI
- 2026.1 Workflow, forms and TotalAgility Studio
- 2026.1 Integration, security and administration
- 2026.1 Changes in behavior, removals, resolved and known issues

## 2026.1 Release overview, version strings and documentation
2026.1 themes (from What's new): document intelligence, connectivity to external data, knowledge discovery, AI transparency, UI accessibility. What's new lists: IDP enhancements, Knowledge Base chunk enrichment, other Knowledge Base enhancements, MCP support, AI transparency, Capture Client, Import Connector, TotalAgility Studio, general enhancements.

| Item | Value |
|---|---|
| 2026.1 original build | `2026.1.0.0.119` |
| 2026.1 R2 build | `2026.1.0.0.243` (R2 release notes dated April 16, 2026; R2 only updated the build number) |
| Where to check build | **System** > **System settings** in Advanced Studio; version at bottom right; last three digits = build number |
| System requirements | Only a pointer to the **Technical Specifications** document on the 2026.1 Product Documentation page; no requirement values in the release notes |
| Security enhancements | Generic statement only; no specific items listed |

Documentation notes that matter to a builder:
- When upgrading to 2026.1, select the "Import system Workspace package" option to get Workspace help online; otherwise import the WorkspaceHeader form from the TotalAgility Workspace package.
- Offline docs: per-language zip from the Fulfillment Site (e.g. `TotalAgilityDocumentation_2026.1_EN.zip`); languages pt_BR, EN, FR, DE, IT, JA, ES. To go offline, remove the docshield URL from the `OnlineHelpURL` key in Web.config (Advanced Studio, Devices, TD, XDoc Browser, Transformation Converter) and in `Agility.Server.ExportConnector.exe.config`; for Message Connector and Document Converter set `<OnlineHelp>1</OnlineHelp>` to 0 in configuration.xml.
- TotalAgility Studio Help covers Tungsten Copilot, DocAI, Classification, Workflow, Skins, Rules, RPA, AI Agent, Business Data, Import.
**Gotchas:** The 2026.1 revision table dates the initial version December 11, 2024 (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_aboutthisrelease.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_whatsnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_versioninformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_systemrequirementsRN.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/t_accessTAdocRN.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_securityenhancement.html

## 2026.1 Capture, IDP and DocAI Studio
DocAI Studio:
| Feature | What it does |
|---|---|
| Single document processing | **Processing mode** setting chooses Document vs folder processing. Document mode propagates through the whole generated workflow; generated processes/forms use the document context. For ad hoc, low-volume ingestion (claims, contracts, onboarding packets). |
| Email as an input channel | Ingest email attachments from a monitored inbox in DocAI Studio, auto classify and process. |
| Generative AI classification | No training samples: name and describe document types; an LLM classifies when traditional models show low confidence. |
| Trainable document separation | Added to the Standard tier; classification training samples train a separation model to split multi-document files. |
| PDF profile configuration | Standard users can configure PDF profiles in DocAI Studio. |
| Standard license | Created DocAI solutions and imported items are automatically available for use in DocAI Studio. |
| UI | Splitter between training and test documents is draggable per document type. |

Other Capture:
- Improved PDF compression options (Advanced Studio and DocAI Studio); see Properties of a PDF profile.
- Classification and extraction models no longer need full training sets at runtime; online learning works with external datasets.
- Azure AI Document Intelligence OCR can connect with OAuth instead of API keys (alternative to OmniPage).
- **OCR activity** gains an option to use Microsoft Azure AI Document Intelligence (Bring Your Own Key or Tungsten-provided) or Tungsten Clarity.
- Capture operation permissions: new **User behavior** card with a **Capture operations** link in System settings (also in DocAI Studio under **Settings** > **User behavior**) to assign scanning, validation, verification and review rights to users/groups.
- Microsoft Document Intelligence Layout Model in the extraction pipeline; output stored per page as JSON in the text-extension field `Kofax.CEBPM.RawPageData`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_idpenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_captureenhnacements.html

## 2026.1 Capture Client and Import Connector
Capture Client:
- Amazon S3 cloud storage **Authentication type**: Access Key (key ID + secret) or IAM Assume Role (rotated temporary credentials). Details in the Installation Guide.
- Fuzzy search action: **Show confidence** setting on the **Display** tab shows a Confidence column (match percentage); hidden by default.
- **Hide empty fields tab** property hides Document/Folder/Activity tabs without data on Document review and Validation forms.
- **Lasso snipping tool** toggle on Scan create new job, Scan activity, Document review and Validation forms; snippets feed form actions on the new **Lasso drawn** event via the `PageSnippet` or `PageSnippetRectangle` SDK methods.

Import Connector:
- "External message ID" metadata on the MS Graph import source (prefixed per source system, e.g. `MsGraph.`...); mappable to variables.
- **Retry on import error** option on import sources (configuration, concatenation, timeout, network, application and other errors); options to reject without retry or reject after the last retry.
- IAM Assume Role for Amazon S3 watched folders: TotalAgility must run on an EC2 instance with an IAM role attached through an instance profile.
**Gotchas:** Known issue 2218300: an S3 watched folder URL ending in `/` causes the watched folder to be deleted automatically; leave the trailing slash off. Known issue 2219816: if the configured "Processed folder" does not exist in the MS Graph mailbox, multiple jobs are created for a single process; verify with the **Test mailbox** button.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_captureclientenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_importconnectorenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_knownissues.html

## 2026.1 AI: Knowledge Base, MCP, transparency and generative AI
Knowledge Base (Enterprise customers only):
| Feature | What it does |
|---|---|
| Extended index field properties | Custom index fields in the AI Knowledge Base integrations. String fields support vectorization, search, retrieval, filtering; other types default filtering. Existing fields upgraded automatically; workflow activities map variables to new types. |
| Enrichment of index field values when adding a document | Variables (all field types); string collections from a comma-separated list or single-column complex/dynamic complex variable; Agent/custom service: a synchronous process with one string initialization parameter returning a value of the index field type; one job per chunk, chunk text passed in. |
| Extended filter operators | In **Knowledge discovery agent** activity, Copilot Insights and Generative AI chat control; type-specific operators plus an overall AND/OR. |
| Retrievable and vector fields | Choose which fields a search query uses/returns. |
| Override query type | **Enable query type override** lets designers pick a query type at design time; runtime falls back to the integration's query type if not overridden. |
| OAuth for Knowledge Base | OAuth instead of API keys for BYOL Knowledge Base providers; not for the Tungsten AI provider. |
| Use seed | Use seed can be set dynamically from a Boolean variable per job. |
| Thread pool | New **Add to knowledge base** activities get the pre-installed **Knowledge Base Thread Pool** (32 threads). In Azure and on-premise multi-tenant, custom thread pools are not available to tenants; setting `KnowledgeBaseThreadPoolSize` (default 32) is used instead. |
| Rename | "Knowledge base search" activity renamed **Knowledge discovery agent**. |

Other AI:
- MCP support: external MCP-compatible AI services usable in chat-based experiences without custom connectors (e.g. send an email by prompt, retrieve from the Knowledge Base). See MCP servers in Advanced Studio Help.
- AI transparency: an AI icon marks AI-generated content; a "Learn more about the use of AI" link to Tungsten Automation Trust appears beside it.
- AI auditing: new **Audit conversation** property on the Generative AI chat control and on forms with Copilot Insights.
- **Retry if response empty** option on the **Generative AI** activity retries when the LLM returns an empty result.
- Extended prompt editor (plain text and markdown) in the Generative AI activity, Knowledge Base activity and Generative AI form action.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_chunkenrichment.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_otherkbenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_mcpsupport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_AItransparencyandauditing.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html

## 2026.1 Workflow, forms and TotalAgility Studio
- PDF profiles defined in TotalAgility Studio (**Settings** > **PDF profiles**) and used in Workflow and RPA via PDF generation activities; also available to the PDF generation activity in DocAI Studio.
- Document variable supported in the Azure Export activity (export independent documents, one blob with the configured name).
- Document variable supported in the Classification activity in Advanced Studio, TotalAgility Studio Workflow and DocAI Studio.
- "Data model" variable fields usable in skin rules.
- Word document generation keeps original template fonts (including Code 39 barcode fonts).
- Supervisor/subordinate relationships definable at individual and group level for workload filtering (see Scenarios of displaying activities based on assignment).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_totalagilitystudio.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html

## 2026.1 Integration, security and administration
| Feature | Where / setting | Notes |
|---|---|---|
| Trace logging per tenant | **Trace Logging** option in the Tenant Management System | Per-tenant output/log settings. |
| OAuth for SMTP | Tenant Management System | Replaces deprecated basic auth (Exchange Online). |
| View certificate | **View certificate** button where certificates are configured (e.g. JSON web signature token) | |
| File upload session check | **Require session ID** system setting | Validates the user session before a file upload to the database. |
| Encrypted SAML responses | Federated Security | Decrypt with up to three assertion certificates. |
| Federated logon audit | **Resources - Group Modified** audit category | Resource groups can change from user claims at logon. |
| Expect: 100-Continue | **Remove Expect 100-Continue header** option on web service references | Avoids 500 errors on REST POST to servers that reject the header. |
| AD sync full name | `AD_DISPLAYNAME_FIELD` server variable in the SYSTEM Active Directory Synchronization process map | Chooses AD attribute for resource Full Name (e.g. displayName, userPrincipalName); invalid or empty falls back to displayName. |
| Sync timeout | **Max Sync Processing Duration In Seconds** on the Web, Core Worker and Transformation Server tabs of the Configuration Utility | Caps synchronous APIs, synchronous processes and business rule executions. |
| License consumption | **Record license usage** system setting | Records license consumption in the audit log. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html

## 2026.1 Changes in behavior, removals, resolved and known issues
Changes in behavior (can break existing solutions):
- No support for LLM-based classification in the TotalAgility Studio: Classification application in this release.
- All Base64 document types in TotalAgility and Document Libraries are deprecated and removed.

Resolved issues: 27 listed. Ones a builder may have worked around:
- 2215462 database lookups made forms unresponsive after upgrade.
- 2213399 empty optional calendar fields blocked cancel/complete of forms.
- 2210758 encrypted SAML response did not work on a distributed system.
- 2210663 package creation failed when a process had too many skins.
- 2208285 PDF generation quality dropped after upgrade; 2195442 PDF attachments lost with PDF compression on; 2195451 PDF generation suspended despite **Reject documents on exceptions**.
- 2200774 work queue query criteria not applied to its filter.
- 2195045 Expression activity failed when several mapped fields referenced the same document with different attributes.
- 2195413 near-empty pages deleted with **Remove blank pages** in KFXConverter.
- 2085892 QR codes and barcodes not recognized.
The other 16 are conversion, OCR, memory and error-message fixes.

Known issues:
| ID | Issue | Workaround |
|---|---|---|
| 2202685 | Control Panel shows Scan Agent Service, Repository Browser (and Reporting Service from Tungsten.Reporting.TAService.msi) as 26.1.0.0 | None stated |
| 2218300 | S3 watched folder URL ending in `/` gets the watched folder deleted | Omit trailing slash |
| 2219816 | Missing MS Graph "Processed folder" creates multiple jobs | Ensure the folder exists; use **Test mailbox** |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_resolvedissues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_knownissues.html
