# Capture profiles: Formats

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Supported formats: normalization and conversion
- Input and output formats: Document Converter, Message Connector, KFXConverter PDF
- Email conversion with file extraction (use cases)
- Document conversion error codes
- Document pre-loading in Capture Client forms
- Bar code type numeric identifiers and MIME types

## Supported formats: normalization and conversion
Tools: Microsoft Office, Apache OpenOffice.org / LibreOffice, Total HTML ConverterX, third-party tools inside Message Connector / Document Converter, KFXConverter. Switching tools can change how output looks.
Document conversion (Document Converter):
| Format | MS Office | OpenOffice | Total HTML | DC tools | KFXConverter |
|---|---|---|---|---|---|
| Word (DOC, DOCX, DOT, DOTM, DOTX, DOCM) | Yes | DOC, DOCX only | | Yes | Yes |
| Excel (XLS, XLSX, XLM, XLT, XLSM, XLTX, XLTM, XLSB, XLAM, CSV) | Yes | XLS, XLSX only | | Yes | Yes |
| PowerPoint (PPT, PPTX, POT, PPTM, POTX, POTM, PPS, PPSX, PPSM, SLDX, SLDM) | Yes | PPT, PPTX only | | Yes | Yes |
| Text (TXT, LOG, RTF, XPS) | Yes | Yes | | Yes | Yes |
| OpenOffice (ODP, OTP, STI, SXI, ODG, OTG, STD, SXD, ODT, OTT, STW, SXW, ODS, OTS, STC, SXC) | | Yes | | | ODT, ODS, ODP only |
| HTML, MHT, HTM, MHTML | Yes | | Yes | Yes | Yes |
| EML, MSG, PST | | | | Yes | Yes |
| Images (BMP, GIF, JPG, JPEG, PNG, TIF, HEIF, HEIC, JFIF, TIFF, WebP) | | | | Yes | Yes |
| PDF (portfolio, Acro Forms, XFA) | | | | Yes | Yes |
| Compressed (ZIP, RAR, 7Z, TAR, GZ) | | | | Yes | Yes |
| XML | | | | Yes | |
| XPS, OXPS, VCF | | | | | Yes |
Document normalization (separate table; tool columns: Microsoft Office, Apache OpenOffice.org / LibreOffice, Total HTML ConverterX, third-party tools used in Message Connector, KFXConverter):
| Format | MS Office | OpenOffice / LibreOffice | Total HTML | MC tools | KFXConverter |
|---|---|---|---|---|---|
| Word, Excel, PowerPoint documents (notes 1, 7) | Yes | Yes | | Yes | Yes |
| Text documents (attachments and email body) | Yes | Yes | | Yes | Yes |
| OpenOffice documents | | Yes | | | Yes |
| HTML, MHT (attachments and email body) | Yes | | Yes | Yes | Yes |
| EML (header embedded on first page of body) (note 5) | | | | Yes | Yes |
| MSG (notes 3, 5) | | | | Yes | Yes |
| PST (note 5) | | | | Yes | Yes |
| PDF incl. portfolio PDFs (notes 1, 2) | | | | Yes | Yes |
| Compressed (ZIP, RAR, 7Z, TAR, TZ, GZIP) (note 1) | | | | Yes | Yes |
| XML (note 6) | | | | Yes | |
| XPS (note 7) and OXPS | | | | | Yes |
| VCF | | | | | Yes |
Normalization notes: 1 no password-protected documents; 2 XFA PDFs from Adobe Experience Manager Designer need Adobe Experience Manager via network; 3 MSG with attachments removed by Outlook archiving are errors; 4 PST needs manual steps ("Import PST files", Administrator's Guide); 5 folder import treats EML/MSG as arrived email and uses message metadata; 6 XML may need third-party tools at configuration only; 7 KFXConverter supports Office 2016 to 2021 and Office 365 documents and XPS. No Images row in this table.
**Gotchas:**
- MS Office, OpenOffice and Total HTML Converter cannot be used in an Azure environment.
- Password-protected documents (and password-protected PDF portfolios) are not converted.
- XFA PDFs from Adobe Experience Manager Designer need an Adobe Experience Manager environment on the network.
- MSG files whose attachments were stripped by Outlook archiving are conversion errors.
- PST needs manual steps ("Import PST files", Administrator's Guide).
- Folder import treats EML/MSG as arrived email and uses message metadata, not file metadata.
- XML may need third-party tools at configuration time only.
- KFXConverter handles Office 2016 to 2021 and Office 365 documents, plus XPS.
- Images convert at 200x200 or 300x300 dpi, black & white, grayscale or color.
- .ppsx is not supported via OpenOffice.org.
- Import Connector attachment encodings: Base64, Quoted-printable, Uuencode/x-uuencode; Xxencode not supported.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_supportedformats.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_supportedformatsfordocumentconversion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_supportedformatsfordocumentconversion_dc.html

## Input and output formats: Document Converter, Message Connector, KFXConverter PDF
**Document Converter** input and output formats (yes = supported; numbers are the source's footnote markers):

| Input file format | TIFF | PDF | PDF/A (6) |
|---|---|---|---|
| MSG, EML | yes | yes | yes |
| MS Office documents (1, 2, 3) | yes | yes | yes |
| CSV | yes | yes | yes |
| TXT, LOG, RTF, XPS, and OXPS | yes | yes | yes |
| OpenOffice (4) | yes | yes | yes |
| HTML | yes | yes | yes |
| MIME HTML (MHT) | yes | yes | yes |
| PDF (1.2 - 2.0) | yes | Output is similar to the input file | yes |
| XML (5) | yes | yes | yes |
| GIF, JPEG, PNG, HEIF, HEIC, BMP, JFIF, and WebP | yes | no | no |
| VCF | yes | yes | yes |

Footnotes: (1) DOC, DOCX, DOCM, DOT, DOTX; (2) XLS, XLSX, XLM, XLSM, XLT, XLTX, XLTM, XLSB, XLAM; (3) PPT, PPTX, PPTM, POT, POTX, POTM, PPS, PPSX, PPSM; (4) ODP, OTP, STI, SXI, ODG, OTG, STD, SXD, ODT, OTT, STW, SXW, ODS, OTS, STC, SXC, SLDX, SLDM; (5) requires a matching XSLT that converts to HTML, which is then converted to PDF; (6) PDF/A-1a, PDF/A-1b, PDF/A-2a, PDF/A-2b, PDF/A-2u, PDF/A-3a, PDF/A-3b, PDF/A-3u. Images convert to TIFF only.

**Message Connector** input and output formats (yes = supported). The output columns are PDF and PDF/A (PDF/A-1a, PDF/A-1b, PDF/A-2a, PDF/A-2b, PDF/A-2u, PDF/A-3a, PDF/A-3b, PDF/A-3u); PDF is an output here, not an input.

| Input file formats | PDF | PDF/A |
|---|---|---|
| MSG, EML | yes | yes |
| MS Office documents: DOC, DOCX, DOCM, DOT, DOTX, DOCM, MPP, ONE, VSD; XLS, XLSX, XLM, XLSM, XLT, XLTX, XLTM, XLSB, XLAM; PPT, PPTX, PPTM, POT, POTX, POTM, PPS, PPSX, PPSM | yes | yes |
| CSV | yes | yes |
| TXT, LOG, RTF, XPS, and OXPS | yes | yes |
| OpenOffice: ODP, OTP, STI, SXI, ODG, OTG, STD, SXD, ODT, OTT, STW, SXW, ODS, OTS, STC, SXC, SLDX, SLDM | yes | yes |
| HTML | yes | yes |
| MIME HTML (MHT) | yes | yes |
| PDF (1.2 - 2.0) | Output is similar to the input file. | yes |
| VCF | yes | yes |
| XML (requires a matching XSLT that converts to HTML, which is then converted to PDF) | yes | yes |

MPP files created with Microsoft Project 98 or earlier are not supported by Aspose. Images are not supported for conversion.

**KFXConverter** (PDF output is PDF 1.7): DOC, DOCX, DOT, DOTX, ODT, DOCM; HTML, HTM; MHT; MPP, ONE, VSD, VSDX (MPP from Project 98 or earlier not supported); OFD; PPT, PPTX, PPTM, POTX, ODP; TXT, LOG; VCF. The PDF/A column (PDFA1a, PDFA1b, PDFA2a, PDFA2b, PDFA2u, PDFA3a, PDFA3b, PDFA3u) appears only on the first row, so which inputs support PDF/A cannot be read from the table. PDF 1.2-2.0 input: for PDF output the conversion is ignored and the output equals the input; PDF/A output from PDF input follows the downgrade table below.
PDF/A downgrade rules (content cannot meet the requested level):
| Requested | Downgraded to | Output PDF version |
|---|---|---|
| PDF/A-1a | PDF/A-1b (no tags) | 1.4 |
| PDF/A-1b | N/A | 1.4 |
| PDF/A-2a | PDF/A-2u, PDF/A-2b | Input version (1.3/1.6/1.7 input) or 1.7 (2.0 input) |
| PDF/A-2u | PDF/A-2b (text not extractable) | Same rule |
| PDF/A-3a | PDF/A-3u, PDF/A-3b | Same rule |
| PDF/A-3u | PDF/A-3b | Same rule |
| PDF/A-2b, PDF/A-3b | N/A | Same rule |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_inputoutformatsdc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_inputoutformatsmc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_inputoutputformatpdfconv.html

## Email conversion with file extraction (use cases)
Combines **Body with message header**, **Convert to** and **File extraction** (Email (MSG, EML)) to control header inclusion and nested emails.
| Case | Body with message header | Convert to | Email extraction | Result |
|---|---|---|---|---|
| 1 | Exclude message header | None | Off | Main body TEXT/HTML/MHT; nested emails EML/MSG with attachments |
| 2 | Exclude | TIFF or PDF | Off | Main body TIFF/PDF without header; first nested level TIFF/PDF with header |
| 3 | Exclude | None | On | Main and all nested levels TEXT/HTML/MHT |
| 4 | Exclude | TIFF or PDF | On | Main and all nested levels TIFF/PDF without header |
| 5 | Include message header of email | None | Off | Main body EML without attachments; nested EML/MSG with attachments |
| 6 | Include (email) | TIFF or PDF | Off | Main and first nested level TIFF/PDF with header |
| 7 | Include (email) | None | On | Main EML without attachments; all nested TEXT/HTML/MHT |
| 8 | Include (email) | TIFF or PDF | On | Main TIFF/PDF with header; all nested TIFF/PDF without header |
| 9 | Include message header of email and embedded email(s) | None | Off | As case 5 |
| 10 | Include (email and embedded) | TIFF or PDF | Off | Main and first nested level TIFF/PDF with header |
| 11 | Include (email and embedded) | None | On | Main and nested EML without attachments |
| 12 | Include (email and embedded) | TIFF or PDF | On | Main and all nested levels TIFF/PDF with header |
The page frames these as ways to work around two issues: attached email bodies always imported with headers, and attachments in nested emails ignored.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_usecases.html

## Document conversion error codes
| Code | Meaning |
|---|---|
| 0 | Success |
| 50000 | Command line argument read error |
| 50001 | INI file read error |
| 50002 | No license |
| 50003 | Unsupported file format |
| 50004 | Resource loading error |
| 50005 | Encode read error |
| 50006 | Mutex open error |
| 50100 | General conversion error |
| 50101 / 50102 / 50103 | Word / Excel / PPT conversion error |
| 50104 / 50105 / 50106 | MSG / EML / Personal Information Store (PST) |
| 50107 / 50108 / 50109 | MHT / image / TXT |
| 50110 / 50111 / 50112 | RTF / XPS / XML |
| 50113 / 50114 / 50115 | HTML / ODG / VCF |
| 50116 / 50117 / 50118 / 50119 | VSD / OneNote / MPP / PDF |
| 50120 | PDF/non-PDF normalization error |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_docconverrorcode.html

## Document pre-loading in Capture Client forms
**Where:** **Enable document pre-loading** (System › System settings › System › Forms).
| Setting | Behaviour on form load | On navigating to another document |
|---|---|---|
| false | Synchronous `GetImage()` for the current page; background `GetThumbnail()` for first pages of other documents | `GetDocument()` loaded on demand plus `GetImage()` |
| true | `GetDocument()` calls made asynchronously alongside `GetThumbnail()` | Only `GetImage()` |
Example in docs: batch of 20 single-page documents, no custom actions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_docpreloading.html

## Bar code type numeric identifiers and MIME types
Bar code structures (JSON `DocBarcodes` › `PageId`, `PageIndex`, `Barcodes` › `BarcodeType`, `BarcodeValue`) report the type as a number:
| Type | Id | Type | Id |
|---|---|---|---|
| Aztec | 1 | EAN-13 | 10 |
| Codabar | 2 | PDF 417 | 11 |
| Code 39 | 3 | POSTNET | 12 |
| Code 39 (Full ASCII) | 4 | QR | 14 |
| Code 93 | 5 | UPC-A | 15 |
| Code 128 | 6 | UPC-E | 16 |
| Interleaved 2 of 5 | 7 | Micro PDF 417 | 17 |
| Data Matrix | 8 | Micro QR Code | 18 |
| EAN-8 | 9 | (13 not listed) | |
**MIME types** for Capture Repository documents sent to integration sites (CMIS, SharePoint): None, PDF, BMP, GIF, PNG, TIFF, WMP, JBIG2, JPEG2000, DICOM, DOCX, CSV, DOC, DOCM, MHTML, HTML, MSG, PCX, PPT, PPTX, RTF, TXT, XLS, XLT, XLSM, XLSX, XML, XPS.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_numericidentifiersbarcode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/References/c_mimetype.html
