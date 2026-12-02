# Activities: Capture imaging scan transfer

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Document conversion activity
- Handle document conversion exceptions (email rejected documents)
- Bar code and patch code detection activity
- Image processing activity
- Image quality analysis activity
- Scan activity (manual)
- Verification activity (manual)
- Transfer activity
- Mark finished activity
- Mark finished activity (Capture)
- OCR activity (Capture)
- Online learning copy activity (Capture)
- Save to Local Drive/Share activity (Capture)
- Chapter 3: Capture activities - PDF generation, Document conversion, Bar code and patch code detection
- Chapter 3: Capture activities - Image processing and Image quality analysis
- Chapter 3: Capture activities - Scan, Verification, Transfer, Mark finished, OCR, Online learning copy, Save to Local Drive/Share

## Document conversion activity
Applies a document conversion profile to any document regardless of import source; works in synchronous and asynchronous maps.
Can: convert MSG, EML, MS Office, CSV, TXT, LOG, RTF, XPS, OpenOffice, HTML, MIME HTML (MHT), VCF to PDF; convert password-protected PDFs to PDF, TIFF or PDF/A; convert images (GIF, JPEG, PNG, HEIF, HEIC, BMP, JFIF) to TIFF; normalize images (scaling, orientation) before other capture activities. Use Image processing for eVRS.
Cannot: convert image files to PDF (use PDF generation); convert password-protected PDF Portfolio and ZIP files.
**Where:** **Type** > **Capture** > **Document conversion**.
| Setting | Notes |
|---|---|
| **Input document/folder** | Must be a folder if the profile uses Enable Portfolio PDF extraction, Enable ZIP extraction or Concatenate multiple PDF files; also a folder when ExtractEmlAndMsg is True |
| **Conversion profile** | Mandatory |
| **Password** | Dynamic complex list of encrypted passwords |
| **Save page PDF data** | Splits source PDF into page PDFs saved as page binary extensions |
| **Reject documents on exceptions** | |
Password-protected PDFs: create a Dynamic complex variable (1 column, many rows) of plain passwords, encrypt it by calling `EncryptStrings` in `TotalAgility.Sdk.ServerService` (e.g. via a .NET activity; array in, array out), pass the encrypted variable to **Password**. Passwords are tried in order; none matching fails conversion. Use a synchronous process because passwords sit in clear text until encrypted.
**Gotchas:** With Microsoft Office applications in the Document Converter, conversion runs on one system at a time, no parallelism.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydocconversion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydocconversion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityconvpassword.html

## Handle document conversion exceptions (email rejected documents)
Unsupported formats imported via Message Connector can be lost; route them by email instead.
1. **System** > **System settings** > **System** > **General**: under **Transformation server** select **Reject documents on exceptions**, Save.
2. In the map add a Decision after the Document conversion node (e.g. "Documents Rejected?"); condition uses folder variable > **System** > **Has rejections**.
3. Add an Email activity on the True path: Attachments = folder variable > **System** > **Documents**; Body = folder > **System** > **Rejection reason**.
4. Save and release.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_handlerejecteddocuments.html

## Bar code and patch code detection activity
Detects bar/patch codes using a profile and exposes them to the process. Map the **Bar codes** system property (Data Object) to a Data Object variable based on "Document Bar codes". Bar code types appear as numeric identifiers, not names.
**Where:** **Type** > **Capture** > **Bar code and patch code detection**: **Input document/folder**, **Bar code and patch code profile**, **Rescan existing bar codes** (on: rescan types in the profile; off: only missing types), **Reject documents on exceptions**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitybarpatchcode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityconfigbarpatchcode.html

