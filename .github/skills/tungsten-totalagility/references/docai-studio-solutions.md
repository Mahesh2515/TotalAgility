# DocAI Studio: Solutions

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- DocAI Studio: purpose, license tiers and access
- DocAI Studio menu and Settings submenu
- DocAI solution ribbon
- DocAI solutions list page
- DocAI solution build sequence
- DocAI import settings (local network import)
- Import a DocAI solution (ZIP package)
- Create a DocAI solution
- Manage documents and document types
- Add a user-defined document type
- Add a predefined document type
- Edit an existing document type
- Sample documents: training and test documents
- Extraction methods for user-defined document types
- Predefined formatter and validator business rules (DocAI Studio category)
- Field validation rules (per document type)

## DocAI Studio: purpose, license tiers and access
Web-based simplified environment to build a basic document solution with AI help: basic workflow and solution design, fields, field formatters and validators, and capture-enabled processes. Can be done without Transformation Designer or Advanced Studio.

| | Tier 1 Standard | Tier 2 Advanced | Tier 3 Enterprise |
|---|---|---|---|
| Focus | DocAI Studio | Full current TotalAgility | Full-featured TotalAgility |
| Usage | IDP transaction-based | Case-driven | Knowledge-driven |
| Capabilities | DocAI Studio incl. workflow editing of underlying processes; limited activity types (no .NET, SharePoint, web services, RPA and a few others); can add variables but not modify or delete them; no SLA management; Copilot for extraction and Generative AI activity with Tungsten AI provider only; simple Workspace (resource management, license statistics, license reactivation); predefined document types; import from on-premise local network via import settings | All current features except Knowledge Base | All features including Knowledge Base |
| Tokens (Tungsten AI) | Not purchasable separately from concurrent users | Same as Standard | Can buy more tokens independently; in on-premise multi-tenant all tenants share one Azure search service linked to the BPO |

**Where:** (all tiers) `http://<TotalAgilityServer>/TotalAgility/Designer/#/docai/home`, or **Start** > **Tungsten TotalAgility** > **DocAI Studio**. Standard users use the link and credentials from their Sales representative; Advanced/Enterprise log in with credentials or Windows authentication.
Initial view: Standard tier shows a DocAI Studio home page with a home list to switch between Advanced Studio, DocAI Studio and TotalAgility Studio; Advanced/Enterprise open on the DocAI solutions page.
UI header on all pages: logo (home), **Help button**, signed-in user's name with **Profile** and **Logout**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_DocAI.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_Solutions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_LicenseTiers.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_AccessBasedOnLicenseTier.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_UserInterface.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/r_StandardInitialView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/r_InitialViewAdvancedEnterprise.html

## DocAI Studio menu and Settings submenu
Visible to all tiers; for Standard users several items replicate what Advanced/Enterprise users get via Advanced Studio.

| Menu item | Does |
|---|---|
| **Home** | DocAI Studio home |
| **New solution** | Opens the Documents page for a new solution |
| **Manage solutions** | DocAI solutions list |
| **Workspace** | Opens Workspace in a new tab: app list and new jobs, work queue, jobs list, statistics dashboard, administration (users, volume usage) |
| **Settings** | Submenu below |
| **Import** | Import packages to extend a DocAI solution (also on the DocAI solutions page) |

Settings submenu: **Azure Blob Storage** (storage for import), **Categories**, **General settings** (cards: **Email server (SMTP)**, **License** reactivation, **User sessions**, **Capture operations**), **Field formatters** (dates, amounts, percentages; can use business rules created in Advanced Studio), **Field validators** (regular expression or date validation), **Separation profiles**, **PDF generation profiles**, **Scan/VRS profiles**, **Import settings** (only when deployed on-premise), **Error codes** (shared library with Advanced Studio, both directions; used as business rule outputs).
Import packages can contain: PDF generation profiles, separation profiles (Scan/File upload channel), formatters, business processes (sub-process activities), business rules, custom services, resources and groups, images for the application icon.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_DocAIMenu.html

