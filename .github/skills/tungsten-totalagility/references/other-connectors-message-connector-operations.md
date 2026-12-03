# Other connectors: Message connector operations

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Chapter 5: Import MSG and EML files from folder
- Chapter 5: Import XFA files (Adobe Experience Manager)
- Chapter 5: Archive documents (Message Connector import archiving)
- Chapter 5: Configure SSL connection and SMTP source IP filters (Message Connector)
- Chapter 5: Access other user's mailbox and Permissions for OAuth
- Chapter 5: Registry settings to enable TLS v1.1 and TLS v1.2 support for EWS
- Chapter 5: Windows Failover Clustering (Message Connector)
- Chapter 5: Network Load Balancing (Message Connector SMTP)
- Chapter 5: Fax server integrations (Biscom, RightFax COM API, RightFax Rest Web API, Tungsten Communication Server)
- Chapter 5: Operation and maintenance - Message Connector and KFXConverter logs
- Chapter 5: Message Connector status monitor and test messages
- Chapter 5: Message Connector storage, viewing messages and managing failed messages

## Chapter 5: Import MSG and EML files from folder
- MSG/EML imported from a folder are treated as received emails: subject, to, from, date come from the message; content options (convert to TIFF, add message header, import only body or attachments) apply.
- Via a controlling XML file that links emails: only the body is imported; attachments are discarded unless **Extract referenced MSG/EML files** is selected in Advanced Studio.
- Single file without **Import trigger file**, or with **File not modified since**: email metadata kept. Single file with **Import trigger file**: only disk-file metadata kept. Two or more files via trigger file: always disk-file metadata.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Import XFA files (Adobe Experience Manager)
Message Connector can import and flatten XFA-form PDFs through Adobe Experience Manager Server (minimum 6.3; Output service and its web service running). Tungsten does not ship or support AEM; customer handles Adobe licensing. Only XFA PDFs with no rights, signature or certification convert. Adobe LiveCycle can also be used if supported.
Setup: install AEM on a separate machine on the same LAN segment (fewer timeouts/retries); enter connection details on the **Adobe Experience Manager** tab of Message Connector Configuration; enable the import source setting **Flatten XFA forms to PDF documents using Adobe Experience Manager** in the Integration module.
**Gotchas:** enabling it can hurt performance because every PDF is sent to the document converter to detect XFA. AEM exceptions are logged and treated as standard document conversion errors.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Archive documents (Message Connector import archiving)
TotalAgility can archive processed import documents; configure archive folder, formats and file name prefixes separately for Successfully imported, Partially imported, and Rejected or failed (details in Advanced Studio Help).
Upgrade from 7.11.0 or higher: archive folder keeps its previous value; subfolder/prefix defaults become `{OK}\{Timestamp(YYYYMMDDhhmmss)}_{Message-ID}\`, {PARTIAL}\... and {REJECT}\... (same pattern); all formats are selected for all three sections.
**Gotchas:** this is import-message archiving, not case/job data retention; the rejected/failed archive is a place to find failed imports.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Configure SSL connection and SMTP source IP filters (Message Connector)
- Certificates: create per component (Microsoft AD Certificate Services or OpenSSL). MC needs `.pem` (private key + certificate pasted into the configuration utility); TotalAgility needs the certificate installed via MMC local account and its thumbprint in the Configuration Utility. Install certificates on all connecting machines.
- MC to TotalAgility: Message Connector Configuration > **Advanced** > **HTTP** tab, select **SSL/TLS active**; set the certificate on the **SSL/TLS certificate** tab; then **Test connection**. (The guide's step 4 here repeats the XFA flatten setting, which looks like a copy error.)
- Inbound SMTP: **Email inbound via SMTP** tab, **SSL/TLS active** = ONREQUEST or ALWAYS. Outbound SMTP: **Email outbound** tab, same values.
- POP3/IMAP import source: SSL Always or Negotiate. EWS: the URL prefix decides; use https.
- AD CS example: https binding, key archiving, exportable-key template; request with **Mark keys as exportable**, export PKCS #12, then `openssl.exe pkcs12 -in "c:\certif.pfx" -out "c:\certif.pem" -nodes`.
- Source IP filter (**Email inbound via SMTP** tab, **Source IP filter**): one line per rule, Allow or Deny + CIDR (for example `Allow 10.20.30.0/24`). First match wins; if filters exist and none match, the request is denied; default no filters = all allowed. Only SMTP is filtered, not HTTP.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Access other user's mailbox and Permissions for OAuth
- Exchange Impersonation: one user reads many mailboxes; EWS import source only; broad rights, configured per impersonator. Shared mailbox: any mail client, granular rights, configured per user.
- Minimum Microsoft Entra ID API permissions:
| Protocol | Grant type | Permissions |
|---|---|---|
| MS Graph | Resource Owner Password Credentials | User.Read, Mail.ReadWrite, Mail.ReadWrite.Shared (delegated) |
| MS Graph | Authorization Code | same as above |
| MS Graph | Client Credentials | Mail.ReadWrite (application) |
| IMAP | Authorization Code | User.Read, Mail.ReadWrite, Mail.ReadWrite.Shared, IMAP.AccessAsUser.All (delegated) |
| POP3 | Authorization Code | User.Read, Mail.ReadWrite, Mail.ReadWrite.Shared, POP.AccessAsUser.All (delegated) |
| IMAP / POP3 | Resource Owner Password Credentials | Not applicable |
| IMAP / POP3 | Client Credentials | Not supported by Microsoft Entra ID |
- Authorization Code grants: pass `offline_access` (and optionally `openid`, `profile`) in the Scopes parameter.
- MS Graph with ROPC: in Entra ID App registrations > Authentication > Advanced settings set **Default client type** to Yes, then restart the Message Connector service. Do not specify a Client secret when it is Yes; otherwise specify one.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Registry settings to enable TLS v1.1 and TLS v1.2 support for EWS
For EWS imports to talk TLS 1.1/1.2 to Exchange, install the needed .NET Framework updates and set registry keys on both the MC machine and the Exchange server, then restart. On MC: `SystemDefaultTlsVersions` = 1 under HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\.NETFramework\v2.0.50727 (and the Wow6432Node path on 64-bit), plus Schannel `TLS 1.1\Client` / `TLS 1.2\Client` with `DisabledByDefault` 0 and `Enabled` 1 (all values are dword; the Schannel keys sit under HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\SecurityProviders\Schannel\Protocols). On Exchange: the same Schannel Client and Server subkeys (`DisabledByDefault` 0, `Enabled` 1 for TLS 1.1 and TLS 1.2), then restart the computer. ".NET update is not applicable" just means a sufficient version is already present.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Windows Failover Clustering (Message Connector)
MC can run as a clustered Generic Service so another node takes over automatically. Options: whole MC on the shared disk (shared application, recommended) or only MC storage on the shared disk (shared storage). Prerequisites: configured failover cluster; MC owns a shared disk of 1 GB or more; conversion apps installed on every node in the same local path; MC service runs as the same domain user with local admin rights on all nodes. Set **Storage file** (General tab) and **Trace location** (Trace settings tab) to the shared disk.
- Shared application: run Message Connector Configuration/Monitor only on the active owner node (use remote desktop to the cluster IP).
- Shared storage: configuration changes must be made on every node; a non-default storage file is not removed on uninstall.
- Config tool cannot restart a clustered service: save, then take it offline and online in Failover Cluster Management.
- Clustered service: High Availability Wizard > Generic Service > MC or TotalAgility service > name + IP > shared disk; point TotalAgility, MC and SMTP senders at that IP; use the clustered name for SSL certificates.
- Availability: by default the service may restart twice in six hours before failover; MC failover takes 2-3 minutes, with no HTTP or SMTP connections accepted during it; afterwards TotalAgility reloads the mailbox list.
- Active/active needs multiple MC instances per machine (see Installation Guide). TotalAgility can be clustered but not active/active (one instance per computer).
- Uninstall: delete the clustered service, uninstall on each node, delete shared storage file manually.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Network Load Balancing (Message Connector SMTP)
MC's SMTP listener can sit in a Windows NLB cluster for scale and availability where senders can target only one IP. NLB alone only fails over when a node is fully down, so MC adds NLB Port Control, which disables a node's ports when its processes are unhealthy.
- Variants: simple (Windows or hardware NLB, nodes in parallel) and active/active Windows cluster (two MC instances per machine; with SMTP on one IP an external load balancer is needed).
- Restrictions: short gaps of usually 1-8 seconds remain (abrupt stop: about 5 s detection + 2-3 s redistribution; node start; MC process hang 1-3 s). SMTP clients that retry will normally succeed on retry.
- Setup: add Network Load Balancing feature, fixed IP per node, `nlbmgr`, new cluster with Default state Suspended and **Retain suspended state after computer restarts** (MC updates state at startup), Multicast unless two NICs, port rule SMTP 25 with Multiple host filtering and Affinity None, then Add Host for more nodes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Fax server integrations (Biscom, RightFax COM API, RightFax Rest Web API, Tungsten Communication Server)
All are configured as external fax server import sources in Advanced Studio plus server-side setup.
- Biscom: create/reserve a user or extension in FAXCOM Administrator, enable the network share, install FAXCOM client on each MC machine (use `Net Use <Biscom_service_path> /USER:<Biscom_user> <password>` if the domain user lacks share rights).
- RightFax COM API: create a user in Enterprise Fax Manager, install the RightFax Typical Client and log in with FaxUtil (leave **Remember password** clear). Keep messages: add a FaxServer element containing `<RFaxKeepMsgs>2</RFaxKeepMsgs>` to SolutionConfig.xml in the MC\config folder (between the SSL and CallPeerList lines); then imported faxes are tagged "KCFax:marked to delete" and `FAXFLAG_GENERIC2` instead of deleted. COM API support is discontinued from RightFax 16.6.
- RightFax Rest Web API: needs RightFax 24.4 or higher with Web API enabled (IIS GET/POST/PUT/DELETE; the guide adds that PUT and DELETE may be disallowed); no RightFax client needed. Optional check: browse `http://<RightFaxServer>/rightfax`, **FaxUtil Web**. In Advanced Studio: **Integration** > **Import settings** > import connection > new import source > **General** tab **External fax server** > **Fax users to monitor** tab, **Fax server type** = **RightFax Rest WebAPI**, Host http[s]://<RightFaxServer>/rightfax/api, choose Operation mode (single or multiple MC).
  - Single instance: fax fetched at once (comment KCFax:fetched ... awaitConfirm for 600s), then `KCFax:deleted` after import. Running several MCs in this mode can import the same fax multiple times.
  - Multiple instances: fax reserved for one MC for `ReservationTimeout` 60 s before fetch, so no duplicates but a 60 s delay. If the reserving MC dies: `ProcessingTimeout` 3600 s, then `ExpiryTimeout` 300 s, then any MC treats it as new. `MaxReservedTotal` 100 per instance. Change in `Create_Config.xslt`.
  - Keep messages: **Keep messages on RightFax server** = [8] Yes on the **Fax server** tab.
  - Poll order: Web API takes oldest fax first and round-robins inboxes; COM API takes newest first and serves later users only when the first inbox is empty.
  - Security: REST Web API supports basic authentication only; use https in production. For self-signed test certificates set `<IgnoreCertificateError>true</IgnoreCertificateError>` in `Create_Config.xslt` (`C:\Program Files (x86)\Tungsten\Import Connector\MC\xcd`) and run `configure.bat`.
  - Troubleshooting: Fiddler cannot see a Windows service's Web API traffic directly; set the `<Proxy>` `<Enabled>` element to true in `Create_Config.xslt`, run `configure.bat`, restart MC; Fiddler must then be running for MC to work. Alternative: stop the service and run `run.bat` (command-line mode is traceable by Fiddler).
