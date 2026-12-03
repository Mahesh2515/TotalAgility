# Platform services: Management console

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Cloud operational dashboard (Management Console) and service profiles
- Core Worker Service profile settings
- Transformation Service profile settings
- Update, associate and delete service profiles
- Management Console logging
- Management Console dashboards
- Manage service profiles (combined page)

## Cloud operational dashboard (Management Console) and service profiles
The Management Console gives visibility of automatic activity execution, system and worker tasks, user logons and document processing across the deployment. Only available in certain variants of TotalAgility; when included it is on the TMS main menu.
**Where:** **Management Console > Service Profiles**.
Service profiles exist for the Core Worker and for Transformation and are associated with a deployment; Core Worker Service profiles are stored within the single data center because a Core Worker can access only one data center.
- **Refresh deployments with assigned profiles after**: refresh interval in seconds, per deployment (not per profile); can be set only after a profile exists. **Update** applies.
- Add Core Worker and Transformation profiles, **Save**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/c_managementconsole.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_addserviceprofiles.html

## Core Worker Service profile settings
A named set of Core Worker settings applied to a deployment (OPMT). Without a profile the Core Worker uses its configuration file `Agility.Server.Core.WorkerService.exe.config`.
**Where:** **Management Console > Service Profiles** > **Create** (Add Core Worker Service Profile page) > **Profile Name** > settings > **Save**.

| Group | Setting | Default |
|---|---|---|
| General | **Worker task poll interval (seconds)** (in-memory worker tasks due) | 1 |
| General | **Database worker task poll interval (seconds)** | 1 |
| General | **Worker task timeout interval (seconds)** | 300 |
| General | **Maximum evaluate job task size** | 50 |
| General | **Thread pool monitoring interval (seconds)** (thread timeout check, Automatic activity pools only) | 60 |
| General | **Archive delete worker tasks to retrieve** (ArchiveJob and DeleteItem worker tasks) | 50 |
| General | **Archive delete retry interval (seconds)** | 0 |
| General | **Upgrade jobs thread pool size** | 4 |
| Activity Timeout | **Activity timeout interval (minutes)** (activity freed only once the task executes) | 60 |
| Activity Timeout | **Poll time activities reset interval (seconds)** | 300 |
| Import Connector | **Import connector name** (pin a Core Worker to one import connection; useful with several Core Workers) | All |
| Import Connector | **Maximum messages/documents to import** | 50 |
| Automatic Activities | **Maximum Work Queue Task Size** | 50 |
| Automatic Activities | **Maximum number of activities to lock** (per poll) | 32 |
| Automatic Activities | **Activity order** | Activity Due Date, Priority |
| Automatic Activities | **Auto activities pool name** / **Auto activities pool ID** | None |
| Automatic Activities | **Maximum Tenant Active Automatic Activities** (per-tenant cap; 0 = unused; non-zero must be >= `MaximumNumberOfActivitiesToLock`) | 0 |
| Automatic Activities | **Maximum Tenant Active Automatic Activities Backoff in Seconds** | 1 |
| Message Connector | **Maximum direct ingest threads** (per tenant) | 1 |
| Message Connector | **Direct ingest burst duration (seconds)** | 600 |
| Message Connector | **Direct ingest timeout (seconds)** (worker thread cancelled after this; must exceed worst-case receive+import time) | 7200 |
| Message Connector | **Direct ingest confirm timeout (seconds)** | 600 |
| Thread Pools | **Process Activities Thread Pool Queue Size** / **Job Thread Pool Queue Size** / **Auto Activity Thread Pool Queue Size** (Core Worker waits when full) | 100 each |
**Gotchas:** **Maximum Tenant Active Automatic Activities** caps how many automatic activities one tenant can have taken or locked; when a tenant hits it, locking of new activities waits for the backoff time. The page does not call it a fairness setting.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_addcoreworkerserviceprofile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_addserviceprofiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_associateaseviceprofile.html

## Transformation Service profile settings
Controls how the Transformation Server works on a deployment. Not defined by default.
**Where:** **Service Profiles** > **Create** > **Service Profile** list > **Transformation Service Profile** > **Profile Name** > settings > **Save**.

| Setting | Default |
|---|---|
| **Pool Name** (pool the Transformation Server processes from) | Empty |
| **Maximum number of slots** (concurrent CPU-intensive background processes; documented formula `(int)Math.Round(Environment.ProcessorCount*1.25)`) | 0 |
| **Number of reserved slots** (for pushed high-priority activities such as synchronous calls) | 0 |
| **Activity order** | Activity Due Date, Priority |
| **Poll timeout activities reset interval (minutes)** | 10 |
| **Taken activities reset timeout (minutes)** | 10 |
| **Enable online learning** | Selected |
| **Enable processing of synchronous activities** | Selected |
| **Maximum Tenant Active Automatic Activities** | 0 |
| **Maximum Tenant Active Automatic Activities Backoff in Seconds** | 1 |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_addtransformationserviceprofile..html

