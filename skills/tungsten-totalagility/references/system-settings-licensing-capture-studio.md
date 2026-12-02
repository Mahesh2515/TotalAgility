# System settings: Licensing capture studio

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Capture configurable keys (hotkeys)
- Capture operations (Capture action permissions)
- Query default
- License servers and statistics
- License decrementation
- Capture card (overview)
- Capture groups (Real Time Transformation preload)
- Web Capture Service and thumbnail settings
- TotalAgility Studio: Enabled for use
- Additional settings: database, retention, reporting and utilities
- Additional Capture settings: page renditions and devices
- Additional TotalAgility Studio settings: app status and solution access defaults
- Ch. 11 System: License servers and statistics
- Ch. 11 System: Capture card (Capture groups / Real Time Transformation, Web Capture Service, Thumbnail settings)
- Ch. 11 System: TotalAgility Studio card (Enabled for use)
- Ch. 11 System: Additional settings (Reporting tags, Job clear down, Lock status search, Federated security)
- Ch. 11 System: Additional settings, Capture (Page renditions, Devices), TotalAgility Studio, GitHub

## Capture configurable keys (hotkeys)
Customisable hotkeys for Capture Client commands on Scan, Validation, Verification and Document review forms. Commands cannot be deleted or renamed.
**Where:** **System** > **System settings** > **User behavior** > **Capture configurable keys**.
Key types: Single (CTRL/ALT/SHIFT + key), Double (CTRL then CTRL/SHIFT/ALT + key), and one Pop-up window shortcut (default CTRL; custom keys: Enter, ESC, SPACE, PAGE UP/DOWN, END, HOME, arrows, INSERT, DELETE, F1-F12).
Steps: set **Pop-up window shortcut** > **OK**; double-click a command > set **Shortcut key** to **Single** or **Double** > combination > **OK** > **Save**. **Restore defaults** resets all.
Selected defaults: Complete Activity CTRL then C; Complete and Take Next Activity CTRL then Y; Cancel Activity CTRL then X; Next Invalid Field CTRL then N; Force Valid CTRL then V; Reject Document CTRL then R; Split Document CTRL then D; Merge Document CTRL then SHIFT+M; Scan One Sheet CTRL then S; Scan All Sheets/Import Files CTRL then O; Online Learning CTRL then SHIFT+L; Zoom In/Out CTRL then +/-. Full table (81 commands) on the source page.
**Gotchas:** Changing the pop-up shortcut changes the first part of every double key (CTRL+SHIFT makes Best Fit CTRL+SHIFT, 1). Browser-defined hotkeys (e.g. CTRL+C) are not supported. Get Source File is not enabled for upgraded forms.
Excluded keys:
- Not allowed with a modifier: BACKSPACE (8), TAB (9), NUM_CENTER (12), ENTER/RETURN (13), SHIFT (16), CTRL (17), ALT (18), PAUSE (19), CAPS_LOCK (20), PRINT_SCREEN (44), ';', '=', '-'.
- Cannot be overridden (browser/OS keys, not usable as a configurable single or double key), full list: F1, Alt+F4, Alt+F6, Alt+Tab, Alt+Esc, Alt+E, Alt+T, Alt+A, Alt+D, Alt+F, Alt+H, Alt+Enter, Alt+Z, Alt+X, Alt+C, Alt+V, Alt+Home, Ctrl+F1, Ctrl+F4, Ctrl+[1 to 9], Ctrl+-, Ctrl+=, Ctrl+Tab, Ctrl+Shift+Tab, Ctrl+W, Ctrl+T, Ctrl+O, Ctrl+P, Ctrl+A, Ctrl+Z, Ctrl+X, Ctrl+C, Ctrl+V, Ctrl+N, Ctrl+PgUp, Ctrl+PgDn, Alt+Shift+D, Alt+Spacebar, Ctrl+Shift+F1, Ctrl+Shift+-, Ctrl+Shift+=, Ctrl+Shift+Q, Ctrl+Shift+W, Ctrl+Shift+T, Ctrl+Shift+N, Ctrl+Alt+F1. Hotkey combinations beginning with Shift are not recommended; single sequence hotkeys of Shift + a printable character should not be used (they type into fields). Any hotkey native to the browser may not work, because TotalAgility may not be able to override it.
- Already used by Capture Client (context-sensitive): Ctrl+arrows, Ctrl+Home/End, Alt(+Shift)+arrows/Home/End (move pages/documents), Shift+arrows (extend selection), Tab/Shift+Tab, arrows, Page Up/Down, Esc, Delete, Backspace, Space, Ctrl/Shift+Space, Enter (confirms field).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syshotkeys.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syshotkeysconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syshotkeysexcluded.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syshotkeycombination.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syshotkeysoverridden.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syshotkeysthinclient.html

