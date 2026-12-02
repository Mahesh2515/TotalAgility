# Other connectors: Integrations

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- RPA integration
- Insight integration
- SignDoc integration
- TCM (Tungsten Communications Manager) integration
- Linked servers
- OpenText Content Manager integration
- CMIS sites
- Azure Storage (Blob) connection
- Recognition providers (OCR)
- SharePoint integration site and events
- SharePoint web parts and maintenance
- Microsoft Dynamics CRM integration
- Microsoft Exchange integration
- ControlSuite integration
- Ch. 17 Integrate with other systems: RPA, Insight, SignDoc, TCM
- Ch. 17 Integrate with other systems: Linked servers
- Ch. 17 Integrate with other systems: OpenText Content Manager, CMIS, Azure Storage
- Ch. 17 Integrate with other systems: Recognition providers
- Ch. 17 Integrate with other systems: SharePoint, Dynamics CRM, Exchange, ControlSuite

## RPA integration
Connects TotalAgility to an RPA (Robotic Process Automation) server so a process or form can execute an RPA robot (automated workflow against a website, Excel document or database). RPA is installed independently, on the same or a separate machine.
**Where:** Integration > **RPA** > **New** (**New RPA configuration**)
| Setting | Meaning / default |
|---|---|
| **ID** | Identifies the RPA server; cannot be edited after save |
| **Display name** | Name shown in the list |
| **Management Console URL** | Must be whitelisted if **"Allow all"** is not enabled |
| **Authentication** (Management Console security) | **Basic (Default)** (RPA user name/password); **Basic (external)** (secret name in external storage); **OAuth** (select OAuth server) |
| **Test connection** | Validates Management Console credentials |
Maintain: select to edit (**Edit RPA configuration**), context menu **Delete**, **Associations** (business processes, case definitions, fragments, business rules, forms).
**Gotchas:** OAuth authentication with RPA is not supported when data models are used in an RPA activity.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_kapow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_kapowintegrate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_kapowmaintain.html

## Insight integration
Connects TotalAgility to Insight for reports, dashboards and business analysis.
**Where:** Integration > **Insight** > **New** (**New Insight configuration**)
| Setting | Meaning |
|---|---|
| **Server URL** | Insight server; must be whitelisted unless **"Allow all"** is enabled |
| **Authentication** | **Basic** (valid Insight user name/password) or **Basic (external)** (secret name in external storage) |
**Gotchas:** Only one Insight connection can be added. After refresh, the Insight menu appears at the bottom of the Advanced Studio main menu. On TotalAgility Azure, install Insight per tenant and use SSL.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_insight.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_insightintegrate.html

## SignDoc integration
Digital signature capture, management and verification; used from processes, rules and forms (and TCM can distribute documents for eSigning through SignDoc).
**Where:** Integration > **SignDoc** > **New** (**New SignDoc configuration**)
| Setting | Meaning |
|---|---|
| **ID** | Not editable after save |
| **Display name** | |
| **Server URL** | Whitelisting rule applies |
| **API key** | From the SignDoc User Interface > User Preferences |
| **Test connection** | Checks connectivity |
Maintain: select to edit (**Edit SignDoc configuration**), context menu **Delete**, **Associations** (business processes, case definitions, fragments, business rules, forms). Multiple TotalAgility servers may share one SignDoc server.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_signdoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_signdocintegrate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_signdocmaintain.html

## TCM (Tungsten Communications Manager) integration
Generate customer communication documents from TCM templates, on demand (process) or interactively (form); pass data from other systems; review/regenerate; distribute, including for eSigning via SignDoc.
Prerequisite: TCM server URL must be in the TotalAgility Web.config, either edited manually or by running Setup.exe from `\\TungstenTotalAgility-2026.4\TCMProxyInstallation` (see "TCM Proxy installation" in the Installation guide). Without it you cannot add an instance.
**Where:** Integration > **TCM** > **New** (**New TCM configuration**); one or more instances allowed
| Setting | Meaning / default |
|---|---|
| **ID** | Not editable after save |
| **Display name** | |
| URL | Read-only, from Web.config; whitelisting applies |
| **Port** | Read-only, from Web.config (Default: 8081) |
| **Partner ID** | Case sensitive |
| **Customer ID** | Several developers can share one to see the same projects/templates |
| **Use application authentication** | Default Clear. **Application name** (alphanumeric and underscore, max 50) and **Application key** (generated, 64 characters); invalid values make the connection fail |
| **Projects** | **Add** > choose from **Available items** > **Done**; fails if TCM is unreachable |
| **Document template version** | **Published** (Default), **Current**, **Accepted**; can be switched later |
| **Test connection** | |
Maintain: **Edit TCM configuration**, **Delete** (warning shown), **Associations** (business processes, case definitions, fragments, business rules, forms).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_ccm.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_ccmintegrate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_ccmmaintain.html

