# Other connectors: Message connector setup

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Chapter 5: Tungsten Message Connector overview and connection modes
- Chapter 5: Migration from Import Connector to TotalAgility
- Chapter 5: Message Connector ports
- Chapter 5: Message Connector deployment scenarios and Core Worker mapping
- Chapter 5: Advanced Message Connector features and Windows permissions
- Chapter 5: Import PST files, PDF normalization and document normalization (Message Connector)
- Chapter 5: Third-party converters for Message Connector (Office, OpenOffice/LibreOffice, Total HTML ConverterX)
- Chapter 5: Configure KFXConverter (KFXConverter.ini)
- Chapter 5: Date/Time format for imported message metadata

## Chapter 5: Tungsten Message Connector overview and connection modes
Message Connector (MC) is a Windows service that imports messages and files in many electronic formats (email, fax, files) for TotalAgility import sources. Imports are configured in Advanced Studio at **Integration** > **Import settings** (Import connections).
| Mode | How it works | Notes |
|---|---|---|
| Storage mode | MC pulls from import sources into its internal storage; TotalAgility retrieves through the MC web service | Each MC needs a separate Integration Server to connect to a tenant; recommended for larger jobs |
| Direct mode | MC pulls from sources and imports straight into TotalAgility | No Integration Server needed; one MC can serve many tenants (up to 100 tenants with an average of 10 passive inputs each) |
Both modes are enabled by default in Message Connector Configuration.
Direct mode limits: available for On-premise and On-premise multi-tenant; message polling via FoIP, SMTP and POP3 not available; **Enable SMTP server** and **Enable FoIP server** unavailable on Import connections; **Send test fax** and Inbound/Outbound status views unavailable in Message Connector Monitor.
Docker: start the MC utility remotely from Message Connector Monitor; MS Office, Open Office, Total HTML Converter and Total EML Converter cannot convert office documents in Docker.
Multiple MC instances on one machine only make sense for network load balancing (active/active cluster) or elementary prioritisation.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Migration from Import Connector to TotalAgility
Map existing Import Connector destination metadata fields to TotalAgility import-source metadata fields so the import configuration keeps working. Selected mappings (applicability by source type IMAP/EWS/POP3/SMTP, external fax/FoIP, File per the guide's table):
| Import Connector field | TotalAgility metadata field |
|---|---|
| `KfxImportFolderName` | Message Import Folder (file) |
| `KfxMessageAttachmentList` | Message Attachment List |
| `KfxMessageCorrelation` | Message Correlation |
| `KfxMessageDeliveryPriority` | Message Delivery Priority |
| `KfxMessageDeliveryType` | Message Delivery Type |
| `KfxMessageFileName` | Message General File Name |
| `KfxMessageID` | Message ID |
| `KfxMessagePages` | Pages (fax) |
| `KfxMessageSubject` | Subject |
| `KfxMessageTimePosted` | Time Posted |
| `KfxOriginalRecipients` | Import Source Recipients |
| `KfxOriginatorName` | Message Originator Name |
| `KfxRecipientNumber` | Import Source Address |
| `KfxRecipientsTo` / `KfxRecipientsCC` / `KfxRecipientsBCC` | To / CC / Bcc |
| `KfxRoutingNumber` | Message Routing Number |
Also mapped: owner reference, reception caller id, reception error importing/info/level (Message Importing Error, Error information, Error Level), reception time created/received, originator number/service, recipient name/service, suspected duplication. The error fields are useful for diagnosing failed imports in a process.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Message Connector ports
| Port | Use |
|---|---|
| TCP 25086 (default) | Web interface between TotalAgility and MC |
| TCP 25 | SMTP |
| TCP 1720 | Fax over IP via H.323 |
| UDP 5060 | Fax over IP via SIP |
| UDP 10000-10999 | FoIP voice/T.38 media |
| TCP 25087, 25088 | Web services |
**Gotchas:** change ports in MC configuration if other apps use them; firewall/anti-virus often blocks port 25, so check them first on connection problems.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Message Connector deployment scenarios and Core Worker mapping
One Core Worker can poll several MCs, but one MC must not be polled by several Core Workers; recommended: assign each Core Worker to one MC. Configurations the guide allows in any scenario: one Core Worker polls all MCs; or add another application server and assign each Core Worker to an MC; or configure each Core Worker with an MC and disable unused MCs in TotalAgility when MC and Core Worker are not on the same machine. For best performance install MC and Core Worker on the same computer. Restrict MC HTTP access with **Local IP Address** (127.0.0.1 for standalone, or one adapter's IP) and use the same address in the **Message Connector URL** field of the Import connection.
| Scenario | Summary |
|---|---|
| Standalone | MC + Core Worker on one machine; no load balancing or failover; fine for test/demo |
| Load-Balancing | One Core Worker, two or more MCs on separate machines, spreading conversion load. Multiple MCs on one machine do not speed up processing but allow prioritisation (for example a dedicated fax instance so faxes are not stuck behind email) |
| Failover | MCs in a Windows failover cluster; active node handles documents, next node takes over |
| High-performance | Several machines import from a folder in parallel; co-locate MC and Core Worker; tune **Prefetched Messages** (40 gave the best results in Tungsten's test) |
Core Worker mapping: in `C:\Program Files\Tungsten\TotalAgility\CoreWorkerService\Agility.Server.Core.WorkerService.exe.config` set `<add key="ImportConnectorName" value="..." />` to the Import connection name from Advanced Studio; only one MC per Core Worker. Disable unmapped Import connections: **Integration** > **Import settings**, open the connection, clear **Active**, save.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Advanced Message Connector features and Windows permissions
Import settings are normally done in Advanced Studio; advanced parameters live in Message Connector Configuration (see the MC Help). Not applicable to TotalAgility: Document Conversion tab **Image to PDF**; Security Options **Disable Web Service Input**; Web-Service Input **Local IP Address**, **HTTP Port**, **HTTPS Port**, **TC Plugin URL**, **MC Cluster Enabled**, **Local MC Cluster IP Address**, **MC Cluster Port**, **MC Cluster Members**.
Permissions: installer must be a local Administrator; Office conversion runs only as the interactive user or the user defined in MC Document Conversion configuration. Folders: `C:\ProgramData\Tungsten\Import Connector\MC` Full Control; installation folder Read; Temp folder (usually Windows\Temp) Full Control.
Example sizing: 200 tenants on two MCs; or 100 tenants on one MC plus a second MC with a different configuration (for example advanced trace settings).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Import PST files, PDF normalization and document normalization (Message Connector)
- PST: extract messages with `KFXConverter.exe –s <sourcepath>\<filename> –f <destinationpath>\ –type msg` from `C:\Program Files (x86)\Tungsten\Import Connector\MC\bin\KFXConverter`, then move the MSG files to a watched folder. MSG files whose attachments were stripped by an Outlook archive tool cannot be imported. For parallel KFXConverter runs use `-logfile <logfilename>` per instance, otherwise later instances' log entries can be lost.
- PDF normalization: non-PDF message parts are normalised to PDF/A; PDF parts can also be normalised. With Microsoft Office as tool, Excel files become plain PDF, not PDF/A. Embedded Office macros are ignored.
- PDF variant: edit `KFXConverter.bat` in the MC Scripts folder (`C:\Program Files (x86)\Tungsten\Import Connector\MC\Scripts`). Non-PDF to PDF: `PDF`, `PDFA1A`, `PDFA1B` (default), `PDFA2B`. Existing PDFs: `PDF` (disables PDF normalization), `PDFA1AN`, `PDFA1BN` (default), `PDFA2BN`. Only affects KFXConverter, not Office conversion.
- Document normalization (Start > Tungsten > Message Connector Configuration, **Document conversion** tab): text, HTML, OpenOffice and Office documents go to PDF; images are never normalised and stay in original format.
| Option | Behaviour |
|---|---|
| **Unpack archives** | Extracts zip, rar, 7z, tar, gzip before normalization, recursively; duplicate names are extracted. Not extracted: password-protected archives, multi-volume archives; EML from archives not further processed. On success the archive is discarded; archiving to folder keeps the extracted files, not the archive |
| **MS Office and selected Open Office documents** | Converter for Office files (Microsoft Office or Open/Libre Office, which needs the extension) |
| **MHTML and HTML documents** | Converter for HTML (for example Total HTML Converter) |
Then **Advanced** > **Security options**: make sure **Disable Document Converter** is clear; **Save**, **Exit and restart service**.
**Gotchas:** Microsoft Office on Windows Server 2016 / Windows 10 or later needs a Windows user account for Office DCOM automation; interactive user only for tests, an administrator user for production.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Third-party converters for Message Connector (Office, OpenOffice/LibreOffice, Total HTML ConverterX)
- Microsoft Office: install on the MC machine, at least one printer (needed for Excel), start Word/Excel/PowerPoint once; for 64-bit Office create `C:\Windows\System32\config\systemprofile\Desktop`.
- OpenOffice/LibreOffice: close all instances (including Quickstarter), run `setup.exe` from the installation files folder TIC\Export\MC\OpenOfficeExtension, then `Install.bat`; priority if several installed: LibreOffice > ApacheOpenOffice > OpenOffice.org. Verify under Tools > Extension Manager ("Kofax Conversion for OpenOffice 1.0.").
- Total HTML ConverterX: install on MC machine at default path.
| File type | Converter |
|---|---|
| Microsoft Office | KFXConverter (internal) or Apache OpenOffice 4.1.7, LibreOffice 6.4 (32-bit), Microsoft Office 365 |
| HTML | KFXConverter or Microsoft Office 365, Total HTML ConverterX |
| ODT, ODS, ODP | KFXConverter |
| Other OpenOffice formats | OpenOffice.org |
**Gotchas:** third-party licences are not included in the MC licence. Install all third-party software in its default installation path. The guide says to use Internet Explorer for the MC UI and conversion configuration utilities.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Configure KFXConverter (KFXConverter.ini)
KFXConverter is Message Connector's internal conversion tool. Settings live in `KFXConverter.ini` next to the executable (`C:\Program Files (x86)\Tungsten\Import Connector\MC\bin\KFXConverter\`). If the ini is missing at MC start, a copy of `KFXConverter_Default.ini` is made; setup never overwrites an existing ini.
| Group | Parameter | Default | Meaning |
|---|---|---|---|
| EML2PDF | `EnableMargin` | False | Use margin and `PgNmDistFromHeader` values |
| EML2PDF | `LeftMargin`/`RightMargin`, `TopMargin`/`BottomMargin` | 3.175 cm, 2.54 cm | Page margins |
| EML2PDF | `PgNmDistFromHeader` | 1.3 cm | Page number distance from header |
| EML2PDF | `EnableFontSize` / `FontSize` | False / 12 | Force one font size |
| EML2PDF | `DateFormat` | empty (default format) | For example `yyyy-MM-dd`; OS regional settings may swap separators |
| EML2PDF | `FitTableWidthToPage` | True | Fit table width to page for EML |
| EML2PDF | `ResizeLargeImages` | 2 | 0 no resize (may lose data), 1 fit to section, 2 fit to page by longer side |
| PDF2PDF | `ALCWebServiceTimeout` | 1200 sec | Adobe Experience Manager web service timeout |
| TEXT2PDF | `FontType` | Arial Unicode MS | Font must be installed |
| EXCEL2PDF | `FitAllColumnsToOnePage` | True | |
| EXCEL2PDF | `PaperOrientation` | -1 | -1 default, 0 landscape, 1 portrait |
| EXCEL2PDF | `PaperSize` | Default | |
| EXCEL2PDF | `ConvertSheets` | All | `All`, `Active`, sheet numbers, comma separated; blank sheets without print area are skipped |
| EXCEL2PDF | margins | 1 cm each, `EnableMargin` False | |
| HTML2PDF | margins | 0.3528 cm left/right, 2.54 cm top/bottom, `EnableMargin` False | |
| MHT2PDF | margins | 3.175 cm / 2.54 cm, `EnableMargin` False | |
| EXTERNAL RESOURCE LOADING | `LoadExternalResources` | True | False stops downloading linked resources (for example web images) in EML/MSG |
| GENERAL | `OriginalDocumentFolder` | empty | If conversion fails and path valid, the original file is saved here (useful for diagnosing failed conversions) |
| GENERAL | `EnablePageHeader` | True | False removes page number at top |
| GENERAL | `EncodingType` | UTF-8 | Used for HTML, MHT, EML when input has no encoding |
| GENERAL | `DebugLog` | False | True adds trace lines to `KFXConverter.log` on errors |
| PDF2PDFA | `AllowedErrors` | 128 | Bitmask of tolerated PDF/A conversion errors (with Standard (Recommended) engine); 0 tolerates none |
| SKIPCONVERSION | `InputPDFhasAttachments`, `InputPDFhasUnknownFonts`, `InputPDFisaValidPDFA`, `InputPDFisSigned` | False | True skips converting such PDFs |
`AllowedErrors` codes: 4 visual differences, 8 colorant name collisions, 16 removing optional content groups (layers), 32 removing transparency, 64 removing embedded files, 128 removing non-convertible XMP metadata, 512 removing signatures, 4096 normalizing a corrupt input, 16384 similar font substitution, 32768 removing interactive elements. Combine by OR (for example 132 = 4 + 128).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Date/Time format for imported message metadata
Date/Time metadata fields from Message Connector imports return UTC by default. To return local system time, set `<add key="IsUtcTime" value="false" />` in `Agility.Server.Core.WorkerService.exe.config` on each Core Worker (true reverts to UTC).
**Gotchas:** processes comparing import timestamps should assume UTC unless the server was changed; this is a Core Worker config file on the server; whether it is changed for a hosted cloud tenant is not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
