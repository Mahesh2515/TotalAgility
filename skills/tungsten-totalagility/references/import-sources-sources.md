# Import sources: Sources

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Import source common tabs (fax, FoIP and similar sources)
- External fax server import source
- FoIP import source
- SMTP import source (full email-style tab set)
- FILE import source (watched folder)
- Cloud File import sources (overview)
- Cloud file: Microsoft Azure Files share import source
- Cloud file: Microsoft Azure Blob Storage import source
- AWS S3 bucket import source: prerequisites
- Cloud file: AWS S3 bucket import source (configuration and troubleshooting)
- Cloud file: Google Cloud Storage import source

## Import source common tabs (fax, FoIP and similar sources)
Most import source types share the same tab set; the type-specific topics below list only what differs. Create any import source from **Import settings** > **New** > (New import connection dialog) under **Import sources** select the add icon > **New import source** dialog > **General** tab > **Type**.

General tab (shared fields):
| Field | Meaning / default |
|---|---|
| **Type** | Protocol of the import source |
| **Display name** | Name of the import source |
| **Active** | Active by default |
| **Max concurrent polls** | Default 1, maximum 5. Only for direct mode import connections. Available by default on-premise; on Azure only if **Override Maximum Ingest Threads** is configured in Tenant Management System. Limiting it can improve overall performance (see vertical scaling of import sources) |
| **Message Connector service timeout** (under **Error handling**) | Timeout when calling the Message Connector service. Default 1200 seconds (20 minutes); maximum 86400 seconds (24 hours). Raise it for messages that take long to process |
| **Retry on import error** | Applies when connected to the Message Connector in Storage mode. **Reject without retries**: rejected as soon as import fails; reject notification and reject job (if configured) happen immediately. **Reject after retries**: rejected when the last retry fails; retry behaviour is set in the Message Connector Configuration tool, **Advanced** > **Performance and limits** (**Retry delay**, **Number of import attempts**); notification and job only after the final attempt |

Advanced tab:
| Field | Meaning / default |
|---|---|
| **Normalize images and create pages** | Normalizes incoming images to TIFF and creates pages. Default clear. Switched on automatically when upgrading from 7.5.0 or lower. Not recommended for new process maps: use the **Document conversion** activity instead (runs on the Transformation Server, handles converting, splitting, page creation, scaling and orientation) |
| **Include complete message as EML file** | Imports an EML file identical to the original email, attachments included. Default clear |
| **Include complete message as MSG file** | Same, as MSG |
| **Skip importing files** | Rules of **File extension** + **Operator** (**Less than** / **Greater than**) + **Size** in bytes; select **Add**. Example: `.png` Less than 10 skips only PNGs under 10 bytes. Records can be edited (then **OK**) or deleted (then **Yes**) |
| **Extract referenced MSG/EML files** | Imports nested emails and attached EML/MSG files with their attachments, also EML/MSG referenced in XML files. Selected by default on upgrade. With an XML import, enabling it while **Import content** is set to **Only body** is not a valid scenario |

VRS processing tab:
| Field | Meaning / default |
|---|---|
| **Scan/VRS profile** | Name of the Scan/VRS profile |
| **Apply scan/VRS profile to eDocuments** | Applies the profile to the documents. Default clear |
| **Save page PDF data** | Splits the original PDF into single-page PDF files. Default clear |

Notification settings tab (emails sent on successful, partially successful and rejected/failed import)
| Field | Meaning |
|---|---|
| **To**, **CC**, **Bcc** | Recipients; inline value (semicolon-delimited), server variable or metadata |
| **From** | Sender; only one value; inline entry through the button next to the box, server variable/metadata through the down button |
| **Subject**, **Body** | Inline value, server variable or metadata |
| **Format** | **Text** (plain only) or **HTML** (images, tables, fonts) |
| **Include complete email message as attachment** | Attaches the original message as EML. Default clear |
| **Remove email attachments** | Removes attachments from the original email. Default clear. If the original email has no body, an empty email is generated |
- Server variables/metadata: right-click inside the box; the pop-up opens on **Server variable** (pick category and type), or select **Metadata** for message data such as Bcc, CC, To; a **Filter** box searches.
- Test connection validation fails if metadata is used in **To**, but the notification still sends (metadata is resolved at send time).

