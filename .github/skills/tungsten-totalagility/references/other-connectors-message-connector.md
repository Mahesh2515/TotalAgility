# Other connectors: Message connector

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Message Connector: what it is
- Message Connector Configuration: opening, saving, remote configuration
- Message Connector General tab
- Message Connector Document conversion tab
- Message Connector Structured (XML) input handling tab
- Message Connector email and proxy tabs (MS Graph/EWS proxy, SMTP inbound, outbound)
- Message Connector Web-Service input tab and MC cluster
- Message Connector SSL certificate tab
- Message Connector Fax server tab (RightFax)
- Message Connector Security options tab
- Message Connector Adobe Experience Manager tab
- Message Connector fax over IP tabs (Call Peers, VoIP/FoIP network, codecs, Fax, H.323, SIP)
- Message Connector HTTP tab (web portal)
- Message Connector Trace settings tab
- Message Connector Performance and limits tab
- Message Connector Monitor: overview and General menu
- Message Connector Monitor test tools (Test Email, Convert Document, Convert Email, Test Fax, Find by ID)
- Message Connector Monitor: Direct mode passive inputs
- Message Connector Monitor: Storage mode pages
- Message Connector storage: Inbound/Outbound Status folders and commands
- Getting help (Knowledge Portal), all tools

## Message Connector: what it is
A converter that turns external input (SMTP email, fax over IP, online services) into a Capture-compatible format, keeps the result in its internal storage, and hands it to Capture via Capture Plug-In. It can run on a standalone computer, but the conversion tools must be installed on the same computer as Message Connector (see the Import Connector Installation Guide; not in this lane). Documentation for other Import Connector parts is on the Import Connector Product Documentation page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/c_intro.html

## Message Connector Configuration: opening, saving, remote configuration
**Where:** Windows Start menu > Tungsten > **Message Connector Configuration**; or Message Connector Web Portal > **Configuration Tool** > **View/Edit configuration**.
- Tabs are grouped; toggle **Advanced** / **Basic** to show or hide advanced tabs. Most important tabs are expanded at the top.
- Basic tabs: **General tab**, **Document conversion tab**, **Structured (XML) input handling tab**, **MS Graph or EWS proxy settings tab**, **Email inbound via SMTP tab**, **Email outbound tab**, **Web-Service input tab**, **SSL certificate tab**, **Fax server tab**.
- Advanced tabs: **Security options tab**, **Adobe Experience Manager**, **List of Call Peers tab**, **VoIP/FoIP network tab**, **Voice codecs tab**, **Fax tab**, **H.323 signaling tab**, **SIP signaling tab**, **HTTP tab**, **Trace settings tab**, **Performance and limits tab**.
- **Save** saves and opens the **Exit configuration** window; **Exit** closes without saving.
- Exit window (local configuration only): **Go back to edit configuration**, **Exit and restart service** (applies config), **Exit configuration** (no restart; restart the service yourself to apply changes).

Remote configuration (from any networked computer):
1. Browse to the Message Connector Monitor site (example given: `https://messageconnector:25086/file/index.html`).
2. **Configuration Tool** > **View/Edit configuration**, make changes.
3. **Save** returns to the Remote Configuration Tool; then **Restart service** to make changes effective.

**Gotchas:** Config changes are not effective until the service restarts. Remote config can be turned off with **Disable remote config** (Security options tab); with user access control on, the Admin user can additionally perform remote configuration.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_configuringmessageconnector.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/t_usingremoteconfiguration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/t_exitingconfiguration.html

