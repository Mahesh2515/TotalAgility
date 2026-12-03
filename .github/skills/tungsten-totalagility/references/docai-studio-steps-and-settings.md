# DocAI Studio: Steps and settings

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- DocAI Studio: Steps (user operation steps) overview
- DocAI step: Document conversion
- DocAI steps: Review, Validation, Verification, Rescan (human tasks)
- DocAI step: PDF generation
- DocAI step: Document export (channels)
- DocAI step: Document deletion
- DocAI Settings: overview and General tab
- DocAI Settings: Processing (mode, recognition, separation, classification, extraction, fuzzy lookup)
- DocAI Settings: Import channels
- DocAI Settings: Export data format
- DocAI Settings: Access
- DocAI lifecycle: Save, Publish, Customize workflow, Try, Close
- Manage DocAI solutions (list)
- Manage DocAI solutions: edit, delete, lock, unlock, associations
- DocAI solution export, package import, and handing off to Advanced Studio
- Classification app (Quick Classification): purpose, access, logon
- Classification app: toolbar, editing, document types, training, benchmark, publish

## DocAI Studio: Steps (user operation steps) overview
A DocAI solution's processing after extraction is configured as a set of user-operation steps, each on its own
tab under the ribbon's **Steps** menu. Each enabled step adds its activity to the generated DocAI Studio workflow.
**Where:** open a DocAI Studio solution > ribbon **Steps** > tab per step.
| Tab | Toggle question / switch | Default |
|---|---|---|
| **Document Conversion** | **Do you want to convert document(s) before processing?** | not stated |
| **Review** | **Do you want a human operator to review the document classification if the system was uncertain?** | No |
| **Validation** | **Do you want a human operator to review the extracted data** | No |
| **Verification** | **Do you want a second human operator to double-check some of the extracted data** | No |
| **Rescan** | **Do you want documents to be rescanned in case of quality issues** | No |
| **PDF Generation** | **Enable** | not stated |
| **Export** | **Export channel** list | not stated |
| **Delete** | **Delete documents from DocAI when processing is complete** | No |
Status icons: green check on the tab/step list = enabled and correctly configured; red circle = configuration incomplete.
**Gotchas:** most step pages recommend you **Configure fields** first. Once the generated workflow is customized
(see Customize a solution workflow) the **Steps** menu is hidden and steps can no longer be configured.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_UserOperations.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureDocumentConversion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UseDownloadForExport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureDocumentDeletion.html

## DocAI step: Document conversion
Converts imported documents to a standard format for consistent processing.
**Where:** **Steps** > **Document Conversion** tab > set **Do you want to convert document(s) before processing?** to Yes.
| Setting | Notes |
|---|---|
| **Document conversion profile** | Profile used to convert imported documents. Pre-configured: **Default - PDF**, **Default - TIFF**; more appear if configured in Advanced Studio. |
**Gotchas:** conversion is required when using file import, not for other import channels. The profile must exist
before configuring (create others in Advanced Studio).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureDocumentConversion.html

## DocAI steps: Review, Validation, Verification, Rescan (human tasks)
Human operator steps. Review handles low-confidence classification (the system learns from operator corrections);
Validation reviews extracted field data; Verification is a second operator double-checking some extracted data;
Rescan lets operators send poor-quality documents back for rescanning.
**Where:** **Steps** > **Review** / **Validation** / **Verification** / **Rescan** tab; set the tab's question to Yes.
| Setting | Applies to | Notes |
|---|---|---|
| **Who can review?** | Review, Rescan | Mandatory, at least one entry. Default **Everyone (Group)**. |
| **Who can validate?** | Validation | Mandatory, default **Everyone (Group)**. |
| **Who can verify?** | Verification | Mandatory, default **Everyone (Group)**. |
| **Average duration** | all four | Average time a user spends. Default 0 Minutes. |
| **Add an additional validation step** | Validation (also listed on Verification page) | One validation step by default; each extra step has its own users and duration. |
| **Rescan after** | Rescan | Checkboxes **Review**, **Validation**, **Verification**; each only available when that step is enabled; default Selected. Clearing an option makes it unavailable for that solution. |
Assigning users: **Create new** (New group window: name, **Add** members, **Done**, **Save**) or **Add** (Add reviewers window, **Done**).
Resource groups are managed in Advanced Studio.
**Gotchas:** Verification requires Validation; if Validation is disabled while both are on, Verification is disabled
automatically. The Rescan page says the **Verification** option is available only when the Validation step is enabled
(likely a doc slip). Several pages reuse the "reviewing the classification results" wording for Average duration.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureTheReviewUserOperation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureTheValidationUserOperation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureTheVerificationUserOperation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureDocumentReScan.html

