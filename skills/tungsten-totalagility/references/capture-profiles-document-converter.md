# Capture profiles: Document converter

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Chapter 6: Tungsten Document Converter Configuration
- Chapter 6: Advanced configuration for document preparation (Document Converter)
- Chapter 6: Configure Tungsten Document Converter (document conversion profiles) and Flatten XFA files
- Chapter 6: Image normalization rules and Manage conversion time for large files
- Appendix I: Supported input and output file formats

## Chapter 6: Tungsten Document Converter Configuration
Document Converter (KFXConverter) does document conversion for Transformation Server activities; defaults come from TotalAgility settings. Change them only when KFXConverter is not an acceptable substitute for MS Office. The Document Converter Configuration utility installs with Transformation Server and must be configured on each TS instance separately.
**Gotchas:** deployment differences: in an Azure environment you cannot modify Document Converter utility defaults and only KFXConverter is used; in Docker the utility is not accessible. So on a Tungsten-hosted cloud tenant expect KFXConverter-only conversion with default utility settings. Third-party licences needed if used: Adobe Experience Manager Server, Total HTML ConverterX, OpenOffice.org, Microsoft Office.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 6: Advanced configuration for document preparation (Document Converter)
Normalises text, HTML, OpenOffice and Office documents to PDF (non-PDF parts to PDF/A; PDFs can also go to PDF/A); images keep their original format.
**Where:** Start > Tungsten > Document Converter Configuration > **Document conversion** tab.
1. **MS Office and selected Open Office documents**: pick the converter (OpenOffice needs the extension; Microsoft Office on Windows Server 2016 / Windows 10+ needs a Windows account for DCOM automation, administrator user in production).
2. **MHTML and HTML documents**: pick the HTML converter.
3. **Save** and **Exit configuration**.
- PDF variant: `KFXConverter.bat` in `C:\Program Files (x86)\Common Files\Tungsten\Document Converter\Scripts`, same values as Message Connector (`PDFA1B` and `PDFA1BN` default).
- Microsoft Office prerequisites: same machine, a printer, apps started once, systemprofile Desktop folder for 64-bit. OpenOffice extension: run `RunAsAdmin` (Run as Administrator) then `Install.bat` from TotalAgility\TIC\Export\MC\OpenOfficeExtension. Total HTML ConverterX: same machine, default path, trial is fine for tests.
**Gotchas:** with Microsoft Office as tool, Excel becomes PDF not PDF/A; do not open Office apps on a machine doing Office conversion. MS Office converts only one document per computer at a time, so put Office conversion in its own Transformation Server pool and let other conversion run elsewhere.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 6: Configure Tungsten Document Converter (document conversion profiles) and Flatten XFA files
- By default each document conversion profile uses default KFXConverter settings; override them per profile in Advanced Studio (see "Document conversion profiles" in Advanced Studio Help). This is the builder-side lever, available without server access.
- XFA flattening via Document Converter: Adobe Experience Manager Server (the guide here says minimum ES3, while Chapter 5 says 6.3) on a separate machine on the same LAN, Output service running; connection details on the Document Converter **Adobe Experience Manager** tab; enable **Flatten XFA forms to PDF documents using Adobe Experience Manager** on the document conversion profile. Only XFA PDFs without rights, signature or certification convert; AEM exceptions are logged and treated as standard conversion errors; enabling it costs performance because every PDF is checked.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 6: Image normalization rules and Manage conversion time for large files
Parameters in `image2tif.bat` (`C:\Program Files (x86)\Common Files\Tungsten\Document Converter\Scripts`). First matching rule wins:
1. Resolution equals requested: unchanged.
2. Print size above `MaxPrintSize` (default 60): changed without keeping print size.
3. Different x and y resolution: re-sampled to requested resolution.
4. Wrong resolution (below `MindxResolution` 96 dpi, ImageMagick reports 72 if unset; or over 200 dpi with width under 1500 px or height under 2000 px): resolution set without re-sampling (print size changes).
5. Higher than requested: down-sampled.
Otherwise `Set ResetResolution=0` decides: 0 re-sample (default; bigger files, slower, no quality gain), 1 change resolution without re-sampling (smaller print size), 2 leave image unchanged (best performance).
Large files: raise `<MaxTimeout>` under `<ConversionOptions>` (default 900000 ms = 15 min) in `Create_Config.xslt` (C:\Program Files (x86)\Common Files\Tungsten\Document Converter\xcd), adding the elements under `<TncDocConv>` if missing, then run `configure.bat`. Conversion timeouts on big documents point here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix I: Supported input and output file formats
- Normalization (Message Connector) and conversion (Document Converter) support Word, Excel, PowerPoint, text, OpenOffice, HTML/MHT, EML, MSG, PST (manual extraction steps), PDF including portfolio, compressed (ZIP, RAR, 7Z, TAR, GZ; the Message Connector table also lists TZ), XML (needs a matching XSLT to HTML, third-party tools only at configuration time), XPS/OXPS, VCF; Document Converter also images (BMP, GIF, JPG, JPEG, PNG, TIF, HEIF, HEIC, JFIF, TIFF, WebP) to 200x200 or 300x300 dpi in black and white, grayscale or color. Message Connector does not convert images.
- KFXConverter supports Office 2016 to 2021 and Office 365 documents plus XPS. OpenOffice.org cannot convert .ppsx. OpenOffice in Document Converter handles only DOC/DOCX, XLS/XLSX, PPT/PPTX of the Office formats; KFXConverter covers only ODT, ODS, ODP of the OpenOffice formats.
- Not supported: password-protected documents and password-protected PDF portfolios; MSG whose attachments were removed by Outlook archiving (treated as conversion errors); Xxencode attachments (supported encodings: Base64, Quoted-printable, Uuencode/x-uuencode); `.mpp` from Project 98 or earlier.
- XFA PDFs need Adobe Experience Manager over the network.
- Azure: you cannot use MS Office, Open Office or Total HTML Converter, so KFXConverter is the converter in cloud.
- Switching conversion tool can change how converted documents look.
- Output: Document Converter produces TIFF, PDF and PDF/A (PDF/A-1a, 1b, 2a, 2b, 2u, 3a, 3b, 3u); PDF 1.2-2.0 input is passed through ("output is similar to the input file"). KFXConverter outputs PDF 1.7 for DOC/DOCX/DOT/DOTX/ODT/DOCM, HTML/HTM, MHT, MPP/ONE/VSD/VSDX, OFD, PPT/PPTX/PPTM/POTX/ODP, TXT/LOG, VCF.
- PDF/A downgrade: if content does not qualify, output drops a level (no extractable text: 2u to 2b; no tags: 1a to 1b; 2a to 2u or 2b; 3a to 3u or 3b; 3u to 3b). PDF/A-1 output is PDF 1.4; PDF/A-2/3 output keeps the input PDF version (1.7 for PDF 2.0 input).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