## Message Connector General tab
| Setting | Meaning / default |
|---|---|
| **Storage mode** | Enabled by default. If cleared, storage-only fields (e.g. **Own fax number**, **Storage size**, **Storage file**) are disabled; disabled fields are independent of direct mode. |
| **Direct mode** | Enabled by default. |
| **Own fax number** | FoIP number (CSI) for incoming fax; digits, `+` and blanks only. |
| **Operator email** | Inbound messages that could not be imported are forwarded here; empty disables forwarding. |
| **Email from** | "From" address on messages forwarded to the operator. |
| **Keep failed** | Keeps failed inbound documents (not imported and not forwarded) pending; they must be handled and deleted manually or storage eventually fills. |
| **Storage size** | MB reserved; default 100 MB, min 10, max 250000. To decrease, delete the storage file manually (deletes all stored documents). |
| **Storage file** | Default: common application data folder, subfolder `Tungsten\MC\`, file `Storage.bin`. Uninstall removes only storage files in the default location. |
| **Prefetched messages** | Documents prefetched from mailboxes/folders/passive inputs; 1 to 100. For optimal performance set to 1 + number of app process instances. |
| **Own computer name** | Important for SMTP and web service connections; remote server may need it with SSL. In a cluster it must contain the cluster name, not individual computers. |
| **Load balancer support** | Default supports both Windows NLB and external NLB; usually unchanged. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_generaltab.html

## Message Connector Document conversion tab
Chooses the tools for converting documents. Third-party tools must be installed on the Message Connector computer and customers supply their licences. The default internal tool, KFXConverter, needs no extra install or licence.
| Setting | Meaning |
|---|---|
| **Unpack archives** | Decompress zip, rar, 7z, tar, gzip. |
| **Ignored folders in archives** | Comma-separated folder names inside archives not to import; wildcards allowed anywhere (e.g. `__MACOSX, hex, *hex, h*ex`). |
| **Handle body of nested emails as** | Treat body of an attached email as body or attachment. |
| **Inline image size limit in bytes** | Larger inline images become separate attachments; 0 = never. For EML/MSG input with inline images such as a logo, set a minimum non-zero value so they become attachments. |
| **Inline page count limit** | Email body exceeding this page count is treated as corrupt and not converted; 0 = never. |
| **MS Office and selected Open Office documents** | Tool for Office, plain text and Open Office (ODT, ODS, ODG, ODP only) to PDF; disabled = no conversion. ODG files with tables may lose data. |
| **MHTML and HTML documents** | Tool for MHTML/HTML to PDF. |
| **Email body and header** | Tool for email/header to PDF; default KFXConverter. |
| **Image to PDF** | ImageMagick version; on 64-bit OS choose ImageMagick-32Bit or ImageMagick-64Bit (default ImageMagick-32Bit). |
| **PDF to PDF/A conversion engine** | Default Standard; if Legacy (Limited support) gives a conversion error, use Standard. |
| **MS Office user** | Windows account for Office DCOM automation (Windows Server 2008 / Vista or later). Options: **Interactive user** (user must be logged on; Office windows visible; for troubleshooting), **Current configuration** (account from DCOM Config tool), **This user** (enter **Name**/**Password**; for production with no one logged in, an administrator user is necessary). |
| **Custom extension list** | Blank-separated extensions converted to PDF by the customisable script `CustomToPdf.bat`. |

XML to PDF: put `xml` in **Custom extension list** and add to `Scripts\CustomToPdf.bat`:
```
set SourceFile="%~dpn1.txt"
copy %1 %SourceFile%
Call KfxConverter.bat %SourceFile% %2 "" "PDF"
```
The page also says to select options in **File import mode** in Capture Plug-In for the folder import source, but does not list which options.
**Gotchas:** Document conversion can be disabled entirely in the Security options tab. Switching conversion tools changes how converted documents look.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_documentconversiontab.html

## Message Connector Structured (XML) input handling tab
XML schema validation, mainly useful for web service input (invalid documents are rejected and the sender is told why). Before schema validation, Message Connector checks whether the XML document is valid; documents failing that check are also handled by **If validation fails**.
- **Types**: comma/blank-separated MIME types or extensions treated as XML.
- **Schema validation**: **Disabled** (no validation); **Optional** (validate documents with a defined XML type); **Required** (validate all documents with a matching XML type; no match or failure goes to **If validation fails**).
- **If validation fails**: **Do not apply XML handling** (treat as non-XML) or **Reject the message** (not imported; web service sender informed immediately; kept temporarily in Message Connector for troubleshooting).
**Gotchas:** How XML types/schemas are defined is not stated on this page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_structuredxmlinputhandlingtab.html

## Message Connector email and proxy tabs (MS Graph/EWS proxy, SMTP inbound, outbound)
MS Graph or EWS proxy: **Proxy server address** (empty = no proxy), **Proxy port**, **Override proxy server credentials** with **Username**, **Password**, **Domain**.

Email inbound via SMTP (configure with your mail server admin):
- **Local IP address** (empty = all interfaces; failover cluster: use cluster IP), **SMTP port**.
- **Source IP filter**: one rule per line, `Allow` or `Deny` plus CIDR, e.g. `Allow 10.20.30.0/24`. Default no filter (all IPs allowed).
- **SSL/TLS active**: if/when to use SSL (certificate on SSL certificate tab).
- Inbound SMTP can be disabled in Security options.

Email outbound: used to tell the operator about failed messages and to send notifications to originators of incoming email.
- **SMTP server mode**: **Auto Mode (MX record)**, **Smart Host (A record)**, **Smart Host (hosts file)**.
- **SMTP smart host** (when not auto), **TCP port**, **User ID**, **Password**, **SSL/TLS active**.
- Outbound email can be disabled in Security options.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_ews_proxy_settings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_emailinboundtab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_emailoutboundtab.html

## Message Connector Web-Service input tab and MC cluster
Import files through web services.
| Setting | Meaning |
|---|---|
| **Local IP address** | Empty = all interfaces; failover cluster: cluster IP. |
| **HTTP port** / **HTTPS port** | Ports without/with TLS; "0" disables that one. |
| **Tungsten Capture Plugin URL** | Web service URL of Capture Plug-In; required for `GetContentTypeList` and `GetContentTypeDescription` web service calls. |
| **Authentication** | Enable User ID/Password authentication for web-service input; the "admin" user from Security options can also authenticate. |
| **User ID** / **Password** | Not allowed: "admin", "process", "view". |
| **MC cluster enabled** | Several Message Connectors behind NLB for throughput; enable to check status of a document previously sent via web service and NLB (members must communicate). |
| **Local MC cluster IP address**, **MC cluster port**, **MC cluster members** | Local interface (active-active Windows cluster with NLB: cluster IP); TCP/UDP port for internal cluster traffic; member IPs separated by comma or space. |
**Gotchas:** Web service input can be disabled in Security options. Cluster mode is only needed for status checks of documents sent through NLB.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_webserviceinputtab.html

## Message Connector SSL certificate tab
Message Connector ships a default certificate; the docs say you must change its values for security. Values are Base64 including BEGIN/END lines: **SSL/TLS certificate**, **SSL/TLS private key**, optional **SSL/TLS chain certificate**.
**SSL/TLS config** options:
- "[2.8] TLS 1.1-1.3; OWASP-C, FS (KIC 2.8)": default; TLS 1.1, 1.2, 1.3, OWASP cipher string C, forward secrecy.
- "[2.7] TLS 1.0-1.2; HIGH (KIC 2.7)": approximates Message Connector 2.7.0 behaviour.
- "[Adv] Advanced settings from Create_Config.xslt": from the `AdvancedOpenSslConf` variable in `Create_Config.xslt`; advanced users/troubleshooting.
SSL is enabled per channel on the SMTP inbound, Email outbound and HTTP tabs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_sslcertificatetab.html

## Message Connector Fax server tab (RightFax)
- **Keep messages on RightFax server**: "[0] No, delete fax after transfer to MC"; "[1] Yes, set GenericFlag1 (for RightFax/COM)"; "[2] Yes, set client GenericFlag2 (for RightFax/COM)"; "[4] Yes, set COM-Api GenericFlag2 (for RightFax/COM)"; "[8] Yes (for RightFax/REST)". If you keep messages, provide a way to delete processed ones or the RightFax inbox fills.
- **Bad content mode** (messages with reception error): "[0] Retry every 10h (Default)"; "[1] Process as message with content error" (treated like a conversion error); "[2] Process as rejected message" (not imported). With [1] or [2], corrupt messages become an email with body "Bad fax image received" and the corrupt TIFFs attached.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_fax_server.html

## Message Connector Security options tab
Disable or restrict functions (also saves resources).
- **Users**: enable access control for monitor/config. View user views documents; Process user views and manages documents (delete, reactivate) and is also the user the app uses to import from Message Connector; Admin user can also do remote configuration. Passwords: **'admin' user password**, **'process' user password**, **'view' user password**.
- Switches: **Disable remote config**, **Disable Document Converter** (document may still import unconverted, depending on app settings), **Disable SMTP server**, **Disable POP3/IMAP**, **Disable EWS**, **Disable MS Graph**, **Disable email outbound**, **Disable FoIP**, **Reject unknown Call Peers**, **Disable KCS** (Tungsten Communication Server), **Disable RightFax**, **Disable Biscom**, **Disable web service input**, **Disable folder import**, **Disable archiving**.
- **Folder input base directory**: root directories for folder input, one per line (local or UNC). Folders configured in the app's administration must lie below these. Recommended to be as specific as possible (e.g. not `C:\Windows\`).
- **Archiving base directory** (restrict folder output), **Archiving user** (`<user>` or `<domain\user>`; empty = Network Service), **Archiving password** (ignored if user empty).
**Gotchas:** From Message Connector version 2.11, access to the local watch folder is denied by default. To enable: **Advanced** > **Security options** > **Folder input base directory**, remove the "[Deny]" attribute from the directory, **Save**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_securityoptionstab.html

## Message Connector Adobe Experience Manager tab
Connection to the Adobe Experience Manager Output Service, used to convert XFA forms to PDF (Adobe LiveCycle can also be used if supported). Settings: **Output service URL** (example `http://10.20.30.40:8080/soap/services/OutputService?blob=base64`), **Output service user name**, **Output service password**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_adobelivecycletab.html