## Update, associate and delete service profiles
- Update: **Management Console > Service Profiles** > select profile (Update Core Worker Service Profile / Update Transformation Service Profile page) > **Save**.
- Associate: **Configuration > Data Centers** > data center > **Service Profiles** > **Core Worker Service Profile** / **Transformation Service Profile** list (default **None (Default System Settings)**) > **Save**. Takes effect after the service profile refresh interval and then applies to all environments on that deployment and all tenants using them.
- Removing the association: Core Worker falls back to `Agility.Server.Core.WorkerService.exe.config`; Transformation falls back to default system settings.
- Delete: select profile on Service Profiles page > **Delete** > confirm.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_updateaserviceprofile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_associateaseviceprofile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_deleteaserviceprofile.html

## Management Console logging
Automation agents poll the database: the Core Worker runs standard automatic activities and system tasks; the Transformation Server runs Capture-related automatic activities. Logging feeds the dashboards. Retention clean-up covers all tenants and environments; for activities, worker tasks and system tasks only completed items are deleted. If logging is off for an item, retention removes all its existing records, and no entries are written.
**Where:** **Management Console > Logging**.

| Section | Settings (defaults) | Version note |
|---|---|---|
| **Automatic Activities** | **Enable Logging** (clear); **Retention Period** (Last 12 hours) | Deployments on TotalAgility 8.1.0 and higher only |
| **Monitor User Logons** | **Enable Logging** (clear); **Snapshot Interval** (0 hours, max 24); **Retention Period** (Last 28 Days, min 1 day) | |
| **Document Volume Used** (transformation page count) | **Enable Logging** (clear); **Snapshot Interval** (1 hour, max 24); **Retention Period** (1 day, max 28 days) | |
| **System Tasks** / **Worker Tasks** | tick tasks; **Retention Period** (Last 12 hours) | 8.1.0 and higher only |

**Gotchas:** Standard users can tick up to five system or worker tasks; administrators can tick more or all (header check box). Saving task logging sends an email listing the selected tasks to recipients defined in web.config. Logon and volume snapshots are taken by the Management Console system task in each tenant environment. Example from the docs: the Archiving System Task runs ArchiveJob and DeleteItem worker tasks.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_logging.html

## Management Console dashboards
Monitor fairness and health across tenants sharing a deployment.
**Where:** **Management Console > Dashboard >** dashboard name. Every dashboard has a **Deployment** list (default Production), auto-refreshes every minute, and has **Refresh** (keeps filters).

| Dashboard | Shows | Filters / options |
|---|---|---|
| **Activity Overview** | Live automatic activities: count tile, status pie (pending, locked, taken, on hold, awaiting events, suspended, evaluation failed), activities per tenant, min/max/avg pending and locked time | Tenant, Environment, Machine |
| **Activity Breakdown** | Summary table for Core Worker and Transformation; select a row for status pie, machines pie, per-environment pie, times | Tenant, Environment, Machine |
| **Automatic Activity Throughput** | Line chart of activities by status; rates pending/locked/taken/suspended/completed | **Automation Agents** (Core Worker or Transformation); **Period** Last hour (default) to Last 7 days |
| **Worker Task Overview** (Pending Worker Tasks page) | Stacked bar of pending worker tasks per type per tenant, only types exceeding **Task Count** | Task Count default 2000, min 1, max 50,000; click a bar to drill in |
| **Worker Task Throughput** | Status tiles with min/max/avg times, line chart, list of task types | type, status, time range (incl. All), tenant, environment |
| **System Tasks Overdue** (Overdue System Tasks page) | System tasks not completed or failed and overdue by more than 5 minutes; name links to System Task Throughput | Tenant, Environment, Machine |
| **System Task Throughput** | As Worker Task Throughput, for system tasks | |
| **User logons** | Latest logged-on count, line chart (hourly points up to 24 h, longer periods use days as interval) | **Period** All (default), Last 4 hours to Last 7 days |
| **Documents Processed** | Total documents processed tile, line chart (transformation volume) | **Period** All (default) to Last 7 days |
**Gotchas:** The logging page says entries are not written unless logging is enabled; that the dashboards then stay empty is not stated explicitly. The dashboards and Management Console exist only in certain TotalAgility variants.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managedashboard.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageactoverview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageactbreakdown.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageautoactivitythroughput.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageworkertaskoverview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageworkertaskthroughput.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managesystemtaskoverview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managesystemtaskthroughput.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageuserlogons.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managedocsprocessed.html

## Manage service profiles (combined page)
A single page that repeats the add, Core Worker settings, Transformation settings, update, delete and associate content covered in the service profile topics above (same settings and defaults).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managecoreworkerprofiles.html
