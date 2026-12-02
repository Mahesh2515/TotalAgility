# Activities: Capture classify extract review

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Capture activities catalogue and shared settings
- Classification activity
- Extraction activity
- Validation activity (manual)
- Document review activity (manual)
- Delete activity
- Composite activity
- Export activity
- PDF generation activity
- Chapter 1: Imaging - capture nodes overview
- Chapter 3: Capture activities - list and inheritance rule
- Chapter 3: Capture activities - classification, extraction, review, delete, composite, export

## Capture activities catalogue and shared settings
| Automatic | Manual |
|---|---|
| Classification, Extraction, Delete, Composite, Export, PDF generation, Document conversion, Bar code and patch code detection, Image processing, Image quality analysis, Transfer, Mark finished, OCR, Online learning copy, Save to Local Drive/Share | Scan, Document review, Validation, Verification |
Inheritance: a Capture activity in an embedded process inherits Capture settings (classification group, Capture access permissions, other Capture process settings) from the parent; in a subjob it uses the subjob process settings.
Common setting on Transformation Server activities, **Reject documents on exceptions**:
| Option | Behaviour |
|---|---|
| **Use system level setting** (default) | Follows "Reject documents on exceptions" in System settings (General) |
| **Enabled** | Reject documents/pages instead of suspending; job continues and handles rejected documents |
| **Disabled** | Suspend the activity on exception |
Classification group via variable: a String process/server variable holding the classification group GUID (copy it from the classification group's General properties).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpcapture.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityclassification.html

## Classification activity
Automatic; classifies documents into folders by document type; has a separation profile property; creates a record in Job History / View Job. Runs automatically if Transformation Server is installed. On failure the job is suspended with a job note.
**Where:** **Type** > **Capture** > **Classification**.
| Setting | Notes |
|---|---|
| **Input document/folder** | Document or folder variable |
| **Separation profile** | Optional, only for folder input |
| **Inherit from process** | Use process classification group; clear to choose a **Classification group** or GUID String variable |
| **Reject documents on exceptions** | See Capture shared settings |
| Partial completion | Supported |
**Gotchas:** Missing classification group (inherited but not set on process, or not set on activity) shows a message; you can save but not release until fixed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityclassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityclassification.html

## Extraction activity
Automatic; extracts and stores data from documents. Runs if Transformation Server is installed; failure suspends job with job note.
**Where:** **Type** > **Capture** > **Extraction**: **Input document/folder**; additional input variables allowed (simple types, readable in Transformation Designer script); **Reject documents on exceptions**; partial completion supported.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityextraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityextraction.html

## Validation activity (manual)
Operator validates documents/folders using the generated Validation form. Not supported in a business rule.
**Where:** **Type** > **Capture** > **Validation**.
| Setting | Notes |
|---|---|
| **Input document/folder** | Exactly one Document or Folder variable; other inputs/outputs on Inputs/outputs tab (not Document/Folder, but their fields allowed). Output parameters set only on completion; lost on cancel |
| **Allow validation to complete with invalid fields** | Default off (error at runtime if invalid); when on, completes; invalid documents can also be rejected |
| **Allow operator to classify documents** | Classification group inherited from process; clear **Inherit classification group from process** to pick **Classification group** or GUID String variable |
| Page rendition | Inherited from system; clear **Inherit settings from system** to set **Default displaying image** |
| Imported documents | Inherited from process; clear **Inherit settings from process** for **Merge / Split / Delete** and **Rotate / Reorder**; keep both clear to preserve originals of imported (non-scanned) documents |
| **Copy online learning documents asynchronously** | Requires an Online learning copy activity somewhere after this activity |
| **MFP ready** | **No** (default), **MFP friendly**, **MFP only**, **MFP only - no password required** (HP and MFP Emulator devices) |
**Gotchas:** No classification group configured: "You can save the process but cannot release it until the configuration is complete." No partial completion. Capture activities do not support concurrent activity access.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityvalidation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityvalidation.html

## Document review activity (manual)
Operator reviews documents/folders in the generated Document review form. Not supported in a business rule.
**Where:** **Type** > **Capture** > **Document review**. Settings as Validation: one **Input document/folder**; classification (**Allow operator to classify documents**, **Inherit classification group from process**, **Classification group**/GUID variable); page rendition (**Inherit settings from system**, **Default displaying image**); imported documents (**Merge / Split / Delete**, **Rotate / Reorder**); **Copy online learning documents asynchronously** (needs a later Online learning copy activity); **MFP ready**.
Messages: "Classification group must be mapped at the process level" (inherit on, none on process); "Classification group must be mapped at the activity level" (inherit off, none on activity).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydocreview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydocreview.html

## Delete activity
Automatically deletes a document or folder at runtime (Transformation Server required).
**Where:** **Type** > **Capture** > **Delete**.
| Setting | Notes |
|---|---|
| **Input document/folder** | |
| **Suspend job if deletion fails** | Default clear: on failure the activity still completes and items stay put |
| **Error message variable** | String; message when deletion fails without suspension |
| **Deletion succeeded** | Boolean |
| **Mark completed** | Reporting flag marking documents as finished processing (useful for invalid documents excluded from analytics); keep clear if processing continues |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydelete.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydelete.html

## Composite activity
Runs several capture actions (Image processing, Classification, Extraction) as one activity for better Transformation Server performance. Use standalone activities only for non-linear maps or when other activities must sit between steps. Actions in any order, repeatable; all process the same Document or Folder input. Partial completion supported.
**Where:** **Type** > **Capture** > **Composite** > add for **Actions** > **Actions** dialog.
| Action | Settings |
|---|---|
| **Image processing** | **Name**, **Scan/VRS profiles**, **Convert page images to TIFF** (performance; clear to keep format), **Generate image thumbnails** (non-TIFF; enabled only when Convert is clear), **Save page PDF data**, Scanned image: **Inherit settings from process** or **Save as rendition** + **Page rendition** |
| **Classification** | **Name**, **Separation profile**, **Inherit from process** or specific **Classification group**/GUID variable |
| **Extraction** | **Name** only |
Plus **Reject documents on exceptions**.
**Gotchas:** Classification action not allowed with a Document input. Page renditions apply only to the Image processing action.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycomposite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycomposite.html

## Export activity
Exports documents/folders to a system of record (database, IBM/FileNet, SharePoint, ...) through export connectors associated with the process and document types.
**Where:** **Type** > **Capture** > **Export**.
| Property | Options / notes |
|---|---|
| **Input document/folder** | |
| **Take page image from rendition** + **Page rendition** | Use a rendition instead of source image (falls back to source) |
| **Export order** | **By document order** (per document, each of its connectors) or **By assigned Export Connector** (per connector, all its documents). Disabled for a document input |
| **Export source document** | Sends source file; each non-image file exported separately |
| **Export page image** | Sends documents with pages |
| **Export annotations** | **None** (default), **Annotations only**, **Annotations and masks**. PDFs get native PDF annotations; images get them burned in. Permanent redactions always applied to the exported PDF only |
| **Mark completed** | Mark exported documents complete; keep clear if not the end of processing |
| **Error handling** | **Never stop** (default), **Stop entire job** (route to next activity), **Stop export for error document only** |
| **Export success indicator** | Boolean variable |
| **Documents not exported** | Complex variable: document ID, connector name, error message, document type ID and name |
| **Documents exported** | Complex variable: document IDs |
**Gotchas:** Not supported in Azure. Not supported in a subjob. Connector errors or missing connectors still complete the activity (details in the complex variable). For multiple Export Service instances set "SupportMultipleInstances" and "RemainLoaded" to True in the connector INF file (default folder C:\Program Files (x86)\Tungsten\TotalAgility\ExportConnectors\bin\KEC-TotalAgility). No thread pool setting.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityexport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityexport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actexecution.html

## PDF generation activity
Creates a PDF from a document or each document in a folder using a PDF generation profile (Transformation Server required).
**Where:** **Type** > **Capture** > **PDF generation**.
| Setting | Notes |
|---|---|
| **Input document/folder** | Folder = PDF per document |
| **PDF generation profiles** | Required profile |
| Title, Author, Subject, Keywords | **Document type** (from document type fields; only filled if the document is classified) or **Custom** (variable or static) |
| **Merge page PDF data** | Merge saved page PDF representations (profile ignored); pages without one use image-based PDF. Enables the two below |
| **Retain original PDF metadata** | Keeps original metadata instead of the fields above |
| **Delete page PDF data on success** | Deletes page PDF representations afterwards |
| **Reject documents on exceptions** | |
| Partial completion | Supported (see Partial completion gotchas) |
Embedding files: upload them as asset files and set text extensions `PdfAttachment.AssetName.0`, `.1`, ... (start at 0, no gaps); they are attached automatically.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitypdfgeneration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitypdfgeneration.html

## Chapter 1: Imaging - capture nodes overview
Capture any content, classify, extract, validate and deliver to applications and repositories.
- Capture nodes for process maps include Scan, Extraction, Classification and Image Processing (see
  Capture activities topic below).
- Uses: scan single docs or collections; classify into folders by document type; extract and store data;
  validate/verify/review; process imported and MFP-scanned images; export to a "System of Records"
  (database, IBM/FileNet, EMC/Documentation, SharePoint, ...) via an export connector; transfer documents
  or folders between two linked TotalAgility servers.
- Export images (or images plus extracted text) to PDF or other formats; convert to HTML and XML;
  accessible output for assistive software.
- The property **Initialize from Scan** lets an inbound document automatically start (or restart, or wake
  from a wait state) a process, for example a loan approval process when a loan application arrives.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Capture activities - list and inheritance rule
Automatic: Classification, Extraction, Delete, Composite, Export, PDF generation, Document conversion, Bar
code and patch code detection, Image processing, Image quality analysis, Transfer, Mark finished, OCR,
Online learning copy, Save to Local Drive/Share. Manual: Scan, Document review, Validation, Verification.
**Gotchas:** in an embedded process a capture activity inherits capture settings (classification group,
capture access permissions, other capture process settings) from the parent; in a subjob it uses the
subjob process's settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Capture activities - classification, extraction, review, delete, composite, export
| Activity | Facts |
|---|---|
| Classification | Classifies documents into folders by document type; has a separation profile property; creates a Job History record; runs automatically if Transformation Server is installed; failure suspends the job with a job note |
| Extraction | Extracts and stores data; needs Transformation Server; failure suspends the job |
| Validation (manual) | Validate documents and folders; not supported in a business rule |
| Document review (manual) | Review documents and folders; not supported in a business rule |
| Delete | Deletes a document or folder; can mark deleted documents complete; option to suspend the job if deletion fails; needs Transformation Server |
| Composite | Several capture actions as one activity; better Transformation Server performance. Use standalone activities only in a non-linear map or when other activities must sit inside the chain |
| Export | Exports documents/folders to a System of Records via an export connector; can mark exported documents complete |
**Gotchas:** Export activity: not supported in TotalAgility in an Azure environment; one or more export connectors
must be associated with the process and document types; not supported in a subjob.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