## Message Connector fax over IP tabs (Call Peers, VoIP/FoIP network, codecs, Fax, H.323, SIP)
List of Call Peers (fax servers, gateways, T.38 devices incl. Cisco CallManager): **Enabled**; **Protocol** (H.323, SIP, H.323 with RAS, SIP with registration; if H.323 with RAS is used, no other active call peer may use H.323; H.323 not enabled by default); **Remote address** (IP or hostname plus signalling port; host names supported for H.323); **Authorization** (gatekeeper/SIP server user and password); **Reg. numbers** (prefix when H.323 **Registration type** is Gateway; terminal number when Terminal).

VoIP/FoIP network: **Local IP** (empty = all), **Ports lower limit** (>1023), **Ports upper limit** (<65536), **Enable DSCP**, **DSCP for signaling**, **DSCP for fax**.

Voice codecs: **Nr** (priority via arrows), **Enabled**, **Codec**, **Max. packet interval**.

Fax tab:
| Setting | Values |
|---|---|
| **T.38 outbound mode** / **T.38 inbound mode** | 10 T.38 without G.711 pass-through; 20 try T.38 with fallback to G.711; 40 G.711 pass-through unless remote requests T.38 (default); 60 G.711 only, prevent T.38. |
| **Enable V.34** | High-speed fax and T.38 version 3 (Wireshark 1.0.7 does not display v3 encoding correctly). |
| **Enable ECM reception** | T.30 Error Correction Mode for incoming. |
| **Bearer capability** | Q.931 for outgoing: 0 Speech, 16 3.1 KHz Audio. |
| **Protocol redundancy** / **Data redundancy** | T.38 low/high-speed redundancy 0..3. |

