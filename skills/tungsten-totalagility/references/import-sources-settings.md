# Import sources: Settings

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Integration area overview
- Import settings: concept, active vs passive sources, metadata
- Configure an import connection (local and shared Message Connectors, Storage vs Direct mode)
- FoIP server settings (active fax over IP import)
- SMTP server settings (active email import)
- Import sources list
- POP3 import source (General tab)
- Import source shared tabs (Advanced, Document normalization, VRS, XML, Notification, Archiving, Associated actions)
- IMAP import source (General tab)
- MS Graph import source (General tab)
- EWS import source (General tab)
- Ch. 17 Integrate with other systems: Import settings (active and passive import sources)

## Integration area overview
The **Integration** menu holds connections to web services, relational databases, external .NET assemblies and third-party apps. Listed integration types: Web service references, .NET assemblies, RPA, Custom service groups, Generative AI, AI Knowledge Base, Insight, SignDoc, TCM, Import settings, Linked servers, OpenText Content Manager, CMIS, Azure Storage, Recognition providers, SharePoint, Dynamics CRM, Exchange, ControlSuite, OAuth servers, TotalAgility Rest API, TotalAgility SDK JSON payload, TotalAgility OAuth clients, MCP servers (only the first ones are in this lane).
**Gotchas:** When you import a process containing integration nodes (CMIS, SignDoc, and so on) and the target server already has an integration configuration with the same ID, the node configuration is retained.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_integration.html