## Linked servers
Two-way link between two TotalAgility installations to move documents between them (high-speed remote scanning) and optionally send reporting data.
**Where:** **Integration** > **Linked servers** > **New** (dialog **New linked server configuration**)

| Setting | Notes |
|---|---|
| **Name** | Unique; identifies the linked server |
| Current server: **URL** | Must be the Web server URL |
| Current server: **Credential type** | **User credentials (Default)** (TotalAgility user/password), **Certificate** (upload + **Certificate password**; **View certificate** > **Get details** shows Issued to/by, validity), **User credentials (external)** (secret names in configured external storage) |
| Target server: URL | e.g. `http://<servername>/TotalAgility`; on-premise, on-premise multi-tenant or Azure |
| Target server: **Credential type** | Same three types. For user credentials types: **Validate Windows credentials on the target** (Default: Clear). Certificate: client certificate for two-way TLS requires HTTPS on both servers |
| **One-way transfer** | Default: Clear. Set = only target validated and documents go current to target; clear = both directions |
| **Send reporting data** | Default: Clear. Sends statistics/KPI data to the target (Tungsten Reporting, single reporting DB). Changing it requires restarting the Reporting Server Service |

Maintain: select the row to edit (**Edit linked server configuration**), context menu **Delete**, context menu **Associations** (lists business processes, case definitions, fragments, business rules and forms that use it).

**Gotchas:**
- On-premise multi-tenant to Azure (and vice versa) is not supported; other combinations are.
- Distributed install: URLs must point to the Web server. Multi-tenant/Azure: URLs must reference the tenant (`<tenant_name>.<WebServerFQDN>/TotalAgility` on-premise multi-tenant; `<tenant_name>.<AzureServerFQDN>` on Azure).
- After upgrading to 2026.4, existing linked server configs must be reconfigured so current and target URLs point to the Web Server.
- Target URL must be whitelisted unless the "Allow all" system setting is enabled.
- With Windows validation, the user is authenticated only when a document moves; failure suspends the job.
- Browsers may prompt for a client certificate over HTTPS: choose Cancel; TotalAgility passes the certificate itself.
- Public IP access needs Web.config changes (Installation Guide).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_linkedsrvrs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_linketaserver.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_linkedservmaintain.html

## OpenText Content Manager integration
Out-of-the-box link to one or more OpenText Content Manager (records management) systems and file plan locations; Content Manager events can trigger TotalAgility actions; a ready-made search form retrieves documents.
**Where:** **Integration** > **OpenText Content Manager** > **New** (dialog **New Content Manager site configuration**)

| Setting | Notes |
|---|---|
| **ID** | Not editable after save |
| **Display name** | e.g. London Server |
| **Web Service URL** | TotalAgility web service installed on the Content Manager server: http://TrimServer/TotalAgilityTrimCommunicatorService/TrimCommunicatorService.svc for Content Manager below 10, http://TrimServer/TotalAgilityCMCommunicatorService/CMCommunicatorService.svc for 10 and higher. Must be whitelisted unless "Allow all" is enabled |
| **Fileplan shortcut** | File plan location for folders/files, e.g. Accommodation - Domestic - General |
| **Dataset identifier** | Default 45 |

Events (**Events** add button in **Edit Content Manager site configuration** > dialog **New Content Manager event configuration**):
- **Event** (default CreateFolder): Create Folder, Add Document, Delete Document, Document CheckIn, Document CheckOut, Declare Record.
- **Record type** (default Folder).
- **Action** (default **Create new job**):

| Action | Fields |
|---|---|
| **Change state** | **Job ID**, **State** (dynamic or static) |
| **Create job in case** | **Process** (process or case map); **Case identifier** = **Case reference** or **Case ID**; map attributes to initialization variables |
| **Create new case** | Case map; **Case reference**; map attributes to initialization variables |
| **Create new job** | **Process**; map attributes to **Initialization variables** |
| **Raise event** | **Job ID**, **Event**, **Source** |

