# Platform services: Integration server

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- What the Integration Server is and when a cloud tenant needs one (Chapter 1: Installation planning)
- Prerequisites, licensing and system requirements (Chapter 1: Installation planning)
- Offline documentation setup (Preface: Offline documentation)
- Silent installation of the Integration Server (Chapter 2: TotalAgility Integration Server installation)
- Standard (wizard) installation of the Integration Server (Chapter 2: TotalAgility Integration Server installation)
- Integration Server in a Docker container (Chapter 3: TotalAgility installation in a Docker container)
- Transformation Designer installation (Chapter 4: Transformation Designer installation)
- Post-install configuration and encrypting configuration files (Chapter 5: TotalAgility Integration Server configuration)
- Pointing the IS at an on-premise multi-tenant deployment (Chapter 5: Use Integration Server with on-premise multi-tenant server deployment)
- Thread pool monitoring, anti-CSRF and cookie settings (Chapter 5: Edit the TotalAgility configuration settings)
- Launch and uninstall the Integration Server (Chapter 10: Launch TotalAgility Integration Server; Chapter 11: Uninstall TotalAgility Integration Server)
- Upgrading the Integration Server (Chapter 12: Upgrade process)
- Troubleshooting (Chapter 13: Troubleshooting)

## What the Integration Server is and when a cloud tenant needs one (Chapter 1: Installation planning)
The TotalAgility Integration Server (IS) is an on-premise TotalAgility install that lets a TotalAgility Azure (cloud) tenant use on-premise line-of-business (LOB) applications. LOB Connectors are configured in Advanced Studio similarly to TotalAgility On-Premise, and each new node can be set to execute either on the Azure tenant or on the Integration Server.
- The IS connects to a tenant by **Tenant URL**: either an on-premise multi-tenancy tenant or an Azure tenant (Chapter 2, Tenant Information window).
- Core Worker on the IS authenticates to TotalAgility in Azure with the **System Session ID** of the tenant (Chapter 2).
- The IS can instead point at an on-premise installation: silent parameter IsIntegrationServerTargetMultitenanted (split across lines in the PDF table) = false (wizard: Integration Server mode **Multi Tenant** or **On Premise**).
- Integrations documented for the IS: Microsoft Dynamics CRM, Dynamics 365 CRM, OpenText Content Manager, Tungsten Communications Manager, Tungsten SignDoc (later chapters).
- How process maps are designed to run on the IS (per-node execution location setting names, routing, data passing) is Not stated in the docs beyond the one sentence above. How the IS and tenant exchange work (polling, ports, direction of connection) is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Prerequisites, licensing and system requirements (Chapter 1: Installation planning)
| Item | What the guide says |
|---|---|
| System requirements | See the Technical Specifications document on the Product Documentation site (recommended reading). |
| Installation ZIP | Unblock the ZIP in File Properties before extracting. |
| Prerequisites Utility | Run it before installing to confirm required software (see Prerequisites Guide). |
| Accounts | Administrator account needed to install. Run-as user needs "Log on as Service"; the user running TotalAgility with the IIS service account needs "Log on as a Batch Job". |
| HTTPS | You must set the HTTPS site binding for the Integration Server. |
| SQL Server | SQL and TotalAgility servers must be in the same time zone, otherwise e.g. activities can reset incorrectly. |
| Licensing | Get an Integration Server license key from your Account Manager or Tungsten Automation Support. |
| Transformation Designer | Installed with the IS only if `TransformationDesignerInstaller.exe` is in the build folder; otherwise use the standalone installer (needs the supported .NET Framework). |
| Repository Browser | Development/testing utility with direct SQL access; should not be used in production or against large datasets. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Offline documentation setup (Preface: Offline documentation)
Docs can be downloaded as documentation.zip from the Tungsten Automation Fulfillment Site (help and print folders). Not in the offline package (Product Documentation page only): Cloud InfoSec Primer, DocAI Accelerators, Federated Security in TotalAgility, Release Notes, Technical Specifications, and the Capture Starter Pack, Case Management, Data Objects, Online Learning and Workflow tutorials. Steps in brief:
1. Create an EN folder per help item under the install (installer creates only TotalAgility_designer and API under Agility.Server.Web\Help; create Workspace, TotalAgilityStudio, Devices etc. manually). DocAI Studio help is part of TotalAgilityStudio help; for a separate DocAI help, copy it into Help\DocAI\EN.
2. In a distributed environment, copy files on the Web server and apply Web.config changes on Application and Web servers.
3. Turn off online help: in TotalAgility Web.config `<appSettings>` remove the docshield URL from the `OnlineHelpURL` key; for Export Connector do the same in `Agility.Server.ExportConnector.exe.config` (CoreWorkerService folder) or via `TotalAgility.ConfigurationUtility.exe`; for Message Connector and Document Converter set `<OnlineHelp>1</OnlineHelp>` to 0 in configuration.xml.
**Gotchas:** Transformation Designer, XDoc Browser and Transformation Converter offline help need TotalAgility connected to Transformation Designer (**File** > **Connections**). When upgrading to 2026.4, select "Import system Workspace package" to see Workspace help online, else import the WorkspaceHeader form from the Workspace package.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Silent installation of the Integration Server (Chapter 2: TotalAgility Integration Server installation)
Use for many servers with the same configuration. Edit `SilentInstallConfig.xml` in \\IntegrationServerInstall, then run `Setup.exe /Silent` from the folder of Setup.exe.
Prerequisite (2026.4): install TotalAgility 2026.1 as base version, then upgrade to 2026.4. Uninstalling removes 2026.4 and the 2026.1 base.