## Import settings: concept, active vs passive sources, metadata
Import connections let TotalAgility receive documents via Cloud file, POP3, IMAP, SMTP, MS Graph, fax servers, folder and Exchange Web Services and create processes when business documents arrive (through the Message Connector). Import sources can also be configured on the TotalAgility Integration Server as on-premise; the event raised on the Integration Server is executed on Azure.
**Where:** Integration > **Import settings**
- Active sources (run as services, receive pushed messages): SMTP, FoIP. Only one import source type per import connection.
- Passive sources (polled): POP3, IMAP, EWS, MS Graph, Fax, File, Cloud File. One or more import connections per Message Connector, each with one or more sources.
- Email body as document: mime type follows the body format. Text: classify/extract (normalize with Document conversion activity) then Capture Client activities; RTF: needs customization to convert to a supported format before a Capture activity; HTML: classification/extraction after image processing.
Key metadata available to map into process variables (columns: Email = IMAP/EWS/POP3/SMTP/MS Graph; Fax = external fax/FoIP; File; Cloud File):
| Metadata | Email | Fax | File / Cloud File |
|---|---|---|---|
| Archive folder | archive path | archive path | archive path |
| Error information | error text | error text (partial or not imported) | error text |
| Error level | n/a | 0 imported, 1 partially, 2 not imported | n/a |
| Fax extension, Fax user, From fax number, Pages, Message reception caller ID, Message original recipients, Message general file name | n/a | fax details | n/a |
| File path | n/a | n/a | folder path (File only) |
| File name | n/a | n/a | file name |
| From, To, Cc, Bcc, Subject | email fields | n/a | fields from EML/MSG; Sender used when From missing. For other (non-EML/MSG) files, From is the watch folder (File) or cloud folder (Cloud File) path including the file name |
| Body | email body (plain-text alternative preferred); output depends on header option, see below | n/a | n/a (File); EML/MSG field (Cloud File) |
| External message ID | MS Graph only; prefixed (e.g. MsGraph.) - strip prefix before using in a .NET activity | n/a | n/a |
| Message import folder | polled folder/subfolder, e.g. "Inbox/sub1" | n/a | n/a |
| Import source address | mailbox name | fax number / extension | watch folder name |
| Import source type | EMAIL | FAX | FOLDER |
| Input source type | POP3, IMAP, SMTP or EWS | BISCOM, RightFax or TCS | folder |
| Message attachment list | attachment names, ';' delimited | n/a | document names, ';' delimited |
| `KfxMessageRemovedAttachmentList` | skipped file names (';'); usable in notification emails | n/a | file types excluded by Allow/Skip importing files |
| Message delivery priority | 0 Low, 1 Normal, 2 High (IMAP, POP3, MS Graph, EWS) | n/a | n/a |
| Message ID | ID assigned by Message Connector on arrival | same | same |
| Import source recipients | comma-delimited To and CC recipients | original fax number | watch folder name |
| Message owner reference | mime-header or message ID of the email | server-specific message ID | mime-header or message ID of EML/MSG |
| Message importing error | error text if TotalAgility rejects the message | same | same |
| Message recipient name | recipient full name (POP3: mailbox display name) | recipient full name | recipient name in EML/MSG |
| Message recipient service | EMAIL | FAX | FOLDER |
| Time created | date/time message retrieved | time fax server received it | n/a |
| Message originator name / number / service | display name / address / EMAIL | TSI / caller ID / FAX | originator display name / watch folder incl. file name / FOLDER |
| Message routing number | SMTP: active recipient; POP3/IMAP/EWS: mailbox user name | extension or called number | full path of file |
| Message reception time created / received | time retrieved by Message Connector (use "received" for email) | Biscom/RightFax start time; TCS start/finish | time retrieved |
| Message response XML | all metadata of the message; if used, no other mapping is needed | same | same |
| XML DATA | n/a | n/a | root XML document (first XML or trigger file) |
| Message MetaData Xml | XML holding most fields above | same | same |
| Time posted | message date/time, else current time | n/a | n/a |
Element names inside Message MetaData Xml, verbatim (including the docs' spellings): `ArchiveFolder`, `Bcc`, `CC`, `ErrorInformation`, `ErrorLevel`, `FileName`, `FilePath`, `ImportSourceAddress`, `ImportSourceReceipients`, `ImportSourceType`, `InputSourceType`, `MessageAttchmentList`, `MessageCorrelation`, `MessageDeliveryPriority`, `MessageDeliveryType`, `MessageID`, `MessageImportingError`, `MessageOriginatorName`, `MessageOriginatorNumber`, `MessageOriginatorService`, `MessageOwnerReference`, `MessageReceptionTimeCreated`, `MessageReceptionTimeRecieved`, `MessageRecipientName`, `MessageRecipientService`, `MessageRoutingNumber`, `MessageSuspectedDuplication`, `Subject`, `To`.
Reserved/static: Message delivery type = "TO"; Message suspected duplication = 0; Message correlation is internal.
Body output when **Include message header** is False: text body -> plain text; in-line images -> MHT; HTML -> HTML. When True: any body -> Base64 encoded string.
`MessageAttachmentList` is filled only when **Import content** is Body first and attachments, Attachment first and body, or Attachments.
**Gotchas:** Date/Time metadata is returned in UTC by default (local format: see Administrator's Guide). "Time created" is superseded by Message Reception Time Created.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_importsettings.html

## Configure an import connection (local and shared Message Connectors, Storage vs Direct mode)
**Where:** Integration > **Import settings** > **New** (**New import connection**)
Environment support:
| Environment | Core Worker - Message Connector | Local connector, Storage mode | Local connector, Direct mode | Shared connector (Direct) |
|---|---|---|---|---|
| On-premise | One-One | Supported | Supported | Not supported |
| On-premise | One-Many | Supported | Supported | Not supported |
| On-premise | Many-One | Not supported | Supported | Not supported |
| On-premise | Many-Many | Supported (set `ImportConnectorName` in Agility.Server.Core.WorkerService.exe.config so each Message Connector serves one Core Worker) | Supported | Not supported |
| Tenant (on-premise multi-tenant or Azure) | all | Not supported | Not supported | Supported (local connector shown in a tenant is the Integration Server configuration) |
| Integration Server (multi-tenant or Azure) | One-One | Supported | Supported | Not supported |
Storage vs Direct:
| Feature | Storage | Direct |
|---|---|---|
| Document normalization at import | Yes | No (use Document conversion activity) |
| Document archiving | Yes | No (use an activity) |
| Load-balanced, fault-tolerant pool of Message Connectors | No | Yes |
| Messages stored in Message Connector and removed from source | Yes | No |
| History; download and rerun messages | Yes | No |
| Message rejected by TotalAgility | Kept as inbound failure, optional operator email | Renamed/moved at source (IMAP to "Rejected" folder; EWS/MS Graph to "KfxRejected" if it exists, else retried hourly; File locked with ".?????+99999.locked" suffix); fax retried hourly until removed |
| Import to TotalAgility fails | Retried after configured period until retries used up | Retried hourly until removed manually |
| Best for | Large files/messages | Multi-tenant and fault-tolerant installs |
Steps:
1. **Name**, optional **Description**, **Active** (default on).
2. On-premise multi-tenant with Message Connector pools in Tenant Management System only: **Connection Type** = **Local connectors** or **Shared connectors** (hidden if no pools; then local only).
3. **Connection mode**: **Storage** (default; exactly one active Message Connector; can **Enable SMTP server** / **Enable FoIP server**) or **Direct** (multiple Message Connectors; no SMTP/FoIP server).
4. Local connectors: add Message Connectors (**Add Message Connector**): **Name** (unique), **Active** (default on), **Message Connector URL** (whitelisting applies), **Credential storage** = **Local (Default)** (**Process password** and **Administrator password**, same values as in Message Connector Configuration; admin password not shown in Direct mode) or **External** (secret names in external storage); **Test connection**; **Save**.
5. Add import sources (**Type**): **POP3** (Default), **IMAP**, **MS Graph**, **EWS**, **External fax server**, **FoIP**, **SMTP**, **FILE**, **Cloud file**.
6. **Test connection** (tests all listed Message Connectors), **Save**.
Shared connectors: mode is always Direct; pick **Shared Message Connector pool**; sources available IMAP, MS Graph, EWS (Default), External fax server, FILE, Cloud File; ensure source connection works before saving; pool test passes if at least one active connector in the pool is up.
**Gotchas:** FoIP, SMTP and POP3 sources are not available in Direct mode. Credential storage option is not available for FoIP and SMTP. In Direct mode (and for shared connectors) the **Notification settings**, **Document normalization** and **Document archiving** tabs are not available. Import sources and connections can be included in packages for export.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetconfig.html

## FoIP server settings (active fax over IP import)
**Where:** **New import connection** > **Enable FoIP server** (default Clear; Storage mode only) > **Configure** (**FoIP settings**)
| Group | Setting | Meaning / default |
|---|---|---|
| Network | **Own fax number** | CSI for incoming calls; digits, +, blanks only |
| | **Local IP address** | Empty = all networks |
| | **Ports lower limit** | Lower limit for voice/T.38 media ports; must be greater than 1023 |
| | **Enable QoS** | Then **QoS for signaling** (H.323/SIP) and **QoS for T.38** |
| Fax | **Outbound T38 mode** / **Inbound T38 mode** | 10: start G.711, switch immediately to T.38 (default; best performance, least bandwidth); 20: one CNG tone then T.38 (better interoperability and test calls); 40: repeat CNG until gateway switches |
| | **Enable V.34** | High-speed fax plus T.38 version 3 |
| | **Enable ECM reception** | |
| | **Q.931 Bearer capability** | 0 Speech or 16 3.1 KHz Audio (Default: 3.1 KHZ Audio) |
| H.323 | **Local H.323 port** | |
| | **Registration type** | Gateway or Terminal (default); Gateway needed for multiple inbound numbers |
| | **Zone ID** | Optional, for gateway registration |
| SIP | **Local SIP port** | |
| Codecs | **Max packet interval** | Default 20 (docs say "mins"); reorder codecs; clear **Enabled** to disable a codec (e.g. G.711 A-Law) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetfoipconfig.html

## SMTP server settings (active email import)
**Where:** **New import connection** > **Enable SMTP server** (Storage mode only)
| Setting | Meaning / default |
|---|---|
| **SMTP port** | Incoming port (Default: 25) |
| **Local IP address** | Empty = all local interfaces; for Windows failover cluster use the cluster IP |
| **SSL active** | **Always**, **Never**, **On request** |
| **Own computer name** | Message Connector host name; needed by remote server with SSL; in a cluster use the cluster name |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetsmtpconfig.html

## Import sources list
Source types per import connection: POP3, IMAP, MS Graph, EWS, External fax server, FoIP, SMTP, FILE, Cloud file. Limiting the maximum number of messages polled concurrently improves overall performance (see Vertical scaling of import sources, not in this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_importsources.html

## POP3 import source (General tab)
**Where:** Integration > **Import settings** > **New** > add icon under **Import sources** > **New import source** > **Type** = **POP3**. Tabs: General, Advanced, Document normalization, VRS processing, XML processing, Notification settings, Document archiving, Associated actions (shared tabs are described in the next topic).
| Field | Meaning / default |
|---|---|
| **Display name**, **Active** | Active by default |
| **Max concurrent polls** | Default 1, max 5. Direct mode only; on by default on-premise; on Azure only if **Override Maximum Ingest Threads** is configured in Tenant Management System |
| **Poll cycle in seconds** | Min/default 5, max 86400 |
| **Host** | e.g. pop.gmail.com; Exchange Online: outlook.office365.com |
| **SSL** | **Always** (Default), **Never**, **Negotiate** |
| **Port** | 110 POP3; 995 SSL-POP |
| **Credential storage** | **Local** (Default; for OAuth put the mailbox in **User name**, password disabled) or **External** (**User name secret**, **Password secret**) |
| **Use OAuth server** + **OAuth server** | OAuth authorization; hides Password; the OAuth server must use the "Secret in post body" authentication method |
| **Test mailbox** | Checks connector-to-mailbox connection |
| **Message Connector service timeout** | Default 1200 s (20 min); max 86400 s |
| **Retry on import error** (Storage mode) | **Reject without retries** (reject at once; reject notification and reject process job created immediately) or **Reject after retries** (uses **Retry delay** and **Number of import attempts** in Message Connector Configuration > Advanced > Performance and limits; notification/job only after final attempt) |
**Gotchas:** POP3 is not available in Direct mode or for shared connectors (per the import connection page), yet its General tab documents **Max concurrent polls** as available only for Direct mode; the docs do not resolve this.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetpop3.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetconfig.html

## Import source shared tabs (Advanced, Document normalization, VRS, XML, Notification, Archiving, Associated actions)
These tabs are documented on each email import source page (POP3, IMAP, MS Graph, EWS); details below come from the POP3 page and are repeated on the others unless noted in their topics.
**Advanced**
| Field | Meaning / default |
|---|---|
| **Normalize images and create pages** | Normalize images to TIFF and create pages (Default: Clear). Docs recommend doing this in the Document Conversion activity instead (runs on the Transformation Server) |
| **Create document from body** | Default: Clear |
| **Import content** | **Attachments**, **Attachments first and body**, **Body first and attachments** (Default), **None**, **Only body** |
| **Body with message header** | **Exclude message header** (Default), **Include message header of email as PDF**, **Include message header of email and embedded email(s) as PDF**, **Include message header of email as EML**, **Include message header of email and embedded email(s) as EML**. The "embedded email(s)" options also need **Body** selected for **Handle body of nested emails as a field** on the Document conversion tab of Message Connector Configuration, and embedded-email extraction on |
| **Include complete message as EML file** | Default: Clear |
| **Include complete message as MSG file** | Original email incl. attachments as MSG |
| **Skip importing files** | Rules by **File extension**, **Operator** (**Less than** / **Greater than**) and **Size in bytes** |
| **Allow importing files** | Allowed **File extension** list. Only one of Allow or Skip may be configured |
| **File extraction** | ZIP (.zip, .rar, .7z, .tar, .gz): extract and convert; Portfolio PDF: embedded files extracted (else only main PDF); MS Office Document (.docx, .xls, .xlsm, .xlsx, .pptx): embedded files extracted (else only main doc); Email (MSG,EML): attached emails become separate documents (else only body). Email is selected by default on upgrade; **Body with message header** is only enabled when Email is selected |
**Document normalization** (Storage mode only)
| Field | Meaning / default |
|---|---|
| **Normalize non-PDF eDocuments to PDF/A** | Default Clear. Sub-settings: **Skip converting files** (extension/operator/size rules), **Concatenate multiple PDF files** (Default Clear), **Output PDF format**, **Embed original source file** (only PDF/A-3a/3b/3u; XML sources never embedded). Keep File extraction Email (MSG,EML) on to avoid losing embedded email attachments |
| **Normalize incoming PDF documents to PDF/A** | Default Clear; **Output PDF format**, **Embed original source file** |
| **Output PDF format** | PDF, PDF/A-1a, PDF/A-1b, PDF/A-2a, PDF/A-2b (Default), PDF/A-2u, PDF/A-3a, PDF/A-3b, PDF/A-3u. Incompatible input downgrades output (e.g. PDF 1.5 to PDF/A-1a/2a/3a gives PDF/A-1b/2u/3u) |
| **Flatten XFA forms to PDF documents using Adobe Experience Manager** | Default Clear; needs Adobe Experience Manager output service and credentials in Message Connector configuration (Adobe LiveCycle also usable) |
| **Import exception page for failed preparation** | Default Clear; imports an error document with the original appended |
**VRS processing**
| Field | Meaning / default |
|---|---|
| **Scan/VRS profile** | Profile name |
| **Extract text from PDF** | **All text** (Default; visible and invisible), **Automatic** (visible, falls back to invisible), **Ignore all text layer** (OCR), **Visible text only** |
| **Word separation characters** | Default "/", ":", "(", ")", "-", "#" |
| **Apply scan/VRS profile to eDocuments** | Default Clear |
| **Save page PDF data** | Default Clear |
**XML processing**: documents referenced in the XML Page tag are imported with the XML; a Batch Name in the XML sets the process (derived from the Batch Class name).
| Field | Options |
|---|---|
| **Tungsten XML import mode** | **Do not map XML fields to TotalAgility fields**; **Map XML fields to TotalAgility fields and allow fields mismatch** (errors shown in Message Connector); **Map XML fields to TotalAgility fields and reject on mismatch** |
| **Tungsten XML page tag processing level** | **Document** (multi-page TIFF) or **Page** (Default; single-page TIFF) |
| **Create document from XML content** | Default Clear; pick a **Process** containing a Document conversion activity with XML rendering; required for XML rendering; by default XML content maps only to an XML process variable |
**Notification settings** (Storage mode only): emails for successful, partial and rejected/failed imports. Fields **To**, **CC**, **Bcc**, **From** (one value), **Subject**, **Format** (**Text** / **HTML**), **Body**; **Send email to originator**, **Include complete email message as attachment** (EML), **Remove email attachments** (all Default Clear). Values may be inline (';' between addresses), server variables or metadata (right-click the box, or the edit button for From). **Test connection** fails when metadata is used in To, but sending still works.
**Document archiving** (Storage mode only): per outcome (**Successfully imported**, **Partially imported**, **Rejected/Failed**) set **Archive folder** (local or network), **Format** (**File**, **EML**, **XML** custom Tungsten metadata), **Test archive folder**, **Subfolder and file prefix** using fields `{OK}`, Hostname, Process-ID, Import-Date-Short(YYYY-MM-DD), Import-Date-Long(YYYY-MM-DDThh-mm-ss), Processmapname, Processinstance-ID, Timestamp(YYYYMMDDhhmmss), Message-ID, MCHostname; without "\" all fields are appended to the file name (e.g. `{OK}\{Process-ID}`).
Partial import happens when: a file cannot be normalized (e.g. DAT) with non-PDF normalization on; fax partially received; PDF/A normalization fails; password-protected attachment with both normalizations on or with Unpack archives on; attachment conversion errors (the original file is imported). Import fails when: non-PDF normalization + concatenate with a BIN/DAT attachment; password-protected attachment with normalization + concatenate; XML field mismatch under reject-on-mismatch; null attachment content; no process map for the import source.
**Associated actions** (**Job type**):
| Job type | Settings |
|---|---|
| **Create new job** (default) | **Process** (process or case); map **Initialization variables** to metadata (dynamic) or static values. For rejected/partial documents only metadata is passed; for rejected, the original EML content is added as a document |
| **Create new case** | **Case**; **Expression type** **Regular** (expression extracting the case reference from the subject, in **Case ref**), **XSL** (from XML data into **Case reference**), **None** (default; job ID becomes case reference); map variables |
| **Create job in case** | **Process** (process, case or case fragment); **Expression type** **Regular** (default) or **XSL**; map variables |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetpop3.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetimap.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetmsgraph.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetews.html

## IMAP import source (General tab)
**Where:** **New import connection** > **Import sources** > **New import source** > **Type** = **IMAP**. Same tab set as POP3; the Advanced through Associated actions tabs are identical to the shared-tabs topic.
General fields that differ from POP3:
| Field | Meaning / default |
|---|---|
| **Poll mailbox** | Inbox by default; enter another folder name to poll it |
| **Poll sub folder** | Also poll subfolders |
| **Keep message on server** | Keep processed messages on the server |
| **Processed folder name** | Only with Keep message on server; must exist at the same level as the polled inbox; cannot be a subfolder |
| **Mode** | **Multiple instance** (Default; several connectors can poll one mailbox without duplicates; requires IMAP rename-inbox support, check with **Test mailbox**) or **Single instance** (one connector; parallel connections may import duplicates) |
| **Port** | 143 IMAP; 585 IMAP4-SSL; 993 IMAPS |
Same as POP3: **Display name**, **Active**, **Max concurrent polls** (1, max 5; Direct mode; Azure needs **Override Maximum Ingest Threads**), **Poll cycle in seconds** (5 to 86400), **Host** (outlook.office365.com for Exchange Online), **SSL** (**Always** default, **Never**, **Negotiate**), **Credential storage** (**Local**/**External**), **Use OAuth server** (OAuth server must use "Secret in post body"), **Test mailbox**, **Message Connector service timeout** (1200 s, max 86400), **Retry on import error**.
**Gotchas:** Multiple-instance mode is mandatory for multi-core applications such as cloud-based import sources; choosing Single instance shows a warning about duplicate jobs. In Direct mode, rejected IMAP messages are moved to a "Rejected" folder.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetimap.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetconfig.html

## MS Graph import source (General tab)
Polls a Microsoft 365 mailbox through Microsoft Graph using an app registration in Microsoft Azure / Entra ID.
**Where:** **New import connection** > **Import sources** > **New import source** > **Type** = **MS Graph**. Same tab set as POP3; Advanced through Associated actions tabs are identical to the shared-tabs topic.
| Field | Meaning / default |
|---|---|
| **URL** | Default `https://graph.microsoft.com/v1.0`; editable, e.g. a Microsoft 365 GCC High endpoint |
| **Tenant ID** | Directory/tenant ID from the Azure portal |
| **Client ID** | Application ID from the app registration |
| **Client secret** | From Certificate and secrets of the app; specify only if the default client type is set to NO for the application in Microsoft Entra ID |
| **Shared mailbox** | Poll a shared mailbox, format SharedMailbox@domain.com |
| **Poll mailbox** | Inbox by default |
| **Poll sub folder** | Poll subfolders; nested folder path uses backslash, e.g. Inbox\Subfolder1\Subfolder2 (nested polling can lower performance) |
| **Keep message on server** / **Processed folder name** | Processed folder must exist at same level as the polled inbox |
| **Leave messages unread** | Keep processed emails unread before moving them to the processed folder (Default: Clear) |
| **Mode** | **Multiple instance** (Default) / **Single instance**; Multiple instance mandatory for multi-core/cloud import sources |
| **Credential storage** | **Local** (Default) / **External**; user name format user@domain.com |
| **Use OAuth server** / **OAuth server** | OAuth server must use "Secret in post body" |
Also: **Display name**, **Active**, **Max concurrent polls** (1, max 5, Direct mode), **Poll cycle in seconds** (5 to 86400), **Test mailbox**, **Message Connector service timeout** (1200 s, max 86400), **Retry on import error**.
**Gotchas:** MS Graph is the only source that fills **External message ID** metadata (prefixed MsGraph.; strip the prefix for .NET use). In Direct mode, rejected messages go to a "KfxRejected" folder if it exists, otherwise retried hourly. The Mode help text on this page mentions IMAP servers (copied text).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetmsgraph.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetconfig.html

## EWS import source (General tab)
Polls an Exchange mailbox through Exchange Web Services.
**Where:** **New import connection** > **Import sources** > **New import source** > **Type** = **EWS** (default type for shared connectors). Advanced through Associated actions tabs are identical to the shared-tabs topic.
| Field | Meaning / default |
|---|---|
| **URL** | EWS subscription URL |
| **Poll mailbox** | Inbox by default |
| **Shared mailbox** | Poll a shared mailbox |
| **Poll sub folder**, **Keep message on server**, **Processed folder name** | As IMAP; processed folder at same level as inbox, not a subfolder |
| **Enable impersonation** | Access other users' mailboxes; User name / Shared mailbox formats: domain\user + mailbox, user@domain.com + mailbox, or user@domain.com + mailbox@domain.com. Impersonation must be enabled on the Exchange server |
| **Enable NTLM authentication** | Exchange on-premise servers only |
| **Mode** | **Multiple instance** (Default) / **Single instance** |
| **Credential storage** | **Local** (Default; **User name** and **Password**) or **External** (secret names) |
Also: **Display name**, **Active**, **Max concurrent polls** (1, max 5, Direct mode), **Poll cycle in seconds** (5 to 86400), **Test mailbox**, **Message Connector service timeout** (1200 s, max 86400), **Retry on import error**.
**Gotchas:** No **Use OAuth server** option is documented for EWS (unlike POP3, IMAP and MS Graph). In Direct mode, rejected messages go to "KfxRejected" if it exists, otherwise retried hourly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetews.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetconfig.html

## Ch. 17 Integrate with other systems: Import settings (active and passive import sources)
Receive documents through Cloud file, POP3, IMAP, SMTP, MS Graph, fax servers, folder and Exchange Web Services; each creates TotalAgility processes when documents arrive. Import sources can be configured on the TotalAgility Integration Server as on-premise; when the event is raised on the Integration Server, the action is executed on Azure.
- Active import sources run as services that accept messages: **Simple Mail Transfer Protocol (SMTP)** and **Fax Over Internet Protocol (FoIP)**. Only one import source type per import connection.
- Email body as document: the mime type follows the email format. Text: classification or extraction possible, viewable in Capture Client activities after image processing. RTF: needs customization to convert to a supported format before a Capture activity. HTML: after image processing, classification, extraction or viewing possible.
- Passive import sources are polled through a Message Connector; one or more import connections each with connector settings and one or more sources: POP3, IMAP, EWS, MS Graph, Fax, File, Cloud File.
**Gotchas:** the guide's pointer to supported input and output file formats is a broken sentence with no target in this part.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
