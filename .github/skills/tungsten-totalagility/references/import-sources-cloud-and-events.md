# Import sources: Cloud and events

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Import settings audit log entries
- Tungsten XML format (XML import mapping)
- Maintain import connection settings
- Handle import events (avoid duplicate imports)
- Cloud file import source

## Import settings audit log entries
Every add, edit and delete on an import source, import connection or Message Connector is logged with the item name, activity and user. Editing an import source writes two logs (import source + import connector); modifying an import connection writes two (import connection + Message Connector).
**Where:** viewed and removed in TotalAgility Workspace (audit log pages); filter **Category** on **Import settings**.
| Filter/field | Meaning |
|---|---|
| **From** / **To** | Date range |
| **Audit Log Type** | **Import Connection - Add**, **Import Connection - Edit**, **Import Connection - Delete**, **Import Source - Add**, **Import Source - Edit**, **Import Source - Delete**, **Message Connector - Add**, **Message Connector - Edit**, **Message Connector - Delete** |
| **Date** | From/To dates of the filter |
| **Type** | Activity type |
| **Description** | Activity description |
| **Resource Name** | The user who performed the activity (as documented) |
| **Category** | Where it happened: **Import settings**; removing audit logs is categorized under **Audit log** |
| **Level** | **Information** (add/edit/delete), **Warning**, **Error** (for example login error) |
| **Source IP Address** | IP of the computer where the import source is configured |
You can remove all audit logs or those of a time period.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_auditlogs.html

## Tungsten XML format (XML import mapping)
How a Tungsten import XML maps to TotalAgility when an import source processes XML. TotalAgility needs the right document or folder type to populate fields.
| XML | TotalAgility |
|---|---|
| Batch class name (`BatchClassName`) | Process name; overrides the import configuration. If absent, the process from the import configuration is used |
| `FormTypeName` on Document | Classification group and document type (format below); if no document type, it comes from the process type |
| `FolderClassName` on Folder | Folder type |
| Table field values / Tables | Document table columns / table fields |
| Document field values / Folder field values | Document fields / folder fields |
| Batch field values | Process variables: auto-populated when the batch field name equals an initialization variable name (XML Expression ignored); XPath XML Expression only used otherwise |
| Batch Totals | Process variables |
| `RelativeImageFilePath` | Where referenced files are read: full path used as is; blank = XML file location; relative = relative to the XML file location |
| e-document type document | Converted to a document |
| Page tags | **Page** level: each page tag becomes a page. **Document** level: each page tag becomes a document |

FormTypeName format: classification group and document type separated by a pipe, for example `ClassGroup|DocType`.

Initialization variable type decides job shape:
- Folder initialization variable: one job per XML folder. **Document** level: a folder with one document per page tag. **Page** level: a folder with one document per XML document, page tags as pages.
- Document initialization variable: **Document** level: one job per page tag with one document. **Page** level: one job per XML document with all page tags as pages. XML folders are ignored.

Exceptions:
- Empty form/document type: imported unclassified. Invalid type: imported unclassified or rejected.
- No batch class name and no process in the import configuration: rejected.
- Document/folder fields not defined in TotalAgility, or field type mismatch: imported and marked rejected, or rejected.
- Folder type missing: imported unclassified and marked rejected, or rejected.
- Referenced file missing at its path: rejected.
- Unreferenced files: folder-level processing groups them as unclassified documents in one last job; document-level puts each in its own job.

XML skeleton (from the sample): `ImportSession` > `Batches` > `Batch` (`BatchClassName`, `RelativeImageFilePath`) > `BatchFields`/`BatchField` (`Name`, `Value`) and either `Documents` or `Folders` > `Folder` (`FolderClassName`, `IndexFields`, `Documents`) > `Document` (`FormTypeName`) > `IndexFields`/`IndexField`, `Tables` > `Table` (`Name`) > `TableRows` > `TableRow` > `IndexFields`, and `Pages` > `Page` (`ImportFileName`).
**Gotchas:** The first sample has spaces inside the FormTypeName value (`" project|AAMInvoice "`); do not copy them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_kofaxxmlformat.html

## Maintain import connection settings
**Where:** **Integration** > **Import settings**
- Modify: select the connection; **Update import connection** dialog; change; **Save**.
- Delete: connection context menu > **Delete** > **Yes**.
- Associations: context menu > **Associations**; the Integration associations dialog lists business processes, case definitions, fragments, business rules and forms using it, with name links that open the item in a new tab.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_impsettingmaintain.html