- Forward faxes to a single queue user (RightFax): TotalAgility accepts one RightFax user; to avoid using an admin, each fax user forwards received faxes to a dedicated user in FaxUtil (Tools > Options > Receiving).
- Tungsten Communication Server: create/reserve a user in the TCfW Communication Server Client, optionally forward other users' faxes. When an email with attachment is sent through it as fax server type, only the attachment is imported; no document is made for the email body.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Operation and maintenance - Message Connector and KFXConverter logs
- MC logs: `C:\ProgramData\Tungsten\Import Connector`, files in `<path>\MC\log`. Set in Message Connector Configuration > **Advanced**. Default `TraceLevel` 10 and `MessageTraceSize` 1 (plenty of detail, no performance hit); troubleshooting `TraceLevel` 40 and `MessageTraceSize` 100000 for reproducing errors in a controlled environment. Save, then **Exit and restart service**.
- KFXConverter log: `KFXConverter.log` in C:\ProgramData\Tungsten\KFXConverter, max 5 MB then overwritten; `-logFile <path>\<filename>` to redirect. PDF/A Standard (Recommended) engine results go to `StandardPDFAEngine.log`. `DebugLog` = true in `KFXConverter.ini` adds error traces.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Message Connector status monitor and test messages
Message Connector Monitor (Start > Tungsten > Message Connector Monitor) sends test messages, shows documents in storage, manages failed documents and shows status.
- **Test Fax**: enter **Number to Dial**, **Send Fax**, expect "Server returned ok!", find it under **Outbound Status** > **Processed**; **Inbound Status** > **Active** shows it if TotalAgility is not running. **Test Email**: enter **To**, **Send Email**. A loop test (MC to MC) proves send and receive, then the Core Worker imports it.
**Gotchas:** test fax and inbound/outbound status views are unavailable in Direct mode.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 5: Message Connector storage, viewing messages and managing failed messages
MC keeps every received message/file in internal storage before TotalAgility imports it. Storage is self-managed: correctly imported items are marked for deletion and purged when space is needed; items that fail to import can fill it.
| Under | Folder | Contents |
|---|---|---|
| Inbound Status | Active | Received, not yet delivered to TotalAgility (also held here until "Archive to folder" finishes) |
| Inbound Status | Active > Failures | Not delivered; only when "Keep failed" is selected. Stays until an operator reactivates or deletes it; unmonitored, it can fill storage and stop processing |
| Inbound Status | Processed | Delivered; if "Keep failed" is clear also permanently failed items; auto-deleted when space is needed |
| Inbound Status | Processed > Failed | Permanently failed (with "Keep failed" clear); auto-deleted when space is needed |
| Outbound Status | Active / Processed / Processed > Failed | Test faxes queued or sending / sent / could not be sent |
- View: Message Connector Monitor > Inbound or Outbound Status > folder > **View/Save message**. Email is EML; fax is multipage TIFF.
- Reactivate: **Inbound Status** > **Active > Failures**, inspect with **View / Save**, then reactivate (back to Active, MC retries import) or delete (moves to Processed > Failures).
- Rerun: items in Processed > Failures are already marked for deletion and lost once storage fills; while present you can rerun them, which copies the message into Active as if newly arrived.
**Gotchas:** this is the main place to diagnose an import that never reached a job. The guide names the folders inconsistently (Inbound > Active > Failures vs Processed > Failed vs Processed > Failures).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
