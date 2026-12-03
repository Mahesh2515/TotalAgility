# Packages and deployment: Import export

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Deploying a TotalAgility Studio solution
- Import: overview, file types, size limit
- Import a process (standalone process ZIP)
- Import a form
- Import and export languages (translation packages)
- XPDL to TotalAgility mapping
- Import a package
- Additional package import rules (conflicts, what is carried)
- Solution rollback
- Import a benchmark test
- Export: overview
- Export a process
- Export a form (Advanced Studio: Packages, Import, Export, System part 1/2)
- Export a package
- Export a test suite and benchmark tests
- Package export options
- Work with packages (modify, export, copy, delete, unlock, versions)
- Compare packages (and import from the compare page)
- Solution rollback setting
- Export a form (Advanced Studio: System data, Benchmarking, Glossary part 1/2)

## Deploying a TotalAgility Studio solution
Solutions built in TotalAgility Studio can be deployed (or compared then deployed) to another server from Advanced Studio.
**Where:** **TotalAgility Studio > TotalAgility Studio** › solution context menu › **Deploy** or **Compare and deploy** (opens a new tab listing all artifacts plus the solution entry).
- **Deploy to**: a pre-configured deployment server (Configure a deployment server).
- **Execute test plans**: selected by default; runs test cases of the solution's processes.
- **Artifact** filter (default All); **Import options** tab (deselected items and their associations are not imported); **Results** tab shows errors/warnings.
- Compare view: **View** filter (default Total) for new (green), different (red) and same artifacts; filter per artifact type (e.g. Capture).
- Failed deployment writes an audit log entry. With the **Allow solution rollback** system setting, a **Rollback solution** button appears on error; rollback can be retried or cancelled and is audited.
**Gotchas:** If the solution exists on the target with the same name its content is imported; if the target has a higher version you get "A Workflow with a higher version already exists, and therefore could not be imported." Details of the tabs live under package deployment pages (outside this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/TAApps/c_quickapps.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/TAApps/t_qaworkwith.html

## Import: overview, file types, size limit
Moves artifacts between TotalAgility installations (for example dev to production). The item type imported is decided by the file you pick.
**Where:** **Import** (Import page, **File to import** box: browse or drag a file)
- Only ZIP and XPDL files are supported.
- Max import file size: default 2000 MB, set by **Package Content Max Size in MB** on the **Streaming** tab of the **Configuration Editor** tool. Over the limit, an error appears and the file is refused.
- XPDL: versions 2.0 or 2.1, SIMPLE conformance class only. An .xpdl file becomes a process map; resources defined in it are created; unsupported nodes become synchronous nodes.
- Importable item kinds on this page set: process, form, languages (translation zip), package, benchmark test (KB and AI).
**Gotchas:** On a split Web/App deployment, simultaneous package imports are capped at 100 concurrent Web-to-App connections by default. Change `maxconnection` in the `<connectionManagement>` element of `Agility.Server.StreamingService.exe.config` (in the Streaming service exe folder).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_import.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importprocess.html

## Import a process (standalone process ZIP)
**Where:** **Import** > choose file; message "The file you have selected contains a process." then import options appear > **Import**.
Rules:
- Only unlocked maps can be imported, unless locked by the importing user.
- Only a higher version than the one on the system can be imported; lower versions are refused.
- Work queue automation rules (decision tables) come along, but their resources do not; config still works if resources with the same IDs exist on the target.

Items imported automatically with the process:
| Item | Behaviour |
|---|---|
| Functional access, default usable, workflow rules, business rules, custom services, work types, .NET dlls | Imported (no extra detail) |
| Test plan | Imported if it was exported with the process |
| Web services | Web service category created if missing. Same ID as existing: imported one is used. Can also be imported separately |
| Activities | Includes capture activities Extraction, Classification, PDF Generation, Online Learning, Scan, Validation, Verification, Document Review |
| Roles | For a new version of an existing map, you can choose to overwrite role members |
| Checklist templates | Same name exists: option selected replaces all elements; cleared adds imported elements to existing template. No match: added as new |
| Entities | Same name: can overwrite. Multilingual lookup content imported with the entity |
| Lookups | Same name: can overwrite |
| Profiles | For capture-enabled maps, associated profiles imported even if absent |
| Thread pools | Same ID as existing: imported one is used |
| Variables | Existing server variables are NOT overwritten. Process variable vs server variable differing only in type = "Clashing" variable warning. Capture-enabled process also imports document/folder variables set as initialization variables. Upgrading from earlier version: "Clear on archive" defaults to false |
| Checklist items | Same name: existing item overwritten; else added |
| Classification group, extraction groups, document types | Imported even if absent, into Default category unless you select **Category** |
| Predictive model | Weighting and score calculation imported with the selected version; Evaluate score settings on activities too |

Optional items:
| Option | Behaviour |
|---|---|
| **Categories** | Only available if categories were exported with the map |
| **Resources** | Worker resource with same User ID or Resource ID: existing used. Non-worker resource or category with same name and type or Resource ID: existing used. Resource without active email + **Unique Email Enforcement** = Yes: error. New resources are added to existing groups, regardless of "Overwrite non-versioned items" |
| **Group resource members** | Only enabled if Resources selected |
| **Connector mappings** | Imports export connector mappings (and skin export connector configs for template processes). All export connectors must be installed on the target, else error and the process is not imported |

Overwrite defaults: work types, role members, checklist templates, entities, lookups and profiles (Scan/VRS, PDF generation, Separation) are overwritten by default. Page renditions and reporting tags are optional overwrites; when overwritten, the target ends up with only the incoming renditions (target set replaced, not merged).
**Gotchas:** Warnings (e.g. variable clashes, missing web services) still allow import; errors block it until fixed. Maximum limit of the extraction and classification group: 500MB on Azure and On-Premise Multi-Tenancy (configurable via `MaxCaptureProjectSize` in Web.config of TotalAgility Azure), 2GB on On-Premise.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importprocess.html

## Import a form
**Where:** **Import** > file; message "The file you have selected contains a form."
Optional include items: Header form, Navigation, Global variables (imported by default), Business rules, Security tokens, Security roles, Security role members, Lookups, Entity definitions, Scan profiles.
- Custom services and data models used by the form are imported automatically.
**Gotchas:** If the same form version already exists, a warning is shown and the form is not imported.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importform.html

## Import and export languages (translation packages)
Export builds a translation ZIP for external translation; import loads the translated ZIP back.
**Where:** **Export** > **Export** list > **Language**; **Import** > language zip.
Export contents (resx files): selected forms, any existing translated files, and `PackageInfo.xml` (default language name, list of forms and supported languages).
Export steps:
1. **Add** under **Languages to export**, pick languages, **Done**.
2. **Add** under **Files to export**: processes, cases, case fragments, skins, work types, forms, navigation, entities.
3. Optional: Global variables (for forms); SLA, Page renditions, Error codes (for processes). Error codes exports all error codes with translations.
4. **Export**, confirm save to ZIP.
Import: error codes in the file are imported with their translations.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportlanguages.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importlanguage.html

## XPDL to TotalAgility mapping
XPDL 2.0/2.1 SIMPLE conformance import. Key mappings:
| XPDL | TotalAgility |
|---|---|
| Package | Category (new GUID as Category ID; blank name uses ID text) |
| Participants (Resource Set, Role, Resource, Org Unit) | Package level: Worker Groups; process level: Fixed Role |
| Human participant | Package level: Worker Resources; process level: Fixed Role |
| System participant | Not imported at package level; activity treated as automatic |
| Activity with no performer / system performer / unknown type | Synchronization node; unknown resource assigned to Everyone group |
| Extended Attributes / References | Not supported |
| BasicType data fields | Time and Reference become String; Performer type becomes system variable (Previous activity) |
| SchemaType | XML variable |
| ArrayType, DeclaredType, ExternalReference | Ignored |
| Workflow Process | Process map (business process) |
| Duration Unit year/month | Converted to days (x365, x30) |
| Waiting Time | Default Activity lead time for all nodes |
| Version absent | 1.0 (released) or 0.1 (saved) by publication status |
| Deadline | Activity Due Date trigger (asynchronous only); fixed or relative times; variables ignored |
| Tool Activity, Route | Synchronization node |
| Subflow ASYNCHR / SYNCHR | CNJ / CSJ; self-reference, package ref or partial detail becomes Synchronization node |
| Formal parameters | Initialization variables (ID, Name as Display Name, Data Type, Initial Value); IsArray becomes dynamic variable with null value; Description, Length, ReadOnly not supported; Required ignored; inline values not supported |
| Parameter Mode, sync subflow (CSJ) | In to initialization parameter, OUT to output parameter, INOUT to both |
| Parameter Mode, async subflow (CNJ) | In only, to initialization parameter |
| Ignored attributes | Vendor, Created, Documentation, Priority Unit, Cost Unit (package header); Access Level; Working Time; SuppressJoinFailure, EnableInstanceCompensation, AdHoc, AdHocOrdering (process); Status, Start Mode/Finish Mode, Implementation on start/end/ordinary nodes; Lane Performers and Parent Pool |
| Not supported attributes | Codepage, Country key, Responsible(s); activity Start mode, Finish mode, Icon; InstanceDataField; Gateway Instantiate, Marker Visible; transition Description, Extended Attributes, ID; Pool Orientation, Participant; Association ID and Direction |
| Block activity / embedded subprocess | New process plus Create subjob activity in parent |
| Expanded subprocesses | Not supported |
| Transactional subprocess | Limited; "Failed completion (Cancel)" outcome unsupported |
| Gateways XOR/OR | Branching rules; AND split/join become branching rules with condition TRUE; only simple gateways |
| Transitions without condition | Condition TRUE; "otherwise"/"default" becomes default, else last processed transition |
| Pools | New GUID; main pool is primary, other activities become collaboration activities |
| Nested lanes | Not supported |
| Artifacts | Data Object: attachment; Text Annotation: annotation; Group: group artifact (not linkable to activities) |
**Gotchas:** Remote subprocess nodes are not imported as such (use web services). Valid To row says "Need to populate DB with this field" (looks like an unfinished doc entry).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_importxpdlktamapping.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_import.html

## Import a package
Imports all items, selected items, or selected items per group (Artifact). For automated import, the page points to "Automated export and import of packages" in the Tungsten TotalAgility Best Practices Guide.
**Where:** **Import** > **Browse** or drag package zip into **File to import**.
Artifact groups: All, Capture, Custom service groups, Devices, Export Connector, Integration, Miscellaneous Files, Monitoring, Packages, Queries, Resources, System, System data, User interface, Workflow.
Views:
- **Main view**: every item (incl. global variables, server variables, web service references, custom services, custom service groups, package category, field validators, device settings, export connector mappings); clear check boxes to exclude; filter by group via **Artifact** list.
- **Overview**: selected items with associated items; filter only, no add/remove.

Deployment type at import:
| Deployment selected | Deployment not selected |
|---|---|
| Package includes all defined deployments plus values overridden for the selected deployment type | All deployments included, but values for global variables, server variables, web services, device settings and export connector settings are not overwritten |
| Selected items only: only their values overridden from the selected deployment type | Selected items only: base values imported |

Import actions:
| Action | Behaviour |
|---|---|
| **Import** (whole package) | Only imported if package version is greater than the existing package version on target (but see Additional package import rules: same version imports differing artifacts without error). All items imported even if you excluded some |
| **Import selected items** | Only checked items (main package and sub-package) |
| Selected items from one group | Pick group in **Artifact** list, clear exclusions, **Import selected items** |

Options (all default Clear unless noted):
| Option | Group | Effect |
|---|---|---|
| **Do not import associations** | (selected items only) | Imports selected items without associations; warns of "unexpected behavior on the target system" |
| **Security tokens**, **Security roles**, **Security role members** | **Form import options** | Include form security |
| **Overwrite all** | **Overwrite options** | Selects all overwrite items; edit via **Update** in **Action** column of **Artifacts** table |
| Role members | **Overwrite options** | Overwrite role members on target (listed among individual items) |
| **Global variables** / **Server variables** | **Overwrite options** | Overwrite target values; Complex and XML Expression variables cannot be updated. Missing on target: added with provided value regardless |
| **Web service references** | **Overwrite options** | Change URL, **Endpoint URL**, **User credentials** (Username, Password). Missing on target: added regardless |
| **Devices** | **Overwrite options** | Clear = only devices absent on target imported |
| **Device profiles** | **Overwrite options** | Clear = only absent profiles imported |
| **Device settings** | **Overwrite options** | Clear = only absent custom advanced settings imported; **Is overridable** must be selected to override; certificates can be uploaded (e.g. `webdav.trust.all.certificates`). Missing on target: added with the provided value regardless of the overwrite settings |
| **Connector mappings** | **Capture** | When selected, export connector configurations are imported for template processes with associated skins that have export connector configurations and for the configured document type. Overwrite export connector default username, password, value (e.g. site URL) without changing document type; **Update '{0}' value for all instances with the same value** updates every instance of the setting with the same connector type and property |
| **Transformation settings** | **Overwrite options** | Applies when importing a package with a deployment type. Clear = existing transformation settings kept, only additional ones added; selected = the transformation settings from the deployment configuration in the package overwrite those on the target |
| **Overwrite** | **Non-versioned items** | Default No. Overwrites existing non-versioned items (list below) |

Non-versioned items overwritten by **Overwrite**: Checklist, Lookups, Scan/VRS profiles, PDF generation profiles, Separation profiles, Note types, Hotkeys, Work types, Work allocation rules, Events, Targets, Alerts, Themes, Navigations, Sites, Miscellaneous files, Document templates, .NET references, Page renditions, Stylesheets, Images, Custom pages, Localization strings, Job query, Work queue query, System query, Personas, Node colors, Formatters, Import sources, Import connections, Reporting tags, OAuth servers associated with processes or forms. Renditions are replaced, not merged.

Import sources and connections: an import source without an import connection needs one added before import; **Update** in **Action** column lets you pick the **Import connection**.
OAuth servers (for RESTful web services with OAuth in processes/forms): select them in **Artifacts**, **Update**, enter **Client ID** and **Client secret**. After import, edit each OAuth server and authorize it to get valid access tokens.
Rollback: if the **Allow solution rollback** system setting is on and an error occurs, a **Rollback solution** button appears; failures during rollback offer **Retry** or **Cancel**; an audit log entry is written.
**Gotchas:** Values overwritten at import come from the deployment configuration defined when the package was built. At import you can update OAuth **Client ID** and **Client secret** and web service credentials per item.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importpackage.html

## Additional package import rules (conflicts, what is carried)
- Custom services used by forms/processes are imported automatically; a custom service group brings its category, custom services, server variables and web service references.
- Data models imported only if absent or of a higher version.
- Resource extensions: imported ones added to existing.
- Resource group members: only those absent on target are imported.
- Test plans for business process, case definition, fragment, business rule, skin, custom service are imported.
- Decision tables come with the process; resources do not.
- Same package, same version already present: imports without error or warning; differing artifacts are imported. With rollback, the previous package copy is restored.
- Same name, different ID conflict blocks the whole import with an error for: saved Capture control layout, regular expression, import connection, import source, job schedule, work allocation rule, event, target, alert, category (and its items), process, site, theme, navigation, note type, page rendition, reporting tag, checklist data, lookup, thread pool, persona.
- Categories: different name and ID can be added; same name or same ID cannot be added; deleted on rollback.
- Local assemblies: importing forms/processes using a local assembly into a tenant (On-premise multi-tenant or Azure) gives a warning. Individually exported processes/forms do not carry local assemblies; export them in a package to include them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_additionalinfoimport.html

## Solution rollback
Rolls a package back to its previous state if import or deployment errors. Available on package import and deployment screens and on the auto-import and deployment APIs. Requires the **Allow solution rollback** system setting (see System settings).
On error with rollback: new items removed; imported versioned items removed (original version stays latest); updated non-versioned items restored.
Rollback-covered items:
| Group | Items |
|---|---|
| Monitoring | Business events, targets, alerts |
| Versioned | Business processes, cases, case fragments, business rules, custom services, form templates, child packages, skins, test suites, TotalAgility Studio, packages, forms, localization |
| System data | Checklist templates and items, data models, document or activity templates, lookups, regular expressions |
| Process/form | Roles and members, test suites, Export Connector mappings, process notes, tags |
| Capture | Folders, field formatters, PDF generation/separation/scan-VRS/document conversion profiles, Import Connectors, import sources, field validators, control layouts, classification and extraction groups, page renditions, field zoom settings, document variants, training sets, tags, document retention policy, capture project data |
| System | Job schedules, hotkeys, languages, note types, thread pools, node colors, deployment servers, GitHub folder names; any category in the solution is deleted on the target |
| Query | Job, system, work queue queries |
| Integration | Local and in-store .NET assemblies, web service references, custom service groups, OAuth servers |
| User interface | Navigations, themes, style sheets, images, sites, custom pages, security tokens, session variables, security roles, tags |
| Resource | Individuals, groups, external resources, personas, work allocation rules, resource extensions, group members |
| Device | Devices, device settings, device profiles |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_importsolutionrollback.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importpackage.html

## Import a benchmark test
Imports KB benchmark tests and AI benchmark tests (ZIP) so they can run on another setup without re-entering prompts.
**Where:** **Import** > file; message "The file you have selected contains a benchmark test."
- Non-versioned items (prompts, reference answers) are overwritten by default; clear **Overwrite** to keep target values.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importbenchmarktest.html

## Export: overview
Exports processes, forms, languages, packages, test suites and benchmark tests as ZIP files for another installation.
**Where:** **Export** > **Export** list (Process, Form, Language, package, test suite, benchmark test).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/c_export.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportform.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportlanguages.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportpackage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportestsuite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportkbbenchmarktests.html

## Export a process
**Where:** **Export** > **Export** list > **Process** > **Add** under **Files to export** (tabs for processes, cases, case fragments, skins; **Add all**) > **Done** > options > **Export** > **Yes** to download ZIP.
- Locked maps can be exported; all versions or a specific version.
- An active (saved, not released) map should be saved and released first; exporting an unsaved active map shows a message.
Automatically exported: maintenance access, functional access, default usable resources; workflow rules; work types; custom services; data models; web services with category; checklist templates; roles; lookups; server variables; nested process maps; classification group; Scan/VRS, Separation, PDF generation profiles; decision tables (without resources); multilingual lookups of entities; predictive model weighting/score; "Available evaluate score"/"Completed evaluate score"; capture activities (Extraction, Classification, PDF generation, Online learning, Scan, Validation, Verification, Document review).

| Group | Option | Default / behaviour |
|---|---|---|
| General | **Generalized export** | Default not stated. Exports a simplified map runnable without environment: Script/.NET Script and Web Service activities become automatic VB Script activities with script 'Dim a'; dynamic allocation becomes Everyone group; all map settings lost. For Technical Support troubleshooting. Disables .NET references with path. VBSCRIPT not supported on on-premise multi-tenancy |
| General | **.Net references with path** | On. Only .NET references set to Local exported |
| General | **Fragments** | Include case fragments in case definition |
| General | **Skins** | Template maps only; each skin a separate XML; re-import by selecting template XML plus skin XMLs |
| General | **Test plan** | Include parent process test plan |
| Capture | **Capture project data** | On. Documents, folders, classification project data; off = Transformation Designer project data not exported |
| Capture | **Connector mappings** | Export Connector mappings (plus skin configs for template) |
| Resource | **Individuals and groups** | Resources and groups; a resource with a group supervisor exports the group only, not members |
| Resource | **Group members** | Enabled only with resources |
| Resource | **Resource extensions** | Extended values per resource |
| Category | **Categories** | On |
| Category | **Category parentage** | On; parent and sub-categories; requires Categories |
| System | **Page renditions** | If selected, includes page renditions (default not stated) |
| System | **Reporting tags** | If selected, includes reporting tags (default not stated) |
**Gotchas:** Individually exported processes/forms omit local assemblies; use a package. Maximum limit of the extraction and classification group: 500MB (Azure, On-Premise Multi-Tenant; `MaxCaptureProjectSize`) and 2GB (On-Premise).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportprocess.html

## Export a form (Advanced Studio: Packages, Import, Export, System part 1/2)
Only released forms can be exported.
**Where:** **Export** > **Export** list > **Form** > **Add** (or **Add all**) > **Done** > options > **Export** > **Yes** (ZIP).
| Item | Behaviour |
|---|---|
| Header form | Optional |
| Navigation | Optional |
| Global variables | Exported by default |
| Business rules | Optional |
| Security tokens / Security roles / Role members | Cascading enablement; form must have **Security tokens** selected in General properties |
Custom services and data models used by the form are exported automatically. Local assemblies are not exported for individual forms; use a package.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportform.html

## Export a package
Exports a package (with sub-packages) as a ZIP. Only resources with at least read permission can export.
**Where:** three routes: **Packages** > **New** > build > **Export** on package modeling bar; **Packages** list > context menu > **Export**; **Export** > **Export** list > **Package** > **Package** list > optional **Deployment** list > **Export** > **Yes**.
What is carried:
- Associations of processes and forms only if the package has "Include items associated with processes" / "Include items associated with forms" selected; custom services of processes and forms included.
- Process: global and local data models used by its variables. Form: latest version of global data models; local data models inside the form.
- Decision tables come with the process; resources do not.
- Always exported automatically: thread pools, server variables, web service references, field validators, server XML expression variables.
- Custom service group brings its category, custom services, server variables, web service references.
- Skins only if selected as a process export option. Associated reporting tags are exported.
- ZIP folders: images in `Images`; document templates, custom pages, .NET DLLs and style sheets in `Assets`. .NET DLLs only if added to the package manually.
- Device data: per device options, an XML string package is built from the Device Manager database.
Deployment list: default none selected = all deployment configurations exported, base values kept. Selecting a deployment type overwrites base values of global variables, server variables, web services and device settings with that type's values (example: base server variable BaseDB becomes ProductionDB).
**Gotchas:** Errors produce `Error.txt`; some scenarios show a warning and nothing is exported. The page points to "Automated export and import of packages" in the Best Practices Guide for automation; no API is described here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportpackage.html

## Export a test suite and benchmark tests
**Where:** **Export** > **Export** list > **Test Suite** > **Add** (**Add all**) > **Done** > **Export** > **Yes** (ZIP).
Benchmark tests: **Export** list > **Benchmark tests** > **Add**; **KB tests** tab and **AI tests** tab (each with **Add all**). **Categories** and **Category parentage** included by default (clear **Categories** to exclude).
- Exported benchmark tests include prompts and, for KB tests, reference answers. Test results are never exported. A prompt shared by several tests is exported once.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportestsuite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportkbbenchmarktests.html

## Package export options
**Where:** package > **Export options** tab.
| Group | Option | Default / behaviour |
|---|---|---|
| Process | **Generalized export** | Basic process with minimal node configuration |
| Process | **.Net references with path** | On by default |
| Process | **Test plan** | Exports test plans of process/case definition/fragment/business rule/custom service. On import, plans come in but the setting reverts to off on the target |
| Capture | **Capture project data** | Classification and extraction groups, project data, training sets, document variants; off = all capture data excluded |
| Capture | **Connector mappings** | Includes skin export connector configs |
| Capture | **Document retention policy** | Imported retention policy for a document type always overwrites an existing one, regardless of Overwrite |
| Capture | **Document type chunk settings** | Imported into system settings, listed under **Specific Document Type Chunking** in Chunking settings |
| Forms | **Global variables** | On by default |
| Forms | **Security tokens**, **Security roles** | Tokens and role members added |
| Resource | **Resource extensions** | Clear |
| Resource | **Group members** | Clear |
| System | **Note types**, **Hot keys**, **Page renditions**, **Node colors**, **Reporting tags**, **Error codes** | Clear |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packexportoptions.html

## Work with packages (modify, export, copy, delete, unlock, versions)
**Where:** **Packages** > **Packages** (or **Patch packages**); context menu actions.
- Modify: select, edit, save.
- **Export**: from the list without opening, associations are refreshed for the latest item versions before export. Choose **Deployment** type (not for patch packages) > **OK** > **Yes**. `Error.txt` on errors.
- **Copy**: creates "Copy 1 of <package name>".
- **Delete**: not possible if locked by another user.
- **Unlock**: saved packages are locked by default; opening an unlocked package asks whether to lock it.
- **Deploy package**: **Deployment configuration**, **Deploy to**, **Execute test cases** default selected, **Artifact** filter, **Deploy**.
- **Compare and deploy**: see that topic.
- **Versions**: history pop-up (resource, date, comments); previous versions cannot be opened from it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packworkwith.html

## Compare packages (and import from the compare page)
Compare a package ZIP with the system or with another package ZIP, then import directly.
**Where:** **Packages** > **Packages** > **Compare** (**Compare Packages** page) > **Package** (browse/drag ZIP) > **Compare with** (system by default, or **Other package**).
- Side-by-side lists scroll together; version and comments shown; new green, different red; compared by version number or DateTime.
- **Artifact** filter; **View** list (default Total; new, different, same).
- **Import options** tab (all clear by default): **Do not import associations**; Form import options (Security tokens, Security roles, Security role members); Overwrite options (**Overwrite all**, Role members, Server variables, Global variables, Web service references, Devices, Device profiles, Device settings); Capture **Connector mappings**; Non-versioned items **Overwrite**.
- **Import package** (all) or **Import selected items**; summary with errors/warnings; **OK**; **Close**.
**Gotchas:** Only items explicitly added to the package can be selected or deselected (here and on the main import page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packcompare.html

## Solution rollback setting
**Allow solution rollback** (Database, retention and reporting card) enables rolling a solution back when package import or deployment fails. Default Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syssolutionrollback.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_importsolutionrollback.html

## Export a form (Advanced Studio: System data, Benchmarking, Glossary part 1/2)
Only released forms can be exported.
**Where:** **User interface** > **Forms**, form designer **File** > **Export**
**Export options**: Header form, Navigation, Global variables, Business rules, Security tokens (associated with form controls), Security roles, Role members. Output: `<form name>.zip`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formexport.html
