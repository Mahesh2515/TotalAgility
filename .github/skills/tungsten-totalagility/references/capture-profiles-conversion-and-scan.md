# Capture profiles: Conversion and scan

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Document conversion profiles (concept)
- Add a document conversion profile: General tab
- Document conversion profile: Advanced and Associations tabs; maintain
- Sample XML and Sample XSLT for XML rendering
- Configure KFXConverter (per-profile conversion parameters)
- Change document order for Portfolio PDF extraction (file edit; not possible in Azure)
- PDF generation profiles
- Scan/VRS profiles (concept, VRS Elite, MFP use, create)
- Scan/VRS profile: General tab
- Scan/VRS profile: Advanced tab (eVRS settings) and Access control
- Maintain a Scan/VRS profile
- Ch. 8 Capture: Document conversion profiles, PDF generation profiles
- Ch. 8 Capture: Scan/VRS profiles and MFP scanning

## Document conversion profiles (concept)
Reusable conversion settings for incoming documents, used by the Document conversion activity; create several for different input types.
**Gotchas:**
- Adobe PDF Library SDK smoothing/rendering flags improve JPEG quality in PDF-to-TIFF and remove black lines; for some PDFs at 200x200 DPI color or grayscale TIFF output no flag combination removes them.
- If Microsoft Office is chosen for conversion in Document Converter, only one conversion process instance can run per system at a time.
- TIFF to PDF: use the PDF generation activity instead.
- A Document conversion activity cannot be added to a Composite activity.
- Password-protected PDF Portfolio and ZIP files are not supported.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_docconvprofiles.html

## Add a document conversion profile: General tab
**Where:** **Capture** > **Document conversion profiles** > **New** > **New document conversion profile** (tabs **General**, **Advanced**, **Associations**).
| Setting | Default | Notes |
|---|---|---|
| **Name** | | Unique |
| **Description** | | Max 255 alphanumeric characters |
| **Document conversion timeout** | 600 seconds | Conversion stops after this |
| **File extraction** (add icon > **File type** > **Add**) | | Which containers are unpacked (table below) |
| **Body with message header** | **Exclude message header** | Only when Email file type allowed. Others: **Include message header of email**, **Include message header of email and embedded email(s)** |
| **Flatten XFA forms to PDF documents using Adobe Experience Manager** | Clear | Credentials in Tungsten Document Converter Configuration (Start > Tungsten > Document Converter Configuration); needs AEM output service web service; Adobe LiveCycle also possible. Not supported for cloud applications |
| **Convert to** | **TIFF** | **None**, **PDF**, **TIFF** |
| **Allow conversion** / **Skip conversion** | | Rows: **File extension**, **Operator**, **Size (bytes)**. Configure only one of the two, not both |
| XML Rendering: **Page size**, **Page orientation**, **XSLT for XML rendering** | | Empty XSLT disables XML rendering. XML -> XSLT -> HTML -> PDF. Needs "Create document from XML content" in the Import sources |
File extraction types:
| File type | Selected | Not selected |
|---|---|---|
| ZIP (.zip, .rar, .7z, .tar, .gz) | Inner files extracted and converted | N/A |
| Portfolio PDF | Embedded files extracted and converted | Only main PDF converted |
| MS Office Document (Docx, Xls, Xlsm, Xlsx, Pptx) | Main doc converted plus embedded files | Only main doc |
| Email (MSG and EML) | Separate TotalAgility document for body and each attachment | Only body |
PDF output settings: **Create PDF for capture input** (PDF replaces source), **Preserve original source file** (moves original to binary extension `Tungsten.TotalAgility.OriginalDocumentSource`), **Concatenate multiple PDF files** (Clear), **Normalize PDF documents to PDF/A** (Clear), **Output PDF format** (default PDF/A-2b; may downgrade, e.g. PDF 1.5 input to PDF/A-1a/2a/3a gives PDF/A-1b/2u/3u), **Embed original source file** (only for PDF/A-3a, PDF/A-3b, PDF/A-3u; XML sources not embedded).
TIFF output settings: **Scale to** (size or **Match best** / **Match best Euro** / **Match best US**), **Image color depth** (Black and white default, Grayscale, Color), **Image dpi**, **Compression quality** (75%; 100% = none; JPEG for grayscale/color, Group 4 for black and white; only for grayscale/color), **Normalize PDF documents to PDF/A** (then PDF/A-2b; recommended before TIFF conversion).
**Gotchas:** with Preserve + Concatenate, originals are stored as indexed extensions (OriginalDocumentSource[0], [1], ...), but indexed access is not officially supported in all contexts; after concatenation all originals except one are removed, so copy needed originals to another extension or the parent folder first. To avoid PDF normalisation failure set `FallBackToPDF` True (ANY2PDF section) and `AllowedErrors` 16384 (PDF2PDFA) in KFXConverter.ini.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_docconvprofilenew.html