| Parameter | Default | Note |
|---|---|---|
| `PortNumber` | 3581 | Keep default |
| `SerialNumber` / `ProductCode` | empty (false) | Keep default |
| `SkipLicense` | true | Keep default |
| `InstallDirectory` | C:\Program Files\Tungsten\TotalAgility\ | IS destination |
| `RunAsSystemAccount` | false | true = IIS AppPool and services run as LocalSystem |
| `RunAsNetworkServiceAccount` | false | true = run as NT Authority\Network Service; set true only for Docker installs using a gMSA |
| `ValidOS` / `IISInstalled` | true | Checks OS validity / IIS present |
| `ImportSystemMaps` | true | Keep default |
| `InstallAction` | IntegrationServerInstall | Accept default |
| `InstallMode` | Silent | Accept default |
| `InstallType` | Both | Application Server, Web Server or both |
| `IsIntegrationServer` | true | Installs IS |
| IsIntegrationServerTargetMultitenanted (split across two lines in the PDF) | true | false = IS points to an on-premise installation |
| `TenantId` | (provide) | Valid Tenant URL (emailed when the tenant is created) |
| `SystemSessionId` | (provide) | From Advanced Studio **System Settings** > **Settings**, **General** tab |
| `<SiteRoot>` | Default Web Site | Use a custom IIS site for a non-standard port (example: "testsite" on port 85) |