## DocAI step: PDF generation
Adds a PDF version of processed documents to the export ZIP.
**Where:** **Steps** > **PDF Generation** tab > **Enable** = Yes > choose a profile.
Default profiles: **Compressed PDF**, **Uncompressed PDF**; extra PDF profiles are added in Advanced Studio.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigurePDFGeneration.html

## DocAI step: Document export (channels)
Defines where processed documents go. Export includes each imported document in original form plus the processed
documents. Data format (CSV/JSON) is set separately under Settings > Export.
**Where:** **Steps** > **Export** tab > **Export channel** list.
| Channel | What it does | Settings |
|---|---|---|
| **None** | No export | - |
| **Download** | ZIP downloadable by assigned users/groups | **Assign download task to** (Create new / Add) |
| **Azure Blob storage** | Export to Azure storage container | **Storage Account** (or **Create new**; Azure Blob config in Advanced Studio), **Container Name**, **Export mode** |
| **REST API** | External system pulls via REST calls | Read-only info for three calls: **Logon**, **Export**, **Logoff** |
| **Local Drive / Share** | Write to local drive or network share | **Destination path**, **Unzip on save**, **On filename collision** |
Azure **Export mode** (only when Settings > Processing **Mode** = **Folder**): **Folder** (merged, compressed file of all
documents, default) or **Document** (separate file per document). Switching processing mode from document to folder resets it to default.
REST API: each call shows tabs **General** (HTTP method, endpoint path, sample URL, content type), **Parameters**,
**Response**, **Response messages** (Logoff has three tabs). You implement the calls in your external system; no green/red status icons for this channel.
Local Drive / Share:
| Setting | Notes |
|---|---|
| **Destination path** | Static path (e.g. `C:\Export\ProcessedDocs` or a UNC share) or a variable via variable selector; secure server variables supported. Must be accessible by the Core Worker Service account. Missing path or no write permission suspends the job with an error. Empty path = red status. |
| **Unzip on save** | Extract ZIP at destination then delete the ZIP. Default cleared (ZIP saved as is). |
| **On filename collision** | **Overwrite** (default), **Rename** (append incrementing number), **Suspend** (suspend job with error). |
**Gotchas:** Local Drive / Share on OPMT and Azure deployments needs an on-premise Integration Server installation with
access to the destination path (see the DocAI Studio Administrator's Guide). Recommended prerequisites: Configure export
settings, field extraction, optional PDF generation (Download also lists classification).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_ConfigureDocumentExport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UseDownloadForExport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UseAzureBlobStorageForExport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UseRESTAPIForExport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UseLocalDriveShareForExport.html

## DocAI step: Document deletion
Deletes documents when processing completes.
**Where:** **Steps** > **Delete** tab.
| Setting | Default | Notes |
|---|---|---|
| **Delete documents from DocAI when processing is complete** | No | Yes deletes once exported. |
| **Delete after X days** | 0 | Max retention 180 days. 0 = permanently deleted immediately when processing completes. |
**Gotchas:** with the REST API export channel, set a retention value so documents remain available for the external system to export.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureDocumentDeletion.html

## DocAI Settings: overview and General tab
Settings tabs: **General**, **Processing**, **Import Channels**, **Export**, **Access**.
**Where:** ribbon **Settings** > tab.
General tab:
| Setting | Notes |
|---|---|
| **Solution name** | Rename. |
| **Description** | Free text. |
| **Application icon** | Image on the Workspace App List. Default **Quick Apps.png**. **New** > Upload images window (**Category**, **Browse** or drag, **Overwrite existing files**, **Save**, **Finish**); saved to the database. |
| **Category** | Default **Default Category**. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_SolutionSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureGeneralSettings.html

## DocAI Settings: Processing (mode, recognition, separation, classification, extraction, fuzzy lookup)
**Where:** **Settings** > **Processing** tab; sections Processing, Separation, Classification, Extraction, Fuzzy Lookup Sources.
Processing:
| Setting | Values / default | Notes |
|---|---|---|
| **Mode** | **Document** / **Folder** (default) | Passed as a variable to every step. Not editable once the workflow is customized. |
| **Recognition provider** | **OmniPage** (default), **Tungsten**, **Tungsten with Layout**, plus providers configured in Advanced Studio | OmniPage: fast, machine print. Tungsten: Azure AI Document Intelligence Service via a Tungsten volume, raw text; recommended for hand print and boxed form fields. Tungsten with Layout: uses text hierarchy/structure (e.g. tables). |
| **Perform OCR on entire document at once** | default No | Tungsten / Tungsten with Layout. Yes = whole document in one transaction; No = page by page. Required for multi-page tables or each page's table extracts separately. |
| **Use for table detection** | Yes/No | Tungsten with Layout: Azure service does table detection instead of Tungsten's. |
| **Language of documents** | default English | Only with OmniPage; language is auto-detected for Tungsten, Tungsten with Layout, Clarity, Azure AI Document Intelligence Service. |
Separation: **Enable Trainable Separation** (default No) only when Mode = Folder and layout or content classification is enabled; uses the classification training documents. Generative AI classification needs no separation.
Classification:
| Setting | Default | Notes |
|---|---|---|
| **Enable classification accuracy calculation** | No | Enables accuracy run with result matrix (F1 Score, Precision, Recall). |
| Layout **Enabled** | Yes | Needs 2 to 5 training documents. |
| Layout **Scope** | **Classify first page only** | or **Classify each page** (stops at first classified page). |
| Layout **Minimum confidence (%)** | 70 | |
| Content **Enabled** | Yes | Needs 10 to 20 training documents. |
| Content **Scope** | **Classify first page only** | or **Classify each page**, **Classify all pages at once** (merge text of all pages). |
| Content **Minimum confidence (%)** | 50 | |
| Generative AI **Enabled** | No | Sends documents to an LLM when trainable classification fails. |
| **Generative AI provider** | **<Default> Tungsten** | Choosing the `<Default>`-tagged entry follows future default changes in Advanced Studio; choosing the same-named untagged entry does not. Missing provider = warning, must reselect to save. |
| **Page count** | 1 | Pages from the start sent to the LLM. |
| Generative AI **Minimum confidence (%)** | 90 | |
| **Run before other classifiers** | No | Yes runs GenAI classification first. |
Extraction: **Enable extraction accuracy calculation** (default No; per solution or per document type) and **Generative AI provider** (same `<Default>` behaviour).
Fuzzy Lookup Sources: **List of fuzzy databases** managed with **Add fuzzy lookup source**, **Edit fuzzy lookup source**, **Delete fuzzy lookup source**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureYourSolutionSettings.html

## DocAI Settings: Import channels
How documents enter a DocAI solution. Channels: Scan/File upload, REST API, Azure Blob Storage, Email. None is mandatory.
**Where:** **Settings** > **Import Channels** > channel.
Scan/File upload:
| Setting | Default | Notes |
|---|---|---|
| **Scan support** | **All devices** | or **MFD devices only**. |
| **Separation profile** | None | Only when Mode = Folder. Built-ins: **Separate into single-page documents**, **Separate at any Barcode**. |
| **Scan/VRS profile** | **DocAI** | Extra profiles from Advanced Studio. |
REST API: publish the solution first. Tabs **General**, **Parameters** (includes a JSON payload sample populated from the published solution, specialised for Document vs Folder mode), **Response**, **Response messages** (HTTP status codes). Configured outside DocAI Studio.
Azure Blob Storage: **Enable channel** (No disables all); **Message connector** (OPMT/Azure only, configured on the Tenant Management System), **Storage account name**, **Account access key**, **Container URL**. Behaviour depends on Mode. Prerequisite storage preferences in Advanced Studio and required storage account settings, including: **Require secure transfer for REST API operations** Enabled, **Enable storage account key access** Enabled, **Default Azure Active Directory authorization in the Azure portal** Disabled, **Enable hierarchical namespace** Enabled, **Enable large file shares** Enabled, public network access Enabled, soft delete for blobs/containers/file shares Disabled, **Enable versioning for blobs** Disabled, **Enable version-level immutability support** Disabled, **Enable infrastructure encryption** Disabled.
Email:
| Setting | Notes |
|---|---|
| **Enable channel** | Default No. |
| **Message connector** | OPMT or Azure only (Tenant Management System). |
| **Provider** | **Gmail**, **Microsoft 365**, **Outlook.com**, **Other**. |
| **Mailbox** | Email address; **Connect account** (not for Other) opens OAuth config: **Redirect URI** (read-only), **Client ID** (alphanumeric), **Client secret**, **Token URL**, **Auth URL** (prefilled per provider; adjust for your server) > **Authorize** > **OK**. Creates an OAuth server connection in Advanced Studio; **Disconnect** or disabling the channel deletes it. |
| **Folder** | Folder to monitor. |
| **Include sub folders** | Default cleared. |
| **Post processing** | **Delete emails** (default) or **Move emails** (then **Move to folder**). |
| **Host**, **Password**, **Port** | Only for Other; port default 993. |
**Gotchas:** an OAuth email connection cannot be reused across solutions; each solution needs its own. Docs warn against
personal inboxes: **Delete emails** permanently removes messages. Use a dedicated service mailbox.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_ImportChannels.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureScanFileUpload.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UseRESTAPIInformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UserAzureBlobStorageForDocumentImport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UseEmailForImport.html

## DocAI Settings: Export data format
**Where:** **Settings** > **Export** tab > **Export data format** (used by the export step).
| Value | Notes |
|---|---|
| **CSV file with extracted fields** | Default. One CSV per document type; table data included as a JSON string. |
| **JSON with extracted fields and raw OCR results** | Field data plus raw OCR. When Mode = Folder, **JSON output type**: **Merged file containing all documents** (default) or **Separate file for each document**. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureExportSettings.html

## DocAI Settings: Access
**Where:** **Settings** > **Access**. Users must already exist in Advanced Studio.
| Section | Default | Notes |
|---|---|---|
| **Who can modify this solution** | Everyone with Full Control | Access types: **Full control** (modify + change permissions), **Read/Write** (modify, not permissions), **Read** (view only). **Add**, **Edit**, **Delete**, **New Group**. |
| **Who can use this solution** | Everyone | Runtime access; App list in Workspace only shows apps you can use. |
**Gotchas:** deleting a solution or changing its classification group needs Read/Write or Full control. Publishing pushes
maintenance and functional access to all generated items. Upgraded/imported older solutions: existing maintenance
resources get Full Control and "use" is set to Everyone.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureSolutionAccess.html

## DocAI lifecycle: Save, Publish, Customize workflow, Try, Close
| Action (ribbon) | Effect |
|---|---|
| **Save** | Blocked by red indicators. Increments minor version (V0.05 = saved 5 times); asterisk marks unsaved changes. |
| **Publish** | Blocked by red circles. Increments major version, drops minor (v1.05 becomes v2). Creates and releases: a process map (with an image processing activity converting PDF to images, precondition "Scanned>0" in Advanced Studio), document types and extraction groups, a "Scan create new job" or "Device create new job" form; adds the process to the DocAI Studio solutions list in Advanced Studio. Scanned event is raised automatically with those forms. |
| **Workflow** > **Customize** | Generated workflow is read-only until Customize; after confirming, the **Steps** menu is hidden and user operations can no longer be configured. Toolbar: **Zoom out**, **Zoom in**, **Fit on screen**, **Reset layout** (to last save), **Customize**. Needs a published solution. Republish after customizing. |
| **Try** | Visible only after publish; opens Workspace App list in a new tab reusing your session (no sign-in). |
| **Close** | Unsaved changes are lost. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_SaveYourSolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_PublishYourSolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CustomizeSolutionWorkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_TryYourSolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CloseYourSolution.html

## Manage DocAI solutions (list)
List columns: **Name**, **Locked by**, **Last modified by**, **Last modified date**, **Version**, **Extraction accuracy**,
**Last calculated (Extraction accuracy)**, **Classification accuracy**, **Last calculated (Classification accuracy)**, **Actions**.
**Actions** menu: edit, delete, lock, unlock, view associations, export. Also refresh, filter by category or search term,
import a solution, import a package to an existing solution, create a solution.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_ManageASolution.html

## Manage DocAI solutions: edit, delete, lock, unlock, associations
All from the DocAI solutions page, context menu at the right of a solution.
| Action | Notes |
|---|---|
| **Edit** | Solution must be closed. Standard license: home page **Manage solutions** card shows the five most recently edited; open **Manage solutions** for all. Enterprise license: all listed on the DocAI solutions page. Opens on the **Documents** menu. |
| **Delete** | Solution closed, no live jobs (blocked otherwise). Removes the corresponding process in Advanced Studio. Confirmation prompt. |
| **Lock** | Only if not locked by another resource; locked solution cannot be edited until unlocked. |
| **Unlock** | Only your own lock; needs permission; solution closed. |
| **Associations** | Lists associated artifacts (names and types). |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EditaSolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_DeleteASolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_LockASolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UnlockASolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AssociationsofASolution.html

## DocAI solution export, package import, and handing off to Advanced Studio
Export: context menu > **Export** > **Yes**. Exports the latest published version only (saved but unpublished changes
are excluded) as a ZIP package with all associated items; download the ZIP.
Import a package to an existing solution: DocAI solutions toolbar **Import** (also on the DocAI Studio menu) > pick ZIP >
validity check > **Import**. The ZIP must be a valid DocAI Studio file. A package can carry: PDF generation profiles,
separation profiles (Scan/File upload channel), formatters (field extraction), business processes (sub-process activities),
business rules (business rule activities), custom services (custom service activities), resources and groups, images (app icon).
Whole-solution import is a separate topic (Import a solution, not in this lane).
Edit in Advanced Studio: needs a published solution and a TotalAgility Advanced or Enterprise license. Advanced Studio
**Workflow** > **Business processes** > select solution > edit > **Save** > confirm. This removes the DocAI associations and
the solution can no longer be edited in DocAI Studio (one-way).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ExportASolution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ImportAPackage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EditSolutionInTADesigner.html

## Classification app (Quick Classification): purpose, access, logon
Simplified editor for document types in existing classification groups: add/delete sample documents, drag and drop samples
between document types, add new document types with samples, train, benchmark, save/publish. It edits existing groups;
it does not create groups.
**Where:** Start > All Programs > Tungsten TotalAgility > TotalAgility Studio > **Classification** card or menu; or URL
`http://<TotalAgility server hostname or IP>/TotalAgility/Designer/#/quickclassification` (user credentials or Windows authentication).
List columns: Name, Locked by, Last modified by, Last modified date, Version, Action; edit, lock or unlock a group.
**Gotchas:** needs access to Advanced Studio, Process, Extraction groups and Classification groups (Access control list in
Advanced Studio). The logon page oddly says the "Business Data application" is installed automatically (copy slip).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/c_quickclassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/t_logonqclassi.html

## Classification app: toolbar, editing, document types, training, benchmark, publish
| Toolbar | Notes |
|---|---|
| **New Document Type** | Add a document type. |
| **Delete Document Type** | Only document types created in this session; pre-existing types cannot be deleted. Confirmation. |
| **Train** | Red when training is required; then Save and Publish are blocked. Turns white after successful training. Result circles green/amber/red; aim for green, add samples and retrain otherwise. |
| **Benchmark** | Only when a benchmark document set in Transformation Designer is set to "Upload Benchmark Set to Server for Classification", or an imported package includes one. Run before and after changes. Benchmark set applied to a group is included in export packages. |
| **Save** / **Publish** | Blocked while Train is red. |
| **Close** | Prompts to save unsaved changes. |
Editing a group (select it or context menu **Edit**) shows a warning: saving removes the association with the Capture
Solution (other Capture Solution artifacts unaffected). Confirm **Yes**.
Adding samples: drop files on a document type or **Upload**; new type: **New Document Type**, name, **Upload**, checked on
**Save** (green tick = OK). Guidance: clean, readable samples, one type per document type; 3-5 samples for fixed or
semi-structured forms (application form, sales order), 10-20 for unstructured (legal contract, customer letter).
Manage: rename (select name), delete an uploaded sample (header count updates), open full screen.
**Gotchas:** a package imported from another server keeps its benchmark set, but it is not available in Transformation
Designer on the new server; copy the original set across manually.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/r_QCToolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/t_editqclass.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/t_CreateANewDocumentTypes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/t_ManageADocumentType.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/c_TrainYourDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/t_RunaBenchmark.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Classification/c_SaveAndReleaseTheClasificationGroup.html
