# Process design: Skins and custom services

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- System processes
- SYSTEM Active Directory Synchronization (server variables and setup)
- Skins and process templates
- Create a skin
- Manage skins, skin versions and skin associations
- Custom services and their modeling bar
- Custom services: what they are and how to create one
- Custom service properties
- Work with custom services (lock, copy, delete, versions, compare)
- Custom service associations
- Chapter 3: Skins (Templates and Rules)
- Chapter 3: Custom services
- Chapter 3: System processes

## System processes
Customisable system maps installed with TotalAgility on-premise. **Where:** Workflow > Business processes > **Category** list > System Category.
| Map | Purpose |
|---|---|
| **System Benchmark Evaluation Response** | Customise how knowledge base responses and references are rated against the expected response in a benchmark test. |
| **SYSTEM Active Directory Synchronization** | Syncs AD organizational units and their groups/users (nothing outside OUs). One-way; Object ID obfuscated (HEX) as Resource ID. |
| **SYSTEM Check for Completed Delegations** | Scheduled nightly at one minute past midnight; deletes expired delegation rules. |
| **System License Expiry Threshold** | Records license type, remaining count, threshold, license server, serial number when usage exceeds limits. |
| **SYSTEM Passcode Notification** | Emails a random passcode at first login when multi-factor authentication is enabled. |
| **SYSTEM Perform Auto Work Allocation** | Allocates today's awaiting activities to resources with AutoWorkAllocation debits. |
| **System Process Email Activity** | Sends pending-activity notification emails; imports server variable `SYSTEM_EMAIL_FROM` (set to the sender address); URL to an ASP page placed in C:\Inetpub\wwwroot. |
| **SYSTEM Reset Password** | Emails a password reset. |
| **SYSTEM Reset Quantity Counts** | Resets checking and sampling counts to zero. |
**Gotchas:** After upgrading you must import the SYSTEM maps manually. AD synchronization is not supported on the Integration Server or Azure Cloud.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_systemmaps.html

## SYSTEM Active Directory Synchronization (server variables and setup)
System map that imports AD organizational units, groups and users as TotalAgility categories, groups and resources. One-way (never writes to AD).
- Scope: syncing an OU imports all OUs, groups and users beneath it. Syncing a specific group (`AD_SERVERNAME_CN`) creates one top-level category for that group and puts its members in it; it does not copy the structure.
- Existing users are not overwritten; errors go to the ErrorXml variable. An existing category name is not duplicated; users go to the default category.

| Server variable | Meaning / default |
|---|---|
| `AD_EMAIL_ADMINISTRATOR` | Address notified of critical errors. |
| `AD_EMAIL_CONTENT_CRITICAL`, `AD_EMAIL_SUBJECT_CRITICAL` | Critical error email body/subject. |
| `AD_EMAIL_CONTENT_ERRORS`, `AD_EMAIL_SUBJECT_ERRORS` | Soft error email body/subject. |
| `AD_DEACTIVATE_USER` | When deleting a user removed from AD fails (logged in, on a live activity): false (default) logs an error and routes to review; true deactivates the user with no error. |
| `AD_DISPLAYNAME_FIELD` | AD attribute for resource full name (e.g. display name, user principal name, common name); empty/invalid = display name. |
| `AD_LAST_USNCHANGED` | Last AD change number; default 0 = full sync; later runs are incremental. Reset to 0 and run a new job for a full resync. |
| `AD_PASSWORD`, `AD_USERNAME` | AD account; username over 56 characters is truncated; needs rights on synced items. |
| `AD_PORT` | LDAP/LDAPS port; default 389 / 636. |
| `AD_SECURITY_LEVEL` | Security level needed to complete the activity; default 10 (anyone); 1 = highest only. |
| `AD_SERVERNAME` | Server name or server/OU path: `<SERVER_NAME>` alone syncs from the AD root; `<SERVER_NAME>/OU=OU-ABC` syncs from that OU downward; nested OU lists the child first: `<SERVER_NAME>/OU=OU_ABC-Sales,OU=OU-ABC`. |
| `AD_SERVERNAME_CN` | Group to sync, e.g. "CN=OU_ABC-Group 1"; case sensitive (wrong case suspends the job with "Parameter is Incorrect" or "Parameter is not Found"). |
| `AD_USE_SECURED_CONNECTION` | SSL over LDAP; default False. |
| `AD_CHASE_REFERRAL` | True imports group members living elsewhere in AD (cross-domain); needs Chase Referral enabled in AD; default False. |
| `SYSTEM_EMAIL_FROM` | Sender address. |