- Non-standard port: put the port into `<TenantServiceURL>` as https://<tenantname.FQDN>:<port>.
- Installs: Tungsten TotalAgility Integration Server, Utility for Tungsten Export Connector, Tungsten Import Connector.
- Logs: summary TungstenTotalAgilityIntegrationServerSilentInstallLog.txt on the desktop; errors in TungstenTotalAgilityInstallErrorLog.txt under \\ProgramData\Tungsten\InstallationLogs; result also in the event log.
- Exit codes: 0 = Success, 1 = Success with warnings, 2 = Failure.
**Gotchas:** fix line breaks if copying XML from the guide. The table names the tenant URL parameter `TenantId` but step 3 edits `<TenantServiceURL>` (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Standard (wizard) installation of the Integration Server (Chapter 2: TotalAgility Integration Server installation)
Run Setup.exe in \TungstenTotalAgility-2026.4_IS\IntegrationServerInstall (Run as administrator if UAC is on). Wizard order: licence agreement > **Type of Install** (Web/Application Server; optional extra Import Service / Message Connector instances 2 and 3, all removed on uninstall) > **Software Checks** > **Destination** > **Credentials** (must be an existing Integration Server user) > **Root Website to host TotalAgility Application** (default Default Web Site) > tenant details > **Installation Review** > **Installation Progress** > **Finish**.
- Web/Application server: **Tenant Information** window: **Tenant URL** (e.g. on-premise multi-tenancy https://TenantName.<fqdn>/TotalAgility; Azure https://tenantname.cloudserviceURL/) and **System Session ID** (Core Worker authentication with TotalAgility in Azure).
- Web Server only: **Choose Server Location with Options**: mode Multi Tenant or On Premise, FQDN URL, system session ID, and the existing Integration Server machine name (e.g. HW-ABC-W7) or IP.
- Afterwards configure Dynamics CRM, Content Manager, Communications Manager integration as needed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Integration Server in a Docker container (Chapter 3: TotalAgility installation in a Docker container)
TotalAgility comes pre-installed in the image; at run time only configuration (e.g. DB connection strings) is supplied. Containers have no memory/CPU limits by default. SQL Server is not in the TotalAgility container.
**Limitations:** Export Connectors are not supported in Docker. On Windows Server 2022, Image Quality Analysis, Mobile ID and Mobile Card Capture are not supported. Docker host requires Windows Server 2022 or higher.
**Prerequisites:** recommended standalone DB server; DBs remotely reachable by IP or FQDN; firewall allows remote SQL; Mixed mode authentication; TCP/IP enabled (Named Pipes does not work).
Image build (brief): extract the 2026.4 ZIP; copy Utilities\Docker to a working directory; move sources into <working directory>\ContainerFiles\Setup; create a local guest user and share ContainerFiles to it; put that user in the Dockerfile `RUN powershell` line (runs ConfigureContainer.ps1 with `-IISRequired`); then docker build --build-arg IISRequired=true -t <image> "<working directory>" (IISRequired=false for service-only containers; build takes about an hour on a quad-core host).
Silent config for Docker: `RunAsSystemAccount` true, `RunAsNetworkServiceAccount` false (one of the two must be true to run as gMSA), `InstallType` Both, `IsIntegrationServer` true, `ValidateTenant` false (container expected to start with valid configuration).
Run: edit DockerSettings_IntegrationServer_FullInstall.Env (Utilities\Docker\ContainerFiles\PowershellScripts): replace <localhostorISContainermachinename> with the machine name of the IS container you will create (the `--hostname` value of docker run, not the container host) and <tenantname>.<fqdn> with the tenant name/machine. docker run -d --hostname <name> --name <name> --env-file <.Env file> totalagilityis; add --security-opt "credentialspec=file://win.json" for Windows authentication. Open firewall for the exposed port. Advanced Studio URL: https://<host IP>:<exposed port>/TotalAgility/Designer.
**Gotchas:** state not on persistent storage is lost when the container stops. Recommended: VirtualHost file for port/URL exposure and a rewrite rule to lowercase URLs, because Docker (WSL v1) caches case-sensitive URL resolutions; cache must be cleared to change casing. Same container port cannot be exposed for multiple protocols. Key Value Pairs extraction in DocAI / Key Value Pairs locator in Transformation Server needs `docker pull mcr.microsoft.com/windows/server:ltsc2022`. NLP in Transformation Server is not enabled by default: set "storage-opts": ["size=50GB"] in C:\ProgramData\docker\config\daemon.json and restart the Docker Engine (also raises max image size). The guide lists common docker/PowerShell commands (docker images, ps -a, logs, cp, inspect, Get-Service, get-iisapppool).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Transformation Designer installation (Chapter 4: Transformation Designer installation)
Normally installed with full TotalAgility; standalone installer exists in the installation files (needs supported .NET Framework).
- Silent: from \\Transformation Designer run `"TransformationDesigner Installer.exe" /quiet` in an (elevated if UAC) Command Prompt. Same command applies a fix pack over a compatible install (rename to the fix pack installer).
- Wizard: \\TotalAgilityInstall\TransformationDesigner, run TransformationDesigner Installer.exe: licence > **Install Options** > **Installation Review** > **Install** > **Finish**.
- Uninstall: removed together with TotalAgility when on the same server; standalone installs use silent mode or the wizard (continued in next topic).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf
- Silent uninstall (standalone): `"TransformationDesigner Installer.exe" /quiet /uninstall` (alternative `/quiet /x`). Wizard uninstall: Start > Tungsten Transformation Designer > Uninstall > Programs and Features > Tungsten TotalAgility Transformation Designer 2026.4 > Uninstall.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Post-install configuration and encrypting configuration files (Chapter 5: TotalAgility Integration Server configuration)
Change settings after install by editing config files or running the Configuration Utility (must be copied manually onto the server; see the Configuration Utility Guide). Main files: `Agility.Server.Core.WorkerService.exe.config` and `Web.config`.
Encryption is recommended for `Web.config`, `Agility.Server.Core.WorkerService.exe.config` and `Agility.Server.Core.ExportService.exe.config` (they hold DB connection settings and secrets); at minimum encrypt the appSettings section.
| File | Tool | Notes |
|---|---|---|
| Web.config (Agility.Server.Web) | Microsoft `aspnet_regiis` | any section |
| Core Worker / Export Worker configs (CoreWorkerService) | `TotalAgility.EncryptConfig.exe` with `-f` file, `-s` section, `-p` provider, `-enc` / `-dec`, `-h` help | cannot work with Web.config |
- Before encrypting, add a `<configProtectedData>` block with providers `DPAPIProtection` (machine protection) and `RSAProvider` (keyContainerName `CPUServerKeys`).
- DPAPI: decrypt only on the machine that encrypted, so run per server. Stop the Core Worker service, then e.g. `TotalAgility.EncryptConfig.exe -f Agility.Server.Core.WorkerService.exe.config -s "appSettings" -p DPAPIProtection -enc`.
- RSA (several servers, same config): on a source server `aspnet_regiis -pc "<KeysFile>" -exp`, grant the Core Worker service user with `-pa`, encrypt as that user with `-p RSAProvider`, export with aspnet_regiis -px "<KeysFile>" "<c:\keys.xml>" -pri; on each target copy keys.xml to C:\, import with `aspnet_regiis -pi`, delete keys.xml (it holds the unprotected private key), then grant the Core Worker service user with `-pa`; repeat on every target.
- Docker: add `-e KTA_CONFIG_ENCRYPTION_PROVIDER_TYPE="DPAPI"` or `"RSA"` to docker run to encrypt Web.config and all executable config files.
- Editing an encrypted config: decrypt (RSA: only on the source server), edit `<appSettings>`, re-encrypt (RSA: re-export and install key on targets), restart the Core Worker service.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Pointing the IS at an on-premise multi-tenant deployment (Chapter 5: Use Integration Server with on-premise multi-tenant server deployment)
With a separate Web/Application on-premise multi-tenant (OPMT) deployment the IS must point to the OPMT Application server, which fails if that server is not directly reachable from the IS. Recommended: point the IS at the OPMT Web server instead. In the IS Web.config (default C:\Program Files\Tungsten\TotalAgility\Agility.Server.Web) set `CoreIntegrationServicesLocation` in `<appSettings>` to the OPMT Web server machine name.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Thread pool monitoring, anti-CSRF and cookie settings (Chapter 5: Edit the TotalAgility configuration settings)
| Setting (file) | Default | Purpose / Configuration Utility name |
|---|---|---|
| `CoreWorkerThreadPoolMonitoringIntervalInSeconds` (Agility.Server.Core.WorkerService.exe.config) | 60 | Frees automatic-activity threads held by long-running taken activities that were reset on timeout. Utility: **Thread Pool Monitoring Interval** on the **Core Worker** tab. Restart Core Worker after manual edit. |
| `TargetHostName` (Web.config) | not stated (sample shows a placeholder) | FQDN of the Web server; anti-CSRF origin/referrer validation, failing requests are terminated. Utility: **Anti-CSRF Target Host Name**. |
| `TargetPortNo` (Web.config) | sample shows 443 | Website port. Utility: **Anti-CSRF Target Port Number**. |
| SameSite in `<hostCookies>` (Web.config) | not stated | Set Strict or Lax to help prevent CSRF. |
| `UseHostPrefixForCookies` (Web.config, Web or combined Web/App server) | make sure it is true | Prefixes cookie names with "__HOST-" (same-domain, HTTPS-only cookies). Utility: **Use Host Prefix for Cookies** on the **Web** tab. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Launch and uninstall the Integration Server (Chapter 10: Launch TotalAgility Integration Server; Chapter 11: Uninstall TotalAgility Integration Server)
- Launch: https://[host or IP]/TotalAgility/Designer/default.htm, sign in with the tenant credentials used during installation; or Start > All Programs > Tungsten TotalAgility > Designer.
- Uninstall removes the application, not the databases. Silent uninstall also removes applied fix/service packs and the whole application; reinstall needs the base version plus patches.
- Silent: `Setup.exe /Silent/U` (summary log on desktop, error log in \\ProgramData\Tungsten\InstallationLogs, result in event log). Wizard: Start > All Programs > Tungsten TotalAgility > **Uninstall or Repair Tungsten TotalAgility** > **Uninstall**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Upgrading the Integration Server (Chapter 12: Upgrade process)
No direct upgrade to 2026.4: first upgrade to 2026.1 (required base), then to 2026.4.
| Method | How |
|---|---|
| Silent | Elevated prompt at Setup.exe root: `Setup.exe/Silent/Upgrade`. Errors: TungstenTotalAgilityInstallErrorLog.txt on the desktop. |
| Silent via AutoUpgrader | In Program Files/Tungsten/TotalAgility/CoreWorkerService: `TotalAgility.AutoUpgrader.exe IntegrationServer /Silent <path to IS silent config>`. Errors: TotalAgilityAutoUpgradeSilentLog.txt on desktop. |
| Interactive | IntegrationServerInstall\Setup.exe, follow the wizard. |
| AutoUpgrader (OPMT upgraded ahead of IS) | Restart the Core Worker service on the IS; a version compatibility check writes an event-viewer error if OPMT and IS versions differ. Configure auto upgrade in the Tenant Management System, run TotalAgility.AutoUpgrader as administrator, **Start**: the IS zip is fetched from the repository set in Tenant Management into ProgramData/Tungsten/SetUp, extracted, the installer runs, then deletes the zip. Errors: AutoUpgradeErrorLog.txt on desktop. Supported from TotalAgility 8.1.0 and higher. |
- On upgrade the installer restores all existing AppSettings and all existing Security Bindings.
**Gotchas:** when the OPMT deployment has been upgraded and the IS has not, restarting the Core Worker service on the IS runs a version compatibility check and writes an event-viewer error if the versions differ; the guide's remedy is the AutoUpgrader (it does not state whether the IS keeps working with a mismatch).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Troubleshooting (Chapter 13: Troubleshooting)
- The IS creates an application pool named TotalAgility AppPool; an existing pool with that name may break install or upgrade.
- **Integrations** > **Linked servers** in Advanced Studio shows an unknown error because client certificates are not supported with TLS 1.3 on IIS. Fix: IIS Manager > Default Web Site > **Edit Bindings** > https > **Edit** > tick **Disable TLS 1.3 over TCP**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf
