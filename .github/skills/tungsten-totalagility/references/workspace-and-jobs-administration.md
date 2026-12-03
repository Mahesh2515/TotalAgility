# Workspace and jobs: Administration

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Administration menu overview
- Create a user (resource)
- Create a group, external user; associated groups; search and modify resources
- Security roles (tokens + users)
- View a process: change map and activity properties at run time, performance
- Note types
- Remove finished jobs; logged-on users; reset taken activities
- Audit logs (view, remove, calendar audit)
- Work allocation rules (Complete and Next ordering)
- Upgrade live jobs (Job Upgrader)
- Retention policy failures
- Business rule logging
- License statistics, failed worker tasks, edit business data, workload monitor
- Apps menu: Workflow, RPA, DocAI, AI Agent apps
- Management Console: overview, agents, tasks, profiles
- Management Console service profiles (Core Worker, Transformation, Export)
- Management Console jobs and Monitor Reporting
- Getting help (Knowledge Portal)
- Ch. 5 Workspace: Manage your system (Logged on users, Audit log)
- Ch. 5 Workspace: Upgrade jobs, Remove finished jobs, Performance statistics
- Ch. 5 Workspace: Get insight into deployment functioning (Management Console), Access applications

## Administration menu overview
**Administration** menu items: Manage resources, Manage security roles, View a process, Manage note types, Remove finished (archived) jobs, logged-on users, audit log view/remove, calendar/work pattern audit, Reset the status of activities, work allocation rules, Upgrade live jobs, retention policy failures, business rule logging, license statistics, worker tasks, Edit business data, Manage workload.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managingadministration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managingresourcesasanadministrator.html

## Create a user (resource)
**Where:** **Administration** > **Manage Resources** > **Create** > **User** (Resources - Create User).
| Tab | Setting | Notes / default |
|---|---|---|
| **General** | **User Name** | new resources go to Default Category |
| | **Full Name**, **Category**, **Email** | |
| | **Managerial Level** | 1-10, lower = more authority; default not a supervisor |
| | **Phone Number** | max 30 characters |
| | **Supervisor** | must have higher authority (lower number) |
| | **Persona** | optional, one per resource; sets landing page |
| | **Work Allocation Rule** | overrides working group's rule; not for external resources |
| | **Active From** / **Active To** | outside the period all application access is denied |
| **Additional Information** | **Password Settings (Optional)** | must match password format if one is set |
| | **Working Category**, **Working Group** | |
| | **Security Level** | activity completion by security level |
| | **Minimum Skill Level** / **Maximum Skill Level** | defaults 10 and 1 |
| | **Fixed Cost Rate**, **Variable Cost Period**, **Variable Cost Rate** | variable cost added to job at run time |
| **Resource Extensions** | extension fields | defined in Advanced Studio: System > System settings > Logon and authentication > Resource extensions |
| **Account Settings** | **Account Locked**, **Change Password on Next Logon** | |
Then **Save**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_creatingauser.html

## Create a group, external user; associated groups; search and modify resources
**Where:** **Administration** > **Manage Resources** (list of users, groups, external users with type, name, email).
Group (**Create** > **Group**):
| Tab | Settings |
|---|---|
| **Group Resource** | **Name**, **Category**, **Supervisor** (no member may have higher managerial level than the supervisor), **Work Allocation Rule** (dialog: **Category**, rule, **OK**) |
| **Group Members** | drag from **Available Resources** to **Selected Resources**; **Find Resource** + **Go**, or **Advanced Search** |
| **Additional Information** | **Email Address**, **Security Level**, **Minimum Skill Level** (default 10) / **Maximum Skill Level** (default 1) |
| **Resource Extensions** | extension fields from Advanced Studio |
Groups can contain groups; a task assigned to a group is available to members of nested groups.
External user (**Create** > **External User**, page Resources - Create External Resource): **General**: **Category** (default Default Category), **Email Address**, **Name**, **Password and Confirm Password**, **Phone Number** (max 30), **Start Date and End Date**, **Persona** (optional); **Account Settings**: **Account Locked**, **Change Password on Next Logon**. External users log on with their email address, see only their own work queue (view, retrieve, complete activities), cannot use other TotalAgility applications, and are not listed under the Resources category.
Assign external user: Work Queue activity > **View Job** > **Resources** (Edit Floating Role Resources) > **Edit** > **External Users** > drag to **Selected Resources** > **Update**. External users receive work only as floating role members.
- **Associated Groups**: select resource > lists its groups.
- Search: **Search** box + **Go**, or **Advanced Search**: **Find Worker Or Group**, **Use Category**, **Belongs to Supervisor**, **Belongs to Group** > **Search**.
- Modify: select resource, edit, **Save**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_creatingagroup.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_creatinganexternaluser.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewinggroupsassociatedwitharesource.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_searchingforaresource.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_modifyingaresource.html