## Document conversion profile: Advanced and Associations tabs; maintain
Advanced (TIFF quality): **Smooth flags** (text, line art, image), **Render flags** (**No dithering**), **Settings for conversion of Office documents** > **Configure** (KFXConverter settings, override the defaults per profile). Upgrades from 7.8.0 populate settings previously edited as XML.
Associations: processes using the profile (links).
Maintain: open > **Edit document conversion profile**; **Copy** (CopyOf_ plus the name); **Delete**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_docconvprofilenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_docconvmaintain.html

## Sample XML and Sample XSLT for XML rendering
The docs ship a sample invoice XML (root `Documents/InvoiceData` with Header, IdFields, Buyer, Supplier, InvoiceFields, LineItems/LineItem, Attachments, Notes, Footer; elements carry `DisplayName`, `Title`, `Alignment` attributes) and a matching XSLT 1.0 stylesheet that renders it to an HTML invoice (entry template `match="/"` applying `Documents/InvoiceData`; recursive `renderFields` template that lays out field nodes in a configurable number of columns; tables for line items and attachments). Use them as starting points for the **XSLT for XML rendering** setting.
**Gotchas:** the sample XSLT contains `{styleLightSkyBlueColor}` without `$` in one th style (likely typo).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_samplexslt.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_samplexml.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_docconvprofilenew.html