Map nodes: **AD Sync** (.NET activity), **Critical** (decision), **Format Message** (Script), **Notify Administrator of Critical Errors** (Email: To `AD_EMAIL_ADMINISTRATOR`, From `SYSTEM_EMAIL_FROM`, Subject `AD_EMAIL_SUBJECT_CRITICAL`, Body MSGTXT), **Successful** (decision), **Review Errors** (manual; opens the **AD Error Handling** page to resubmit, complete/abandon, cancel/hold), **Resubmit** (decision), **Process Errors**.
Setup: map AD Sync .NET parameters (AD_SERVERNAME, AD_SERVERNAME_CN, AD_USERNAME, AD_PASSWORD, AD_LAST_USNCHANGED, AD_SECURITYLEVEL, AD_CHASE_REFERRAL, SETCATEGORYACCESS, AD_DEACTIVATE_USER, BSUCCESSFUL, ERRORXML, BCRITICAL, CRITICAL_ERROR_TEXT); configure the email node; replace Everyone on Review Errors; set the notification URL (https if SSL; `<tenant.machine name>` on on-premise multi-tenant); select **Append associated file**; start manually or on a schedule.
**Gotchas:** Anonymous binding is not supported. History of sync jobs is not kept unless **Record history** is selected. Not supported on Integration Server or Azure Cloud (System processes page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_systemprocessadsynch.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_synchadwithta.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_systemmaps.html

## Skins and process templates
Skins are variants of one process (template) that override resourcing, SLAs, values and selected activity settings, so you do not maintain copies. Template changes flow to all skins immediately; skins always use the latest template version.
- Skin rules pick the skin when a job is created on the template: the first skin whose rule is true wins (latest active skin version); no match = no overrides. Skins can be re-evaluated during a job (e.g. after data changes; the Re-evaluate Skin tool in debugging and test scripts).
- Structural variation: put the variable part in an embedded process and override the embedded **Process** in the skin.
Create a template: process **General** tab > **Support skins**; create rule variables (make them initialization variables to supply values at job creation); release. Modifying the template releases a new version applied to all skins.
**Gotchas:** Removing a variable used in a skin rule makes that skin fail to save. Clearing **Support skins** deletes all associated skins.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_skin.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_skinprocesstemplate.html

## Create a skin
Prerequisites: a process template and rule variables.
**Where:** Workflow > Skins > **New** (**Create new skin**): **Name**, **Template** > skin opens with **Info** tab; set **Category**, **Valid from** / **Valid to** (unset = always active; must be active at runtime).
Skin rule: right-click the rule editor, insert rule variables, operators and values (e.g. `VAR1=True`), **Validate**. Supports multiple levels of Data object fields; if two skins share a rule, the first met applies.
**Settings** tab overrides: **Classification group** (static or String process/server variable), **Owner**, **Expected cost**, **Expected duration**, **Service level agreement**, **Triggers and alerts**.
Variable overrides: skin modeling bar **Variables** > variable > **Edit variable** > **Override** > value > **Update**. Date and Nullable date: select fx; `@Today` macro, e.g. `@Today+5`.
Activity overrides (activity **Info** tab):
| Property | Applies to |
|---|---|
| **Name**, **Description**, **Priority**, **Associated file path**, **Mobile friendly** | All activities |
| **Override classification group**, **Inherit classification group from process** | Classification, Scan, Document review, Validation |
| **Process** | Embedded process |
| **Thread pool** | Automatic activities |
| **Provider**, **Model** | Generative AI activities (inline value only when overridden) |
| **AI Knowledge Base**, **Index** | AI knowledge base activities |
| **Destination path**, **Output format**, **Unzip on save**, **On filename collision** | Save to Local Drive/Share activity |
Save creates a new skin version; all skin versions appear in the Skins list.
**Gotchas:** On archive, "Clear on archive" variables are not cleared for skins. Exporting a template can include its skins; the template and each skin are exported as separate XML files, and import takes those XML files.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_skinnew.html

## Manage skins, skin versions and skin associations
**Where:** Workflow > Skins list, context menu.
- Modify (opens in new tab), save/release for a new version. **Delete** removes the skin and all versions. **Lock** / **Unlock** toggle.
- **Versions** (or **File** > **Version history**): view read-only; **Revert** (skin must not be open) then release; delete a version also deletes earlier versions.
- Associations: open skin > **File** > **Associations**; **View associations by type** (default **Process**): Skins (process used, template link) and Resources.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_skinmaintain.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_skinversionopen.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_skinassociations.html

## Custom services and their modeling bar
A custom service is a business process type holding reusable custom logic callable from a process, business rule, case definition or form. Can be created, copied, modified, deleted, unlocked, tagged and generated with Generative AI (procedures are in other lanes' pages).
- A process can be converted to a custom service via **Type** (see General tab topic).
**File** tab: **Info** (status New/Saved/Released, minor 0.1 vs major 1.0 versions, author, tags), **Associations**, **Version history**, **Compare**, **Documentation**, **Test plan**, **TotalAgility Studio** (make available to Workflow and RPA; needs one release first and Read/Write or Full Control), **Save** / **Save with comments** (starting a job on a saved map needs a development license), **Release** / **Release with comments** (only released maps in production), **Close**, **Close and unlock**. Other tabs: **Design**, **Variables**, **Data models** (local data model).
**Gotchas:** Automatic activities only; business rule logging cannot be turned on for custom services. Not available on the Integration Server.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_customservices.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_csmodelingbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpintegrationserver.html

## Custom services: what they are and how to create one
A custom service is a reusable component built like a process map, packaged so it can be used as an automatic activity in a process, business rule or form (for example to connect to a third-party application).
**Where:** **Workflow** > **Custom services** > **New**; or **Workflow** > **Business processes** > **New**, then in the properties panel set **Type** to **Custom service** (default **Business process**). The designer opens in a new browser tab with the **Start node** on the canvas.
Steps:
1. Create a custom service group first (a prerequisite; can also be created from the **Group** property, see properties topic).
2. Change the default **Name** if needed.
3. Add nodes: **Activity** (only automatic activities are allowed), optional **Decision**, **Annotation**, **Attachment**, and an **End node**.
4. Configure properties; link nodes by dragging the arrow connector.
5. Optional: add event types on the Start and End node.
6. Save and release. Only released custom services can be used; it then appears on the **Custom services** list.
Canvas editing: move/link elements, delete links, delete elements (not the start node), change orientation, zoom, auto-rearrange, snap to grid.
**Gotchas:** Only automatic activities; unreleased custom services are not usable anywhere.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_customservicenew.html

## Custom service properties
Tabs: **General**, **Capture**, **Access**, **History, Reporting and execution**, **Maintenance access**.

| Tab | Property | Notes / default |
|---|---|---|
| General | **Name** | Unique name. |
| General | **Description** | Free text. |
| General | **Type** | Always **Custom service**; cannot be changed. |
| General | **Group** | Select a custom service group or **Create new group** (dialog **New custom service group**, enter **Name**, **Save**); the new group fills **Group** and **Category**. |
| General | **Category** | Defaults to the resource's working category; switches to the group's category when a group is chosen; can be overridden. Selectors for server variables, resources and web service references open on the custom service's category, not the user's working category. |
| General | **Owner**, **Image** | Owner; image from the store. |
| Capture | **Classification group** | Classification group for document classification. |
| Capture | **Extraction mode** | PDF text extraction: **All text** (visible + invisible, default), **Visible text only**, **Automatic** (visible; falls back to include invisible if empty), **Ignore all text layer** (OCR only). |
| Capture | **Word separation** | Characters treated as word separators. Default "/", ":", "(", ")", "-", "#" (so "1234/56" becomes three words). |
| Access | **Available from and Available to** | Active date window; the service expires when the window ends; if unset it stays active. |
| History, Reporting, and execution | **Max loop count** | Times an activity can run in a synchronous job or business rule (default 1000). Process-level value overrides the system-level value. Not available for a case map. |
| History, Reporting, and execution | **.Net assemblies** | **Add**, pick assembly, **Done**, so the service can use external assembly components. |
| Maintenance access | Access types | **Full control** (modify and set permissions; **Everyone** group has it by default), **Read write** (modify, not permissions), **Read** (view only). |

Max loop count behaviour: job creation on a process with a custom service fails when the loop count is reached. For a **Business rule** node with Synchronous and Maximum loop count set on the node but not on the containing map, the job is created but suspended when the count is reached, and a note is added to the job.
Maintenance access steps: select the add icon, pick **Name** (individual or group), pick **Type**, **Add**, save. Only one resource or group can be assigned maintenance access.
**On release**: choose a custom service that delays the final release of this process until changes are reviewed and approved; the process waits in an awaiting state.
**Gotchas:** Maintenance access limited to one resource/group. Max loop count is a server-load guard.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_customservprop.html

## Work with custom services (lock, copy, delete, versions, compare)
**Where:** **Workflow** > **Custom services** list, context menu of the item.
- **Unlock**: released custom services are locked by default; unlock to allow edits; can be locked again.
- Modify: open from the list (new tab), change, save or release.
- **Delete**: deletes the service and all its versions; not allowed while the service is in use.
- **Copy**: creates "Copy 1 of <name>" on the list; open and modify, then **Save**.
- **Versions**: open a version read-only (shows modifier, last modified date, comments). **Revert** creates a new version from an earlier one: save gives a minor version (revert to 4 then save = 4.01), release gives the next major (revert to 4 then release = 5). **Delete** on a version deletes that version and all lower versions (delete 3 also removes 2 and 1).
- **Compare**: opens a window; pick two versions (default current vs previous). Colours: new green, updated blue, deleted red, unchanged as is.

| Compare tab | Shows |
|---|---|
| **Design** | Visual workflow diff, zoom (default 100%), legend; double-click a node for its **Node properties** diff. |
| **Properties updated** | Process property diff; multiple or complex changes (such as SLA) show "(Value updated)". |
| **Variables** | ID, name, type, value, initialization; footer counts changed/new/removed/unchanged. |
| **Data models** | Name and last modified date. |

Tagging is also available (see Tag an item, outside this lane).
**Gotchas:** Deleting a version is cascading to all older versions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_custservworkwith.html

## Custom service associations
Shows which processes (all types), forms and business rules use a custom service, and what it uses.
**Where:** open the custom service, modeling bar **File** tab > **Associations**. Filter with **View associations by type** (default **Process**).

| Type | Lists |
|---|---|
| Processes | Processes used by this service, and processes using it (name links open in a new tab). Earlier process versions that used it are still listed with version number. |
| Forms | Forms using this service. |
| Server variables | Server variables used, with process name and activity name where applicable. |
| Resources | Individuals and groups used, with activity name if tied to an activity. |
| Integrations | Custom service groups in use (Type = custom service group) and RESTful Open API web service references. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_custservassociation.html

## Chapter 3: Skins (Templates and Rules)
Variants of one process (resourcing, SLAs etc.) without copies; for BPOs and shared service centres.
- Mark a process as a template; create skins on it; template changes apply to all skins. Skins always
  apply to the latest version of the process. Overrides possible for process properties, variables and
  activities; structural variation via embedded processes, which can be overridden in a skin. Skins can be
  tagged.
- Skin rules are evaluated when a job is created on the template: first rule that is true selects that
  skin (latest active skin version); none true = no overrides. Skins can be re-evaluated during a job.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Custom services
Process type exposing custom logic to processes, business rules, case definitions and forms. Automatic
activities only; business rule logging cannot be turned on. Create, copy, modify, delete, unlock, tag;
can be generated with Generative AI.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: System processes
Fully customisable processes installed with TotalAgility on-premise.
| Process | Purpose |
|---|---|
| **System Benchmark Evaluation Response** | Customise how knowledge base responses and references are rated against the expected response in a benchmark test |
| **SYSTEM Active Directory Synchronization** | Sync AD organisational units with their groups and users (nothing outside an OU). Passive (never writes to AD); Object ID is obfuscated (HEX) into the Resource ID. Not supported for Integration Server and Azure Cloud deployments |
| **SYSTEM Check for Completed Delegations** | Deletes expired delegation rules; scheduled nightly at one minute past midnight |
| **System License Expiry Threshold** | Licence thresholds; records licence type, remaining count, threshold, licence server, serial number when usage exceeds limits |
| **SYSTEM Passcode Notification** | With multi-factor authentication, emails a random passcode at first login |
| **SYSTEM Perform Auto Work Allocation** | Allocates today's awaiting-allocation activities using AutoWorkAllocation debits |
| **System Process Email Activity** | Sends pending-activity notifications; imports server variable `SYSTEM_EMAIL_FROM` (set to your sender address); email can contain a URL to an ASP page that you generate and place in C:\Inetpub\wwwroot |
| **SYSTEM Reset Password** | Emails a password reset |
| **SYSTEM Reset Quantity Counts** | Resets checking and sampling counts to zero |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