## DocAI solution ribbon
Shown after opening a solution.

| Menu | Purpose |
|---|---|
| **Documents** | Document types; training and test documents |
| **Fields** | Enable and configure extraction and extraction accuracy |
| **Steps** | User operation steps |
| **Settings** | Solution settings |
| **Workflow** | Published projects only; customize the solution workflow |
| **Save** / **Publish** | Save / publish |
| **Try** | Published projects only; opens the App List |
| **Close** | Prompts to save unsaved changes |
**Gotchas:** a red circle on a tab icon marks incomplete configuration; publishing is blocked until all are cleared.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/r_Ribbon.html

## DocAI solutions list page
Lists, creates, imports and manages solutions. Toolbar: **Refresh**, **New** (only once at least one solution exists; first one via **Create new solution**), **Import**, **Category**, **Search**, **Open Workspace**.
Columns: **Name**, **Locked by**, **Last modified by**, **Last modified date**, **Version**, **Extraction accuracy**, **Last calculated (Extraction accuracy)**.
Row menu: **Edit** (any change such as renaming updates the process name and increments the version), **Delete**, **Unlock** (released solutions are locked by default), **Associations** (impact assessment; empty if none).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_Solutions.html

## DocAI solution build sequence
Order matters; some items must exist before the next step.
1. Configure import settings
2. Create a DocAI solution
3. Configure classification (test, enable accuracy, calculate accuracy)
4. Optional trainable separation
5. Documents: add user-defined or predefined document types, upload training then test documents, test classification
6. Fields: enable extraction; for user-defined types add fields (Copilot Auto Extract, suggested fields, lasso, AI table fields, table detection, fuzzy lookups); for both kinds add validation rules and edit field/table properties; test extraction; extraction accuracy
7. Steps: document conversion, review, validation, verification, rescan, PDF generation, export (Download, Azure Blob storage, REST API, Local Drive / Share), document deletion
8. Settings: processing, import channels (scan and file upload, REST API, Azure blob storage, email), solution access
9. Save, 10. Publish, 11. Customize the workflow, 12. Try, 13. Close
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_SolutionSequence.html

## DocAI import settings (local network import)
Lets Standard-tier (and Advanced/Enterprise) users import files from an on-premise local network whatever the deployment (on-premise, OPMT or Azure cloud). If configured, import channels in DocAI Studio are not needed.
**Where:** on-premise: DocAI Studio **Settings** > **Import settings**. Cloud: needs an on-premise Integration Server (IS) and Message Connector (MC); open the Integration Server at https://[TotalAgility server hostname or IP]/TotalAgility/Designer/default.htm or the Advanced Studio Start menu entry; for Standard users all other settings there are disabled.
Steps: **New** > **New import connection**: **Name**, optional **Description**, **Active** (default on), **Connection mode** = **Direct** (recommended).
Message Connectors (for polling with local connectors; several allowed; messages are sent straight to TotalAgility, not stored in MC): **Name**, **Active**, **Message Connector URL**, **Credential storage** = **Local** (default; process password and administrator password matching the Message Connector Configuration; admin password not shown in Direct mode) or **External** (secret names in configured external storage). **Test connection**, **Save**.
Import source types in Direct mode: **Cloud file**, **EWS**, **External fax server**, **FILE**, **IMAP**, **MS Graph**.
**Gotchas:** FoIP, SMTP and POP3 are not supported in Direct mode (use Storage mode); **Enable SMTP server** and **Enable FoIP server** are unavailable in Direct mode. Storage mode details are only in the Advanced Studio help.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureImportSettings.html

## Import a DocAI solution (ZIP package)
**Where:** DocAI Studio menu or DocAI solutions toolbar > **Import**; pick the exported ZIP; the system validates it is a DocAI package; select **Import**.
A sample solution ships for on-premise and on-premise multi-tenant installs in `C:/Program Files/Tungsten/TotalAgility/Sample Processes/IDP Starter Pack` (zip of sample documents; uses Generative AI classification, Copilot Auto Extract fields and AI table fields for two document types).
Package may contain the same item kinds as the menu import (PDF generation and separation profiles, formatters, business processes, business rules, custom services, resources and groups, icon images).
**Gotchas:** import is refused when a solution with the same name or ID exists with a newer version; same name exists with a different ID (names must be unique); the package comes from Advanced Studio. A form name clash prompts you to rename the incoming form (associated processes are updated); cancel lets you rename the existing form first.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ImportSolution.html