## Configure KFXConverter (per-profile conversion parameters)
Each profile uses default KFXConverter settings; override per profile in Advanced Studio (**Reset** restores defaults). Groups: GENERAL, Any2PDF, EML2PDF, PDF2PDF, TEXT2PDF, EXCEL2PDF, HTML2PDF, MHT2PDF, EXTERNALRESOURCELOADING, PDF2PDFA, DOC2HTML, DOC2PDF, FLATTENXFA, PDFCONCATENATION, SKIPCONVERSION.
| Group | Parameter | Default | Meaning |
|---|---|---|---|
| GENERAL | Original document folder | | Path where original is saved if conversion fails |
| GENERAL | Encoding type | UTF-8 | HTML, MHT, EML only; input-declared encoding wins |
| GENERAL | Enable page header | Selected | Page number on top |
| GENERAL | Enable attachment list | Selected | Clear removes attachment list from header |
| GENERAL | Debug log | Clear | Extra traces in KFXConverter.log |
| GENERAL | Remove blank pages | False | For DOC*/XLS*/PPT*/EML/MSG/HTML/MHT/PDF/RTF/TXT/ODT etc. |
| ANY2PDF | Fall back to PDF | False | PDF output if PDF/A fails |
| EML2PDF | margins | top/bottom 2.54 cm, left/right 3.175 cm | used when Enable margin |
| EML2PDF | Date format | Blank | .NET custom date format e.g. `dd-MMM-yy` |
| EML2PDF | Disable VML support (Clear), Enable font size (Clear), Font size (12), Enable font type (False), Font type (Arial Unicode MS), Enable margin (Clear), Enable table layout (Selected), Fixed column widths (Clear), Fit tables to window (False), Fit table width to page (Selected), Remove redundant objects (False), Preserve original date (False) | | |
| EML2PDF | Conversion engine | Default | Advanced = slower; TotalAgility 8.1+ |
| EML2PDF | Page size / Page orientation | Default | Letter, Legal, A3, A4, A5 / Landscape, Portrait |
| EML2PDF | PgNmDist from header | 1.3 cm | |
| EML2PDF | Resize large images | Resize image based on ratio | or No image resize, Resize images based on section size |
| PDF2PDF | ALC web service timeout | 1200 sec | AEM timeout |
| TEXT2PDF | Font type | Arial Unicode MS | Must be installed |
| EXCEL2PDF | Convert sheets | All | All, Active, 1,2,3 comma-separated |
| EXCEL2PDF | margins 1 cm; Country (system locale); Enable auto fit columns (False); Fit all columns to one page (Selected); Include sheet name (False); Page orientation; Paper size; Print area (Inherit / Disable); Recalculate on open (False) | | |
| HTML2PDF | margins top/bottom 2.54 cm, left/right 0.3528 cm; Enable table layout True; Fixed column widths; Fit table width to page; Fit tables to window; Conversion engine; Left/Right margin for HTML engine 2.25; Page size/orientation; Process HTML table False; Remove redundant objects; Resize large images (No image resize); Resize scale factor percent 100 (1-100) | | |
| MHT2PDF | margins as EML; Enable margin; Fit tables to window; Conversion engine; Page size; Remove redundant objects | | |
| EXTERNALRESOURCELOADING | Load external resources | Selected | EML/MSG download linked images |
| PDF2PDFA | Allow downgrade | Clear | |
| PDF2PDFA | Allowed errors | 128 | Bit flags (OR-combined): 4 visual differences, 8 colorant name collisions, 16 remove layers, 32 remove transparency, 64 remove embedded files, 128 remove non-convertible XMP, 512 remove signatures, 4096 corrupt input, 8192 add structure (level a), 16384 similar font substitution, 32768 remove interactive elements, 65536 remove structure, 131072 post analysis errors. Applies when Standard engine is chosen in Document Converter |
| PDF2PDFA | Enable fallback engine | Clear | Retry with Legacy if Tungsten Integrated fails |
| DOC2HTML | Embed fonts / Embed images / Original image urls | Clear | |
| DOC2PDF | Accept all revisions, Extract hidden text, Remove comments (Clear); Italicize / Make hidden text bold / Underline hidden text (False) | | |
| FLATTENXFA | Try flattening XFA without ALC | Clear | Needs Legacy PDF/A engine in Message Connector Configuration; AEM recommended |
| FLATTENXFA | Remove PDF security / Retain PDF form state | False | |
| PDFCONCATENATION | Enable bookmarks / Enable page number | Clear | Only with Concatenate multiple PDF files; numbering "4 of 20" per source PDF |
| SKIPCONVERSION | Input PDF has attachments / has unknown fonts / is a valid PDF/A / is signed | Clear | Skip conversion when true |
**Gotchas:** default parameters in KFXConverter.ini cannot be modified in an Azure environment. "Left margin for HTML engine" refers to EMLConversionEngine = 2. Print area row text also mentions "bottom margin" (doc error).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_configuringkfxconv_dc.html

## Change document order for Portfolio PDF extraction (file edit; not possible in Azure)
Default order = order files were added to the portfolio (`Flag` 1). Set `<Flag>0</Flag>` in the pdf `Conversion` under `DecompressConversions` in `Create_config.xslt` (C:\Program Files (x86)\Common Files\Tungsten\Document Converter\xcd) for ascending order by name; run `configure.bat` (Document Converter folder); restart the Transformation Server service.
**Gotchas:** cannot be modified in an Azure environment.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_toggledocumentsorderinportpdf.html