## Security roles (tokens + users)
Security tokens are created and attached to form controls in Advanced Studio; in Workspace administrators bundle tokens and users into security roles.
**Where:** **Administration** > **Security Roles** > **Create** (Security Role - Create): category, name, description; **Tokens** tab > **Add** (**Security Tokens** dialog); **Resources** tab > users or groups; **Save**.
**Gotchas:** What a token actually restricts on the control is defined in Advanced Studio, Not stated in the docs here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_associatingsecuritytokensanduserswithasecurityrole.html

## View a process: change map and activity properties at run time, performance
Change map properties without Advanced Studio.
**Where:** **Administration** > **View Process** > Category, process, Version > **View Process** (process viewer toolbar).
- Process properties: **Information**, **Priority**, **Duration** (days/hours/minutes/seconds), **Budget**, **Expected Cost** (**Edit Expected Cost**; no re-release needed), **Resources** (fixed role members; not those of subprocesses or embedded processes), **Performance**. Each change > **Update**.
- Activity properties: **Information**, **Priority**, **Due Date** (**Target Due Date**), **Duration** (**Target Duration**), **Resources** (static resources only; not for activities using rules, the Previous resource, or dynamic resources).
- Process performance: **Performance** > **Show Performance Stats on Process Map**; **Time Frame** (default last 30 days) or **Number of Jobs**; version scope **This version**, **Up to This Version**, **Since version**; shows jobs analysed, % and count within duration and within budget, average duration and cost. Activity performance: **Percentages** or **Numbers** (occurrences, within expected duration, average pending time and duration).
**Gotchas:** The **Monitoring System** task must be active (default active) to record cost overruns. Docs state statistics cover only jobs against which exceptions are raised. Flow line selection highlights the path.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_viewingaprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_modifyingthepropertiesofaprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_modifyingthepropertiesofanactivity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingtheperformanceofaprocess.html

## Note types
System-written job notes have type System (effectively the event log). Custom note types categorise notes.
**Where:** **Administration** > **Notes**: **Note Type** box > **Create** (**Reset** clears); select > edit > **Update**; **Delete** > **Yes**.
**Gotchas:** System note types cannot be deleted (error references action `DeleteNotetype`).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_managingnotetypes.html