## Create a DocAI solution
**Where:** DocAI solutions page > **Create new solution** (first time) or **New**; fill **New solution**, then **Create solution**.

| Setting | Values / default | Notes |
|---|---|---|
| **Solution name** | Max 40 characters; only hyphen and underscore allowed as special characters | Also used for the generated process and forms; duplicate gives an error; if an existing item such as a form group has the same name, either change the name of the current item or rename the existing solution and republish; renaming after publish updates the associated process |
| **Processing mode** | **Folder** (default, batch) or **Document** (one at a time) | Document mode: rescan replaces the document; separation and multi-document export settings are disabled |
| **Recognition provider** | **OmniPage** (default, fast, machine print) / **Tungsten** / **Tungsten with Layout** | Tungsten sends to Azure AI Document Intelligence Service using a Tungsten volume; recommended for hand print or boxed forms. Layout variant uses text hierarchy, e.g. tables |
| **Perform OCR on entire document at once** | Default No (page by page) | Set Yes for multi-page tables, otherwise each page becomes a separate table |
| **Use for table detection** | Tungsten with Layout, or a different Azure AI Document Intelligence Service endpoint | Yes = Azure service detects tables instead of Tungsten table detection |
| **Enable generative AI classification** | Default No | Used when trainable classification fails |
Other recognition providers appear if configured in Advanced Studio. Later edits: name on **Settings** > **General**; others on **Settings** > **Processing**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_createsolution.html

## Manage documents and document types
The Documents page opens after creating a solution. Toolbar: **New Document Type**, **Delete Document Type** (only with two or more types; at least one required), **Train** (trains all types; disabled until documents exist; red when training is required).
Per document type: icon (user-defined or predefined), name (rename/delete), **Default** toggle (only one; used when the system cannot identify a document), training circle (how well training documents aid classification). Sub-headers **Training Documents** / **Test Documents** with **Upload training documents** / **Upload test documents** and a document count.
A solution can mix user-defined and predefined document types; add a document type before configuring extraction.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_SolutionDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_DocumentTypes.html

## Add a user-defined document type
**Before:** several samples per type for trainable classification; generative AI classification enabled if you will use it.
**Where:** **Documents** > **New Document Type**.

| Setting | Notes |
|---|---|
| **Name** | Unique; no special characters except hyphen |
| **Include in generative AI classification** | Only when gen-AI classification is on; default selected |
| **Description for generative AI classification** | Max 1000 characters, counter shown; if blank the type **Name** is sent to the LLM |
| **Use predefined document type** | Keep cleared |
Then **Save**, optionally set **Default** to Yes, save the solution.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AddUserDefinedDocumentType.html

## Add a predefined document type
Predefined document types come from the Tungsten DocAI Accelerators (many document types with ready field extraction; regularly updated; field lists are in the Accelerators help, not here).
**Where:** **Documents** > **New Document Type** > select **Use predefined document type**, pick from the **Predefined document types** list (search field filters it).

| Setting | Notes |
|---|---|
| **Name** | Auto-filled after selecting a predefined document; up to 50 characters; no special characters except hyphen |
| **Include in generative AI classification** | Only when gen-AI classification enabled; default selected |
| **Description for generative AI classification** | Max 1000 characters; blank = the type name is sent |
| **Use predefined document type** | Shows the license required to use the type in production |
**Gotchas:** for predefined types all fields are preconfigured and you cannot add extraction fields; you can apply formatting and validation (except on table fields). Several samples per type are still needed for trainable classification.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AddPredefinedDocumentType.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_FieldExtractionForPreconfiguredDocumentTypes.html