## PDF generation profiles
Improve PDF output: images and text export, PDF/A compliance, compression, PDF tags (structure for HTML/XML conversion and assistive software).
**Where:** **Capture** > **PDF generation profiles** > **New** > **New PDF generation profile** (tabs **General**, **Resources**; edit view also has **Associations**).
| Setting | Default | Notes |
|---|---|---|
| **Name** | | Max 50 characters |
| **Description** | | Optional |
| **Text export mode** | **Image only** | **Text and images**: also select **Add tags** or OCR text may have spaces between letters |
| PDF version | PDF Version 1.7 | Auto, 1.3, 1.4, 1.5, 1.6, 1.7 (cumulative) |
| **PDF/A compliance** | None | PDF/A-3 needs 1.7; PDF/A-1 uses 1.4 |
| **Add tags** | | Document structure, content extraction |
| Compression | None | **Standard**: **Sensitivity** 1-5, **Background quality** 1-5, **Picture detection**, **Picture detection quality** 1-5. **Enhanced**: **Quality** = High (default), Minimum, Low, Medium, Maximum, Lossless (Flate, CCITTG3/G4, JBIG2 only) |
Resources: **Maintenance access**: **Full control** (Everyone default), **Read write**, **Read**.
Maintain: **Edit PDF generation profile**; **Copy** (CopyOf_ plus the name); **Delete**; **Associations** tab lists processes (incl. case definitions and business rules) with latest version, earlier-version associations too; **Refresh**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_profilepdf.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilepdfnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilemaintainencetpdf.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilepdfmaintain.html

## Scan/VRS profiles (concept, VRS Elite, MFP use, create)
Reusable scanner, normalisation, binarisation, conversion and image perfection settings, plus advanced eVRS (crop, deskew, despeckle, advanced binarisation). A Default profile exists (editable). Use with capture-enabled processes, scan interfaces, phone devices, upload scenarios.
**Where:** **Capture** > **Scan/VRS profiles** > **New** > **New Scan/VRS profile**.
VRS Elite: scanning from a VRS Elite Twain-On-Top source disables TotalAgility image processing (configure it in VRS Elite); a configured Scan/VRS profile name auto-selects the same-named VRS Elite profile (see Scan forms under **System** > **System Settings** > **User behavior**). Workstation CPU speed affects VRS scan speed.
MFP: the profile (1) pushes scan settings to the MFP (color mode, resolution, page size, orientation, simplex/duplex, ADF or flatbed) and (2) states image processing that TotalAgility performs with eVRS on received images (output color, output resolution, auto rotate, auto crop, blank page deletion, deskew, despeckle, eVRS command strings).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_profilescanvrs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilescanvrsnew.html

## Scan/VRS profile: General tab
| Setting | Default | Notes |
|---|---|---|
| **Name** | | Max 50 characters |
| **Description** | | Max 255 characters |
| **Paper size** | Letter (8.5" x 11") | Presets Ledger, Legal, Letter, Executive, Half-letter, A3-A6, B3-B6, JIS B3-B6, C3-C6; plus **Custom** (**Long edge length** / **Short edge length**, inches, default 0), **As scanned**, **Maximum** |
| **Orientation** | Any | Portrait, Landscape |
| **Duplex** | Simplex | Duplex, Automatic |
| **Each side as separate page** | | Duplex/Automatic only; blocks runtime edit |
| **Paper source** | Any | Flatbed, ADF |
| **Resolution** | 300 dpi | 75-2400 dpi |
| **Process low-DPI or camera photos** | Clear | Images at or below 96 DPI treated as camera photos; eVRS fixes DPI |
| **Color** | | **Black and white**, **Gray**, **Color**, **Automatic** and **Black and white (enhanced)** (last two need **Image enhancement settings**) |
| **Image enhancement settings** | | **Deskew** (Clear), **Auto rotate** (Clear; needs Deskew), **Auto crop** (Clear; color only), **Delete blank page** (Clear), **JPEG compression** (Clear; not for black and white), **Compression quality** |
| **Scanner connection timeout** | 5 min 0 s | Minutes 0-59, seconds 0-59; minimum 30 seconds; releases scanner reservation if session not closed |
| **Allow runtime editing** | | Paper size, Duplex, Resolution, Color editable at runtime on MFP Scan forms (Scan create new job, Scan activity) |
| Import settings: **Enable file import** | Selected | Clear = scanner only |
| **Importable file types** | BMP, GIF, JPEG, PDF, PNG, TIFF | Remove / **Add** (**Add importable file types**) |
| **Save image source files** | Clear | Source = first imported image; merge keeps the first document's source; split: new document has none |
**Gotchas:** no images larger than A3. **Custom** and **As scanned** apply only to mobile device forms (others fall back to default). MFP does not support **Maximum** (or treats it as A3). With Black and white (enhanced), or Color/Automatic plus eVRS, do not exceed 600 DPI (memory). Do not enable Image enhancement settings when VRS Elite already processes the image (double processing). MFP devices do not show profile resolution as set (profile offers 100/200/300/400 dpi; 600 shows as 400): change on the front panel. Restricted runtime settings are disabled or removed on the MFP. Saving source files is not supported in the Web Capture Control. If the scanner does not become available within the timeout, the scan fails.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilescanvrsprop.html