H.323 signaling: **Local H.323 port**, **Registration type** (terminal/gateway; gateway required for multiple inbound numbers), **Zone ID**. SIP signaling: **Local SIP port**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_listofcallpeerstab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_voipfoipnetworktab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_voicecodecstab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_faxtab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_h323signalingtab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_sipsignalingtab.html

## Message Connector HTTP tab (web portal)
**Local IP address** (empty = all), **Local port** of the web portal, **SSL/TLS active** for a secure portal connection.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_httptab.html

## Message Connector Trace settings tab
| Setting | Values |
|---|---|
| **Single process** | All components in one process. |
| **Trace level** | 0 off; 10 startup only; 20 low per-document; 40 default (production possible, large files, recommended for troubleshooting); 60 restricted performance (max 10 channels recommended); 100 not recommended except extensive troubleshooting (multiple channels can fail). |
| **Message trace size** | 0 off; 1 one line per message; >1 byte limit; 100000 recommended for troubleshooting. |
| **Trace MIME messages** | Store received emails next to log files. |
| **OpenH323 trace level** | 0-255. |
| **Btr trace level**, **Size of Btr trace files**, **Number of Btr trace files** | Binary fax-call traces (size in KB). |
| **Trace location**, **Size of trace files** (KB), **Number of trace files**, **Append trace** | Log location and rotation. |
| **Temporary files location** | Where "mc[xx]\blobs" and "mc[xx]\temp" are created. |
| **Keep blobs** | How long blob files are kept for troubleshooting. |
Defaults are recommended for production; troubleshooting: Trace Level 40, Message Trace Size 100000, and make sure trace files cover the time the problem occurs (increase count/size if needed).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_advancedtab.html