## Handle import events (avoid duplicate imports)
After storage- or direct-mode import, the message must be confirmed/deleted at the source; if that fails the message may be imported again. A process map can branch on import events (visible for a job in Workspace):
- `IMPORTRUN`: the confirm/delete request to the source succeeded.
- `IMPORTDUPLICATE`: the source did not receive the confirm/delete (for example network failure), or the source says the message was already confirmed (another import source imported it). An error message is put in the `ErrorMessage` variable.
- If neither event arrives within a timeout (default 30 minutes), the process moves on.
Sample maps ship as `Import Connector Event Handler Package.zip` in `C:\Program Files\Tungsten\TotalAgility\Sample Processes`; import it and embed the `ImportConnectorEventHandler` map, or build your own in three steps.

Step 1, Handle Import Events map (**Workflow** > **Business processes** > **New**, **Default Category**). String variable `ErrorMessage`; process events `IMPORTRUN`, `IMPORTDUPLICATE`, `CHECKEVENT`. Three branches from Start:
| Branch | Build |
|---|---|
| Successful Import | **Synchronization** activity; **Dependents** tab, rule editor > **Process events** > `IMPORTRUN`, condition `IMPORTRUN > 0`; then End |
| Duplicate Import | **Synchronization** activity dependent on `IMPORTDUPLICATE`; then **.Net** activity Set Error Message: **System Category** `TotalAgility.Sdk.dll`, class `TotalAgility.Sdk.JobService`, method `UpdateJobVariables`, `sessionId` = server variable `SPP_SYSTEM_SESSION_ID`, add an UpdatedVariable[ ] item with **Id** `ErrorMessage`, **Variable Type** 8, **Value** custom text; then **.Net** activity Terminate Job (the docs say to repeat steps 11 to 16 of the Set Error Message configuration, which as written selects the same assembly, class, method `UpdateJobVariables` and `sessionId`); then End |
| Timeout | **Synchronization** activity; **Time and cost** tab, **Triggers** add for **Process**, **Target duration** **After** 30 **Minutes**, **Process** = the raise-event map from Step 2; **Dependents** on `CHECKEVENT` with `CHECKEVENT > 0`; then End |

Step 2, raise-event map (named Raise Event For Timeout): **.Net** activity Raise Event: `TotalAgility.Sdk`, `TotalAgility.Sdk.JobService`, method `RaiseEvent`, `sessionId` = `SPP_SYSTEM_SESSION_ID`, `eventName` = `CHECKEVENT`, `sourceType` = `Map`; End; save and release.

Step 3, embed: in your main map add an **Embedded process** activity with **Process** = Handle Import Events, make it the first node, save and release.
**Gotchas:** Step 1 selects a map called "Raise Event For Duplicate Import" but Step 2 names it "Raise Event For Timeout"; use one name. The Terminate Job step only says to repeat steps 11 to 16, which include selecting `UpdateJobVariables`; no method that actually terminates the job is named (Not stated in the docs). `ErrorMessage` Variable Type 8 is given without saying which type 8 means.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Examples/c_handleImportevents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Examples/t_importeventcreateprocessmap.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Examples/t_importeventraiseevent.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Examples/t_importeventembedprocessmap.html