## Edit an existing document type
Edit in place instead of deleting and re-adding. **Where:** **Documents** > select the document type header (collapse others to avoid mistakes).
Editable in the header: **Name** (double-click), an unnamed gen-AI toggle (only when **Enabled** is on in **Settings** > **Classification** > **Generative AI Classification**; off hides the description), **Description** (sent to the LLM; blank = name used), **Default**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EditExistingDocumentType.html

## Sample documents: training and test documents
Training documents train classification, extraction and (if enabled) separation, and feed classification accuracy. Test documents test classification and extraction (and both accuracy calculations).

| | Training | Test |
|---|---|---|
| File types | TIFF, JPEG, PNG, PDF | TIFF, JPEG, PNG, PDF |
| Quality | Ideal, high resolution, no scan artifacts, all expected fields filled | Readable; realistic artifacts and empty fields are useful |
| Content | Only that document type (layouts may differ) | Any type |
| Length | Avoid more than four pages | Any |
| Colour | Avoid full colour; bitonal recommended | Bitonal and colour |
Recommended 2 to 5 training documents. Documents can be moved between training and test.
**Where:** **Documents** > document type > **Upload training documents** / **Upload test documents**; delete any with an exception (failed recognition, product issue or timed-out session) using **Delete document**; **Save**; then **Train**.
Training circle after training: grey = not trained; orange = more samples recommended (can still classify, e.g. consistent layout); red = a sample has insufficient quality, replace it; green = enough.
**Gotchas:**
- Changing training documents or the document type after training requires retraining; adding test documents does not.
- Training documents are not required for a document type that uses generative AI classification.
- Test documents should be uploaded after the solution is trained.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_SampleDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UploadTrainingDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UploadTestDocuments.html

## Extraction methods for user-defined document types
Methods (combinable): suggested fields (default), Copilot fields (manual descriptions or Copilot proposed fields), lasso, table detection, automatic tables, detected table added as AI table field.
**Gotchas:** bar codes can only be extracted by lasso; lasso cannot capture multiple lines (use a suggested or Copilot Auto Extract field). Predefined types: no new fields, only formatting and validation.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_FieldExtractionForUserDefinedDocumentTypes.html

