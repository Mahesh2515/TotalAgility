# Activities: Tungsten and microsoft

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Tungsten activity group
- RPA activity
- SignDoc activity
- TCM compose activity
- TCM Output management distribution mechanism
- TCM distribute activity
- TCM pack activity
- ControlSuite activity
- Microsoft activity group and deployment support
- SharePoint create site activity
- SharePoint create folder activity
- SharePoint add item activity (overview)
- SharePoint add item activity (configuration)
- SharePoint delete item activity
- SharePoint uploader activity
- SharePoint move item activity
- SharePoint get document activity
- Dynamics CRM activity
- Exchange server get attachments activity
- Azure blob storage import activity
- Azure blob storage export activity
- Chapter 3: Tungsten activities - RPA, SignDoc, TCM compose/distribute/pack, ControlSuite
- Chapter 3: Microsoft activities - SharePoint, Dynamics CRM, Exchange, Azure blob storage

## Tungsten activity group
Automatic activities under Type > Tungsten: RPA, SignDoc, TCM compose, TCM distribute, TCM pack, ControlSuite.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpkofax.html

## RPA activity
Invokes a robot from a project on an RPA Server, mapping variables to robot inputs and outputs; used to integrate with third-party products (websites, Excel, databases).
**Where:** **Type** list > **Tungsten** > **RPA**
| Property | Notes / default |
|---|---|
| **Use data model** | Auto-creates Data Object variables to pass data to/from the robot. Default: Clear (selected by default if added via RPA). When selected you can set **Robot description** and input/output data values. |
| **Server** | RPA server; drives **Project** list |
| **Project** | Drives **Robot** list |
| **Robot** | Robot whose parameters appear in **Configure RPA activity** dialog |
| **Input data as** | single object, all objects, first object, last object. Default: Single object |
| **Output data as** | single object or multiple objects. Default: Multiple objects |
| **Name** / **Value** | Name and process/server variable for each input/output |
| **Execute asynchronously** | Default: Clear. Adds the robot request to a queue; robot calls back to TotalAgility on completion. |
| **Queue priority** | Minimum, Low, Medium, High, Maximum. Default: Medium |
| **Queue timeout** | Seconds the robot may sit on the queue. Default: 300 Seconds |
Parameter mapping: **Configure** for **Parameters** opens the dialog; map inputs/returns to process or server variables or inline values. Mapping "Data as base64 string" adds a mime type option: at runtime the document file data for that mime type is fetched from the capture repository and passed as base64. A document variable can be mapped for processing an Excel file.
**Gotchas:** The page states you cannot delete the first node added an RPA node (wording garbled). Export/import: the RPA activity config and the RPA server reference go into the XML; on import, a same-named RPA server is used; if none exists the server shows as "Unknown" and execution fails.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitykofaxkapow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitykofaxkapow.html

## SignDoc activity
Defines a signing package (SignDoc server, documents, signers/reviewers with emails, optional package name) to get documents digitally signed. SignDoc emails each signer a link; SignDoc notifies TotalAgility when the ceremony completes, which completes the activity. Supported in process, case and case fragment; not supported in a business rule.
**Where:** **Type** list > **Tungsten** > **SignDoc**
SignDoc server prerequisite (log on as Administrator): **Settings** > **Plugins** > **Configuration**; set `plugin.cfg.KTAStateChangeNotification.ktaurl` (`http://<TotalAgility server>/TotalAgility`) and `plugin.cfg.KTAStateChangeNotification.sesionid` (System Session ID).
| Setting | Notes / default |
|---|---|
| **Server** | SignDoc server |
| **Package name** | Variable or static. Default: Documents to be signed. If not specified at runtime, defaults to jobID + EPC + NodeID + State Var. Max 128 characters. Shown in emails and SignDoc UI. |
| **Template type** = **SignDoc** (default) | Pick a SignDoc **Template**; per recipient set **Email address** (string variable or static) and optional **Display name** (else template's generic name). Per document optionally set **Input document** (else the template's document is signed). |
| **Template type** = **Generated document** | Uses Microsoft Word document templates from the store. **Signing order**: **Parallel** (default, all at once) or **Series** (next signer after previous signs). **Input document**; per signer **Mandatory**, **Email address**, **Display name**; **Signing methods**: **Click to sign**, **Photo**, **Handwritten**, **Sign with image**. |
| **Email subject** / **Email body** | String variable (right-click in rule editor) or inline; defaults to SignDoc's default text |
| Return: **Package ID** | String variable, filled when activity becomes pending |
| Return: **Signed PDF** | Document variable referencing final PDF of all signed documents |
| Return: **Package state** | String variable, set when package completes or is canceled |
**Gotchas:** A job note is added with the package ID on creation and as each user signs. Package creation failure (e.g. communication failure): note added and job suspended. Terminating the job leaves the document in the SignDoc package. Restarting the activity deletes the existing package; everyone must sign/review again. Signed PDF includes audit trail details. All users in the administrator account can access the SignDoc details/settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitykofaxsigndoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitykofaxsigndoc.html