## Message Connector Performance and limits tab
| Setting | Min | Max | Default |
|---|---|---|---|
| **Storage blob cache duration** (keep blobs of newly saved messages for reuse; raise for large messages) | 1 minute | 24 hours | 10 minutes |
| **Message lock duration** | 5 minutes | 2 hours | 60 minutes |
| **Retry delay** (wait before re-importing after unexpected import error) | 30 minutes | 24 hours | 60 minutes |
| **Number of import attempts** | 1 | 100 | 10 |
| **Maximum blob download duration** (blobs kept for download by the app; raise if transfer takes >4 h) | 30 minutes | 24 hours | 4 hours |
| **Server threads** (extra HTTP requests wait in TCP backlog and may fail) | - | 100 | 20 |
| **Maximum FoIP inbound calls** (excess rejected with SIP 486 'user busy') | 1 | 60 | 8 |
**Gotchas:** Recommended not more than 8 FoIP channels per CPU core.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/config/c_performanceandlimits.html

## Message Connector Monitor: overview and General menu
Used to send test messages and test conversion during deployment, manage failed messages and storage in operation, and view component state for troubleshooting. Languages: English, German, French, Italian, Portuguese, Japanese, Spanish (**Language** list, top right).
**Where:** Start menu > All Programs > Tungsten > **Message Connector Monitor** (opens on Storage mode Status). Menus: **General**, **Direct mode**, **Storage mode**.
General menu: **Status**, **Test Email**, **Convert Document**, **Convert Email**, **Configuration Tool**.
Status page: **State**, **Info**, **Description**, **Refresh**, **Commands** (icon shows each component's configuration; protected by admin password if configured; encrypted data such as the private TLS key is not returned), **Standby components**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_monitoringmessageconnector.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_general.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_statusmonitor.html

## Message Connector Monitor test tools (Test Email, Convert Document, Convert Email, Test Fax, Find by ID)
Test Email: sent and received through SMTP; then imported into the app from storage if configured. Fields **SMTP Host**, **SMTP Port**, **Use SSL** (as configured = Email Outbound values), **User Id**, **Password** (empty fields fall back to configuration), **From**, **To**, **Subject**, **Text**, optional attachment; **Send Email** shows "Server returned ok".

Convert Document (verifies third-party converters): **Conversion target format** (PDF or TIFF); **Conversion details**: **Normalize PDF to PDF/A** (PDF input only), **Convert XFA Forms using Adobe Experience Manager**, **Image Coding** (e.g. T.6, JPG), **Image Resolution**, **Scale to**, **Password**, **Output PDF format** (e.g. PDF/A 1b, 2b); pick file under **Content**. Buttons: **Convert (XML request/response)**, **Convert (result as table)**, **Convert (open/download result)**. Does not support compressed files such as ZIP.

Convert Email (extract parts of EML/MSG):
| Option | Result |
|---|---|
| `GET_MAIN_PARTS` | Body and attachments; attached emails returned as EML/MSG. |
| `GET_NESTED_PARTS` | Nested mail-client emails (`message/rfc822`) extracted recursively; attached EML/MSG files returned as files. |
| `GET_EXTRACTED_PARTS` | All attached emails extracted recursively. |
| `GET_EXTRACTED_PARTS_AS_PDF` | All parts converted to PDF, recursive. |
| `GET_EXTRACTED_PARTS_WITH_DOC2PDF` | Non-image parts converted to PDF, recursive. |
| `COMBINE_TO_PDF` | All parts to PDF, combined into one file, including attached emails. |
Same three convert buttons; download result is an email with the parts attached.

Test Fax (Storage mode): sent and received via FoIP. **Call Peer**, **Gateway Host** (ignore if using a call peer), **Number to Dial**, **Caller ID**, **Expected CSI**, **Source TSI**, **Error Correction Mode**, **Max. Transmission Speed**, **Sender Name**, **Retry on Error**, TIFF file (default built-in file if none); **Send Fax**. Check **Outbound Status > Processed**; message appears under **Inbound Status > Active**, or under **Inbound Status > Processed** if the app service is not running.

Find by ID: enter the message **UUID** (no leading/trailing spaces) and **Find**; for troubleshooting.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/t_testemail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/t_convertdocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/t_convertemail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/t_testfax.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_findid.html

## Message Connector Monitor: Direct mode passive inputs
Direct mode shows polling statistics for Import Connections configured in TotalAgility; only applicable to TotalAgility. The Passive Inputs page lists connections to IMAP, MS Graph, EWS, fax server and folder import.
- **Remove Inactive Inputs**: removes inactive inputs; by default inputs inactive >24 hours are removed automatically. With a filter, applies only to the filtered result.
- **Tenant Filter** (wildcards allowed), **Sort Order** (By tenant default, or By last activity).
- **State**: OK (processed messages in last 10 minutes / 600 s), Inactive (>10 minutes), Error (most recent failed operation).
- **Tenant** (TotalAgility Tenant Management System name; empty on-premise), **Displayname**, **Service and Location** (e.g. "Folder: C:\ Watchedfolder"), **User**, **Error**, **Active**, **Failed** and **Processed** (since last restart), **Last Activity** (seconds since).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_directmode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_passiveinput_directmode.html

## Message Connector Monitor: Storage mode pages
Menu items: **Passive Inputs**, **Fax Calls**, **License**, **MC Cluster**, **Test Fax**, **Find by ID**, **Inbound** (Active = waiting for delivery; Processed = delivered and, depending on config, undeliverable; Failures = not delivered), **Outbound** (test faxes and notification emails: Active, Processed, Failures). The page also says Failures shows undelivered messages if a **Keep Active** setting is selected (the General tab calls the setting **Keep failed**).

Passive Inputs (storage mode; POP3, IMAP, Tungsten Communication Server, Biscom, RightFax, folder import): **State**, **Display Name**, **Service and Location**, **User**, **Error**, **Processed** (since the last restart of Message Connector Monitor, as the page words it), **Messages** (minimum pending on server; may be more), **Next Poll** (seconds), **Poll** (**Poll Now** button per input).

Fax Calls (only if FoIP enabled): **Protocol**; **Last State** Unknown (white), OK (green), No Channel (yellow), Unreachable (red); **Active Calls** (Out Pend, Out Conn, In Conn); **Processed Calls** (Out CP failed, Out CP OK which includes rejected/fax-failed calls that reached target, In Conn).

Licenses: red/green circles per service; **Last Updated**; **Mode** (Test Mode, No License, KC License); **Command** shows "[Activate test mode]" on a fresh install for a trial period, usable once.

MC Cluster (only if Web Service and MC Cluster enabled): **State**, **Error**, **Address**, **Tcp** (Outgoing = local initiated check, Incoming = remote initiated).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_storagemode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_passiveinputs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_faxcalls.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_licenses.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_mccluster.html

## Message Connector storage: Inbound/Outbound Status folders and commands
All received messages and files sit in internal storage before import into the app. Storage is configured on the General tab and managed automatically: correctly imported items are marked for deletion and removed when storage fills; failed items may fill storage depending on **Keep failed**.
| Folder | Contents |
|---|---|
| Inbound Status > Active | Received, not yet delivered. If save to folder / archive folder is active in the app, documents stay until archiving concludes. |
| Inbound Status > Active > Failures | Not deliverable; only when **Keep failed** is selected. Stays until an operator reactivates or deletes; if not monitored, storage can fill and processing may stop. |
| Inbound Status > Processed | Delivered; if **Keep failed** is cleared, also permanent failures. Auto-deleted when space is needed. |
| Inbound Status > Processed > Failures | Permanent import failures; auto-deleted when space is needed. |
| Outbound Status > Active / Processed / Processed > Failures | Test faxes and notification emails queued, sent (or not), and failed. |
Commands per document (icons): view/save content; view outgoing test fax with generated headerline; details (Folder properties); XML source; reactivate/rerun (inbound active or processed: re-import; on an already imported document a copy is imported again; outgoing test fax: resend); delete.
Folder properties groups: Status (**Type**, **Transfer of Tungsten App**, **Forward to Operator**, **Archive to Folder**, **Commands**); Document (**Stored**, **Universally Unique Identifier**, **Size**); Routing (**Input Display Name**, **Address**); Addressing (**Type** From/To, **Name**, **Email Address**); Content (**Subject**, **Content Type**, **Part Types**); Destination (**Name**, **Batch Class**, **Batch ID**).
**Gotchas:** Rerunning a processed document that already imported successfully creates a duplicate in the app.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/IC_mc_help/monitor/c_storage.html

## Getting help (Knowledge Portal), all tools
Each tool's help has an identical support page pointing to the Tungsten Automation Knowledge Portal (`https://knowledge.tungstenautomation.com/`), with links to Community, Customer Portal and Partner Portal. No builder content. XDoc Browser also has a page: to get the version for support, **Help** menu > **About**, copy the window contents.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/MessageConnector/All_Shared/c_gettinghelp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/All_Shared/c_gettinghelp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/All_Shared/c_gettinghelp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/All_Shared/shared_c_gettinghelp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/All_Shared/shared_t_GetProductVersion_Tools.html