Document search form: out-of-the-box Document Search form (page title Content Manager Search); attach it to the Workspace navigation menu. Choose server, **Fileplan shortcut**, **Folder path** (folder\subfolder; or the folder's record number when names are duplicated, otherwise the smallest record number wins; empty = only documents directly in the file plan shortcut), **Search parameters** (**Title**, **Author**, **Type**, **contains**; Type and contains accept wildcards; date range), **Metadata** (**Data field** + **Value** > **Create**; **Update**, **Reset**), then **Search** and **View document**. Only documents the user may access are returned.

Maintain: select row to edit, context menu **Delete** and **Associations**.

**Gotchas:** on-premise only; not available on on-premise multi-tenant or Azure. Event page says events can be configured on the Integration Server the same way, with the action executing on Azure (contradicts on-premise only; see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_microfcm.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_microfcmlinkTA.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_microfcmevents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_microfcmchangestate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_microfcmcreatejobincase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_microfcmcreatenewcase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_microfcmcreatenewjob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_microfcmraisevent.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_microfcmdocsearch.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_microfcmaintain.html

## CMIS sites
Connect to any CMIS-compliant document management system (e.g. SharePoint, Alfresco, FileNet) through one interface. CMIS process nodes then add/upload, update properties, get copy / check out, search, cancel check out, check in documents and create folders.
**Where:** **Integration** > **CMIS** > **New** (dialog **New CMIS configuration**)

| Setting | Notes |
|---|---|
| **ID** | Not editable after save |
| **Display name** | e.g. MySite |
| Service URLs | **Repository service**, **Object service**, **Navigational service**, **Version service**, **Discovery service**; must be whitelisted unless "Allow all" is enabled |
| **Authentication types** | **Custom credentials** (internet third party; username/password or **Use external storage** secret names), **Basic** (cross-domain intranet over SSL), **NTLM (Default)** (Windows auth in intranet), **WS security** (SOAP WS-Security); all but NTLM take username/password or external-storage secrets |

Maintain: select to edit (**Edit CMIS configuration**), context menu **Delete**, **Associations**.

**Gotchas:** NTLM is not available on on-premise multi-tenant and Azure. Cross-domain CMIS needs SSL configured. The docs' descriptions of Object vs Navigational service look swapped (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_cmis.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_cmissitenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_cmismaintain.html

## Azure Storage (Blob) connection
Connection to an Azure Blob Storage account so the Azure blob storage import and export activities can pull documents in and push them back. Alternative to the Import and Export Connectors. Multiple connections allowed.
**Where:** **Integration** > **Azure Storage** > **New** (dialog **New Azure Storage configuration**)

| Setting | Notes |
|---|---|
| **ID** | Not editable after save |
| **Display name** | e.g. MyStorage |
| **Authorization type** = **Account access key** (default) | **Storage account name**; **Authentication** **Local** (**Account access key**, primary or secondary) or **External** (**Account access key secret**, retrieved from external storage/key vault) |
| **Authorization type** = **Microsoft Entra authorization token** | **Storage account name**; **OAuth server** (an Integration > OAuth server that returns the access token) |
| **Authorization type** = **Shared access signature** | **Authentication** **Local** (**Blob service SAS URL**) or **External** (**Blob service SAS URL secret**) |

Then **Test connection** (success message: The Azure Storage configuration is successfully connected) and **Save**.

**Gotchas:** SAS URL must allow services Blob, resource types Container and Object, permissions Read, Write, Delete and List. Access keys give full control over the account; protect them (key vault supported). Maintain via row select / context menu **Delete** / **Associations**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_azurestorage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_azurestorageconfigureconnection.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_azurestoragemaintain.html

## Recognition providers (OCR)
External or alternative OCR engines that capture can use. Two read-only providers ship out of the box: **Tungsten** and **Tungsten with Layout**. You can add Azure AI Document Intelligence Service or Tungsten Clarity providers.
**Where:** **Integration** > **Recognition providers** > **New** (dialog **New recognition provider configuration**)

| Type | Settings |
|---|---|
| **Azure AI Document Intelligence Service** | **ID** / **Display name** (default to the provider ID; ID not editable after save); **Endpoint**; **Authentication** = **API key** or **OAuth** (pick an **OAuth server**); **Model** = **OCR only** (best text output) or **OCR and layout** (adds structure, built on the read model) |
| **Tungsten Clarity** | **ID** / **Display name**; **Endpoint** of the Clarity OCR engine. Purpose: better visual quality/precision of extracted text |

Maintain: select row to edit, context menu **Delete** (Associations not mentioned on the page).

**Gotchas:** On-premise use of Azure AI Document Intelligence needs a dedicated Azure account and the Microsoft Docker container `mcr.microsoft.com/azure-cognitive-services/form-recognizer/read-3.1`; the container supplies the key, so enter the endpoint and any text as the API key (field cannot be empty). The maintain page calls the edit dialog **Edit CRM system configuration** (likely a doc copy error).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_recognitionproviders.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_recognitionprovider.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_configureusingtungstenclarity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_recognitionprovidermaintain.html

## SharePoint integration site and events
Act on SharePoint from processes (all SharePoint nodes) and start TotalAgility actions on SharePoint events (e.g. start a job when a document is uploaded to a library). Works on-premise and online.
**Where:** **Integration** > **SharePoint** > **New** (dialog **New SharePoint site configuration**)

Access rights on the integration (take effect at next login): **Full Control** (add/modify/delete sites and events, manage permissions), **Read/Write** (no permission management), **Read only**, **No Access**.

| Setting | Notes |
|---|---|
| **ID** | Not editable after save |
| **Display name** | e.g. MySite |
| **Location** | Must equal the URL used outside TotalAgility, e.g. `http://spserver01/Site1`. No trailing "/" or page names, or event actions will not fire |
| **Type** = **Online** | Select an OAuth server; token fetched at runtime. **Authentication** fixed to OAuth (read-only); Basic is legacy for SharePoint Online |
| **Type** = **On-Premise** (default) | **Authentication**: **Basic (Default)** (SharePoint user/password), **Windows** (system account), **Basic (external)** (secret names) |

Events (**Edit SharePoint site configuration**):
1. Enter **Receiver service URL** and save first (events can be configured only after it is saved). Example `http://<TotalAgility server name>/Services/Core/Integration/SharepointReceiverService.svc`; must be reachable from the SharePoint server.
2. **Events** add > **New SharePoint event configuration**: **Select source** (list/library, e.g. Shared Documents), **Event**, **Action**.

| Action | Fields |
|---|---|
| **Create new job** | **Process** (process map or case); map metadata to **Initialization variables** |
| **Create job in case** | **Process** (process or case fragment); **Case identifier** = **Case ref** or **Case ID**; map metadata |
| **Create new case** | **Case** (case map or inline value); **Case reference**; map metadata |
| **Change state** | **Job ID**, **State** |
| **Raise event** | **Job ID**, **Event**, **Source** |

SharePoint events: ItemAdded, ItemUpdated, ItemDeleted, ItemCheckedIn, ItemCheckedOut, ItemUnCheckedOut. Sources can be document, forms, wiki, picture libraries, contacts, discussion board, announcements, agenda, links, calendar, tasks, issue tracking, survey, custom list.

Jobs created per user action (on-premise, custom columns): add item = 1 job (ItemAdded); upload = 2 (ItemAdded + ItemUpdated); check in = 3 (ItemCheckedIn + two ItemUpdated). ItemUpdated appears to fire twice on upload with auto check-in.

**Gotchas:**
- SharePoint Online supports only ItemAdded, ItemUpdated, ItemDeleted; add fires only ItemAdded; check-in/out/discard fires a single ItemUpdated; ItemDeleted does not populate Created By and Server Relative URL.
- Insufficient privileges, wrong parameter values or location/web service mismatch: item not configured, job suspends at runtime; details in the Event Log.
- Events can be configured on the Integration Server as on-premise; when raised there, the action runs on Azure.
- Several SharePoint action pages tell you to save in the **Edit Exchange site configuration** dialog (copy error).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_sharepoint.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointsite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_sharepointevents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointchangestate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointjobincase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointcreatenewcase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointcnj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointraiseevent.html

## SharePoint web parts and maintenance
TotalAgility web parts deployable on a SharePoint site once connected; they pick up the SharePoint theme. Web parts: Login, Create new job, Work queue, Job list, Job note, Job properties, Complete activity. Logging into SharePoint logs the user into TotalAgility too; the user needs access to both.
- Work queue columns: web part menu > **Modify Shared Web Part** > on the **Work Queue Tool Part** choose columns (default all); work type columns from **Work Queue Definition Name** show automatically; **Apply**, **OK**.
- Case jobs by reference: **Modify Shared Web Part** > enter **Case reference ID** (e.g. TotalAgility1) > **Apply** > **OK**; work queue / job list web parts then show matching case jobs.
- Maintain site: select to edit (**Edit SharePoint site configuration**), context menu **Delete**, **Associations** (business processes, case definitions, fragments, business rules, forms).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_sharepointwebparts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointwqwebpart.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointviewcasejobs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_sharepointmaintain.html

## Microsoft Dynamics CRM integration
Out-of-the-box link to Microsoft Dynamics CRM business units; respond to CRM entity events with TotalAgility actions.
**Where:** **Integration** > **Dynamics CRM** > **New** (dialog **New CRM system configuration**)

| Setting | Notes |
|---|---|
| **ID** | Not editable after save |
| **Display name** | e.g. Sales |
| **Type** = **Online** | **CRM Location**; **Authentication** **OAuth (Default)** (username, password, client ID) or **OAuth (external)** (secret names + client ID). Events are not supported for Online |
| **Type** = **On-Premise**, **Use discovery service** | **Discovery service URL** (full `http://<server name>/XRMServices/2011/Discovery.svc` or just server); **Authentication** **Basic (Default)** (username, password, domain) or **Basic (external)**; pick from **Organization** list |
| **Type** = **On-Premise**, **Enter manually** | **Server Name/IP**, **Port**, **Is secure** (https), **Organization** (copied from CRM server), same Authentication options |

Overview page also lists CRM version (Pre 2011 for CRM 3 and 4, Post 2011 for version 5); this setting does not appear in the procedure.

Events (**Edit CRM system configuration** > **Events** add > **New CRM event configuration**): **Entities**, **Event** (Create, Update, Delete), **Action** (default **Create new job**): **Change state** (**Job ID**, **State**), **Create job in case** (**Process**, **Case identifier** **Case reference**/**Case ID**), **Create new case** (**Case**, **Case reference**), **Create new job** (**Process**), **Raise event** (**Job ID**, **Event**, **Source**). Map metadata to initialization variables. Extra TotalAgility attributes for mapping: Entity Logical Name and Instance ID on Create; only Entity Logical Name on Update.

Maintain: select to edit, context menu **Delete**, **Associations**.

**Gotchas:** on-premise only (not on-premise multi-tenant or Azure); events can be configured on the Integration Server with actions executing on Azure. Discovery URL / server must be whitelisted unless "Allow all" is enabled.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_dyncrm.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dyncrmlinkta.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dyncrmtaactions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dyncrmchangestate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dyncrmcreatejobincase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dyncrmcreatenewcase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dyncrmcnj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dyncrmraiseevent.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dyncrmaintain.html

## Microsoft Exchange integration
Link a mail server so users can take/complete jobs from the inbox, and start TotalAgility actions on mail events (e.g. new job when an email arrives).
**Where:** **Integration** > **Exchange** > **New** (dialog **New Exchange site configuration**)

| Setting | Notes |
|---|---|
| **ID** | Not editable after save |
| **Display name** | e.g. London Exchange Site |
| **Exchange web service URL** | e.g. `http://<Exchange Server IP Address/Folder Name/exchange.asmx>`; this and the Subscription URL must be whitelisted unless "Allow all" is enabled |
| **Type** | **On-Premise** (default; Authentication read-only Basic) or **Online** (Authentication read-only OAuth; select the OAuth server, which needs EWS API scope permissions) |
| **Email regular expression** | Optional, e.g. (?<=\[)[a-fA-F0-9]{32}(?=\]) (example from the docs); an event fires only when the mail subject matches |
| **Mailbox** > **Credential storage** | **Local (Default)** (username, password, domain) or **External** (secret names) |

Events (**Edit Exchange site configuration** > **Events** add > **New Exchange event configuration**): **Folder** (default Inbox), **Event** (default NewMail; the only event documented), **Action** (default **Create new job**): **Change state** (**Job ID**, **State**), **Create job in case** (**Process** = process map or case fragment; **Case identifier** **Case reference** / **Case ID**), **Create new case** (**Case**, **Case reference**), **Create new job** (**Process**), **Raise event** (**Job ID**, **Event**, **Source**). Map metadata to initialization variables.

Maintain: select to edit, context menu **Delete**, **Associations**.

**Gotchas:** on-premise only (not on-premise multi-tenant or Azure), though events can be configured on the Integration Server with actions running on Azure. Notification processing only starts for emails received after the "Process MS Exchange Events" system task has run. Several pages describe outcomes as "when a folder is created in the Exchange system" although the event is NewMail (copy errors).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_exchange.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_exchangelinkTA.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_exchangevents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_exchangechangestate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_exchangecreatejobincase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_exchangecreatenewcase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_exchangecnj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_exchangeraiseevent.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_exchangemaintain.html

## ControlSuite integration
Send document images and metadata from the ControlSuite activity to a ControlSuite server (reach its DMS, fax, line-of-business connectors and print queue for MFP pickup).
**Where:** **Integration** > **ControlSuite** > **New** (dialog **New ControlSuite configuration**)

| Setting | Notes |
|---|---|
| **ID** | Server identifier |
| **Display name** | Unique |
| **Host name**, **Port** | Host must be whitelisted unless "Allow all" is enabled |
| **Connection mode** | **Anonymous** or **Windows authentication** (Default: Windows authentication) |

**Test connection**, then **Save**. Multiple integrations allowed. Maintain: select to edit (**Edit ControlSuite configuration**), context menu **Delete** (confirm **Yes**), **Associations**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_controlsuite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_controlsuitenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_controlsuitemaintain.html

## Ch. 17 Integrate with other systems: RPA, Insight, SignDoc, TCM
- RPA: run an RPA robot (automated workflow over a website, Excel document, database) from a process or a form; integrates applications not built to connect.
- Insight: reports, dashboards and business analysis on demand. For TotalAgility Azure, install Insight for each tenant and use SSL (see the Tungsten Analytics for TotalAgility Administrator's Guide).
- SignDoc: digital capture, management and verification of signatures.
- TCM (Tungsten Communications Manager): use TCM templates and invoke document creation from TotalAgility, on demand (process) or interactively (form); pass data from other systems to TCM; review or regenerate before distribution; distribute during composition or later; distribute for eSigning via SignDoc.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 17 Integrate with other systems: Linked servers
Two-way link between two TotalAgility installations to move documents for high-speed remote scanning. Combinations of on-premise, on-premise multi-tenant and Azure are allowed, except on-premise multi-tenant to Azure and the reverse.
**Gotchas:** in a distributed environment (separate Application and Web server) the current and/or Target URLs must reference the Web server; in multi-tenant and Azure they must reference the tenant. License proxy installation is in the Installation Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 17 Integrate with other systems: OpenText Content Manager, CMIS, Azure Storage
- OpenText Content Manager: records and document lifecycle; connect to one or more Content Manager systems and file plan locations. Only for TotalAgility on-premise; not for on-premise multi-tenant and Azure.
- CMIS: integrate with any CMIS-compliant document management product (for example SharePoint). CMIS nodes: add (upload) a document, update document properties, get a copy / check out, search, cancel check out, check in, create a folder. For a CMIS-compliant site across domains you must configure SSL.
- Azure Storage: configure access to an Azure Blob Storage account and test the connection; import documents from Blob Storage, process, export back. Alternative to the Import and Export Connectors. Activities: **Azure blob storage export activity**, **Azure blob storage import activity**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 17 Integrate with other systems: Recognition providers
Cloud OCR recognition providers such as the Azure AI Document Intelligence service (printed and handwritten text). The guide names Google Cloud Vision, Microsoft Azure Computer Vision and Amazon Textract as notable cloud OCR providers in general (it does not say these are all supported). A **Tungsten Clarity** recognition profile is available for visual quality of extracted text. Two read-only providers are built in: **Tungsten** and **Tungsten with Layout**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 17 Integrate with other systems: SharePoint, Dynamics CRM, Exchange, ControlSuite
- SharePoint: act on SharePoint from TotalAgility (upload to a document library) and respond to SharePoint events (start a job on upload). Users need the necessary access permissions; 'Read' only sees sites and events.
- Dynamics CRM: create, retrieve and update business unit entities; respond to Dynamics CRM events.
- Exchange: link the mail server; take and complete jobs from the inbox; trigger actions on mail events (create a job when an email arrives). Only for TotalAgility on-premise; not for on-premise multi-tenant and Azure.
- ControlSuite: ControlSuite activity sends document images and metadata to the ControlSuite server (connectors to DMS, fax, line-of-business apps; print queue for MFPs with the ControlSuite MFP client).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