## TCM compose activity
Generates communication documents from Tungsten Communications Manager (TCM) templates (single document template or document pack) and optionally distributes them (print, email, portal, SignDoc, archive, output management).
**Where:** **Type** list > **Tungsten** > **TCM compose**
| Setting | Notes / default |
|---|---|
| **Data backbone** | Variable holding the data used to generate documents. Template version depends on the TCM instance setting tied to the backbone. |
| **Tracking ID** | Static alphanumeric or variable; appears in TCM server logs on error (use Job ID or case reference for correlation) |
| **Type** | **Document template** (default) or **Document pack template** |
| Output type (per template) | **Word**, **PDF**, **Secure PDF**, **PDF-A**, **Secure PDF-A**. Default: PDF |
| Import slots (pack only) | Map a document variable, a string variable with a document path, or inline path; with a document variable you can choose a **File type**. Missing doc for a mandatory slot = error. |
| **Store pack** | Default: the returned pack (ZIP) is stored in the TotalAgility database. Cleared/unavailable for Output management. |
| **Pack ID** | String variable holding the TCM pack ID; only when **Store pack** is selected |
| **Distribute** | Sends the pack to TCM for distribution. Not supported for the cloud deployment of TCM. |
| **Distribute mechanism** | **Archive**, **Email**, **Portal** (recipient gets URL and logs on to a secure portal), **Print**, **SignDoc** (select SignDoc server, Package ID, Signed PDF, Package state; activity completes only after signing ceremony; signers come from template + backbone data), **Output management** |
| **Configuration** | Organizational metadata key/value pairs (**Key** free text, **Value** static or variable) |
**Gotchas:** Changing the document pack template clears the document template list; you cannot delete templates from a pack. For SignDoc distribution the returned pack does not contain the signed documents; they are in the document variable mapped to signedPDF. TCM distribution scripts are shared across projects and cannot see backbone data; pass data only via metadata key/value pairs. Delete unneeded packs by calling the `DeleteAsset` API with the Pack ID (e.g. at process end) or with a retention policy. TCM Rules engine (needed for Output management) is in TCM 5.1.1; that version is recommended.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitykofaxccmcomp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitykofaxccmcomp.html

## TCM Output management distribution mechanism
Distributes each document pack by centralized rules in the TCM Rules engine (legal, policy, customer preference); the Batch Output Management engine picks the channel and the channel drives the output type. Available in TCM compose (with **Distribute**) and TCM distribute.
| Setting | Limit |
|---|---|
| **Request reference** | Static or variable, max 100 characters |
| **Correspondence reference** | Static or variable, max 100 characters |
| **Brand** | Optional, max 250 characters; used by communication rules for styling (e.g. HTML generated from a non-HTML source) |
| Recipients (**Contact items** dialog) | At least one. **Type** must be unique per recipient and match the recipient type in the TCM Rules engine. Each contact item **Name** max 50 characters, only `0-9`, `a-z`, `A-Z`, `_`, `-`, and must match the TCM Rules engine; **Value** static or variable. |
| **Sender** | Optional; only one sender; **Name** same 50-character/charset rule |
**Gotchas:** Only for the **Document pack template** type. Output type cannot be specified and the pack cannot be stored in the TotalAgility database.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitykofaxccmcomp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitykofaxccmoutputdistribution.html

## TCM distribute activity
Distributes a pack created earlier in TCM (and stored in TotalAgility) through print, email, portal, SignDoc, archive or output management, at a later point than composition.
**Where:** **Type** list > **Tungsten** > **TCM distribute**
| Setting | Notes / default |
|---|---|
| TCM instance | Error if unsuitable (cloud TCM) |
| **Pack ID** | String process/server variable; ID of a pack previously created in TCM and stored in TotalAgility |
| **Tracking ID** | Variable or static alphanumeric (logged in TCM on error) |
| **Distribute mechanism** | **Archive**, **Email** (Default), **Output management**, **Portal**, **Print**, **SignDoc** (**Server**, **Package ID**, **Signed PDF**, **Package state**) |
| Organizational metadata | Key/value pairs, available to the TCM distribution script |
**Gotchas:** Distribution not supported for the cloud deployment of TCM. For SignDoc, signer details are not configured here; signature lines are defined in the TCM template from backbone fields. The pack does not contain signed documents. If configured on the Integration Server, it uses the TCM server configured on the Integration Server.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitykofaxccmdistribute.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitykofaxccmdistribute.html

## TCM pack activity
Extracts documents from a TCM pack (returned by TCM compose), optionally starting a job per template or placing documents in a folder.
**Where:** **Type** list > **Tungsten** > **TCM pack**
| Setting | Notes |
|---|---|
| **TCM instance** | Existing TCM server; fills **Project** list |
| **Pack ID** | String variable with the pack ID from TCM compose |
| **Project** | TCM project |
| **Type** | **Document pack template** (Default) or **Document template** |
| Per template: **Process** | A job is created on this process for each mapped template. Process must have exactly two initialization variables in order: 1) String = parent job ID, 2) Document = the template's document. For a pack, map a process for at least one template. |
| Per template: **Folder** | Optional String or Folder variable; extracted document is added there, otherwise to its own folder. If both process and folder are set, the document goes to the folder and the document variable holds it. |
**Gotchas:** If the chosen template does not match the one used to create the pack, extraction may give unexpected results.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitykofaxccmpck.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitykofaxccmpck.html

## ControlSuite activity
Sends documents and metadata to a ControlSuite server and starts a new ControlSuite workflow.
**Where:** **Type** list > **Tungsten** > **ControlSuite**
| Setting | Notes |
|---|---|
| **ControlSuite server** | Server set up in Integration |
| **Input document/folder** | Folder = iterates and submits each document |
| **Specify file type** / **Source file type** | e.g. BMP, PDF, TIFF, PNG. **None**: sends generated PDF if present, else imported multipage format (PDF/doc), else scanned pages. Mismatched type = document rejected. |
| **Submit rejected documents only** | Resubmits only documents rejected with reason "Unable to submit to ControlSuite"; other rejections are skipped |
**Gotchas:** Failed submissions in a folder mark documents rejected and the folder as containing rejected documents from an automated activity. If ControlSuite is unreachable at activity start, the job is suspended.
Example pattern: Start > ControlSuite (folder) > Decision using system property **Has rejections** > (true) second ControlSuite with **Submit rejected documents only** > End.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitykofaxcontrolsuite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitykofaxcontrolsuite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_examplecontrolsuite.html

## Microsoft activity group and deployment support
Automatic activities under **Type** > **Microsoft**: SharePoint create site, SharePoint create folder, SharePoint add item, SharePoint delete item, SharePoint uploader, SharePoint move item, SharePoint get document, Dynamics CRM, Exchange server get attachments, Azure blob storage import, Azure blob storage export.
**Gotchas:** Dynamics CRM and Exchange server get attachments are not supported in On-premise multi-tenant and Azure environments. Only SharePoint add item and SharePoint uploader are supported directly in Azure or On-premise multi-tenant; other SharePoint activities there need a locally installed Integration server.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpms.html

