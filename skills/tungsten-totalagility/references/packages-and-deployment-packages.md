# Packages and deployment: Packages

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Packages: concept, contents and exclusions
- Package designer modeling bar and Overview tab
- Create a package and configure properties
- Add items to a package
- Deployment configurations (per-environment values)
- Deploy a package to a deployment server
- Compare and deploy a package
- Patch packages
- Miscellaneous files
- Ch. 12 Packages: overview and export format
- Ch. 12 Packages: Items that can and cannot be included in a package
- Ch. 12 Packages: Manage packages (associated items, deployment configurations, protection)
- Ch. 12 Packages: Miscellaneous files
- Ch. 12 Packages: Solution rollback
- Ch. 12 Packages: Patch package

## Packages: concept, contents and exclusions
A package is a saved, versioned definition of solution items (processes, forms, DLLs, resources, data, monitoring, system items, sub-packages, miscellaneous files) that can be exported repeatedly and moved between deployments. Every save creates a new version. Export is a ZIP; on extraction the contents are organized into subfolders, with file names that match those used in Advanced Studio; part of the data is proprietary and encrypted.
**Where:** **Packages** > **Packages**
Can include:
| Group | Items |
|---|---|
| User interface | Form templates, Navigations, Themes, Style sheets, Images, Sites, Custom pages |
| Capture | Folder types, Field formatters, PDF generation profiles, Separation profiles, Scan/VRS profiles, Document conversion profiles, Import connections, Import sources, Field validators, Capture control layouts |
| Resources | Individuals, Groups, Personas, Work allocation rules |
| Queries | Job queries, Work queue queries, System queries |
| Packages | Packages, Miscellaneous files |
| System settings | DLLs, Job schedules |
| System data | Checklist templates, Checklist items, Data models, Document templates, Lookups, Regular expressions |
| Monitoring | Alerts, Events, Targets |
| Deployment configuration | Global variables, Web services, Device settings, Transformation settings, Export connectors |
Plus commonly used items: processes, cases, case fragments, business rules, custom services, custom service groups, extraction groups, classification groups, forms, categories.

Cannot include:
| Area | Excluded |
|---|---|
| Resources | Category; external resources; personas, supervisors, members of group resources; supervisor, persona, working group, associated groups of individuals; security roles |
| Capture | Currency codes; resources and processes for entities; resources and forms for extraction groups and folder types; server variables in the definition; PDF generation, Scan/VRS, Separation profiles when "Include items associated with categories" is selected |
| Queries | Resources and processes for job and work queue queries (queries overwritten on import only with Overwrite non-versioned items) |
| System | Category; parent category and resources of a category; process and server variables of job schedules |

Management: auto-add associated items of processes, forms, categories (existing items overwritten); exclude items; add by date range or tags; upgrade by importing a new version (non-versioned items overwritten if present); compare; copy, lock, unlock, delete; access permissions; deployment configurations per environment; deploy to deployment server; GitHub.
Protection: protectable types are Processes, Forms, Form templates, Business rules, Classification groups, Extraction groups, Folders. On the target, protected items cannot be opened or modified (can still be packaged), maintenance access cannot be granted or changed, and classification/extraction groups cannot be viewed in Transformation Designer.
**Gotchas:** No duplicate items in a package. After a TotalAgility upgrade all existing items are treated as unprotected. On the target server the package configuration does not retain protected settings even though items stay protected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/c_packages.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packadditems.html

## Package designer modeling bar and Overview tab
| Tab | Purpose |
|---|---|
| **File** | **Info** (Last modified by, Last modified date, Version, GitHub folder name), **Version history** (resource, date, comments per version), **Save**, **Export**, **Close** |
| **Package** | Build the package |
| **Deployment configuration** | Per-target values for server/global variables, web services, device settings (Tungsten Front Office Server settings), transformation settings, export connector settings |
| **Export options** | Include/exclude export options |
| **Overview** | All items plus associated items; totals per artifact type; filter only, cannot add or remove; search by item/date or tags |
| **Close and unlock**, **Close** | Close with or without unlocking |
| **Check in** | Check a checked-out package in to GitHub |
| **Save** | Save |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/c_packagemodelbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/c_packageoverview.html