## Cloud file import source
Import source that pulls documents from cloud storage (Microsoft Azure Files share, Microsoft Azure Blob Storage, AWS S3 Bucket) and starts jobs.
**Where:** **Import settings** page (menu path Not stated in the docs) > **New** (**New import connection**) > **Import sources** add > **New import source**, **Type** = **Cloud file**
Prerequisites for AWS S3: a DynamoDB table named `TungstenImportConnector` with partition key `FolderLock` (String), no sort key, exact casing. In the Message Connector configuration tool: **Advanced** > **View/Edit configuration** > **Advance** > **Security options** > **Folder input base directory**, add `https://*.s3.*.amazonaws.com/*` as the last entry, **Save**, **Restart service**.
General tab:
| Field | Notes / default |
|---|---|
| **Display name**, **Active** | active by default |
| **Storage type** | Azure Files share, Azure Blob Storage, AWS S3 Bucket |
| **Poll cycle in seconds** | min/default 5, max 86400 |
| **File detection mode** | **File not modified since** (default 60 s) or **Use trigger**; only one document is passed to the job whatever the initialization variable type |
| **Mode** (trigger) | **All files in the same directory**; **All files in the subfolder with the same base name**; **Files in the same directory with the same base name** (default) |
| **Delete folder tree after importing files** | on by default; not supported for AWS S3 (flat structure) |
| **Watched folder URL** | Blob: append folder to container URL; S3: use **Copy URL** in the bucket |
| **Process subfolders** | root files then ignored |
| **Maximum subfolder level to poll** | default 1, max 30; paths over 260 characters are not imported |
| **Include watched folder**, **File mask** (`*`, `?`) | |
| **Import files from subfolder as pages of a single TotalAgility document** | one document per subfolder |
| **Trigger file mask** (e.g. `*.trg`; file001.tif.trg imports file001.tif; Folder A.trg processes subfolder Folder A), **Trigger options** (**Delete** default or **Rename extension**), **Import trigger file** (default clear) | trigger content is ignored |
| **Credential storage** | **Local** (default: storage account + access key for Azure, access key + secret access key for S3) or **External** (Azure: secret names for storage account and access key in the configured external store, fields **Storage account secret** and **Storage access key secret**; AWS S3: **Access key ID** and **Secret access key**) |
| **Test cloud file import** | connection test |
| **Message Connector service timeout** | default 1200 s, max 86400 s |
Advanced tab: **Normalize images and create pages** (default clear; doc recommends the Document Conversion activity on the Transformation Server instead), **Create document from body**, **Import content** (default **Body first and attachments**), **Body with message header** (default **Exclude message header**; PDF/EML header options need embedded email extraction), **Include complete message as EML file**, **Include complete message as MSG file**, **Skip importing files** or **Allow importing files** (only one of the two), **File extraction** types: ZIP (.zip, .rar, .7z, .tar, .gz), Portfolio PDF, MS Office Document, Email (MSG,EML).
Document normalization: **Normalize non-PDF eDocuments to PDF/A** (with **Skip converting files**, **Concatenate multiple PDF files**, **Output PDF format**, **Embed original source file**), **Normalize incoming PDF documents to PDF/A**, **Flatten XFA forms to PDF documents using Adobe Experience Manager**, **Import exception page for failed preparation**. Output formats PDF, PDF/A-1a/1b, 2a/2b (default)/2u, 3a/3b/3u; incompatible input is downgraded (e.g. PDF 1.5 to PDF/A-1b); embedding the source only for PDF/A-3 variants, never XML sources.
VRS processing: **Scan/VRS profile**, **Extract text from PDF** (**All text** default, **Automatic**, **Ignore all text layer**, **Visible text only**), **Word separation characters** (default / : ( ) - #), **Apply scan/VRS profile to eDocuments**, **Save page PDF data**.
XML processing: **Tungsten XML import mode** (no mapping / map and allow mismatch / map and reject on mismatch), **Tungsten XML page tag processing level** (**Document** for multi-page TIFF, **Page** default), **Create document from XML content** (needed for XML rendering in the Document conversion activity). Process name can come from the Batch Class name in the XML.
Notification settings: **To**, **CC**, **Bcc**, **From** (single value), **Subject**, **Format** (Text/HTML), **Body** accept inline values, server variables or message metadata (right-click picker); **Send email to originator**, **Include complete email message as attachment**, **Remove email attachments**. Metadata in **To** fails the connection test but works at send time.
Document archiving: per outcome (successfully imported, partially imported, rejected/failed) an **Archive folder**, **Format** (File, EML, XML), **Test archive folder**, **Subfolder and file prefix** using fields like {OK}, {Process-ID}, Hostname, Import-Date-Short, Timestamp, Message-ID, MCHostname. The page lists when imports become partial (e.g. un-normalizable or password-protected attachments, conversion errors) or fail (e.g. reject-on-mismatch XML, null attachment content, missing process map).
Associated actions: **Job type** **Create new job** (default; map initialization variables), **Create new case** (**Expression type** Regular, XSL or None default = job ID as case reference), **Create job in case** (Regular default or XSL to find the case reference). Rejected/partial imports pass only metadata; for rejected ones the original EML is added as a document.
**Gotchas:** several field descriptions on this page talk about emails and a mail server even for a file source (copied text).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetcloudfile.html
