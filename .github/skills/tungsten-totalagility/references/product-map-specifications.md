# Product map: Specifications

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Technical Specifications 2026.4: platform and third-party versions
- Supported browsers
- On-premise installation prerequisites (summary)
- Numeric limits and sizes stated in this lane

## Technical Specifications 2026.4: platform and third-party versions
Document revision: September 28, 2026 (initial version). ARM is supported, with known (work-aroundable) issues in VRS scanning and an Atalasoft error message.

| Component | Requirement |
|---|---|
| Process Orchestration server | Windows Server 2022 and higher; Microsoft .NET Framework 4.8 and higher; ASP.NET; IIS |
| Capture clients (browser UI) | Windows 11; Web Capture Service scanning needs a non-touch-enabled device |
| Transformation Server | Windows Server 2022 and higher; .NET Framework 4.8 and higher; Visual C++ Redistributable for Visual Studio 2017 - 2026 (auto-installed); lookup databases SQL Server 2022 and higher, Oracle 19c, Oracle 21c |
| Transformation Designer | Windows 11 or Windows Server 2022 and higher; .NET Framework 4.8; VC++ 2017 - 2026; DirectX 9.0c (benchmark viewer); same lookup databases. Cannot be on the same machine as Tungsten Transformation. |
| Reporting Server | Windows Server 2022 and higher; Microsoft .NET 8 and higher |
| Converter compatibility | Tungsten Capture 11.1+, Tungsten Transformation 7.1+. Tungsten Transformation and Tungsten RPA transformation components cannot share a machine with TotalAgility Transformation Server / Designer. |
| DBMS | Microsoft SQL Server 2022 and higher (failover clustering and TDE supported); Microsoft Azure SQL, Amazon RDS SQL Server, Azure SQL Managed Instance (each for On-premise and On-premise multi-tenant deployments) |
| Compatible Tungsten software | VRS Elite 5.3+ (Twain-on-Top), Mobile SDK 3.8+, Search and Matching Server 6.10, RPA 11.4+, Insight 6.5+, Communications Manager 5.7+, SignDoc 3.3+, Monitor 8.3+, ControlSuite 1.4+ (ControlSuite integration node). Export Connector: own spec document. |
| Security | TLS |
| Fax servers | Tungsten Communication Server 10.5+; OpenText RightFax 22.x+ (recommended 23.4.1.292); Biscom FAXCOM Server 5.x+ |
| Line of business connectors | SharePoint Subscription Edition (incl. SharePoint Online)+; Dynamics 365 (CRM) on-premise only; OpenText Content Manager 23.4+; CMIS 1.0+; Microsoft 365 Exchange Online |
| Scanners | Any TWAIN scanner; VRS Elite compatible scanners via TWAIN-on-Top. MFP: see MFP Support Matrix. |
| UI languages | English, French, German, Brazilian Portuguese, Italian, Spanish, Japanese |
| SDK | .NET SDK needs Visual Studio 2017 and higher; SOAP or JSON SDK endpoints need no specific IDE |
| Web Capture Service multiuser | Citrix Virtual Apps, Citrix Virtual Desktops, Windows Remote Desktop; Citrix needs TWAIN redirection. Support for Citrix XenApp and XenDesktop ended this release. |
**Gotchas:** For a cloud builder, custom .NET assemblies must still target .NET Framework 4.8+ (safe scripting); the spec marks Dynamics 365 (CRM) "(On-premise only)"; whether that means the CRM edition or the TotalAgility deployment is not stated.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTechnicalSpecifications_EN.pdf, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Supported browsers
| Use | Browsers | Versions |
|---|---|---|
| Basic/mobile forms | Google Chrome, Microsoft Edge, Mozilla Firefox, Safari, and mobile equivalents | latest and second-last |
| Capture forms (Scan, Document review, Validation, Verification) | Chrome, Edge, Firefox | latest and second-last; no mobile browsers |
| Web capture control | Chrome, Edge, Firefox | same |
| TotalAgility Advanced Studio | Chrome, Edge, Firefox | same |
| Integration Server | Chrome, Edge (and mobile equivalents) | latest and second-last |
**Gotchas:** Safari is supported for basic/mobile forms only, not capture-enabled forms. Windows phone not supported. PDF viewing needs a PDF plug-in (the browser's built-in one is fine); scan-enabled forms need the Web Capture Service installed on the client.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTechnicalSpecifications_EN.pdf, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityPrerequisitesGuide_EN.pdf

## On-premise installation prerequisites (summary)
Applies to self-hosted installs only; cloud tenants do not install servers (except Integration Server on-premise). Technical Specifications is the primary source for operating systems.

| Server | Hardware (minimum) | Software checklist / notes |
|---|---|---|
| TotalAgility Web + Application | 64-bit x86, 4+ cores (Core i5 / Ryzen 5 or better); disk 100 GB dev, 500 GB+ prod (SSD for database); RAM 16 GB dev, 32 GB+ prod; Database 2 GB | Windows Server 2022+, Log on as a service, IIS (ASP.NET, Windows Authentication, Static Content), WCF HTTP Activation; App server also database creation permissions. Web and App must be installed with the same user account. SQL and TotalAgility servers must be in the same time zone (else activities can reset). |
| Transformation Server | x64 (Opteron, Athlon 64, Xeon EM64T, Pentium IV EM64T); no database | Windows Server 2022+, Log on as a service, DigiCert Assured ID Root CA certificate; runtime .NET Framework 4.8, vcredist_2019_x86/x64 (auto). Admin needed for OPMT. Non-admin account (for example TS_User): Users group, Log on as Service, full access to log folder, `C:\ProgramData\Tungsten`, `C:\Program Files (x86)\Common Files\Tungsten\Server`; db_reader, db_writer, execute. |
| Reporting Server | not stated | Windows Server 2022+, Log on as a service, Microsoft .NET 8 (install manually first). Must not share a machine with Transformation Server (SQL Timeout error from 99% CPU). |
| Integration Server | same as Web + Application | Windows Server 2022+, Log on as a service, IIS (ASP.NET, Windows Authentication, Static Content), WCF HTTP Activation. URL Rewrite not required. |
| License Server | not stated | Log on as a service; Visual Studio C++ 2019 Redistributable x86; elevated install if separate. Non-admin run needs URL ACLs for `http://+:3581/SAL` and `http://+:3581/SALMetadata`. |
| Message Connector | about 2000 MB app; temp storage up to 250000 MB maximum | .NET Framework 4.8; fax servers RightFax, Biscom, Tungsten Communication Server; attachment encodings Base64, Quoted-Printable, Uuencode/x-uuencode (Xxencode not supported). Non-admin: read on registry `HKEY_LOCAL_MACHINE\SOFTWARE\Wow6432Node` + `\Kofax\KIC-ED\MC` (wrapped in source), full control on `ProgramData\Kofax\KIC-ED\MC`, install and temp folders. |

- Transformation Server memory: slots = cores x 1.25 (quad core = 5 slots); minimum memory = 200 MB + (average extraction process size x slots); extraction processes typically 150-200 MB, up to 500 MB (check `ExtractionProcess.exe` in Task Manager). Example 200 MB + 250 MB x 5 = 1450 MB.
- Database permissions: install account needs dbcreator (new or overwrite-not-yet-created) or dbowners (overwrite existing); runtime account (Windows auth service account or SQL user) needs db_datareader, db_datawriter, execute. OPMT Tenant Management System needs Database Creator and Login Creator accounts when not using Windows auth.
- Amazon S3 capture storage: installer user needs s3:ListAllMyBuckets and bucket owner.
- Service accounts: Allow logon locally (usually), Log on as a service, Bypass traverse checking; read/write ProgramData. The Streaming service account must be able to register a URL and reserve a namespace for it (a local administrator does this for a non-admin account). Kerberos in split web/app: delegation settings on the Web server only.
- Active Directory synchronization account (read-only): Read MemberOf, List Contents, Read E-mail-Addresses, userPrincipalName, department, cName, DeletedObjectsContainer.
- IIS v10 or later; register .NET with `aspnet_regiis -i` if .NET was installed first; both Windows and Anonymous authentication must be enabled in IIS (HTTP activation for WCF services); use IIS Dynamic IP Restrictions and URL Rewrite rules; default website port 80 binding must be free. Network: TCP/IP; HTTP/HTTPS 80/443, WCF basicHttpBinding, SQL 1433, optional LDAP/LDAPS 389/636, SMTP 25/587; IPv4-only, IPv6-only or dual-stack.
- Prerequisite Utility: run `Agility.Installation.Server.Prerequisites` as administrator from `TotalAgility\Utilities\Pre-requisite Utility`; types Database Only, Web Server / Real Time Transformation Service, Application Server, Web / Application Server, both OPMT variants, License Server, Integration Server, Reporting Server, Transformation Server; enter the credentials of the user who will run TotalAgility (a warning appears if that user lacks Log on as Service rights); databases created automatically by the installation program or manually; for automatic creation the database mode is SQL Server NonSSL (Windows or SQL auth) or SQL Azure (SQL auth only); errors in `PrerequisiteUtilityErrorLog.txt` (resolve and rerun until error-free).
- Integration components: TCM Proxy (needs URL Rewrite / Web Platform Installer on every web server; lets the TCM Interactive form control make cross-domain calls); Oracle ODAC driver (OLEDB, 32 or 64-bit to match); OpenText Content Manager needs IIS and .NET Framework.
- Internet connection needed for a shared or remote license server to get product code and serial number.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityPrerequisitesGuide_EN.pdf, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityDocAIStudioAdministratorsGuide_EN.pdf, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf

## Numeric limits and sizes stated in this lane
| Limit | Value | Source guide |
|---|---|---|
| IIS stream maximum (why Streaming Service exists) | 2 GB | Architecture |
| Auto activities locked per run (`MaximumNumberOfActivitiesToLock`) | 16 default | Architecture |
| Auto activity thread pool queue | 100 default | Architecture |
| Default custom job thread pool | 4 threads | Architecture |
| `NoAutoActivitiesFoundIntervalInSeconds` | 10 s | Architecture |
| WSFC nodes | up to sixteen | Architecture |
| CPU threshold to add servers | 70% sustained | Architecture |
| Azure Document Intelligence data deletion | within 24 hours | InfoSec Primer |
| Cloud minimum role instances | 2, no maximum | InfoSec Primer |
| Zone failure slowdown | no more than 30 minutes | InfoSec Primer |
| Backups | point-in-time up to 35 days; also stated every minute, 14 days | InfoSec Primer |
| Default data retention | 6 months; operational logs one year and 45 days; security logs at least 12 months | InfoSec Primer |
| Extra customer database | one per environment | InfoSec Primer |
| Password hashing | 100,000 iterations | InfoSec Primer |
| Message Connector temp storage | maximum 250000 MB | Prerequisites |
| Transformation slots / memory | cores x 1.25; 200 MB + process size x slots | Prerequisites |
**Gotchas:** No maximum document size, page count or upload size is stated in these guides. Supported file types appear only as the AI test-format lists in the InfoSec Primer.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityCloudInfoSecPrimer_EN.pdf, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityPrerequisitesGuide_EN.pdf