## Scan/VRS profile: Advanced tab (eVRS settings) and Access control
Purpose: disable image scaling/colour conversion after eVRS (side effects on mobile images) and give exact eVRS command strings.
Prerequisite: **Image enhancement settings** selected on General.
Steps: **Advanced** tab > select **EVRS settings only** > confirm **Save**. Effects:
- Command strings for Resolution, Color, Deskew, Auto crop, Auto rotate, Delete blank page are generated into the **EVRS settings** box (existing strings kept).
- General tab Deskew, Auto rotate, JPEG compression, Compression quality, and Resolution/Color are then ignored; eVRS uses only the box, except Delete blank pages.
- Edits in the box and General tab no longer sync either way. In the Scan Client all image processing options are greyed out.
- Clearing **EVRS settings only** empties the box.
Blank page sensitivity: thresholds `CBlkPage.Min_Count_Edge.Int` (default 75 at 300 DPI) and `CBlkPage.Min_Count_Black.Int` (default 450 at 300 DPI; prorated by area, e.g. 200 at 200 DPI). Larger values make more pages count as blank. Enter e.g. `_LoadSetting_<PropertyName="CBlkPage.Min_Count_Edge.Int" Value="300" Comment="DEFAULT 75" />` in **EVRS settings** (with **EVRS settings only** selected).
Access control: Everyone by default; **Add** / Replace / Delete users or groups who may use the scan form at runtime; a profile must keep at least one user.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilescanvrsprop.html

## Maintain a Scan/VRS profile
**Where:** **Capture** > **Scan/VRS profiles**: open > **Edit Scan/VRS profile**; **Copy** (CopyOf_ plus the name); **Delete**; **Associations** tab lists using processes with latest version (earlier versions still shown); **Refresh**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profscanvrsmaintain.html

## Ch. 8 Capture: Document conversion profiles, PDF generation profiles
- Document conversion profile: conversion settings for a type of incoming document, used by the document conversion activity; reusable across maps; several profiles for different input types. Adobe PDF Library SDK smoothing and rendering flags improve JPEG quality of PDF to TIFF conversion and remove black lines in certain PDFs.
- PDF generation profile: improves PDF output: export images and text to PDF, PDF/A compliance, maximum resolution and image quality, PDF tags, HTML/XML conversion, accessibility.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 8 Capture: Scan/VRS profiles and MFP scanning
Store common scanner, normalization, binarization, conversion and image perfection settings; advanced eVRS settings (cropping, de-skewing, de-speckling, advanced binarization). A default profile exists and can be edited. Associate with a capture-enabled process or use in scan interfaces, phone devices, uploads.
- With a VRS Elite Twain-On-Top source, TotalAgility image processing is disabled; configure image processing in VRS Elite. If a Scan/VRS profile is configured, its name is used to auto-select a VRS Elite profile.
- Scanner workstation CPU affects VRS performance; use a high-end workstation to scan large documents through VRS.
- For MFP scanning a profile (1) pushes scan settings to the MFP: color mode, resolution, page size, page orientation, simplex/duplex, page source (ADF or Flatbed); (2) sets image processing settings that TotalAgility applies with eVRS on receipt: output color, output resolution, auto rotate, auto crop, blank page deletion, deskew, despeckle, eVRS command strings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