## SharePoint create site activity
Creates a site under a SharePoint integration site, using default SharePoint templates or TotalAgility custom templates (team calendar, contacts list, document folders, job list, work queue, announcements for a document-centric Case site). With the Tungsten case template in a Case map, the shared calendar and address book are reachable from TotalAgility. Parent site permissions are inherited.
**Where:** **Type** list > **Microsoft** > **SharePoint create site**
| Property | Notes |
|---|---|
| **SharePoint site** | Location for the new site |
| **Site name**, **Title**, **Description** | Variable or static |
| **Templates** | Default or custom |
| **Parent site navigation** | Selected = show parent navigation tabs |
| **Use site if already exists** | Selected = reuse same-named site and complete the job; clear + existing name = job fails |
| **Site ID** | Result variable with the new site ID |
**Gotchas:** Insufficient privileges or wrong parameters: job suspended, details in event log.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityshpcreatesite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityshpcreatesite.html

## SharePoint create folder activity
Creates a folder in a SharePoint integration site; location and name static or from variables; folder ID returned to a variable.
**Where:** **Type** list > **Microsoft** > **SharePoint create folder**
| Property | Notes |
|---|---|
| **SharePoint site** | Target site |
| **Relative path** | Variable or static |
| **Folder name** | Variable or static |
| **Use folder if already exists** | Selected = keep existing folder, job completes; clear + existing name = job fails |
| **Folder ID** | Result variable |
**Gotchas:** Insufficient privileges, wrong parameters, or mismatch between location and the TotalAgility Web service: folder not created, job suspended, details in event log.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityshpcreatefolder.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityshpcreatefolder.html

## SharePoint add item activity (overview)
Adds a document to a SharePoint library, its sub-folders, or the root of a list (communication, tracking, custom lists); local or online sites. Can check in a checked-out document and declare a record (adds it to the record center). Item ID returned to a variable.
| SharePoint add item | SharePoint uploader |
|---|---|
| Root of a list, any library, library sub-folders | Document library only |
| Supports item metadata | No item metadata |
**Gotchas:** Check-in, declare-as-record and overwrite are only available for a local SharePoint site, not SharePoint online (as stated on this concept page). The configuration page contradicts this for **Declare as record**: it describes Online declaring via Record Center or a **Retention label** (see Gaps); verify on your SharePoint Online site before relying on either.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityshpadditem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityshpadditem.html

## SharePoint add item activity (configuration)
**Where:** **Type** list > **Microsoft** > **SharePoint add item**
| Property | Notes |
|---|---|
| **SharePoint site** | SharePoint server location and TotalAgility Web service URL |
| **Select target** | **Libraries**, **Communications**, **Tracking**, **Custom Lists** (expand to pick location) |
| **Relative path** | Sub-folder of the chosen library for upload/check-in; variable or static |
| **Source document** | Document variable or static value. With a document variable, **Specify file type** + **Source file type** (e.g. BMP, CSV, TIFF); otherwise the original file type in the repository is used. |
| **Check in** | Only if the document was previously checked out on your computer |
| **Declare as record** | Default: not declared. On-premise: uploads to the SharePoint Record Center. Online: Record Center or a retention label. |
| **Retention label** | Only with SharePoint Online integration; lists labels configured on the site. No label = record in Record Center. |
| **Overwrite** | Local site only. With SharePoint versioning a new version is added. Not selected + same name exists = job suspended. |
| **Metadata** | **Configure** opens **Metadata** dialog; map in **Mapping** column. Column types: **Lookup**, **MultiLookup**, **Choice**, **ChoiceMulti**, **TaxonomyFieldType**, **TaxonomyFieldTypeMulti** (multi types: checkboxes, a variable, or a single static value). All mandatory fields must be mapped. |
| **Document ID** | Result variable with the SharePoint document ID |
**Gotchas:** Insufficient privileges, wrong values, or location vs TotalAgility Web service mismatch: item not added, job suspended, details in event log.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityshpadditem.html