## Capture operations (Capture action permissions)
Per resource/group permission for each action inside a Capture composite control.
**Where:** **System** > **System settings** > **User behavior** > **Capture operations** > add > **Add user permissions** > choose **Resource** > tick actions > **Save**. Edit via **Edit user permissions**; delete from header.

| Group | Actions |
|---|---|
| Documents | Reject documents, Delete documents, Change document type, Split documents, Split on back page, Merge documents |
| Pages | Reject pages, Delete pages, Rotate pages |
| Folders | Add folder, Delete folders |
| Other | Annotations, Online learning (Validation activity only), Override problems, All other batch editing operations, Mask and redact images |
| SDK only (CaptureDocumentService) | Create documents and pages, Modify/Read document, Confirm fields, Mask and redact images (SDK): `AddPageMaskForField`, `AddPageMaskForRegion`, `GetAllMaskedWords`, `GetAllPageMasks`, `RemoveAllMasks`, `RemovePageMasks` |

**Gotchas:**
- New resources have no Capture permissions by default; Device Users and Designers groups have full access; Administrators group has mask and redact by default.
- Across groups, a restriction in any group wins over a grant in another; a user-level permission overrides group-level.
- At least one resource or group must remain.
- Changing document type loses field-based masking and field data; changing back does not restore it.
- On upgrade, Merge documents is enabled only if All other batch-editing operations was selected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscaptureoperations.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syscaptureactions.html

## Query default
Default job list and work queue query selected at runtime for new users (existing users unaffected; users can change only their own).
**Where:** **System** > **System settings** > **User behavior** > **Query default** > **Job list**, **Work queue** > **Save**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_querydefault.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_setthedefaultquery.html

## License servers and statistics
View primary/backup license servers, add a backup server, generate license API keys, reactivate licenses, view usage and set alert thresholds.
**Where:** **System** > **System settings** > **License servers and statistics**.
Deployment: License servers option is on-premise only. On-premise multi-tenant and Azure: no backup server, no manual (re)activation (automatic).

