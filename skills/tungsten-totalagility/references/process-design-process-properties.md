# Process design: Process properties

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Capture process (design steps)
- Process design on the Integration Server
- Process properties (tab list)
- Process properties: General tab
- Process properties: Capture tab
- Process properties: Access tab
- Functional access (process)
- Process properties: History, reporting and execution tab
- Exceptions and exception maps
- Process properties: Maintenance access tab and release approval
- Process properties: Predictive model tab (concept)
- Predictive model: create, evaluate, read the score
- Process properties: Default settings tab
- Process associations
- Process documentation (Word export)
- Process cleanup
- Work with processes (copy, lock, delete, versions, compare, Azure)
- Create a work queue automation rule
- Process properties: Capture
- Chapter 3: Predictive model
- Chapter 3: Access and Maintenance access (process properties)
- Chapter 3: Default settings - Activity defaults, Activity notification defaults, Process variables prefix
- Chapter 3: History, reporting and execution (process properties)
- Chapter 3: Exceptions
- Chapter 3: Process associations, Process documentation, Test plan

## Capture process (design steps)
A business process whose work is document capture: Capture activities plus decisions, annotations, attachments and end nodes.
**Where:** Workflow > process designer; process properties **Capture** tab.
Order of work:
1. Create an extraction group and a classification group.
2. Process properties > **Capture** tab: pick a **Classification group** and enable **Initialize from scan**.
3. Create Folder and/or Document variables and set exactly one Folder or Document variable as initialization variable, otherwise the process cannot be saved.
4. Set the PDF text extraction settings.
5. Add Capture activities; their settings appear on the activity's **Configuration** tab.
6. Release the process.
- To start jobs by scanning, create a **Scan create new job form** (needs a capture-enabled process).
- When generating Activity forms from a Capture process you can generate forms for the manual Capture activities (Scan, Validation, Document review, Verification); one form per activity.
**Gotchas:** Locks happen at document or folder level; the docs refer to the "Folder and document locks" section of the Best Practices Guide (not in these pages).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpcapture.html

## Process design on the Integration Server
On the Integration Server, Advanced Studio offers only Landing page (no quick links or recent items), Workflow (business processes, cases, skins; no business rules, no custom services) and Integration.
- Design an asynchronous process; only these activities can be added:

| Group | Activities |
|---|---|
| Common | .NET, Web service, Data access, Email |
| Capture | Export |
| Tungsten | RPA, SignDoc, TCM compose, TCM distribute, TCM pack |
| Microsoft | SharePoint create site / create folder / add item / delete item / uploader / move item / get document, Dynamics CRM, Exchange Server get attachments, Azure blob storage import / export |
| CMIS | CMIS get document, add document, update document, create folder, check in document, cancel checkout document, find document |
| OpenText | Content Manager Create folder / Add document / Get document |
| Script | Script (not supported on on-premise multi-tenancy), C#, VB.NET |
| Other | RESTful service |

- Activity **Execution** tab: **Thread pool** is forced to "Integration server thread pool" and **Run on integration server** is selected; both read-only.
- Processes/cases/skins created on the main server show Integration-Server-configured activities as read-only.
- Jobs on processes containing these nodes run them using the on-premise integration settings.
**Gotchas:** When debugging activities assigned to an Integration Server pool from on-premise multi-tenant and Azure servers, the activity execution is skipped.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpintegrationserver.html

## Process properties (tab list)
Process properties are grouped under tabs: **General**, **Capture**, **Time and cost**, **Access**, **History, reporting and execution**, **Exceptions**, **Maintenance access**, **Predictive model**, **Default settings**. Each tab has its own topic below.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bpprop.html

## Process properties: General tab
| Setting | Meaning / default |
|---|---|
| **Name**, **Description** | Free text. |
| **Type** | Convert a business process to **Case definition**, **Case fragment** or **Custom service** (one way only; never back). Undo/redo possible until saved. Case definition: process variables become case variables. Case fragment: choose a case map under **Associated Case** > **Case definition**. Custom service: error if unsupported activity types or document set, process events, milestones, roles or states are set. Settings carry over to the new map. |
| **Category** | Defaults to the resource's working category. Exporting a process also exports its category. |
| **Support skins** | Allows skins (different views per product/customer). |
| **Priority** | 1 = highest, 100 = lowest. |
| **Work type** | Custom task list for operational staff. Needs read access to the work type and access to its category. |
| **Synchronous** | All nodes run on one thread; automatic activities only, no manual ones. Default: clear. Not available for case and case fragment maps. |
| **Case completion** | Case maps only (see Case completion topic). |
| **Associated case** | Case fragment maps only: **Case definition** plus **Compatible all versions** (fragment works with all case versions). Associating makes case milestones, variables and roles available to the process. |
| **Process completion** | Process and fragment maps: **Completion process** list; a job starts on that process when a job/case/fragment completes or is terminated. If a case completes with associated jobs set to terminate, the completion process runs for each associated job that has one configured. |