## SharePoint delete item activity
Deletes an item or folder from a library, library sub-folder or list root (communications, tracking, custom lists). If several items share the name, all matching items are deleted. Survey and Discussion Board items cannot be deleted. Usable in process, case, case fragment or business rule.
**Where:** **Type** list > **Microsoft** > **SharePoint delete item**
| Property | Notes |
|---|---|
| **SharePoint site** | Server location and TotalAgility Web service URL |
| **Select target** | e.g. an item under Shared Documents |
| **Delete** | Item or folder. Default: Item |
| Name, Relative path, Unique identifier | Name and path: variable or static; unique identifier: process/server variable only. Library targets need name, relative path and unique identifier; other targets need name and unique identifier. |
**Gotchas:** Deleting by name removes every same-named match.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityshpdeleteitem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityshpdeleteitem.html

## SharePoint uploader activity
Uploads a document to a SharePoint document library (local or online), optionally with a content type. No item metadata (use SharePoint add item for metadata or list targets).
**Where:** **Type** list > **Microsoft** > **SharePoint uploader**
| Property | Notes |
|---|---|
| **SharePoint site** | Server and TotalAgility Web Service URL |
| **Source document** | Variable or static. Document variable: **Specify file type** (Default: Clear) + **Source file type** |
| **Target document URL** | Format `<relativepath>/<documentname to be uploaded>`, relative path includes the library and folders. Example: file at `http://SharepointSitelocation/Shared Documents/filename.ext` gives `Shared Documents/filename.ext`. |
| **Content type** | Must match a content type defined on the library; otherwise ignored and the library default is used |
| **Declare as record** / **Retention label** | Same behavior as SharePoint add item (retention label only for SharePoint Online) |
| **Document ID** | Result: unique SharePoint ID of the uploaded document |
**Gotchas:** Privilege, parameter or Web service mismatch: not uploaded, job suspended, event log. Supported directly in Azure and on-premise multi-tenant.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityshpuploader.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityshpuploader.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpms.html

## SharePoint move item activity
Moves an item between locations on the same SharePoint site; can update metadata and declare as record.
**Where:** **Type** list > **Microsoft** > **SharePoint move item**
| Property | Notes |
|---|---|
| **SharePoint site** | Server and Web Service URL |
| Source: **Select source**, **Document name**, **Relative path**, **Unique identifier** | Variable or static. Unique identifier wins if name and path are also given; with only name and path, the name takes precedence. |
| Target: **Select target**, **Relative path** | New location / library sub-folder |
| **Check in** | Checks the document in |
| **Declare as record** | Moves to Record Center; local SharePoint site only |
| **Overwrite** | Overwrites same name at target; with versioning, creates a new version |
| **Metadata** | **Configure** > map in **Mapping** column |
**Gotchas:** Privilege/parameter/Web service mismatch: not moved, job suspended, event log.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityshpmoveitem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityshpmoveitem.html

## SharePoint get document activity
Copies or checks out a document from a SharePoint site to a local location.
**Where:** **Type** list > **Microsoft** > **SharePoint get document**
| Property | Notes |
|---|---|
| **SharePoint site**, **Select target** | Source site and library |
| **Relative path**, **Document name**, **Unique identifier** | Variable or static; give title and location, only the unique identifier, or all three |
| **Download location** | Local path, variable or static |
| **Check out** | Default: Clear (download a copy only) |
**Gotchas:** Privilege/parameter/Web service mismatch: job suspended, event log. Not directly supported in Azure/on-premise multi-tenant (needs local Integration server, see Microsoft group).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityshpgetdoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityshpgetdocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpms.html