## Image processing activity
Converts documents/images to TIFF and normalizes them (size, resolution, colour) with the Scan/VRS profile's EVRS or image enhancement settings. Applies to all documents of the job, whatever the creation channel (MFP, Web scan, upload, import, mobile...). Converts BMP, GIF, HTML, JPG, Word (.docx/.doc), Excel (.xlsx/.xls, Excel 97-2010), PDF, PNG, RTF, TXT. Multipage files split per page; source text saved as OCR data; originals kept as document source.
**Where:** **Type** > **Capture** > **Image processing**.
| Setting | Notes |
|---|---|
| **Input document/folder** | |
| **Scan/VRS profiles** | At least one; Default scan/VRS profile preselected; or variable with profile name |
| **Convert page images to TIFF** | Default on |
| **Generate image thumbnails** | Default on for non-TIFF formats |
| **Save page PDF data** | Page PDFs as binary extensions; needs the PDF to permit content copying (Acrobat: Enable copying of text, images, and other content; Content Copying and Content Copying for Accessibility allowed) |
| **Inherit settings from process** / **Save as rendition** / **Page rendition** | Existing rendition not overwritten; after upgrade inherit is on and the rendition option hidden |
| **Reject documents on exceptions** | |
**Gotchas:**
- For MFP scanning as first activity of a Device create new job process, set precondition [SCANNED[ >0 (as printed; likely [SCANNED] >0).
- Advanced EVRS settings string overrides image enhancement settings (e.g. Auto rotate) except **Delete blank page**, which must be selected explicitly.
- PDFs: select Image enhancement settings in the profile or pages get extra letter spacing and cannot be classified/extracted. Recommended for PDFs so a TIFF exists for OCR lassoing.
- To convert image file to TIFF use Document conversion first, then Image processing.
- Expected cost and Help text do not apply. Failure suspends the job.
- Document files (Word, Excel, HTML, RTF, TXT) are identified by MIME type; if the MIME type is not set or not recognized, the file is treated as an unknown format.
- Logging: in Tungsten\TotalAgility\Transformation Server\Kofax.CEBPM.ProcessingService.Host.exe.config change `<add name="TraceLevelSwitch" value="Warning"/>` to All.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityimageprocessing.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityimageprocessing.html

## Image quality analysis activity
Analyzes page images (glare, shadow, focus, blur) without changing them; results are written per page as text extensions for later use. Page-level images only (convert PDFs to TIFF first). Only for phone-camera images of small documents (ID cards, passports).
**Where:** **Type** > **Capture** > **Image quality analysis**.
| Threshold | Default | Range | Error code |
|---|---|---|---|
| **Blur threshold sensitivity** | 10 | 0-100 (higher = more sensitive) | 106 |
| **Blur threshold percentage** | 70 | 0-100 (higher = less sensitive) | 106 |
| **Under saturation threshold sensitivity** | 18 | 0-100 (higher = less sensitive) | 104 |
| **Under saturation threshold percentage** | 49 | 0-100 (higher = less sensitive) | 104 |
| **Over saturation threshold sensitivity** | 10 | 0-100 (higher = less sensitive) | 105 |
| **Over saturation threshold percentage** | 33 | 0-100 (higher = less sensitive) | 105 |
Error codes: 0 none; 102 missing borders; 103 glare; 104 poorly lit; 105 overly lit; 106 blurred; 107 shadows; 108 overly skewed; 109 low contrast with background. Multiple conditions: code of the first found, all listed in the description. Plus **Reject documents on exceptions**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityimgqtyanalysis.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityimgqtyanalysis.html

## Scan activity (manual)
Scans one document or a collection. If several Scan activities use the same document/folder variable, the extraction group version from job creation is reused for the job's lifetime even if the group changes. Not supported in a business rule. At runtime the generated Scan - new activity form appears.
**Where:** **Type** > **Capture** > **Scan**.
Capture **Options** (each also takes a **Bar code and patch code profile**):
| Option | Variables |
|---|---|
| **Create new document** | **New document** (not supported by the cSF client) |
| **Add new document to existing folder** | **Target folder** + **New document**; Document/Folder variables cannot be activity inputs/outputs (their fields can) |
| **Add pages to existing document** | **Target document** |
| **Add documents/pages to existing folder** | **Target folder** + optional **Separation profile** |
| **Create new folder and add documents** | **New folder** + **Separation profile** |
| **Create new subfolder and add documents** | **Target folder** + **New folder** + **Separation profile** |
Scan settings: **Scan/VRS profiles** (Default profile; **Add** > **Add scan/VRS profiles**; first = initial default; a profile chosen during scanning persists for future sessions; reorder), Scanned image (**Inherit settings from process** or **Save as rendition** + **Page rendition**).
Scan operator settings: **Allow operator to classify documents** / **Inherit classification group from process** / **Classification group** (GUID variable allowed; "You can save the process but cannot release it until the configuration is complete." if missing); page rendition (**Inherit settings from system**, **Default displaying image**); Rescan (**Auto-navigate to next rejected page/document on rescan**, **Complete only when no rejected pages/documents**); Imported documents (**Merge / Split / Delete**, **Rotate / Reorder**); **After scan event** (fired after scanning; set the same event as precondition of the next Capture activity); **MFP ready** (No default).
Runtime behaviour by mapping:
| Mapping | Result |
|---|---|
| Target folder instance ID set, new document ignored | New document scanned into target folder, document variable updated |
| Target folder set, no new document mapped | Multiple documents stored in target folder |
| Target folder without instance ID, document or folder mapped | Fails (no valid instance ID) |
| Target document instance ID set | Pages added to it |
| Target document without instance ID | Fails |
| Target folder without instance ID + folder variable mapped | Subfolder created in target, folder variable updated (as printed; contradicts row 3) |
| No target, new document mapped | New folder of default folder type, document variable updated |
| No target, new folder mapped | New folder of specified type, folder variable updated |
| Nothing mapped | Scan cannot proceed |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityscan.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityscan.html

## Verification activity (manual)
Verifies documents/folders with the generated Verification form. Not supported in a business rule.
**Where:** **Type** > **Capture** > **Verification**.
| Setting | Notes |
|---|---|
| **Input document/folder** | Exactly one Document/Folder variable; other inputs/outputs (not Document/Folder) on Input/Output tab |
| **Allow verification to complete with unverified fields** | Default off: error at runtime with unverified fields; documents can be rejected instead |
| **Inherit settings from system** / **Default displaying image** | Page rendition |
| **MFP ready** | **No** (default), **MFP friendly**, **MFP only**, **MFP only - no password required** |
**Gotchas:** Documents rejected before the Verification activity show read-only (newly rejected ones can be un-rejected). Since 7.11.0 Check box and Combo box fields render as such; Document Verification forms imported from older versions must be regenerated and re-released.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityverification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityverification.html

## Transfer activity
Moves documents/folders (with metadata, all subfolders) between two linked TotalAgility servers to the target root, deleting them from the source. A job is also created per the **Job type** setting; on which server that job is created is Not stated in the docs.
**Where:** **Type** > **Capture** > **Transfer**.
| Setting | Notes |
|---|---|
| **Linked server** | Link defined between servers |
| **Input document/folder** | Folder or Document variable |
| **Suspend job on error** | Default on; clear and map **Error code** variable to handle manually |
| **Job type** | **Create new job**, **Create new case** (+ **Case reference**), **Create job in case** (**Case ref**/**Case ID** + **Case identifier**) |
| **Process** | Process or case for the created job; map variables to its parameters |
| **Created job** | Variable receiving the created job ID |
Error codes: 2147199033 `UnknownException`; 2147198983 `LinkedServerNotFound`; 2147198982 `LinkedServerLicensingError` (servers on different Licensing servers); 2147198981 `InvalidLinkedServerUrl`; 2147198980 `InvalidCurrentServerCredentials`; 2147198979 `InvalidTargetServerCredentials`; 2147198938 `EXPORT_DOCUMENT_NOT_CALLED`; 2147198937 `EXPORT_FOLDER_NOT_CALLED`; 2147198936 `FOLDER_LOCKED_BY_ANOTHER_USER`; 2147198935 `DOCUMENT_LOCKED_BY_ANOTHER_USER`.
**Gotchas:** Does not decrement volume count on target. Extraction/Classification groups are not created on the target; import them manually. Fails if the link is removed, target credentials are wrong, or the item is locked. Restarting a failed job moves only items not yet moved. Export/import carries the link name; if no link of that name exists on the target, configuration shows "Unknown" and the job is suspended.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitytransfer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitytransfer.html

## Mark finished activity
Marks a document (or every document in a folder, including subfolders) as finished with a timestamp; also marks it complete for reporting. Input: folder or document variable. Configuration steps are on a page outside this lane.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitymarkfinished.html

## Mark finished activity (Capture)
Stamps a document (or every document in a folder, including sub-folders) as finished with a timestamp, so the retention policy knows when the retention period starts and when the document becomes subject to deletion.
**Where:** **Type** list > **Capture** > **Mark finished**
| Setting | Notes |
|---|---|
| **Input document/folder** | Document or folder variable. Folder = all documents incl. sub-folders are marked. |
**Gotchas:** Use it to start retention clocks.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitymarkfinished.html

## OCR activity (Capture)
Performs OCR on all ingested documents, including PDFs (OCR runs even when the PDF has text information). Executed by the Transformation Server like other automatic Capture activities, consuming "Transformation" volume licenses per page.
**Where:** **Type** list > **Capture** > **OCR**
| Setting | Values / default |
|---|---|
| **Input document/folder** | Document or folder variable |
| **Detect orientation** | Static value or Boolean process/server variable |
| Recognition languages | String variable or typed text; several languages separated by comma or semicolon (example `English,German` or `French;Danish`). Full list below. |
| OCR mode | **Fast (0)**, **Normal (1)**, **Accurate (2)**, **Variable** (map a process variable of type Short or Byte) |
| **Force OCR** | Default: OCR is not performed on pages that already have a text layer. Select to always OCR. |
| **Create multipage TIFF** | Builds a multi-page TIFF from single-page images, stored in binary extension `Kofax.TotalAgility.Perfected.Image`. Default: Clear |
Supported recognition languages (spelled as in the docs): English, German, French, Dutch, Norwegian, Swedish, Finnish, Danish, Icelandic, Portuguese, Spanish, Catalan, Galician, Italian, Greek, Polish, Czech, Hebrew, Slovak, Hungarian, Slovenian, Croatian, Romanian, Albanian, Turkish, Estonian, Latvian, Lithuanian, Esperanto, Serbian(Latin), Serbian, Macedonian, Moldavian, Bulgarian, Byelorussian, Ukrainian, Russian, Chechen, Kabardian, Afrikaans, Aymara, Basque, Bemba, Blackfoot, Breton, Brazilian, Bugotu, Chamorro, Tswana(Chuana), Corsican, Crow, Eskimo, Faroese, Fijian, Frisian, Friulian, Gaelic(Irish), Gaelic(Scottish), Ganda(Luganda), Guarani, Hani, Hawaiian, Ido, Indonesian, Interlingua, Kasub, Kawa, Kikuyu, Kongo, Kpelle, Kurdish, Latin, Luba, Luxembourgish, Malagasy, Malay, Malinke, Maori, Mayan, Miao, Minangkabau, Mohawk, Nahuatl, Nyanja, Occidental, Ojibway, Papiamento, PidginEnglish, Provencal, Quechua, Rhaetic, Romany, Rwanda, Rundi, Samoan, Sardinian, Shona, Sioux, Sami, Sami(Lule), Sami(Northern), Sami(Southern), Somali, Sotho, Sundanese, Swahili, Swazi, Tagalog, Tahitian, Pirez, Tongan, Tun, Visayan, Welsh, Sorbian(Wend), Wolof, Xhosa, Zapotec, Zulu, Japanese, Chinese(S), Chinese(T), Korean, Thai, Arabic, Vietnamese.
**Gotchas:** The concept page says OCR runs on PDFs even when they have text; the configuration page says by default pages with a text layer are not OCRed unless **Force OCR** is selected (contradiction, see Gaps). PDF text extraction interplay: with extraction mode **Ignore all text layer** no PDF text is extracted and **Force OCR** has no effect; with **All text** OCR may or may not run depending on extractable text and **Force OCR**. Licensing is per page (Transformation volume).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityocr.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityocr.html

## Online learning copy activity (Capture)
Copies documents marked for Online learning after a manual Capture activity completes, so online-learning processing runs independently (asynchronously). Applies only to Validation and Document review manual capture activities.
**Where:** **Type** list > **Capture** > **Online learning copy**
Prerequisites: a Validation or Document review activity earlier in the capture process; its **Copy online learning documents asynchronously** option enabled; documents marked for Online learning.
| Setting | Default |
|---|---|
| **Input document/folder** | Document or folder variable |
| **Number of retries** | 5 |
| **Suspend job on error** | Selected (job suspends). Clear it to handle the error yourself; then pick a variable in **Error message** to hold the error code. |
**Gotchas:** Uses standard activity timing: times out if not done within **Target duration** (Default: 5 Minutes). Release the map after configuring.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityonlinelearningcopy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityonlinelearningcopy.html

## Save to Local Drive/Share activity (Capture)
Exports processed documents plus their extracted OCR data to a file-system path (local drive or network share). Documents are bundled with OCR data into a ZIP named by Job ID (for example a GUID-named .zip). Use for archiving, backups or file-based hand-off to downstream systems.
**Where:** **Type** list > **Capture** > **Save to Local Drive/Share**
| Property | Options / default |
|---|---|
| **Input source** | **Folder** (folder variable) or **Document** (single document variable) |
| **Destination path** | Static path (e.g. `C:\Export\ProcessedDocs`, `\\NetworkShare\Documents`) or variable; secure server variables supported. No credentials stored in the activity. |
| **Output format** | **CSV**: header row, first column **Document ID**, then extracted field names/values. **JSON**: extracted fields plus raw OCR results. |
| **Output type** (JSON only) | **Merged**: one JSON file named by Job GUID for all documents. **Separate**: one JSON per document named by Document ID; name clashes get `{docId}_1`, `{docId}_2`... |
| **Unzip on save** | **Yes**: extract and delete the ZIP. **No** (default): keep ZIP. |
| **On filename collision** | **Overwrite**, **Rename** (`{guid}_1.zip`, `{guid}_2.zip`...), **Suspend** (job suspended with collision error) |
**Gotchas:**
- Runs under the Core Worker Service account; that account needs write permission to the path.
- Tenant (cloud) environment: runs on Integration Server only (the cloud server cannot reach on-premise paths). Standard on-premise: runs on the on-premise server under Core Worker Service credentials.
- Missing path, no write permission or disk full: job suspended with a descriptive error.
- Destination path can be overridden per environment in skins with static values.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitysavelocalshare.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitysavelocalshare.html

## Chapter 3: Capture activities - PDF generation, Document conversion, Bar code and patch code detection
**PDF generation activity**: PDF from a document or all documents in a folder using a PDF generation
profile. Metadata fields can come from a document field ("Document") or a fixed value; document-sourced
metadata is only filled when the document is classified. Needs Transformation Server.
Embedding miscellaneous files:
1. Upload the files as asset files.
2. Set text extensions holding the asset name as `PdfAttachment.AssetName.0`, `.1`, ... starting at 0 with
   no gaps. The activity attaches them automatically.
**Document conversion activity**: applies document conversion profile settings to any document regardless
of import source; works in synchronous and asynchronous maps.
- Converts MSG, EML, MS Office, CSV, TXT, LOG, RTF, XPS, OpenOffice, HTML, MIME HTML (MHT), VCF to PDF.
- Does not convert image files (GIF, JPEG, PNG, HEIF, HEIC, BMP, JFIF) to PDF: use PDF generation.
- Converts password-protected PDF to PDF, TIFF or PDF/A (not password-protected PDF Portfolio or ZIP).
- Converts images (GIF, JPEG, PNG, HEIF, HEIC, BMP, JFIF) to TIFF; normalises images, fixes scaling/orientation.
- A folder input variable is required when `ExtractEmlAndMsg` is True.
- If Microsoft Office is used for conversion in the Document Converter, conversion runs on one system at a
  time, not in parallel.
**Bar code and patch code detection activity**: exposes detected codes to the process; bar code types show
as numeric identifiers, not names.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Capture activities - Image processing and Image quality analysis
**Image processing activity**: applies to all documents a job is created for, whatever the creation method
(MFP, Web scan, Scan create new job, Upload, Import, Mobile...).
- Required on the map to process MFP-scanned images. If it is the first activity of a process started by a
  Device create new job form, set its precondition to "[SCANNED[ >0" (as printed).
- Uses Transformation Server to convert to TIFF and enhance. Input formats: BMP, GIF, HTML, JPG, Word
  .docx/.doc, Excel .xlsx/.xls (Excel 97 through Excel 2010), PDF, PNG, RTF, TXT.
- Two tasks: convert all formats to TIFF, then normalise using "EVRS settings" or "Image enhancement
  settings" plus Paper size, Resolution, Color mode from the Scan/VRS profile.
- Advanced EVRS settings override image enhancement settings (e.g. Auto rotate ignored when an EVRS string
  is present). Exception: EVRS can only enable blank page detection; to delete blank pages select
  **Delete blank page**.
- Multipage documents and TIFFs are split per page; document files are identified by MIME type (unknown
  MIME = unknown format). Failure suspends the job with a job note. Text from source saved as OCR data.
- Recommendation: use Image processing on PDFs so a TIFF exists for OCR lassoing. To convert an image file
  to TIFF, use Document conversion first, then Image processing for EVRS/enhancement.
- Logging: edit `Kofax.CEBPM.ProcessingService.Host.exe.config` in Tungsten\TotalAgility\Transformation
  Server; default `<add name="TraceLevelSwitch" value="Warning"/>`, set to All for full logging.
**Image quality analysis activity**: detects glare, shadow, focus, blur without changing the image. Page
level images only (convert PDFs to TIFF first). Supported only for small documents (ID cards, passports)
photographed with a phone camera.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Capture activities - Scan, Verification, Transfer, Mark finished, OCR, Online learning copy, Save to Local Drive/Share
| Activity | Facts |
|---|---|
| Scan (manual) | Scan one or many documents. Several scan activities on the same document/folder variable reuse the original extraction group version for the job's lifetime. Not supported in a business rule |
| Verification (manual) | Verify documents/folders; not supported in a business rule |
| Transfer | Moves document/folder plus metadata to root of a linked target server and deletes from source; folders move with subfolders; does not decrement target volume count; does not create Extraction/Classification groups on target (import manually). Fails if link removed, credentials wrong, or item locked. Restart skips already moved items. On import/export the link name travels; if no link of that name on target, configuration shows "Unknown" and the job is suspended |
| Mark finished | Marks a document (or all in a folder incl. subfolders) finished with timestamp; also complete for reporting |
| OCR | OCRs all ingested documents including PDFs that already contain text; uses "Transformation" volume licences per page |
| Online learning copy | Copies documents marked for Online learning after a manual capture activity; only for Validation and Document review |
| Save to Local Drive/Share | Saves documents plus OCR data as a ZIP to a file path; output format CSV or JSON; collision naming control; optional automatic unzip |
**Gotchas:** Save to Local Drive/Share: in a tenant environment it runs on Integration Server (cloud
cannot reach on-premise paths); in standard on-premise it runs on the OP server. Files are written as the
Core Worker Service account, which needs write permission. Missing path, no permission or disk full
suspends the job.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