## Remove finished jobs; logged-on users; reset taken activities
- **Administration** > **Remove Finished Jobs**: **From Specific Period** (**From**/**To**) or **Remove All** > **Remove** > **Yes**. Finished = completed or terminated. Removed list recorded in audit log. Service account needs database owner or sysadmin rights.
- **Administration** > **Logged On Users**: name, last action date, logon protocol; **Refresh**; select one/several/all > **Logout User(s)**.
- **Administration** > **Reset Taken Activities**: **Resource** > **Search** > **Reset to Pending** or **Reset All to Pending**. Taken activities also return to pending automatically when the user logs out of all sessions, logs in with no other active session, session times out, or navigates away from the taken form (Back button, closing browser).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_removingthefinishedjobs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingtheloggedonusers.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_resettingthestatusofactivities.html

## Audit logs (view, remove, calendar audit)
- View: **Administration** > **View Audit Log**: **From**/**To** (default time 00:00:00), **Audit Log Type** (e.g. Logon/LogOff - Logon), **Category** (e.g. Resource Management), **Level** (Information, Warning, Error, All) > **View Details**. Max 200 entries displayed at once. Requires Server ACL permissions. Source IP: localhost shows 127.0.0.1 / ::1; may be blank behind proxies or load balancers that strip the header.
- Remove: **Administration** > **Remove Audit Log Entries**: **Remove All** or **From Specific Period**, **Audit Log Types** (none selected = all types for the period) > **Remove** > **Yes**. The removal itself is logged.
- Calendar audit: **Administration** > **View Calendar Audit Log**: Global (default) or **Resource**; **Calendar** or **Work Pattern**; **From**/**To** may be empty > **View Details**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingtheauditlogentries.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_removingtheauditlogentries.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingtheauditlogsforacalendaroraworkpattern.html

## Work allocation rules (Complete and Next ordering)
Ordered criteria that decide which activity a user gets next with Complete and Next.
**Where:** **Administration** > **Work Allocation Rules** > **Create**: **Category**, **Name**, **Description**; work order rows via **Create** (Work Allocation Rule Details): **Description**, **Type**:
| Type | Extra fields |
|---|---|
| None, All, Individual | none |
| Activity | activity name |
| Activity SLA / Job SLA | SLA colour |
| Priority | **Priority Type**: Activity (default, 1-10) or Job (1-100) |
| Process | Category, Details (maps, process templates, skins) |
| State | state name |
| Work Type | work type (metadata can be created here) |
| Work Queue Query | a work queue query |
Order rows with **Move Up**/**Move Down**, **Save**; **Delete** > **Yes**.
Assign the rule to a resource (user **Work Allocation Rule** or profile) or to a group (effective for resources whose working group it is; a resource-level rule overrides the group rule).
**Gotchas:** Take-next only works as expected if the resource or its working group has a rule.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_prioritizingworkusingworkallocationrules.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_creatingauser.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_updatingtheuserprofile.html

## Upgrade live jobs (Job Upgrader)
Move live jobs to the latest released map version without restarting them; effective immediately.
**Where:** **Administration** > **Job Upgrader**: **Category**, **Process** (type and latest version shown), optional **Version** (only jobs on that version), optional **From**/**To** start-date filters (none = all jobs) > **Start** > **Yes**. Results in the audit log (start, per-job success/failure, end).
**Gotchas:**
- Adds new variables, floating roles, work type fields, milestones; never overwrites or deletes existing job data.
- Pending activities are NOT upgraded: restart the pending nodes; for a pending embedded process use **Restart Next** on the node before it.
- Document sets: new document types added and rules re-evaluated; removing referenced document type metadata fields before upgrading may cause unexpected behaviour.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_upgradinglivejobs.html

## Retention policy failures
**Where:** **Administration** > **Retention Policy Failures**; filter by **Type** (e.g. Delete Business Process Failed) > **Search**. Shows Date, Description, Reason For Failure.
Items past retention period / version count are marked then deleted by the **Retention Policy** system task (default every seven days; minimum interval one hour, set in Advanced Studio). Failures are cleared automatically on the next run.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingretentionpolicyfailures.html

## Business rule logging
Record business rule execution history as a separate job, to debug rules.
**Where:** **Administration** > **Manage Business Rule Logging** (filter by **Category**, default your working category).
**Logging Status** (default Disabled): **Record on Rule Completion** (synchronous, after the rule finishes) or **Record During Rule** (asynchronous, each activity) > **Update Status**. **Delete Logs** > **OK** deletes business rule jobs and subjobs (asynchronously).
- From a process: history viewed from parent job properties (History > **View Business Rule**). From a form, test business rule option or Capture action: find the rule job via job search (Process Type Business Rule).
- In-progress status "New Business Rule", completed "Performed".
**Gotchas:** Child rules are logged too but their own status does not change. A failing logged rule suspends both the rule job and the parent job. With **Archived Finished Job** = Yes, business rule jobs do not move to the archive database. Export and Import are not supported for business rule logging. Viewing history after logs deleted shows a warning.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_managebrlogging.html

## License statistics, failed worker tasks, edit business data, workload monitor
- **Administration** > **View License Statistics**: **Primary** tab (Serial Number, System, Station, Volume licenses with expiry/renewal/available) and **Backup** tab.
- **Administration** > **Manage Worker Tasks** (Failed Worker Tasks page: type and count): **Activate Worker Tasks** or **Delete Worker Tasks**.
- **Administration** > **Edit business data**: lists business rules (with version) the user has been granted business data edit access to; **Category** (default working category) > rule > row > **Update Value** > **OK**. Applies to the latest released rule version. No Advanced Studio or business rule ACL permission needed.
- Workload: `MonitorWorkload` form (open `MonitorWorkload.form` in the browser; not on any menu) shows only system queries for pending work or throughput; **Filter** only for queries with filter fields ("System query filter fields" in Advanced Studio).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_licensestats.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_manageworkertasks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_editbusinessdata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_manageworkload.html

## Apps menu: Workflow, RPA, DocAI, AI Agent apps
**Where:** **Apps** > App List page; **App Type**: Workflow, RPA, DocAI, AI Agent; **Name** + **Search**. Published apps show as cards (name, description, image).
| App type | Card options |
|---|---|
| Workflow, RPA | view dashboard; open Create new job form (new browser window); **Add Note** (note appears on Collaboration tab of the app and Notes tab in Advanced Studio) |
| AI Agent | Create new job form opens with a Generative AI chat control; **Add Note** |
| DocAI | opens the "Scan create new job" form (scan settings, import files, reclassify documents); only solutions using Scan create new job forms, not Device create new job forms |
Dashboard (Workflow / RPA): Start<Application name> button (new instance), **Jobs** (view, terminate, add notes, change states; job details form tabs **General**, **Progress** (map viewer), **History**, **Data** (update variables), **Comments** (**Add Comment**); **Back to Dashboard**), **Activities** (take, view job, add notes), **Tiles** (active and completed job counts), **Charts** (jobs by creator and state).
**Gotchas:** On upgrade, tick **Import system Workspace Package** or the Apps menu is not available (DocAI page: the Workspace package import brings the new form).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/All_Shared/workspace/c_quickstart.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/All_Shared/workspace/t_quickapps.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/All_Shared/workspace/t_quickrpa.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/All_Shared/workspace/t_capturesolutions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/All_Shared/workspace/t_quickAIagent.html

## Management Console: overview, agents, tasks, profiles
Real-time view of jobs, activities, worker tasks, schedules and machines.
**Where:** Workspace menu > **Management Console** (left navigation: **Overview**, **Agents**, **Tasks**, **Profiles**, ...).
**Gotchas:** On-premise installations only; not available for on-premise multi-tenant or Azure.
- **Overview**: active automatic activities (all agents, drill per agent), pending Archiving / Retention / Job Evaluation worker tasks with min/max/average waiting time, failed worker task indicator, machines and services/profiles.
- **Agents** (Automation agents - Activities; also via **Automatic Activities** tile): tiles for Core Worker, Transformation, Export with Machine Name, Status, Profile; drill to statuses pending, locked, active, suspended, evaluation failed, awaiting event, on hold, completed; table Activity Name, Process, Activity Status, Priority, Due Date, Pending Time, Node Type, Machine Name (only for locked/active/suspended/completed), Actions (**Select** list: add note, view job, view job properties).
- **Tasks**: **Job Evaluation**, **Retention**, **Archive**, **All Types** (**Select Worker Task Type**, default Reporting); counts pending/active/failed/complete with min/max/avg times; task list shows name, created, taken, completed, batch (worker task ID). **Settings** > **Record Worker Task History**: keep history e.g. **Last 2 Hours** (default **No History**); completed-task timing only shown when history is recorded; older entries deleted when the retention system task runs. Failed tasks can be activated or deleted.
- **Profiles** (Service Profiles page): add, update, delete Core Worker, Transformation, Export service profiles and associate them with an automation agent.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managementconsole.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsoleoverview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsoleagents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsoletasks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsoleprofiles.html

## Management Console service profiles (Core Worker, Transformation, Export)
Tune automation agents per machine without editing config files.
**Where:** **Management Console** > **Profiles** > **Add** for a service (Configure ... Service Profile page) > **OK**. Update: select profile > edit > **Update**. Delete: select profile > **Delete**.
Refresh: **Refresh agents with assigned profiles after** (seconds/minutes/hours) > **Update**. Default Never, minimum 30 seconds, maximum 24 hours. Profile changes only reach agents after this interval.
Core Worker profile (defaults):
| Setting | Default |
|---|---|
| **Profile name** | Empty |
| **Worker task poll interval (seconds)** (in-memory due tasks) | 1 |
| **Database worker task poll interval (seconds)** | 1 |
| **Worker task timeout interval (seconds)** | 300 |
| **Maximum evaluate job task size** | 50 |
| **Thread pool monitoring interval (seconds)** (thread timeout, Automatic activity pools only) | 60 |
| **Archive delete worker tasks to retrieve** | 50 |
| **Archive delete retry interval (seconds)** | 0 |
| **Upgrade jobs thread pool size** | 4 |
| **Activity timeout interval (minutes)** | 60 |
| **Poll time activities reset interval (seconds)** | 300 |
| **Import connector name** (explicit import connection when several Core Workers) | All |
| **Maximum messages/documents to import** (Document Ingest) | 50 |
| **Maximum work queue task size** | 50 |
| **Maximum number of activities to lock** | 32 |
| **Activity order** | Activity Due Date, Priority |
| **Auto activities pool name** / **Auto activities pool ID** | None |
| **Maximum concurrent activities to process per tenant** (on-premise multi-tenant only) | 0 |
| **Tenant active activities backoff time in seconds** (on-premise multi-tenant only) | 1 |
| **Maximum direct ingest threads** (per tenant) | 1 |
| **Direct ingest burst duration (seconds)** | 600 |
| **Direct ingest timeout (seconds)** (max run of direct import threads; must exceed worst-case receive+import time) | 7200 |
| **Direct ingest confirm timeout (seconds)** | 600 |
| **Process Activities Thread Pool Queue Size**, **Job Thread Pool Queue Size**, **Auto Activity Thread Pool Queue Size** (core worker waits when full) | 100 each |
Transformation profile:
| Setting | Default |
|---|---|
| **Profile name**, **Pool name** (pool the Transformation Server processes) | Empty |
| **Maximum number of slots** (concurrent CPU-intensive processes; computed as `(int)Math.Round(Environment.ProcessorCount*1.25)`) | 0 |
| **Number of reserved slots** (for pushed high-priority / synchronous activities) | 0 |
| **Activity order** | Activity Due Date, Priority |
| **Poll timeout activities reset interval (minutes)** | 10 |
| **Taken activities reset timeout (minutes)** | 10 |
| **Enable online learning** | Selected |
| **Enable processing of synchronous activities** | Selected |
| **Tenant active activities backoff time in seconds** (multi-tenant only) | 1 |
Export profile: **Profile name** (Empty), **Activity order** (Activity Due Date, Priority), **Poll timeout activities reset interval (seconds)** (300), **Activity timeout interval (minutes)** (60).
Associate: **Overview** > **Machine Agents** (or Automation agents - Activities page) > machine name > **Update Agent Profile** (Machine Name, Agent) > **Profile** (default None = system defaults) > **OK**. Takes effect after the refresh interval; clearing a profile reverts to defaults after the interval.
**Gotchas:** The description of **Archive delete retry interval (seconds)** is a copy of the pool-name description, so its real meaning is not stated. Management Console is on-premise only, yet profile settings mention on-premise multi-tenant (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsoleprofileadd.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsoleprofileupdate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsoleprofiledelete.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsoleprofileassociate.html

## Management Console jobs and Monitor Reporting
- **Jobs**: tiles per status; charts of active jobs (On Hold, Suspended, Active) and finished jobs (Terminated, Completed). Tiles **Active** (by status, by priority), **Finished** (by status, by priority), **Suspended** (by suspend reason, by priority).
- **Monitor Reporting**: opens custom `MonitorReporting.form` with line charts of row counts for the last 30 instances of tables `WSA_MESSAGES`, `OBJECT_AUDIT_FACT`, `EVENT_DATA_DIM`, `DOC_SESS_SNAPSHOT_FACT`, `FIELD_ACCUM_FACT_TABLE`. Use to spot Reporting backlog trends.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsolejobs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_mgmtconsolereporting.html

## Getting help (Knowledge Portal)
Product help, community, customer and partner portals via the Tungsten Automation Knowledge Portal (knowledge.tungstenautomation.com). No builder facts.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/All_Shared/c_gettinghelp.html

## Ch. 5 Workspace: Manage your system (Logged on users, Audit log)
- Logged on users: list users logged on to Workspace and log off selected users.
- Audit log: tracks information from execution of a business process or system function (cause, who, when); view all or filter by date range and audit log type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 5 Workspace: Upgrade jobs, Remove finished jobs, Performance statistics
- Upgrade jobs: live jobs that are not complete or terminated can be upgraded to the latest released version of their process map; changes take effect immediately. Adds new items (variables, floating roles, work type fields, milestones); does not overwrite or delete existing job data.
- Remove finished jobs: remove all finished jobs or those in a time range to free database space.
- Performance statistics for a process and its activities over a time period or number of jobs: description of the range, count of jobs evaluated (if you ask for the last 1000 but only 50 exist, 50 is shown), percentage and number completed within duration and within budget, average duration, average cost. Use them to adjust key operational items.
**Gotchas:** the monitor service must be running to correctly record and display cost overruns in process performance.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 5 Workspace: Get insight into deployment functioning (Management Console), Access applications
- Management Console: visibility of current and recent functioning of the whole deployment; lets administrators find issues and intercept automation agents to adjust how work is processed.
- Access applications and use solutions: access existing TotalAgility DocAI, WorkflowRPA and AI Agent applications and use their solutions (for example a Workflow solution to create jobs, complete activities, view job details, charts or tiles).
**Gotchas:** the Management Console option in Workspace is only available for TotalAgility on-premise installations; not available for on-premise multi-tenant and Azure environments.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
