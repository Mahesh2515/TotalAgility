# Other connectors: CRM content signing

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Microsoft Dynamics CRM / Dynamics 365 CRM integration (Chapter 6: TotalAgility and Microsoft Dynamics CRM integration)
- OpenText Content Manager integration (Chapter 7: TotalAgility and OpenText Content Manager integration)
- Communications Manager and SignDoc integration (Chapter 8: Tungsten Communications Manager integration; Chapter 9: Tungsten SignDoc integration)

## Microsoft Dynamics CRM / Dynamics 365 CRM integration (Chapter 6: TotalAgility and Microsoft Dynamics CRM integration)
Same steps for Dynamics CRM and Dynamics 365 CRM; needs administrator rights. Installer fields: **CRM Server** (IP or machine name), **CRM Port**, **Use SSL** (default: clear), **Domain**, **Username**, **Password**. Finishing registers the Event Handler in CRM and places files in the GAC.
- Web.config: add Enterprise Library 5.0.505.0 `exceptionHandling` and `loggingConfiguration` sections (event log listener, source "Total Agility", policy "Agility Exception Policy") for event handler support.
- CRM virtual directory Web.config: `basicHttpBinding` "BasicHttpBinding_Service" (10-minute timeouts, max sizes, `TransportCredentialOnly`, client credential None) and client endpoint `CoreIntegrationEventServiceEndpoint` (contract `Agility.Server.Core.Model.Interfaces.Services.IIntegrationEventService`) pointing to http://<TotalAgility server>/TotalAgility/Services/Core/IntegrationEventService.svc.
**Gotchas:** fix line breaks when copying XML from the guide. Where the installer is launched from is Not stated in the docs (chapter starts at "Select Next").
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## OpenText Content Manager integration (Chapter 7: TotalAgility and OpenText Content Manager integration)
Prerequisites: OpenText Content Manager server installed (installer stops otherwise), .NET Framework 4.8, TotalAgility (optional).
1. On the Content Manager server, run \\ContentManagerInstallation\Setup.exe as administrator to install TotalAgilityCMCommunicatorService components.
2. Edit C:\Program Files\Tungsten\TotalAgility\TotalAgilityCMCommunicatorService\Web.config: if TotalAgility is remote, set the "BasicHttpBinding_TrimCommunicatorService" binding (security mode "Transport" if TotalAgility uses SSL); set `TrimDocumentRecordType`, `TrimFolderRecordType` (from Content Manager **Manage** > record type > **Containment** > **Container Level**) and `WorkGroupServerName` (server computer name).
3. In Content Manager: **Context Administration** > **External Links** > **New External link** > **Generic add-in (.NET)**; **.NET Class Name** `ContentManagerIntegrationEventHandler`; assembly `Agility.Server.Integration.ContentManager.dll` (default folder C:\Program Files\Micro Focus\Content Manager); tick **Add-In supports a multi-threaded environment**; on **Usage (Record)** select **Document** and **File Folder**.
4. In trim.exe.config add Enterprise Library logging/exception sections and the `CoreIntegrationEventServiceEndpoint` client (client credential Windows) to the TotalAgility IntegrationEventService.svc. With separate Web/App, use the App server name.
**Gotchas:** install creates `CMIntegrationAppPool` with local system identity; this errors when Content Manager is remote, so change its identity to an account with Administrator permission. Close Content Manager before uninstalling the components (Control Panel > Tungsten TotalAgility Content Manager Integration Components > Uninstall).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf

## Communications Manager and SignDoc integration (Chapter 8: Tungsten Communications Manager integration; Chapter 9: Tungsten SignDoc integration)
- Communications Manager (TCM): in Agility.Server.Web Web.config replace the placeholder {http://tcmserver:port} with http(s)://<TCMServer>:<Portnum>. The key name is Not stated in the docs.
- SignDoc: configure the SignDoc server to call back to the relevant TotalAgility server when signing completes; configurable per SignDoc account so one SignDoc server can call back to multiple TotalAgility servers. Details: "Integrate TotalAgility with SignDoc" in Advanced Studio Help.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityIntegrationServerInstallationGuide_EN.pdf
