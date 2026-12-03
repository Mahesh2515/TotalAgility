# DocAI Studio: Administration

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- DocAI Studio administration: tiers, deployment types and Integration Server
- DocAI Studio file import settings
- DocAI Studio document conversion and file export

## DocAI Studio administration: tiers, deployment types and Integration Server
What DocAI Studio is, how it is enabled or licensed, and its system needs: Not stated in the docs (this guide only covers import/export administration; the InfoSec Primer only says TotalAgility Standard covers IDP use cases using DocAI Studio).
DocAI Studio Administrator's Guide targets Standard tier administrators who configure DocAI Studio import settings; for cloud customers it covers installing/upgrading Integration Server 2026.4.
- Standard tier users can import files from their on-premise local network for On-Premise, On-Premise Multi-tenant (OPMT) or Azure deployments. Advanced and Enterprise tier customers can also use file import.
- OPMT and Azure: Standard tier users must install the on-premise Integration Server and Message Connector on their network. For Standard tier users the Integration Server gives access to import settings only (all other settings disabled).
- On-premise: no separate Integration Server; import settings live in DocAI Studio (**Settings** > **Import settings**); these integrated settings exist on-premise only.
- File export: configured the same for all deployment types, but OPMT/Azure need the on-premise Integration Server to export; its Windows Service account needs write access to the destination paths.

Integration Server 2026.4 install (summary):
- Prerequisite: install TotalAgility (Integration Server) 2026.1 as base, then upgrade to 2026.4; it cannot be installed directly. Uninstalling 2026.4 also removes the base version.
- Wizard installs Tungsten TotalAgility Integration Server, Utility for Tungsten Export Connector, Tungsten Message Connector. Run `Setup.exe` from the `\TungstenTotalAgility-2026.4_IS` folder, subfolder `\IntegrationServerInstall` (as administrator if UAC is on).
- **Type of Install**: **Web/Application Server**, choose Import Service instances (Instance 2 and Instance 3 for multiple Message Connectors).
- Credentials: must be an existing Integration Server user. Root website: Default Web Site by default.
- **Tenant Information**: **Tenant URL** (from tenant-creation email; Azure example `https://tenantname.cloudserviceURL/`) and **System Session ID** (used for Core Worker authentication in Azure). Web Server-only installs choose Integration Server mode Multi Tenant or On Premise and give the existing Integration Server name or IP.
- Errors logged to `TungstenTotalAgilityInstallErrorLog.txt` in ProgramData under `\Tungsten\InstallationLogs` (path wrapped in source); upgrade restores all existing AppSettings and Security Bindings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityDocAIStudioAdministratorsGuide_EN.pdf

## DocAI Studio file import settings
**Where:** On-premise: DocAI Studio Home page > **Settings** > **Import settings**. Cloud: open the Integration Server (URL https:// + TotalAgility server hostname or IP + /TotalAgility/ + `Designer/default.htm`, wrapped in source, or Start > Tungsten TotalAgility > **Advanced Studio**).
1. **New** import connection; **Name**, optional **Description**; **Active** by default.
2. **Connection mode**: **Direct** recommended. **Enable SMTP server** and **Enable FoIP server** are unavailable in Direct mode; FoIP, SMTP and POP3 need Storage mode.
3. Add Message Connectors (several allowed; messages go straight to TotalAgility, not stored in the connector):

| Field | Notes |
|---|---|
| **Name** | unique |
| **Active** | on by default |
| **Message Connector URL** | URL of the connector |
| **Credential storage** | **Local** (default): Process password (same as Message Connector Configuration; controls import and Passive Inputs display), Administrator password (not shown in Direct mode). **External**: secret names in configured external storage. |

Use **Test connection**, then **Save**.
4. Import sources for Direct mode: **Cloud file**, **EWS**, **External fax server**, **FILE**, **IMAP**, **MS Graph**.
**Gotchas:** With import settings configured you do not need import channels in the solution (**Settings** > **Import Channels**).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityDocAIStudioAdministratorsGuide_EN.pdf

## DocAI Studio document conversion and file export
- Document conversion is required when using file import (not other import channels). Default profiles: **Default - PDF**, **Default - TIFF** (more if configured in Advanced Studio).
- Steps: open solution > **Steps** > **Document Conversion** tab > set **Do you want to convert document(s) before processing?** to Yes > choose **Document conversion profile** > save. Green check = complete, red circle = incomplete. Adds a document conversion activity to the DocAI Studio workflow.
- File export = on-premises archival to file systems. Cloud: the cloud server cannot reach on-premise file systems, so export goes through the Integration Server; no Integration Server settings needed, just the export path in the solution.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityDocAIStudioAdministratorsGuide_EN.pdf