Document archiving tab: three sections, **Successfully imported**, **Partially imported**, **Rejected/Failed**, each with:
| Field | Meaning |
|---|---|
| **Archive folder** | Local (such as `C:\Archive`) or network folder |
| **Format** | **File** (body as text file, attachments separate), **EML** (body + attachments in one EML), **XML** (message metadata, custom Tungsten format) |
| **Test archive folder** | Checks the folder |
| **Subfolder and file prefix** | Fields in braces; a backslash makes a subfolder, otherwise all fields are appended to the file name. Example `{OK}\{Process-ID}` |
Available fields: `OK` (subfolder name), `Hostname` (TotalAgility web server), `Process-ID` (MC instance process ID), `Import-Date-Short(YYYY-MM-DD)`, `Import-Date-Long(YYYY-MM-DDThh-mm-ss)`, `Processmapname`, `Processinstance-ID`, `Timestamp(YYYYMMDDhhmmss)`, `Message-ID` (assigned by Message Connector), `MCHostname` (Message Connector host). Examples given use `{PARTIAL}` and `{REJECTED}` for the other sections.

Partial import happens when: **Normalize non-PDF e-documents to PDF/A** is on and a file cannot be normalized (for example DAT); a fax is partially received; PDF/A normalization failed; both PDF/A normalization options are on and an attachment is password-protected; **Unpack archives** is on in Message Connector and an attachment is password-protected; an attachment has document conversion errors (the original file is imported and available in the workflow; unsupported types like .dat, .xyz, .psz fail conversion).
Import fails when: non-PDF normalization plus **Concatenate multiple PDF files** are on and a BIN/DAT is attached; both normalization options plus concatenation are on and an attachment is password-protected; **Map XML fields to TotalAgility fields and reject on mismatch** is on and XML fields differ; **Unpack archives** plus non-PDF normalization plus concatenation with a password-protected attachment; any attachment content is null; no process map is available for the import source.

Associated actions tab: creates a job for Successfully imported, Partially imported and Rejected/Failed documents. **Job type** defaults to **Create new job**; pick a process or case on **Process**; its initialization variables appear under **Initialization variables** and are mapped on **Mapping** to a dynamic value or a static value.
**Gotchas:** For rejected/failed or partially imported documents only metadata is passed to the process; for rejected/failed, the original EML content is also added as a document to the job.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetextfaxserver.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetfoip.html

## External fax server import source
Receives documents by fax from external fax servers such as RightFax, Tungsten Communication Server (TCS) and Biscom.
**Where:** **Import settings** > **New** > Import sources add > **Type** = **External fax server**
Tabs: **General**, **Advanced**, **Fax users to monitor**, **VRS processing**, **Notification settings**, **Document archiving**, **Associated actions** (shared tabs as in the common topic).

Fax users to monitor tab:
| Field | Meaning / default |
|---|---|
| **Fax server type** | **Biscom** (provide Windows credentials for the file share); **TCS** (for an email with attachment, only the attachment is imported, no document for the body); **RightFax COM** (provide the **Host**); **RightFax Rest WebAPI** (provide the URL to import from) |
| **Poll cycle in seconds** | Minimum and default 5, maximum 86400 |
| **Host** | Fax server host name |
| **Credential storage** | **Local** (default): **User name** + **Password**. **External**: **User name secret** and **Password secret** names in the configured external storage |
| **Test fax server** | Tests the import connector to fax server connection |
| **Single/Multi instance** (under **Operation mode**) | Shown only for **RightFax Rest WebAPI**. **Multiple instance** (default): several Message Connectors poll one RightFax, with a small delay to avoid duplicates (Default: 60). **Single instance**: one connector; parallel connections may import the same message more than once. Multiple-instance mode is mandatory for multi-core applications such as cloud-based import sources; a warning is shown when Single instance is chosen |
| **Fax users to monitor** | Add icon > **Add fax users** dialog > **Load users list**, select users or **Add all**, or type a name and **Add fax user**; selected users go to **Selected items**; **Done**. **Remove all** clears the selection |
**Gotchas:** The poll cycle wording mentions a "mail server" although it is the fax server. The unit of the multiple-instance delay default of 60 is not stated.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetextfaxserver.html

## FoIP import source
Receives messages by Fax over Internet Protocol.
**Where:** **Import settings** > **New** > Import sources add > **Type** = **FoIP**
Tabs: **General**, **Advanced**, **VRS processing**, **Notification settings**, **Document archiving**, **Associated actions**. All fields are the shared ones (see common topic); the page lists no FoIP-specific fields on the import source and no fax-users tab.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetfoip.html

## SMTP import source (full email-style tab set)
Receives emails/messages pushed over SMTP. Has the extended tab set used by message sources: **General**, **Advanced**, **Document normalization**, **VRS processing**, **XML processing**, **Notification settings**, **Document archiving**, **Associated actions**. **General**, **Document archiving** and the partial/failed rules are as in the common topic.
**Where:** **Import settings** > **New** > Import sources add > **Type** = **SMTP**

Advanced tab (SMTP):
| Field | Meaning / default |
|---|---|
| **Normalize images and create pages** | TIFF normalization + pages. Default clear. Recommended to do this in the **Document conversion** activity instead |
| **Create document from body** | Creates, classifies and extracts a document from the email body. Default clear |
| **Import content** | **Attachments**, **Attachments first and body**, **Body first and attachments** (default), **None**, **Only body** |
| **Body with message header** | **Exclude message header** (default), **Include message header of email as PDF**, **Include message header of email and embedded email(s) as PDF**, **Include message header of email as EML**, **Include message header of email and embedded email(s) as EML**. The "embedded email(s)" variants also need **Body** selected for **Handle body of nested emails as a field** on the **Document conversion** tab of Message Connector Configuration. Embedded-email extraction must be on for these options to work. Use cases with File extraction: see "Document conversion file extraction use cases" |
| **Include complete message as EML file** / **Include complete message as MSG file** | Imports the whole original message. EML default clear |
| **Skip importing files** | Extension + **Less than**/**Greater than** + size in bytes rules |
| **Allow importing files** | Whitelist of file extensions (enter extension, **Add**) |
| **File extraction** | File types to extract (table below) |
Only one of **Allow importing files** or **Skip importing files** can be configured.

| **File extraction** type | If selected | If not selected |
|---|---|---|
| ZIP (.zip, .rar, .7z, .tar, .gz) | Files inside are extracted and converted | N/A |
| **Portfolio PDF** | Embedded files extracted and converted | Only the main PDF converted |
| MS Office Document (.docx, .xls, .xlsm, .xlsx, .pptx) | Main document converted, embedded files extracted and converted | Only main document converted |
| **Email (MSG,EML)** | Attached EML/MSG extracted and converted; separate document for body and each attachment; also applies to EML/MSG referenced in XML files. Selected by default on upgrade. For an XML import, extracting referenced MSG/EML while **Import content** is **Only body** is not a valid scenario. **Body with message header** is enabled only when this type is selected | Only the email body converted |

Document normalization tab:
| Field | Meaning / default |
|---|---|
| **Normalize non-PDF eDocuments to PDF/A** | Normalizes non-PDF eDocuments (MS Office) to PDF/A. Default clear. Set file type **Email (MSG,EML)** on Advanced to avoid losing embedded email attachments. Sub-settings: **Skip converting files** (extension/operator/size rules), **Concatenate multiple PDF files** (default clear), **Output PDF format**, **Embed original source file** |
| **Normalize incoming PDF documents to PDF/A** | Converts incoming PDFs to PDF/A. Default clear. Sub-settings: **Output PDF format**, **Embed original source file** |
| **Output PDF format** | PDF, PDF/A-1a, PDF/A-1b, PDF/A-2a, PDF/A-2b (default), PDF/A-2u, PDF/A-3a, PDF/A-3b, PDF/A-3u. May be downgraded if the input is incompatible: a PDF 1.5 input with PDF/A-1a, 2a or 3a gives PDF/A-1b, 2u or 3u. Full input/output list is in the Administrator's Guide |
| **Embed original source file** | Only for PDF/A-3a, 3b, 3u output. XML source files are never embedded |
| **Flatten XFA forms to PDF documents using Adobe Experience Manager** | Default clear. Needs the Adobe Experience Manager output service with its web service interface, and AEM credentials in Message Connector configuration. Adobe LiveCycle can also be used if supported |
| **Import exception page for failed preparation** | Default clear. On normalization exception, imports a document with error information with the original appended |

VRS processing tab (SMTP adds):
| Field | Meaning / default |
|---|---|
| **Scan/VRS profile** | Profile name |
| **Extract text from PDF** | **All text** (default, visible + invisible), **Automatic** (visible; falls back to include invisible if empty), **Ignore all text layer** (OCR only), **Visible text only** |
| **Word separation characters** | Default `/`, `:`, `(`, `)`, `-`, `#`; "1234/56" becomes three words |
| **Apply scan/VRS profile to eDocuments** | Default clear |
| **Save page PDF data** | Here described as saving metadata to render or add back later. Default clear |

XML processing tab:
Documents named in the XML Page tag are imported with the XML file; with no or an empty page tag the fields are not classified or mapped. If the XML names the process (Batch Name), no process is needed on the import source: it is derived from the Batch Class name.
| Field | Options |
|---|---|
| **Tungsten XML import mode** | **Do not map XML fields to TotalAgility fields**; **Map XML fields to TotalAgility fields and allow fields mismatch** (imports, errors shown in Message Connector); **Map XML fields to TotalAgility fields and reject on mismatch** (rejects the XML) |
| **Tungsten XML page tag processing level** | **Document** (XML references a multi-page TIFF); **Page** (default, single-page TIFF) |
| **Create document from XML content** | Default clear. Also pick on **Process** a process with a **Document conversion** activity holding the XML rendering configuration. Required to use XML rendering in Document conversion. By default XML content can only be mapped to the XML process variable |

Notification settings (SMTP adds): **Send email to originator** (sender gets a copy; default clear), plus the common fields.

Associated actions tab: Job type:
| Job type | Steps |
|---|---|
| **Create new job** (default) | Pick process or case on **Process**; map initialization variables (dynamic or static) |
| **Create new case** | Pick on **Case**; **Expression type**: **Regular** (expression extracts case ref from the subject into **Case ref**), **XSL** (XML expression over the XML data in **Case reference**), **None** (default, job ID becomes the case reference); map variables |
| **Create job in case** | Pick process, case or case fragment on **Process**; **Expression type** **Regular** (default) or **XSL** into **Case reference**; map variables |
**Gotchas:** The page intro says SMTP is "(EWS)", a doc typo. Mapping metadata to variables is described on the "Metadata for all import sources" page (not in this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetsmtp.html

## FILE import source (watched folder)
Imports documents from a local or network folder over SMB. EML and MSG files imported from a folder are treated as emails.
**Where:** **Import settings** > **New** > Import sources add > **Type** = **FILE**
Tabs: **General**, **Advanced**, **Document normalization**, **VRS processing**, **XML processing**, **Notification settings**, **Document archiving**, **Associated actions**. Advanced, Document normalization, VRS, Notification (with **Send email to originator**), Archiving and Associated actions (three job types) are identical to the SMTP topic.
Deployment: on-premise only; not available in an Azure environment.

General tab (FILE-specific):
| Field | Meaning / default |
|---|---|
| **Max concurrent polls** | Default 1, max 5 (rules as in common topic) |
| **Poll cycle in seconds** | Minimum and default 5, maximum 86400 |
| **File detection mode** | Prevents importing partially copied files. **File not modified since**: waits this many seconds after last access (default 60). **Use trigger**: a trigger file signals that files or subfolders are ready. Whatever the initialization variable type (document or folder variable), only one document is passed to the job |
| **Mode** (trigger) | **Files in the same directory with the same base name** (default): `Name.trg` imports every file named Name, any extension. **All files in the same directory**: imports all files with a given extension, for example `Testfile.jpg.trg` imports all JPGs; using this naming with another trigger type creates locked TRG files. **All files in the subfolder with the same base name**: drop `Folder A.trg` in the watched folder to process subfolder Folder A; trigger file must have an extension |
| **Delete folder tree after importing files** | On by default (empty subfolders deleted); clear to keep them |
| **Watched folder** | Folder path. Access to a local watch folder is denied by default for security; enable it through **Folder input base directory** on the Security options tab in Tungsten Message Connector Help |
| **Process subfolders** | Imports from subfolders; files in the watched folder root are then ignored |
| **Maximum subfolder level to poll** | Default 1, maximum 30. File paths over 260 characters are invalid and not imported (Windows limit) |
| **Include watched folder** | Includes the watched folder itself in polling |
| **Import files from subfolder as pages of a single TotalAgility document** | One document per subfolder, each file a page. Only for FILE source; requires **Use trigger** with **All files in the subfolder with the same base name**; works correctly only with single-page images. Supported MIME types: `image/tiff`, `image/x-tiff`, `image/png`, `image/bmp`, `image/x-windows-bmp`, `image/gif`, `image/jpeg`, `image/pjpeg`. A subfolder containing other files (PDF, Word) is rejected with "One or more of the pages is not of the correct format". Unselected: one document per file |
| **File mask** | Comma-separated masks; asterisk matches any characters, question mark one character |
| **Trigger file mask** | Comma-separated, for example `*.trg`. Only the existence of the trigger file counts, not its content; `file001.tif.trg` imports `file001.tif` |
| **Trigger options** | **Delete** (default) or **Rename extension** (new extension for processed triggers) |
| **Import trigger file** | Default clear (trigger content irrelevant; deleted/renamed after import) |
| **Credential storage** | Account with full control on the watched folder; by default the Message Connector service uses local system credentials. **Local** (default): **User name**/**Password**; **External**: **User name secret**/**Password secret** |
| **Test file import** | Tests connector-to-folder connection |
| **Message Connector service timeout**, **Retry on import error** | As in common topic |

XML processing (FILE adds): **Import XML as binary content** (default clear): imports the XML file as binary without parsing or mapping; clear it to map XML fields to TotalAgility fields. Other XML fields as in SMTP topic.
**Gotchas:** The poll cycle text says "mail server" for a folder. The Advanced tab shows email options (body, message header); the page also says EML/MSG files from a folder are treated as emails.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_importsetfile.html

## Cloud File import sources (overview)
Cloud file import sources receive documents from a cloud path or location. Supported targets: Microsoft Azure Files Share, Microsoft Azure Blob Storage, AWS S3 bucket, Google Cloud Storage.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_cloudfile.html

## Cloud file: Microsoft Azure Files share import source
Imports files from an Azure Files share.
**Where:** **Import settings** > **New** > Import sources add > **Type** = **Cloud file** > **Storage type** = **Microsoft Azure Files share**
Tabs: **General**, **Advanced**, **Document normalization**, **VRS processing**, **XML processing**, **Notification settings**, **Document archiving**, **Associated actions**. All tabs except General match the SMTP topic (XML tab has no **Import XML as binary content** on this page).

General tab:
| Field | Meaning / default |
|---|---|
| **Type** / **Display name** / **Active** / **Max concurrent polls** | As in common topic (Max 5, default 1) |
| **Storage type** | **Microsoft Azure Files share** |
| **Poll cycle in seconds** | Min/default 5, max 86400 |
| **File detection mode** | **File not modified since** (default 60 seconds) or **Use trigger**; only one document is passed to the job whatever the variable type |
| **Mode** | **All files in the same directory**, **All files in the subfolder with the same base name**, **Files in the same directory with the same base name** (default); same semantics as FILE source |
| **Delete folder tree after importing files** | On by default. Not supported for AWS S3 Bucket (flat structure) |
| **Watched folder URL** | Path of the folder to import from |
| **Process subfolders** | Root files then ignored |
| **Maximum subfolder level to poll** | Default 1, max 30; paths over 260 characters are not imported |
| **Include watched folder** | Polls the watched folder too |
| **File mask** / **Trigger file mask** | Comma-separated, asterisk and question-mark wildcards; trigger existence only counts |
| **Import files from subfolder as pages of a single TotalAgility document** | One document per subfolder, files as pages |
| **Trigger options** | **Delete** (default) / **Rename extension** |
| **Import trigger file** | Default clear |
| **Credential storage** | **Local** (default): **Storage account** + **Storage access key**. **External**: **Storage account secret** + **Storage access key secret** |
| **Use OAuth server** | Enables OAuth authentication and the **OAuth server** list |
| **OAuth server** | OAuth server to use |
| **Test cloud file import** | Tests connector-to-folder connection |
| **Message Connector service timeout**, **Retry on import error** | As in common topic |
**Gotchas:** Intro says it receives "emails/messages" and poll cycle says "mail server": template wording. The page does not state the format of **Watched folder URL** nor which OAuth server types work with Azure Files (Not stated in the docs).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_azurefileshare.html

## Cloud file: Microsoft Azure Blob Storage import source
Imports files from an Azure Blob container (or a folder inside it).
**Where:** **Import settings** > **New** > Import sources add > **Type** = **Cloud file** > **Storage type** = **Microsoft Azure Blob Storage**
Same tabs and fields as the Azure Files share topic (General incl. **Use OAuth server**/**OAuth server**, local **Storage account**/**Storage access key** or external secrets, **Test cloud file import**; other tabs as SMTP). Differences:
- **Watched folder URL**: container URL, for example `https://adlsv2account.blob.core.windows.net/adlscontainer`; to watch folder `test` inside it append the name: `https://adlsv2account.blob.core.windows.net/adlscontainer/test`.
- **Delete folder tree after importing files**: on by default; this page has no S3 caveat.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_blobstorage.html

## AWS S3 bucket import source: prerequisites
Before configuring an S3 import source, prepare AWS and (for older Message Connectors) the Message Connector.
**Where:** AWS console; Message Connector configuration tool. Entry page links "Prerequisites for AWS S3" and "Configure AWS S3 import source".

In AWS, DynamoDB table (purpose not stated):
| Field | Value | Type |
|---|---|---|
| Table name | `TungstenImportConnector` (same casing) | N/A |
| Partition key | `FolderLock` (same casing) | String |
| Sort key | leave empty | N/A |

Minimum permissions:
| Resource | Actions |
|---|---|
| Buckets in **Watched folder URL** | `ListBucket`, `GetBucketLocation` |
| Objects in those buckets | `GetObject`, `DeleteObject`, `PutObject` |
| `TungstenImportConnector` table | `GetItem`, `DeleteItem`, `PutItem` |
The sample IAM policy uses `s3:ListBucket`/`s3:GetBucketLocation` on `arn:aws:s3:::<BUCKET>`, `s3:GetObject`/`s3:PutObject`/`s3:DeleteObject` on the bucket objects, and `dynamodb:GetItem`/`dynamodb:PutItem`/`dynamodb:DeleteItem` on `arn:aws:dynamodb:<REGION>:<ACCOUNT>:table/TungstenImportConnector` (`<BUCKET>` bucket name, `<REGION>` table region, `<ACCOUNT>` account ID).

In Message Connector configuration (only once, and only if Message Connector was installed before TotalAgility 2025.1):
1. Open the Message Connector configuration tool, **View/Edit configuration**, **Advanced**.
2. **Security options** > **Folder input base directory**: add `https://*.s3.*.amazonaws.com/*`.
3. **Save**, then **Restart service**.
**Gotchas:** The sample policy has defects: Statement2's resource is hard-coded as `arn:aws:s3::: testbucket /*` (with spaces) instead of <BUCKET>/*, and Statement3's resource ARN is not quoted, so the JSON is invalid as printed. Presumed intent (from the <BUCKET> placeholder legend): arn:aws:s3:::<BUCKET>/* for objects, with the DynamoDB ARN quoted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_awss3.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_awss3prerequisites.html

## Cloud file: AWS S3 bucket import source (configuration and troubleshooting)
Imports files from an S3 bucket folder. Complete the S3 prerequisites (DynamoDB table, permissions, Message Connector base directory) first.
**Where:** **Import settings** > **New** > Import sources add > **Type** = **Cloud file** > **Storage type** = **AWS S3 Bucket**
Tabs as the Azure Files share topic (other tabs identical to SMTP). General-tab differences:
| Field | Meaning / default |
|---|---|
| **Delete folder tree after importing files** | Not supported for S3 (flat structure, no folders) |
| **Watched folder URL** | In the S3 console go to the bucket, tick the watched folder, **Copy URL**, paste it here |
| **Authentication Type** | **Access Key** (default): shows **Credential storage**, **Access key**, **Secret access key**; values are sent to Message Connector on save. **IAM Assume Role**: hides those fields; TotalAgility must run on an Amazon EC2 instance whose IAM role (through an instance profile) has the needed permissions. Message Connector itself can run anywhere (EC2 or a Windows server) |
| **Credential storage** | **Local** (default): **Access key** + **Secret access key**. **External**: **Access key ID** + **Secret access key** (as written on the page) |
| **Test cloud file import** | Tests connection |
No **Use OAuth server** field is listed for S3. Other General fields (poll cycle, file detection, trigger mode/masks/options, subfolders, max level 30, timeout, retry) are as for Azure Files.

Troubleshooting:
| Error | Cause |
|---|---|
| Access to the watched folder is denied by the configured folder input base directories. | `https://*.s3.*.amazonaws.com/*` not added under **Security options** > **Folder input base directory** in Message Connector configuration |
| The provided watched folder path does not exist. | Bucket or folder name in the URL is wrong |
| Incorrect AWS credentials provided. | Wrong access key ID |
| The requested signature does not match with the signature provided. | Wrong secret access key |
| Access denied. | Access Key: empty key ID and/or secret. IAM Assume Role: TotalAgility is not on an EC2 instance |
| Not authorized to connect to the watched folder because no identity-based policy allows connection to the S3 bucket. | `AmazonS3FullAccess` removed from the EC2 instance's IAM role |
| Unable to poll the watched folder after test connection successful. | `AmazonDynamoDBFullAccess` removed from the EC2 instance's IAM role |
| Amazon S3 watched folder is deleted automatically. | The watched folder URL ends with a forward slash, for example `https://mytestpkbucket.s3.ap-south-1.amazonaws.com/user1/`; never end the URL with a slash |
**Gotchas:** A trailing slash on the watched folder URL makes the S3 folder get deleted. The troubleshooting table names full-access managed policies while the prerequisites page lists minimal permissions; the docs do not reconcile the two. The **Max concurrent polls** row on this page omits the performance note but has the same limits.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_aws3config.html

## Cloud file: Google Cloud Storage import source
Imports files from a Google Cloud Storage bucket using an OAuth server (authorization code grant).
**Where:** **Import settings** > **New** > Import sources add > **Type** = **Cloud file** > **Storage type** = **Google Cloud Storage**
Before you begin (Google Cloud console):
- The polling user (email) needs at least **Storage Object User** permission at bucket level.
- An OAuth application exists and is published.
- OAuth server values: Authorization Code endpoint URL `https://accounts.google.com/o/oauth2/auth?access_type=offline&prompt=consent`; Token endpoint URL `https://oauth2.googleapis.com/token`; Scopes `https://www.googleapis.com/auth/devstorage.read_write`.

**General tab** (differences from Azure Files)
| Field | Meaning / default |
|---|---|
| **Watched folder URL** | In the bucket, tick the watched folder, **Copy URL**, paste it |
| **Use OAuth server** | Use an OAuth server for authorization |
| **OAuth server** | Pick the OAuth server configured with the Authorization code grant type |
| **Delete folder tree after importing files** | On by default |
No **Max concurrent polls**, **File mask** or **Credential storage** rows are listed on this page; trigger **Mode** options sit under **Use trigger** (same three, default **Files in the same directory with the same base name**). Other tabs identical to SMTP topic.
**Gotchas:** The docs list no access-key credential option for Google Cloud Storage; authentication is via the OAuth server. Whether **File mask** really is absent is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_googleoauth.html