## Create a package and configure properties
**Where:** **Packages** > **Packages** > **New** (opens new browser tab).
Steps: set properties > add items > export options > optional deployment configuration > save (saved to your working category and locked by default) > **Close** (stays locked) or **Close and unlock**. Opening an existing package refreshes its associations automatically.
General tab:
| Field | Default / notes |
|---|---|
| **Name** | Name for the package (whether it is mandatory is Not stated in the docs). When a new package is added to GitHub directly, the name cannot contain special characters |
| **Description**, **Comments** | Optional |
| **Category** | Your working category. Includes DocAI and Management Console sub-categories under TotalAgility Forms; Management Console only on on-premise (not multi-tenant or Azure) |
| **Include items associated with categories** | Clear. Pulls in category and accessible subcategories. Not on patch packages |
| **Protect all items in the package** | Clear. When on, nothing can be unprotected |
| **Include role members** | Clear for new packages; selected for older packages with "Include items associated with processes"; only available when that option is on |
| **Include devices** / **Include device profiles** / **Include device settings** | Clear. Device Manager data into the Tungsten Front Office Server package XML |
Maintenance access tab: **Name** (group or individual), **Type**:
| Type | Rights |
|---|---|
| **Full control** | Create, modify, delete, change permissions. Everyone has it by default |
| **Read/Write** | Open and modify items, no permission changes |
| **Read** | View only |
Languages tab: **Add** languages (or **Add all**) for runtime language access.
**Gotchas:** Importing a package or upgrading TotalAgility resets package maintenance access to Everyone / Full control. Same property procedure applies to patch packages (content settings excluded).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packagenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packageprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packageaddtogit.html

## Add items to a package
**Where:** package **Package** tab > **Add** list (common items, or group > item type) or **Search**.
Search modes in **Add items** dialog:
- **Item/Date**: **Category** (default working category), **Artifact** (default All; All, Capture, Custom service groups, Miscellaneous files, Monitoring, Packages, Queries, Resources, System, System data, User interface, Workflow), **Last modified** (default One week; all, since date, between dates, today, one week, this month, this year) > **Search** > select or **Add all**.
- **Tags**: **Add** tags > **Search** > select.
Protect: check per artifact or **Protected** header box.
- Adding a process/form brings its custom service per association settings; data models can be added directly. Adding a process with a skin brings all skin items including export connector config.
- Patch packages have an extra Workflow group (e.g. Skins) and export no associated items: only items explicitly added.
- Protected items on an imported target are listed via system settings protected items search.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packadditems.html

## Deployment configurations (per-environment values)
Defines override values for a deployment target (e.g. production) applied at export, import or deploy.
**Where:** open package > **Deployment configuration** tab > **New** > **Name**, optional **Description**, then tabs under **Configuration** > **OK** > **Save**. Edit by selecting the configuration (**Edit deployment**); delete from its context menu.
| Tab | What can be changed |
|---|---|
| Server variables and Global variables | **Value** via **Update** |
| Web services | URL; **Endpoint URL** (Yes) to change execution location without regenerating proxy DLLs; **User credentials** (Yes) with **Username**, **Password** |
| Device settings | **Override** kept selected, **Value** |
| Transformation settings | **Value**; **Include training sets** (default Selected) |
| Export connectors | **Value** (URL), default username, password, without changing document type; **Update '{0}' value for all instances with the same value** |
Changed settings show in blue.
**Gotchas:** Endpoint URL must be the service location, not the WSDL link, and only works for SOAP and WCF, not RESTful. At deploy time the default **Deployment configuration** is Base.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packdeployment.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packagedeploytodepserver.html

## Deploy a package to a deployment server
Exports the package with values and imports it on a pre-configured deployment server with import options, in one action. Also driven by deployment schedules.
**Where:** **Packages** > **Packages** > context menu > **Deploy package** (new tab, **Deployment** tab).
1. **Deployment configuration** (default Base).
2. **Deploy to**: a configured deployment server.
3. **Execute test plans** (default selected): deployment only succeeds if all test cases pass; on failure deployment stops and **Results** shows map name, status, reason.
4. Filter by **Artifact** (default All).
5. **Import options** tab: set options (below). 6. **Deploy**.
Deployment import options: **Security tokens**, **Security roles**, **Security role members** (Form import options, each default Clear); **Overwrite all** (default Clear) or individually Role members, Server variables, Global variables, Web service references, Devices, Device profiles, Device settings (Overwrite options, individual defaults not stated); **Connector mappings** (Capture, default Clear); **Overwrite** (Non-versioned items, default Clear).
Results and audit (the page describes these for a deployment schedule that reaches its next due date): failures show errors and warnings in **Results**; audit log entries under the package category for success and failure; with multiple servers, a failure on one is logged and deployment continues to the next. Notification process creates a job on failure, and on success only if **Notify on success** is set on the deployment schedule. Rollback via **Rollback solution** if **Allow solution rollback** is on.
**Gotchas:** If an export connector setting has no connector name, value overrides do not work as expected (not uniquely identifiable).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packagedeploytodepserver.html

## Compare and deploy a package
Compare the local package with the target deployment server before deploying.
**Where:** **Packages** > **Packages** > context menu > **Compare and deploy** (**Compare deployment** page, **Compare** tab).
- Select **Deployment configuration** (default Base) and **Deploy to** server; summary shows name, artifact, version, last modified on both sides; new artifacts green, different ones red.
- **View** list: Total (default), new, different, same; combine with **Artifact** group filter.
- **Execute test plans** default selected (same pass-all rule).
- **Import options** tab; a deselected item is not imported, nor its associations. **Deploy**.
**Gotchas:** Associations are imported on deploy. Comparing against a removed server gives an error. Audit log entry is recorded; rollback as above.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packcompareandeploy.html

## Patch packages
A simplified package for shipping a fix (single items) without redeploying the whole solution.
**Where:** **Packages** > **Patch packages** > **New** (new tab) > properties (same as package, minus content settings) > add items > save (working category, locked by default) > **Close** or **Close and unlock**.
- No deployment configuration, export options, overview or content settings.
- Only explicitly added items are exported; no associated items. Extra Workflow group lets you add item types such as Skins.
- Export directly from the list: the step of choosing a deployment type is skipped, because the deployment configuration tab is not available for a patch package. The Work with packages page says the same procedures (modify, export, copy, unlock, deploy, delete) apply to patch packages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/c_patchpackage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_createpatchpackage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packworkwith.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packadditems.html

## Miscellaneous files
Supporting files (e.g. installation guide) carried in a package.
**Where:** **Packages** > **Miscellaneous files** > **New** (**Upload miscellaneous files** dialog): **Category** (default working category), **Browse** (multiple files), **Overwrite existing files**, **Description** (max 255 characters) > **Save** > **Finish**. Maintain: select file (**Edit miscellaneous file**: only category and description editable); context menu **Delete**, **Download**.
- Types: MS Word, MS Excel, PDF, ZIP, PPT. Max 30MB per file; 20 MB recommended.
- On package import they go to the store by default; on re-import of an existing package they are overwritten only if non-versioned items overwrite is selected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/c_packagemiscfile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packagemiscnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packagemiscmanage.html

## Ch. 12 Packages: overview and export format
Packages predefine and organize solution items (processes, forms, DLLs, resources, data, business monitoring components, system elements, other packages, miscellaneous files such as an installation guide) and move them between deployments with all contents.
- Every save creates a new package version.
- You can export the latest version of all items at once; the package definition is saved so the same items can be exported repeatedly.
- Export produces a ZIP file; extracted, contents are in subfolders with file names matching those in Advanced Studio; a subset of the data is proprietary and encrypted.
**Gotchas:** duplicate items cannot be included in a package, but you can delete any referenced item.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 12 Packages: Items that can and cannot be included in a package
Can be included:
| Group | Items |
|---|---|
| User interface elements | Form templates, Navigations, Themes, Style sheets, Images, Sites, Custom pages |
| Capture elements | Folder types, Field formatters, PDF generation profiles, Separation profiles, Scan/VRS profiles, Document conversion profiles, Import connections, Import sources, Field validators, Capture control layouts |
| Resources | Individuals, Groups, Personas, Work allocation rules |
| Queries | Job queries, Work queue queries, System queries |
| Packages | Packages, Miscellaneous files |
| System settings | DLLs, Job schedules |
| System data | Checklist templates, Checklist items, Data models, Document templates, Lookups, Regular expressions |
| Monitoring elements | Alerts, Events, Targets |
| Deployment configuration (when creating a new deployment) | Global variables, Web services, Device settings, Transformation settings, Export connectors |
(Processes and forms are named in the overview; the list above is the guide's own list.)

Cannot be included:
- Resources: category for all; external resources; personas, supervisors and members of group resources; supervisor, persona, working group and associated groups of individual resources; security roles.
- Capture data: currency codes; resources and processes for entities; resources and forms for extraction groups and for folder types; server variables in the definition; PDF generation, Scan/VRS and Separation profiles if the **Include items associated with categories** option is selected.
- Queries: resources and processes for Job query and Work queue query.
- System: category for all; parent category and resources for the category; process and server variables for a job schedule.
**Gotchas:** on import, Job, Work queue and System queries are overwritten only if the **Overwrite Non-versioned items** option is selected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 12 Packages: Manage packages (associated items, deployment configurations, protection)
- Automatically add all or selected associated items of processes, forms and categories (existing items are overwritten); exclude items; quickly add common items or items changed in a date range. Package data is saved directly to the database on save.
- Upgrade by importing a new package version: non-versioned items (checklists, lookups, Scan/VRS profiles, PDF profiles, custom pages, localization strings, personas, formatters and others) are overwritten if they exist on the target.
- Compare a package with the system package or other packages to highlight new or modified items. Copy, open, modify, lock, unlock, delete.
- Access permissions: only users with at least Read permission can view a package.
- Export, and import whole packages or selected items.
- Deployment configurations per environment (test, production) to customize global variables, server variables, web service integrations, device settings (Tungsten Front Office Server settings), transformation settings and export connector settings; during import values can be overwritten according to the selected deployment type.
- Deploy packages to a deployment server (see Ch. 11 in part 2).
- GitHub: add package definitions and contents, check out latest versions, commit changes.
- Protect items from viewing or modification when imported into another machine. Only Processes, Forms, Form templates, Business rules, Classification groups, Extraction groups and Folders can be protected. On the target, protected items cannot get maintenance access granted, cannot be opened or modified (but can be included in a package), their maintenance access cannot be changed after export/import, and classification/extraction groups cannot be viewed in Transformation Designer. Source server items are unaffected.
**Gotchas:** on upgrading TotalAgility all existing items are treated as unprotected. On the target server the package configuration view does not retain the protected settings, even though the items stay protected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 12 Packages: Miscellaneous files
Supporting documentation (installation guide etc.) in the package. File types: **MS Word**, **MS Excel**, **PDF**, **ZIP**, **PPT**.
**Gotchas:** uploads up to 30MB are supported, but up to 20 MB is recommended. On import, miscellaneous files go to the store by default (you can save them locally). Importing an existing package overwrites its miscellaneous files only if overwrite non-versioned items is selected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 12 Packages: Solution rollback
Rolls a package back to its previous version if an error occurs on import or deployment. Available on the package import and deployment screens and in the auto-import and deployment APIs. With the option selected, on error: newly added items are removed; imported versioned items are removed leaving the original version; updated non-versioned items are replaced with the original version.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 12 Packages: Patch package
Simplified package to deploy a fix as individual items instead of the whole solution. No deployment configuration, export options, or overview or content settings. On export, no associated items are included; only items explicitly added are exported.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