| Task | Path / settings |
|---|---|
| Backup server and API keys | **License servers**: primary **Name**/**Port** shown; **Configure backup server** (unique Name and Port from purchase); license API key: Name > **Generate** (Value) > **Add**, can regenerate |
| Reactivate | **Reactivate license on primary** / **Reactivate license on backup**: shows Serial number, Product code, Machine ID, Server version; **Activation** = **Automatic** (default) or **Manual** (Activation code) > **Reactivate** |
| View | **Primary server statistics** > **Information** tab: system, station (default 100), volume (default 10,000) licenses; **Show term expired licenses** (Clear) |
| Thresholds | **Thresholds** tab, each off by default: Concurrent full users (100), Concurrent full users - reserve (100), Imaging page count (10,000), Imaging page count - reserve (10,000), Transformation page count (10,000), Transformation page count - reserve (10,000), LLM token volume count (240,000), License expiration (days) (60) |

**Gotchas:** Backup server used automatically when the primary cannot be reached. Thresholds cannot be set for a backup server, nor for reserve licenses on on-premise multi-tenant. Breach is detected by the Monitoring system task and starts a job on the configured exception map. LLM token threshold covers Generative AI, Copilot for Development and Copilot for Insights, not Copilot for Extraction or OCR. When licenses deplete, reserve licenses are used; when all run out, login is blocked. A Scan activity already open can still complete even if volume reaches zero.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscardlicserverstats.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syslicenseservers.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysreactprimlicense.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysreactbackuplicense.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_primaryandbackupserverdetails.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysprimarystatistics.html

## License decrementation
When licenses and volumes are consumed.
- TotalAgility Limited Users system license: anonymous users create jobs or read job properties; one-off charge, no volume.
- TotalAgility Concurrent Full User: one per concurrent login; same user in Advanced Studio and Workspace at once uses two. Usage per category recorded if **Record license usage** is selected.
- Buying annual Transformation or Imaging volume adds 5% non-expiring reserve, used automatically once annual volume is depleted.
- Imaging Page Count: once per page when pages are created (Scan create new job, Scan activity, Web capture/Mobile capture/File upload controls, MFP), ingested (Import Connector, SDK, ScanClient), converted (PDF/Office to pages, image processing creating pages), copied, retained via `CreateJobSyncWithDocuments` / `CreateJobSyncWithDocument`, or when PDFs are generated. Not for image processing without new pages, bar/patch/fixed page separation, linked-server transfer, export, delete.
- Transformation Page Count: once per page for classification/separation configured in Transformation Designer and extraction with any locator except bar code; Office documents with "All text" PDF text extraction mode. Not decremented when classified by bar code or patch code separation. If a bar code locator and other locators are used on the same page, the Transformation volume is decremented but the Imaging volume is not.
- Composite activity: volume charged only for pages that remain after it runs.
- No volume for viewing, validation logic, moving/classifying in Validation/Verification/Document review, transfer between sites, delete, export, importing a non-normalized source file through Import Connector.
- Blank pages removed by Import Connector before the job starts are not charged; separators deleted by the first Classification separation profile are still charged.
- Knowledge base: checks TotalAgility Indexing Page Count Annual volume, deducts page count.
- LLM: tokens deducted in blocks of 100 tokens (one unit) from TotalAgility LLM Token Count 100 Units Annual.
**Gotchas:** Keep at least one Transformation Page Count volume in the license even if unused: license checks run before it is known whether the volume will be used.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysadditionalicenseinfo.html

## Capture card (overview)
Contains **Capture groups**, **Web Capture Service**, **Thumbnail settings**.
**Where:** **System** > **System settings** > **Capture**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscardcapture.html

## Capture groups (Real Time Transformation preload)
Synchronous, in-memory classification and extraction (Real Time Transformation Service), used through the SDK APIs `CreateJobSyncWithDocuments` and `CreateJobSyncWithDocument`. Data can optionally be persisted after processing.
**Where:** **System** > **System settings** > **Capture** > **Configure capture groups** > **Add** under **Capture groups to preload** > pick classification and extraction groups > **Done** > **Save**.
Prerequisites and architecture:
1. Select **Real Time Transformation Service** mode during installation.
2. Dedicated Web/Application servers for real-time processing (can share the existing deployment database) behind their own load balancer.
3. A Transformation Server instance on each of those application servers; sync requests call the local Transformation Server.
4. Optional port change: TS app config `net.tcp://localhost:9001/TransformationServerExternalService` and Web.config key `TSExternalServicePortForSyncProcessing` (value 9001) must match.
**Gotchas:** In this mode the Transformation Server does not poll for capture activities, preloads selected projects, and bypasses folder/document structure validation rules.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscapturegrps.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syscapturegrps.html

## Web Capture Service and thumbnail settings
**Where:** **System** > **System settings** > **Capture** > **Web Capture Service** / **Thumbnail settings**.

| Setting | Default | Notes |
|---|---|---|
| Web Capture Service download URL | not stated | Custom download location for clients |
| Web Capture Service compatibility mode | Clear | Allows older Web Capture Service with newer Scan Client; not recommended; forward compatibility only up to the most recent service pack (8.1.X service does not work with server 2025.2 or newer) |
| Skip alert message | Clear | For mismatched versions; only enabled with compatibility mode |
| Maximum height (thumbnail) | 88 (30 to 800) | Scan create new job form thumbnails; **Reset** restores defaults |
| Maximum width (thumbnail) | 68 (30 to 800) | |

Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syswebcapserv.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_systhumbnailsettings.html

## TotalAgility Studio: Enabled for use
Controls which processes, business rules and custom services are offered to TotalAgility Studio (the simplified Process/Transformation designer for non-technical users) per solution type: DocAI, Workflow, RPA, AI Agent.
**Where:** **System** > **System settings** > **TotalAgility Studio** > **Enabled for use** > **TotalAgility Studio solutions** dialog: add (choose from **Workflow** list > **Add**), edit (select different item > **OK**), delete; then **Save**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscardquickstart.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysquickapps.html

## Additional settings: database, retention, reporting and utilities
**Where:** **System** > **Additional settings** > cards: **Database, retention and reporting**, **Utilities**, **Logon and authentication**, **Capture**, **TotalAgility Studio**, **GitHub**.
- **Reporting tags**: tag added to a process lets Tungsten Analytics for TotalAgility filter reports; name max 50 characters; can be updated or deleted.
- **Job clear down** (permission-based; removes test jobs from the database): **Status** = All / Live / Finished; **Creation date** = All / Since (date) / Between (From date, To date).
- **Lock status search**: find items locked by name, type, resource; unlock so others can edit. New items (e.g. a business process) are locked on creation. Types: business processes (incl. case definitions, case fragments, custom services), classification groups, data models, document variants, extraction groups, folder types, forms, form templates, form variants, job schedules, packages, skins.
**Gotchas:** Job clear down permanently removes live and finished jobs; it is guarded only by the Job clear down ACL (Administrators by default).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysadditionalsettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysdatabaseretension.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysreportingtag.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysutilities.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysjobclear.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysearchlocked.html

## Additional Capture settings: page renditions and devices
**Where:** **System** > **Additional settings** > **Capture** > **Page renditions** / **Devices**.
Page renditions keep several image versions per page (e.g. original plus binarized for transformation).
- **Number of rendition images**: Default 0, Maximum 5; slots PageRendition_1..n beside Page Source Image; reducing the count removes the last rendition. Rename via edit > **Name** > **OK** > **Save** (name shows in toolbar tooltips).
- **Default displaying image**: slot shown by Capture UI; falls back to Page Source Image.
- Configurable on capture-enabled processes and Scan, Image processing, Export, Validation, Verification, Document review, Composite activities; Scan/Validation/Verification/Document review forms support multiple renditions. Permanent redaction on the source also applies to renditions of the same size.
Devices: opens in a new browser tab to manage MFP and mobile device settings (registration, app download/deployment, device profiles). Phone setup: Scan/VRS profile e.g. Mobile Bitonal, Black and white, image enhancement, Deskew, Auto crop, Auto rotate selected; configure email to receive documents back.
**Gotchas:** The Devices page gives its path as System > System settings > Capture > Devices although it is listed under the Additional settings Capture card.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscapture.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syspagerendition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syspagerendition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysdevices.html

## Additional TotalAgility Studio settings: app status and solution access defaults
**Where:** **System** > **Additional settings** > **TotalAgility Studio**.
- **App status search**: search locked apps by **Item name**, **Type**, **Locked by** > **Search**; context menu **Unlock** unlocks the app and its associated items; **Reset** clears.
- **Solution access default settings** (Workflow, RPA, DocAI solutions): **Who can modify this solution** (default Everyone with Full control; types Full control, Read write, Read); **Who can use this solution** (default nobody except the creator); **Allow access permissions to be updated** (Selected).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysapps.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysappstatussearch.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syssolaccessdefaultsettings.html

## Ch. 11 System: License servers and statistics
View license servers, configure backup license servers, activate license API keys, reactivate the license on the primary server (a license about to expire can be reactivated on the primary and backup servers), view primary/backup details, set threshold values for the primary server (not for a backup). If the primary cannot be reached, the backup license is used automatically.
**Gotchas:** License servers option only on TotalAgility on-premise, not on-premise multi-tenant or Azure; there activation is not available in Advanced Studio and the license is reactivated automatically.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Capture card (Capture groups / Real Time Transformation, Web Capture Service, Thumbnail settings)
- Capture groups: synchronous classification and extraction in memory, with an option to persist to the document repository afterwards. Real-time transformation: a Transformation Server mode that does not poll for pending capture activities (synchronous only), preloading of specific Transformation projects (configured in Advanced Studio), bypassing folder/document structure validation rules. You must select the Real Time Transformation Service mode during installation. SDK APIs: `CreateJobSyncWithDocuments` and `CreateJobSyncWithDocument`.
- Web Capture Service: set a custom download URL for installing it on clients; allow forward compatibility when the installed client version is outdated.
- Thumbnail settings: enlarge thumbnails on a Scan create new job form to check scan quality.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: TotalAgility Studio card (Enabled for use)
TotalAgility Studio is a simplified Process Designer and Transformation Designer for non-technical users. **Enabled for use** controls which workflow solutions and processes are available in Studio. Solution types: DocAI, Workflow, RPA, AI Agent.
**Where:** **System** > **System settings** > **TotalAgility Studio** > **Enabled for use** (opens the **TotalAgility Studio solutions** dialog).
Add a workflow: select [icon lost] on the header bar, choose a process, business rule or custom service on the **Workflow** list, **Add**, add more as needed, **Save**. Edit: select the solution, select [icon lost] on the header bar, choose a different process, business rule or custom service, **OK**, **Save**. Delete: select the workflow, select [icon lost] on the header bar, confirm.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Additional settings (Reporting tags, Job clear down, Lock status search, Federated security)
Cards: Database, retention and reporting; Utilities; Logon and authentication; Capture; TotalAgility Studio; GitHub.
- Reporting tags: as under Reporting server (max 50 characters).
- Job clear down: permission-based utility removing live and finished jobs from the database, typically to remove test jobs; only shown with the right permissions.
- Lock status search: find locked items by name, type and locking resource. Items are locked by default when created (for example a business process) so others cannot modify them; **Unlock** lets others edit. Item types: business processes (including case definitions, case fragments, custom services), classification groups, data models, document variants, extraction groups, folder types, forms, form templates, form variants, job schedules, packages, skins. Access is controlled in the Access control list.
- Federated security: TotalAgility uses a federated security system or claim-based identity for authentication across companies or security domains (no configuration details in this part).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Additional settings, Capture (Page renditions, Devices), TotalAgility Studio, GitHub
- Page renditions: several image versions per page (for example original plus binarized or overlaid). **Number of rendition images** (Default: 0, Maximum: 5) creates slots `PageRendition_1`, `PageRendition_2`... besides Page Source Image. **Default displaying image**: slot shown by the Capture UI; falls back to Page Source Image if unavailable. Reducing the number removes the last rendition. A permanent redaction on the page source also applies to all renditions whose size matches the source image.
- Devices: device application settings for MFPs and mobile devices: registration, app download and deployment, device profiles, advanced settings.
- App status search: find apps locked by a resource; force unlock.
- Solution access default settings: default permissions for users/groups to create or modify Workflow, RPA and DocAI solutions.
- GitHub card: integrates TotalAgility with GitHub source control; search items checked out to GitHub by users (with permissions). Settings: Repository, Check out status search. Part 2 ends here; the details continue in part 3.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