**Gotchas:** Process notes are deleted when the custom service itself is deleted. Best practice for synchronous maps is in the Best Practices Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropgeneral.html

## Process properties: Capture tab
| Setting | Meaning / default |
|---|---|
| **Classification group** | Classification group for the process. Can be set dynamically with a process or server String variable holding the group GUID (copy it from the group's General tab). |
| **Initialize from scan** | Makes the process capture-enabled: allows **Scan create new job form** and **Device create new job form**; runtime starts/restarts/awakens a process when an inbound document arrives; allows saving scanned images as rendition and modifying imported documents. |
| **Separation profile** | Optional; separates documents and assigns folders. |
| **Bar code and patch code detection profile** | Optional. |
| **Scan/VRS profiles** | **Default scan/VRS profile** associated by default; more can be added; first in the list is the default (reorder with arrows). |
| **Device** | Separation profile and Scan/VRS profile used on Device create new job forms. The page contradicts itself on a missing Device scan/VRS profile: it says the default scan/VRS profile settings are applied, and also that image processing is skipped. Test before relying on either. |
| **Scanned image** | **Save as rendition** saves the incoming preprocessed image to the selected page rendition. |
| **Allow modification of imported documents** | Default allows changes to imported eDocs converted to images (also images imported with "Save source file"). Clear **Merge / Split / Delete** and **Rotate / Reorder** to preserve originals. |

PDF text extraction:
| Setting | Options / default |
|---|---|
| **Extraction mode** | **All text** (default, visible + invisible), **Visible text only**, **Automatic** (visible; if empty, include invisible), **Ignore all text layer** (OCR only). |
| **Word separation** | Characters treated as word separators; default "/", ":", "(", ")", "-" and "#" (so "1234/56" = three words). |
| **Maximum number of pages** | Pages whose PDF text layer is read; limits T-Volume usage (by default OCR runs per page and T-Volume is charged per page). |

**Gotchas:** A capture-enabled process can have only one Document or Folder initialization variable, or it cannot be saved. Separation profile, scan/VRS profiles, Device settings, rendition and import-modification settings apply to business processes only, not to cases or case fragments. Pages removed by separation or scan/VRS profiles do not decrement imaging volume licenses.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropcapture.html

## Process properties: Access tab
| Setting | Meaning |
|---|---|
| **Available from and Available to** | Activation window; the process expires after the period; unset = always active. |
| **Job creation form** | Filled automatically if "Update process with associated form" was chosen when generating the Create new job form; can be changed or set to a static value. |
| **Help text** | Plain text or URL. |
| **Owner** | One static individual or group owning jobs; unset = job creator. Usable for dynamic resource assignment and job search; changeable at runtime by the owner or owner's supervisor. Exported/imported with the process, included in process documentation; skins can override it (and export it). |
| **Functional access** | See Functional access topic. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropaccess.html

## Functional access (process)
Who may act on jobs of the process.
| Access type | Allows |
|---|---|
| **Create** | Create a job. |
| **Suspend** | Suspend a job. |
| **Terminate** | Terminate a job. |
| **Restart** | Restart a job. |
| **Place on hold** | Put a job on hold (any user can reactivate a held job). |
| **Customize** | Create custom maps on the current map for a live job; the system makes a new map version and the live job uses it. Process and fragment maps only, not case maps. |
| **View job details** | View job properties; only works when **Restrict job access** is enabled in System > System settings > System > General. |
| **Change Scan/VRS profile** | Change scan/VRS profiles. |
| **Change separation settings** | Change separation settings. |
Steps: add, pick resource/group **Name**, pick **Type**, **Add**.
**Gotchas:** Saved per process version; reverting a map version reverts access. At runtime the latest version's settings apply to all jobs of the process.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropaccessfunctional.html

## Process properties: History, reporting and execution tab
| Setting | Meaning / default |
|---|---|
| **Record history** | Records activity history. On archive, variables with "Clear on archive" (String, Nullable String, Data Object, Dynamic Complex) lose values and tracked change history. |
| **Retain indefinitely** / Retain for | Retention of job history; default 0 years 6 months, minimum 1 day; jobs auto-deleted afterwards (not recoverable). Imports and upgrades keep the earlier setting. |
| **Include in analytics** | Job data picked up by Tungsten Analytics for TotalAgility. |
| **Reporting tag** | Tag for custom report filters. |
| **Capture process** | Marks the process as capture for analytics filtering. |
| **Thread pool** | Controls concurrent activity execution. |
| **Max loop count** | Max executions of an activity in a synchronous job or business rule; default 1000; process value overrides system value; not on case maps. Automatic-activity process: job creation fails at the limit. Business rule node set synchronous with loop count but map not: job created then suspended with a note. |
| **.Net assemblies** | Local and Store .NET assemblies referenced by script activities; exported with the process. |
**Gotchas:** The page also says retention policy can be configured only at the system level (contradicts the per-process Retain fields on the same page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropreporting.html

## Exceptions and exception maps
Exceptions escalate unexpected situations by starting a process map registered for a predefined exception code. Categories: workload exception maps (cost/time tolerance) and system fail exception maps. Server-level assignments apply to every process by default; override per process.
**Where:** process properties > **Exceptions** tab; select an exception, add (or double-click), select **Override server level process**, pick a process or **Create new process** (creates a map with correct initialization parameters and a synchronization node), **OK**, save.
Initialization parameters (add in this exact order):
| Code | Name | Parameters (type) |
|---|---|---|
| EXP0004 | Job Cost Overrun | JOBID (String) |
| EXP0005 | Job Duration Overrun | JOBID (String) |
| EXP0006 | Activity Overrun | TASKNAME, JOBID, RESOURCEID (String), NODEID, EMBEDDED PROCESS COUNT (Short), SUBJOBID (String) |
| EXP0009 | Script Object Failed | EMBEDDED PROCESS COUNT, NODEID (Short), JOBID, SUBJOBID, NODENAME (String) |
| EXP0010 | Process Stalled | JOBID (String). Raised when no live usable resource, no usable resources assigned, exit condition unmet (e.g. all group members excluded), or job active with no live activity after an activity completes. |
| EXP0013 | Activity Due | NODENAME (String), NODEID, EMBEDDED PROCESS COUNT (Short), JOBID, SUBJOBID (String), RESOURCEASSIGNED (Dynamic Complex) |
| EXP0017 | Synchronous Processing Failed | JOBID (String) |
| EXP0018 | No Usable Resources | as EXP0009 |
| EXP0019 | .NET Object Failed | as EXP0009 |
| EXP0020 | Web Service Failed | as EXP0009 |
| EXP0022 | C# Script Activity Failed | as EXP0009 |
| EXP0023 | VB .NET Script Activity Failed | as EXP0009 |
| EXP0025 | Data Access Activity Failed | as EXP0009 |
| EXP0036 | Transfer Activity Failed | as EXP0009 |
| EXP0038 | Automatic Activity Failed | as EXP0009; an activity-specific exception takes precedence |
Also mentioned: EXP0001 (resource inactive too long).
**Gotchas:** For EXP0009, 0018, 0019, 0020, 0022, 0023, 0025, 0036, 0038 the Node Name may be appended as the last initialization parameter to show it at runtime under Initialization Data.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropexceptions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropexception.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropexceptionmaps.html

## Process properties: Maintenance access tab and release approval
Who may maintain the process design.
| Option | Allows |
|---|---|
| **Full control** | Modify process and set permissions. **Everyone** group has Full control by default. |
| **Read write** | Modify, not change permissions. |
| **Read** | View only. |
Steps: add, **Name**, **Type**, **Add**, save.
On release: choose an "Approval process" that delays final release until reviewed; the main process waits pending release. Approval process setup:
1. Initialization variables in order: Process ID, Process name, Version, Resource ID.
2. A .NET activity: assembly `TotalAgility.Sdk.dll`, class `TotalAgility.Sdk.ProcessService`, method `ReleaseProcess`.
3. Map parameters. 4. Release.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropmaintaccess.html

## Process properties: Predictive model tab (concept)
A weighted scoring model over process variables (predictors) to prioritise work. Each predictor value/range gets a weight; a score rule combines them.
Example: variables Score (Long), Gender (String), Age (Long); weights Male 2, Female 1, Age <25 = 4, >25 and <=30 = 3, >30 and <=50 = 1; score rule `Gender + (Age * 2)` gives 8 for a 26-year-old male. The score feeds decisions and work allocation rules. A variable can be added several times with different weights per range.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropredictive.html

## Predictive model: create, evaluate, read the score
**Where:** process properties > **Predictive model** > add on **Weightings** (opens **New weight**).
| Property | Meaning |
|---|---|
| **Variable** | Predictor variable (can be created inline). |
| **Operator** | e.g. **Equals**; **Range** for value ranges. |
| **Value** | e.g. Male, 25. |
| **Weight** | Fixed number. |
- **Score rule**: right-click the rule editor to insert variables (e.g. `Gender+(Age*2)`), then **Validate**.
- When to score: activity properties > **Advanced** tab > **Evaluate score** (evaluates when the activity becomes available or completes); release the map.
- Reading the score: create a process variable of type System with value `JOB_SCORE`; it holds the score. APIs: **GetJobProperties** on JobService (view score), `ActivityService.GetWorkqueue` (filter work queue by score), **Evaluate Score** on JobService (re-evaluate). Details in the API Online Help.
**Gotchas:** Weightings cannot be added for XML and JSON expression variables. Weightings, score rule and per-activity score settings are included in export/import and in process documentation.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropredictiveworkwith.html

## Process properties: Default settings tab
Activity defaults: **Default resources** (Add link) are added to every new manual activity; can be groups, individuals, process roles. Default: Everyone (Group).
Activity notification defaults (email when work is pending; manual activities added afterwards inherit them; activity-level setting overrides only that activity):
| Property | Meaning / default |
|---|---|
| **Send email** | Default: selected. |
| **Send to** | **Group and any assigned users or roles** (group address only) or **Group members and any assigned users/roles** (each member). |
| **Subject** | Variable or static text. |
| **Message** | Body; variable or static. |
| **URL** | Link to where the user takes the activity. |
| **Append associated file** | Appends the associated file name (set on the activity's Inputs/Outputs tab) to the URL. |
Process variables: **Use variable prefix** prefixes process variables with p (pSessionId) and case variables with c (cSessionId).
**Gotchas:** Activity notification works only if the **SYSTEM Process Email Activity** map is installed. Email addresses come from resource configuration.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropdefaultsettings.html

## Process associations
Shows what a process uses and what uses it, to judge change impact.
**Where:** open process/case definition/fragment > Modeling bar **File** tab > **Associations**; **View associations by type** list (default **Process**). Variables: **Variables** > context menu **Associations** (Process and Activity tabs). Milestones: **Milestones** > context menu **Associations**.
Association types:
| Type | Lists |
|---|---|
| Process / Rule | Processes and rules used by this item and processes using it; work queue automation rules used. Links open in a new tab. |
| Forms | Forms used, with activity name; non-TotalAgility forms have no link. |
| Server variables | With activity name where relevant. |
| Resources | Roles (fixed/floating role supervisor and members, job owner), Access (functional, maintenance), Activities (default activity resources, manual assignment, activity job owner), Advanced workflow rules (and exclude resources). |
| Capture | Classification groups (process property, Classification, Validation, Document review, Composite, Scan activities), extraction groups (document type, folder type), separation profiles, Scan/VRS profiles, PDF generation profiles, document conversion profiles, document and folder types. |
| Integrations | CMIS, Exchange, SignDoc, RESTful Open API web service references and more; custom service groups in use. |
| Data models | Data models used; also lists business rules, case definitions and custom services using the model. |
**Gotchas:** Associations display only for saved/released items (concept page) or released items (task page). Select **Refresh** after renaming. Locked items open read-only. Resources tied to milestones, alerts and email activities are not shown. A classification group on an activity with "Inherit from process" shows only at process level.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_associations.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropassociation.html

## Process documentation (Word export)
Generates a Microsoft Word document (cover with name and version, table of contents, map image, a section per process and node) for business processes, cases, case fragments, business rules and custom services.
**Where:** open the item > **File** tab > **Documentation**.
Settings: **Level of detail** = **Analyst** or **Developer**; **Include associated processes**; **Generate**. File name: `ItemName_version.docx`.
Includes process owner, predictive model weightings and scores.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_processdoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_processdocgenerate.html

## Process cleanup
Finds items defined but not used: variables, states, milestones, roles, process events, data models.
**Where:** open process > **File** tab > **Process cleanup**; **View unused items by type**; select items > **Remove**. Removal takes effect after save and release.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_cleanupprocess.html

## Work with processes (copy, lock, delete, versions, compare, Azure)
**Where:** Workflow > Business processes list, context menu.
- Modify: open (new tab), change, save. **Copy**: "Copy 1 of" prefix.
- **Unlock**: released processes are locked; unlock to modify; opening an unlocked process asks to lock it again.
- **Delete**: deletes the process and all versions; not allowed while a live job exists.
- **Versions**: open read-only (modifier, date, comments); **Revert** (process must not be open; creates a new version from the old one including variables, activities, resources, properties, skin rules; then release); **Delete** a version also deletes all earlier versions.
- **Compare**: pick two versions; tabs **Design** (visual diff, double-click node for property diff), **Properties updated** (incl. document set on/off; complex changes shown as "(Value updated)"), **Milestones**, **Variables**, **Process events**, **States**, **Data models**. Green new, blue updated, red removed.
- Azure tenant editing a process built on the Integration Server: Integration Server nodes are read-only (no Configuration tab); new nodes cannot be Exchange, SharePoint, OpenText Content Manager, CRM or Export; **Run on integration server** is read-only on new nodes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpworkwith.html

## Create a work queue automation rule
**Where:** Workflow > Business rules > **New** > **Work queue automation** (default name New work queue automation rule; **Add input**/**Add output** available).
Steps: create input/output variables and order (as other rules); add a condition row (**New condition**):
- Input: **On Behalf Of** = the resource that requested the automation, or empty for system-level.
- Output: **Update Assignment To** a resource or group, or complete using a dynamic value (process variable, server variable, error code, business data) or inline value.
- **Comments**, **Add**; reorder rows with arrows; release.
Runtime behaviour (needs the **Work queue automation** system setting selected):
| Case | Result |
|---|---|
| Completion rule with you in On Behalf Of | Activity recorded as completed by you; audit log says completed by your work queue automation on your behalf; job history same. |
| Completion rule with nobody in On Behalf Of | Recorded as completed by TotalAgility; audit log says on behalf of TotalAgility. |
| Reassignment rule | Activity reassigned to the Update Assignment To resource; audit log says reassigned on behalf of you or TotalAgility. |
| No condition matches, or rule fails | Activity stays on the work queue for manual completion. Failure adds a process note in the Designer and a job note (not when advanced workflow rules are configured for the activity). |
Job history marks auto-completed activities with the work queue automation checkbox.
**Gotchas:** No Compare, no Developer tools, no Capture or History tabs and no local data model for this rule type (per modeling bar and properties pages).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brdigitalassistantrule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brmodelbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brproperties.html

## Process properties: Capture
Properties that make a process capture-enabled and control image handling.
**Where:** process properties, Capture section
| Property | Notes |
|---|---|
| **Classification group** | group used to classify documents for this process |
| **Initialize from scan** | makes the process capture-enabled: enables the Scan create new job form and Device create new job form; capturing documents starts the process automatically; allows saving scanned images as a rendition and modifying imported documents; analytics reports can filter on it |
| **Separation profile** | optional; separates documents and assigns folders; business process maps only |
| **Scan/VRS profiles** | Default scan/VRS profile is associated by default for Scan create new job forms; more can be added; the first in the list is the default (reorder with arrows); business process maps only |
| Device > **Separation profile** | optional; separation on Device create new job forms |
| Device > **Scan/VRS profile** | image processing on Device create new job forms; the description says the default profile applies if none is chosen and also that image processing is skipped if none is specified |
| **Scanned image** > **Save as rendition**, **Page rendition** | save incoming preprocessed image to a chosen page rendition |
| Allow modification of imported documents: **Merge / Split / Delete**, **Rotate / Reorder** | allowed by default for imported (not scanned) documents; clear to protect originals |
| PDF text extraction > **Extraction mode** | **All text** (default), **Visible text only**, **Automatic** (visible, falls back to include invisible if empty), **Ignore all text layer** (OCR only) |
| **Word separation** | default separators / : ( ) - # ("1234/56" becomes three words) |
**Gotchas:**
- A capture-enabled process must have exactly one initialization variable of type Document or Folder, otherwise it cannot be saved.
- Pages removed by the Device separation profile or Device scan/VRS profile do not decrement imaging volume licenses (stated only in the two Device rows).
- Device, scanned image and modification settings are only for business process maps.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropcapture.html

## Chapter 3: Predictive model
Statistical score from weighted predictor variables, used in decision logic and work allocation rules.
Example in the guide:
1. Process variables Score (Long), Gender (String), Age (Long).
2. Value/range weights: Gender Male 2, Female 1; Age Less Than 25 -> 4; Greater Than 25 and Less Than or
   Equal To 30 -> 3; Greater Than 30 and Less Than or Equal To 50 -> 1. A variable can be added several
   times with different weights per value or range.
3. Score rule: Gender + (Age * 2), giving 8 for a male aged 26 and 10 for a male aged 18.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Access and Maintenance access (process properties)
| Property | Behaviour |
|---|---|
| **Available from** / **Available to** | Activate/deactivate a process by date; it expires after the active period, otherwise stays active |
| **Job creation form** | Filled automatically when "Update process with associated form" was selected when generating the Create new job form; can select another form or give a static value |
| **Help text** | Plain text or URL |
| **Owner** | Static individual or group, one at a time; default job owner is the job creator. Owner can be changed by the current owner or the owner's supervisor; usable for dynamic resource assignment and job search |
Maintenance access (several groups/resources allowed):
| Option | Rights |
|---|---|
| **Full control** | Modify process and set permissions; the Everyone group has Full control by default |
| **Read write** | Modify process, not permissions |
| **Read** | View only |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Default settings - Activity defaults, Activity notification defaults, Process variables prefix
- Activity defaults: default resources (individuals, groups, roles or a mix) added to every new manual
  activity; by default the Everyone (Group). (The steps to change it are not in the text.)
- Activity notification defaults: same behaviour as Activity notification; needs SYSTEM Process Email
  Activity installed.
- Process variables: optional prefixing; process variables get p (e.g. pSessionId), case variables c
  (e.g. cSessionId).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: History, reporting and execution (process properties)
| Group | Setting | Behaviour |
|---|---|---|
| History | **Record history** | Records activity taken/completed etc. On archive, values and tracked change history are cleared for String, Nullable String, Data Object and Dynamic Complex variables marked **Clear on archive** |
| History | Retain for / **Retain indefinitely** | Retention for Years, Months, Days (default 0 years, 6 months; minimum 1 day); jobs deleted after the period (non-recoverable). Imports from earlier versions and upgrades keep the earlier setting. The text also says the retention policy can be configured only at the system level |
| Reporting | **Include in analytics** | Job data picked up by Tungsten Analytics for TotalAgility |
| Reporting | **Reporting tag** | Custom report filter in Analytics |
| Reporting | **Capture process** | Treat as capture process for Analytics filtering |
| Execution | **Thread pool** | Controls concurrent activity execution |
| Execution | **Max loop count** | Max executions of an activity in a synchronous job or business rule; default 1000 |
| Execution | .Net assemblies | Assemblies associated with the process |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Exceptions
Escalate when a situation arises; handled by assigning a process map as an escalation process. Predefined
exception codes are placeholders: you must create the map to run for each code. Examples: `EXP0001`
(resource inactive too long), `EXP0013` Activity Due, `EXP0005` Job Duration Overrun. Categories: workload
exception maps (business tolerance breaches) and system fail exception maps (e.g. remote server
connection or script object failure).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Process associations, Process documentation, Test plan
- Associations show: processes using / used by the current process; forms; server variables; resources;
  capture items (classification and extraction groups, folder types, separation, scan/VRS, PDF and
  document conversion profiles); milestones; integrations; data models. Only for a saved or released map.
- Process documentation: generated in Microsoft Word format with chosen detail level; cover page (name,
  version), table of contents, map image, sections per process and node.
- Test plan: for business processes, case definitions, fragments, business rules and custom services.
  For full coverage: identify each independent path, create a test per path, set data and add
  assertions, run each test and view results. The test plan can be included when exporting an
  individual process and imported if part of the ZIP file.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