## Predefined formatter and validator business rules (DocAI Studio category)
Shipped business rules in the DocAI Studio category. Naming: "Format [Function Name]", "Validate SF [Validation Name]" (single field), "Validate MF [Validation Name]" (multi-field).
Formatters (examples input > output where useful): `Format Capitalize`, `Format Currency` (1234.56 > $1,234.56), `Format Date` (20240115 > 01/15/2024), `Format DateTime`, `Format HTML2Text`, `Format MaskCreditCard` (last four digits), `Format MaskEmail`, `Format MaskPhone`, `Format MaskSSN` (***-**-6789), `Format NormalizeEmail`, `Format NormalizePhoneNumber`, `Format NormalizeWhitespaces`, `Format PadLeft`, `Format PadRight`, `Format Percentage` (0.75 > 75%), `Format PhoneNumber`, `Format RemoveAllButDigits`, `Format RemoveAllButLetters`, `Format RemoveChars`, `Format RemoveDigits`, `Format RemoveLetters`, `Format RemoveSpecialCharacters`, `Format RemoveSubString`, `Format RemoveWhitespaces`, `Format Replace`, `Format ReplaceFirst`, `Format ReplaceLast`, `Format ReplaceSubString`, `Format SSN` (123-45-6789), `Format Time`, `Format ToBoolean`, `Format ToCamelCase`, `Format ToChar` (65 > A), `Format ToDecimal` (123.456 > 123.46), `Format ToDouble`, `Format ToFloat`, `Format ToInt` (123.45 > 123), `Format ToLong`, `Format ToLowerCase`, `Format ToPascalCase`, `Format ToString`, `Format ToTitleCase`, `Format ToUpperCase`, `Format TruncateToLength`.
Multi-field validators: `Validate MF Contains`, `Validate MF ContainsLetter`, `Validate MF ContainsSpecialCharacter`, `Validate MF EndsWith`, `Validate MF Equals`, `Validate MF IsAfter`, `Validate MF IsAgeBetween`, `Validate MF IsAgeGreaterThan`, `Validate MF IsAgeLessThan`, `Validate MF IsAmountBetween`, `Validate MF IsBefore`, `Validate MF IsBetween`, `Validate MF IsDateBetween`, `Validate MF IsDayOfWeek`, `Validate MF IsExactLength`, `Validate MF IsGreaterThan`, `Validate MF IsGreaterThanOrEqual`, `Validate MF IsGreaterThanZero`, `Validate MF IsLengthBetween`, `Validate MF IsLessThan`, `Validate MF IsLessThanOrEqual`, `Validate MF IsMaxLength`, `Validate MF IsMinLength`, `Validate MF IsNewerThanDays`, `Validate MF IsOlderThanDays`, `Validate MF IsWithinLastDays`, `Validate MF IsWithinNextDays`, `Validate MF NotEquals`, `Validate MF StartsWith`.
Single-field validators: `Validate SF ContainsDigits`, `Validate SF ContainsLetters`, `Validate SF ContainsSpecialChars`, `Validate SF IsAlpha`, `Validate SF IsAlphanumeric`, `Validate SF IsAmountNegative`, `Validate SF IsAmountPositive`, `Validate SF IsCreditCardNumber`, `Validate SF IsCurrency`, `Validate SF IsDate`, `Validate SF IsDecimal`, `Validate SF IsEmail`, `Validate SF IsEmpty`, `Validate SF IsEuropeanDate` (DD/MM/YYYY), `Validate SF IsEven`, `Validate SF IsInFuture`, `Validate SF IsInPast`, `Validate SF IsNegative`, `Validate SF IsNotEmpty`, `Validate SF IsNotNumber`, `Validate SF IsNumber`, `Validate SF IsNumeric`, `Validate SF IsOdd`, `Validate SF IsPercentage`, `Validate SF IsPhoneNumber`, `Validate SF IsPositive`, `Validate SF IsSSN`, `Validate SF IsThisMonth`, `Validate SF IsThisYear`, `Validate SF IsToday`, `Validate SF IsTomorrow`, `Validate SF IsUKDate` (DD/MM/YYYY), `Validate SF IsUKPostcode`, `Validate SF IsURL`, `Validate SF IsUSDate` (MM/DD/YYYY), `Validate SF IsUSZIPCode`, `Validate SF IsValidBIC`, `Validate SF IsValidIBAN`, `Validate SF IsValidSwift`, `Validate SF IsWeekday`, `Validate SF IsWeekend`, `Validate SF IsWholeNumber`, `Validate SF IsYesterday`, `Validate SF IsZero`.
**Gotchas:** parameters of each rule (e.g. pad character, length, age bounds) are Not stated in the docs; some MF rules (`Validate MF IsGreaterThanZero`, `Validate MF IsNewerThanDays`) are described as single-value checks despite the MF type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/All_Shared/Capture/c_predefbusrules.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/All_Shared/Capture/c_predefform.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/All_Shared/Capture/c_predefval.html

## Field validation rules (per document type)
Validators bound to fields or AI table columns of one document type, limited to predefined business rules. For cross-type reuse or other methods use **Settings** > **Field validators** or Advanced Studio.
**Where:** **Fields** > document > **Field validation rules** > **Add a field validation rule** (the edit icon instead creates an inline validator).

| Setting | Notes |
|---|---|
| **Name** | Unique, mandatory |
| **Business rule** | SF or MF validator from the DocAI Studio category, mandatory |
| Rule inputs | SF: bound to the chosen field only, visible on its **Local** tab (to use the same check on another field, create a new rule with the same business rule); MF: bound to all chosen fields, visible only in this window |
| **Rule makes uncertain extraction results valid** | Default cleared |
**Add**, reorder with arrows, **Save**. Validators run in listed order; each runs only if all earlier ones passed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AddFieldValidationRules.html