## Dynamics CRM activity
Create, retrieve, update or delete an entity instance in a Microsoft Dynamics CRM business unit. Lookups take valid GUIDs; picklists take numeric values (retrieve returns the label, e.g. create with `Name,1` retrieves `Jack,Irish`). A Dynamic Complex variable can read/write Party list fields.
**Where:** **Type** list > **Microsoft** > **Dynamics CRM**
| Setting | Notes |
|---|---|
| **Dynamics CRM** | CRM system; fills **Entity** list |
| **Action** | **Create** (default), **Retrieve**, **Update**, **Delete** |
| **Entity** | e.g. Account |
| **Instance ID** | Create: variable receiving the new CRM ID. Retrieve/Update/Delete: inline ID or process/server variable holding it. |
| Attributes | **Configure** opens **Attributes** dialog; map static values or variables (Create/Update set values; Retrieve writes values into mapped variables) |
**Gotchas:** Only for TotalAgility on-premise; not available in on-premise multi-tenant or Azure. Tip from docs to find an instance ID: open the entity on the CRM website and press Ctrl+N; the ID shows in the address bar.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydynamicscrm.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dyncrmcreatentity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dyncrmdeletentity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dyncrmretrieventity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dyncrmupdatentity.html

## Exchange server get attachments activity
Retrieves all attachments of an email on a Microsoft Exchange server and routes them to a destination. Usable in process, case, case fragment or business rule.
**Where:** **Type** list > **Microsoft** > **Exchange server get attachments**
| Property | Notes |
|---|---|
| **Site name** | Exchange server site |
| **Email item ID** | Variable or static. Populate it by configuring the **Create new job**, **Create new case** or **Create job in case** TotalAgility action on the **New Mail** event (Exchange events). |
| **Target location** | On-premise: String or Folder variable. On-premise multi-tenant and Azure: Folder variable only. Folder is created if missing; documents added to it. |
| **Output path** | Optional Complex or Dynamic complex variable with attachment locations (document IDs when target is a Folder) |
**Gotchas:** The Microsoft group page says this activity is not supported in On-premise multi-tenant and Azure environments, yet this page describes Folder-only target behaviour for those environments (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityexchangeserverget.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityexchangeserverget.html

## Azure blob storage import activity
Imports blobs from an Azure storage container into a TotalAgility folder, optionally filtered by blob index tags. Usable in process, case, case fragment, business rule or custom service.
**Where:** **Type** list > **Microsoft** > **Azure blob storage import**
| Property | Notes / default |
|---|---|
| **Azure storage** | Azure Storage connection configured in Integration. On import to another system the integration name must match, otherwise shown as Unknown. |
| **Container name** | Variable or static. Empty = search all containers in the account. |
| **Index tags** | **Key**, **Operator** (`=`, `>`, `>=`, `<`, `<=`), **Value**. String only (simple types incl. document fields are converted to String); dates in ISO 8601 UTC. Multiple tags = logical AND, lexicographic sorting. |
| **Import success indicator** | Boolean variable |
| **Suspend job if import fails** | Default: Selected |
| **Blobs not imported** | Complex variable listing failed blob names and errors |
| **Folder** | Folder variable receiving the documents (created if missing) |
**Gotchas:** Successfully imported blobs are deleted from the container (so they are not processed again); non-matching blobs remain. On failure the indicator is false and the job suspends if the option is selected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityblobstorageimport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityblobstorageimport.html

## Azure blob storage export activity
Exports TotalAgility data (folder, document, string, data object, XML) as blobs to an Azure storage container. Usable in process, case, case fragment, business rule or custom service.
**Where:** **Type** list > **Microsoft** > **Azure blob storage export**
| Property | Notes / default |
|---|---|
| **Azure storage** | Integration name must be identical on exporting and importing systems, otherwise error |
| **Input source** | String, Data object, Document, Folder, Nullable string or XML variable. Document requires a MIME type. Folder enables **Export as** and **Field data format**. |
| **Container name** | Variable or static |
| **Export as** | **Folder** (default) or **Individual documents** |
| **Field data format** | **CSV** (default, extracted fields) or **JSON** (fields + raw OCR results) |
| **File format** | JSON only, with Export as Folder: **Merged file containing all documents** (default) or **Separate file for each document** |
| **Blob name** | Optional String variable; for folder + individual documents choose **Document ID** or **Filename** (default) |
| **If blob already exists** | **Overwrite** (default), **Rename** (appends current timestamp), **Suspend job** |
| **Metadata** | Key/value strings, static or variable |
| **Index tags** | Case-sensitive key/value; allowed chars a-z, A-Z, 0-9, space, + - . / : = _; key max 128, value max 256 characters; max 10 tags per blob; numbers/dates stored as strings |
| **Blob URL** | String variable receiving the new blob's path |
Runtime output:
| Input | Blob |
|---|---|
| Folder or Document | ZIP with `Documents` folder (image/PDF per document, named by document ID), `FieldData` folder (CSV row per document type with document ID and field/value pairs), `Content_types.xml`. Default name `Job_jobid.zip`. |
| String / Nullable string | `.txt`, default `Job_jobid.txt` |
| Data object | `.json`, default `Job_jobid.json` |
| XML | `.xml`, default `Job_jobid.xml` |
**Gotchas:** Tags and metadata go on every blob created. With individual documents, one blob per document plus one field-data blob (CSV or JSON) with the same base name and a different extension.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityblobstorageexport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityblobstorageexport.html

## Chapter 3: Tungsten activities - RPA, SignDoc, TCM compose/distribute/pack, ControlSuite
| Activity | Facts |
|---|---|
| RPA | Pick a robot from projects on the RPA Server; map variables to its inputs and outputs |
| SignDoc | Defines a signing package: SignDoc server, documents to sign/review, recipients and emails, optional name. Templates on the SignDoc server become available (or create new). SignDoc emails signers; generic signer names can be replaced by display names; SignDoc notifies TotalAgility on completion to complete the activity |
| TCM compose | Generates and distributes documents from TCM templates or document packs; extra documents allowed if the pack has Import slots. Distribution: print, email, portal, SignDoc, output management (rules in TCM Rules engine). Recommendation: TCM 5.1.1 for output management |
| TCM distribute | Distributes previously created documents via the same channels; for SignDoc, signers come from backbone fields in the TCM template, not configuration |
| TCM pack | Extracts documents from a TCM pack |
| ControlSuite | Sends documents and metadata to ControlSuite server and starts a new workflow |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Microsoft activities - SharePoint, Dynamics CRM, Exchange, Azure blob storage
Automatic activities: SharePoint create site, SharePoint create folder, SharePoint add Item, SharePoint
delete Item, SharePoint uploader, SharePoint move Item, SharePoint get document, Dynamics CRM, Exchange
server get attachments, Azure blob storage import, Azure blob storage export.
**Gotchas:** deployment limits: Dynamics CRM and Exchange server get attachments are not supported in On-premise
multi-tenant and Azure environments (Dynamics CRM is on-premise only). Only SharePoint add item and
SharePoint uploader are supported directly in Azure or On-premise multi-tenant; the other SharePoint
activities there need an Integration server installed locally.
| Activity | Facts |
|---|---|
| SharePoint create site | New site in a SharePoint integration site; default SharePoint templates or TotalAgility custom templates (team calendar, contacts, document folders, job list, work queue, announcements for a document-centric Case site). Tungsten case template in a Case map gives calendar and address book access from TotalAgility. Parent site permissions apply to the new site |
| SharePoint create folder | Location and name static or from a variable; folder identifier can be returned into a variable |
| SharePoint add item | Add to a library, library subfolders or root of a list (communication, tracking, custom lists); local and online sites; supports item metadata; can check in, declare as record (record center); item identifier returned into a variable. Check in, declare record and overwrite only on local SharePoint, not online |
| SharePoint uploader | Upload only to a document library; local and online; no item metadata; Web Service and target URL, source file path static or variable; content type can be set |
| SharePoint delete item | Deletes item or folder from library, subfolder or list root; all items with the same name are deleted; Survey and Discussion Board items cannot be deleted |
| SharePoint move item | Move within the same site; can update metadata and declare record |
| SharePoint get document | Copy or check out a document to the local computer |
| Dynamics CRM | Create, retrieve, update, delete entity instances for a CRM business unit; GUID values for lookups, numeric values for picklists (retrieve returns label, e.g. 1 -> Irish); Dynamic Complex variable for Party list fields |
| Exchange server get attachments | Retrieve all attachments of an email and route to a destination |
| Azure blob storage import / export | Import blobs from a container into a folder; export files from a folder to a container |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
