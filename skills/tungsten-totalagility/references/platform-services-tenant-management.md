# Platform services: Tenant management

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- TMS overview, welcome and login
- Database servers
- Data center, deployments and environments
- Storage accounts
- Message Connector pools and alerts
- Create a tenant and its general settings
- Tenant retention policy (per environment)
- Additional environments for a tenant
- Update, disable, delete and email tenants
- Tenant actions (retry, recover, activate, move database, separate environment databases)
- Licensing: activation and statistics
- TMS settings: email template, analytics, users, auto upgrade, tenant retention
- Upgrade tenants: standard process
- Upgrade tenants: zero-downtime process (OPMTDBUpgrader)
- Trace logging per tenant

## TMS overview, welcome and login
TMS is the web admin site for On-Premise Multi-Tenancy: database servers, data center, Message Connector pools, tenants, tenant actions, licensing, settings, cloud operational dashboard, tenant upgrade, trace logging.
**Where:** browser, URL provided for the TMS; **Log in** page.
- Default username and password are both "Administrator" (case sensitive). The docs say to change the password for security reasons (see Manage users).
- **Logout** exits.
- Two TMS user types: **Administrator** and **Standard**. Database servers and the data center are administrator-only for create/update/delete (standard users can only view them); tenant actions are administrator-only (the page does not say standard users can view them).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/c_intro.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_logontotms.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/c_configuration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageusers.html

## Database servers
Tenant database servers on which TMS creates tenant databases. Administrator only for add/update/delete; standard users view.
**Where:** **Configuration > Database Servers** (Add/Update Database Server page).

| Field | Notes |
|---|---|
| **Server Name** | Name for the on-premise server |
| **Database Server** | Name of the database server |
| **Database Server Type** | **SQL Azure**, **SQL Server**, **SQL Server with SSL** (Default: SQL Server) |
| **Database Creator Name** / **Database Creator Password** | User allowed to create tenant databases |
| **Login Creator Name** + password | User allowed to create tenant logins |

**Create**, then **Close**. Update: select the server in the right panel, edit, **Update**, confirm **Yes**. Delete: select, **Delete**, **Yes**.
**Gotchas:** With Windows database authentication you can leave the creator credentials blank; the service account then needs Database Creator and Login Creator permissions. The page labels the login creator password field "Database Creator Password" too (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_createdbserver.html

## Data center, deployments and environments
One data center only (created at OPMT install, cannot be deleted unless OPMT is uninstalled). A data center has a mandatory production deployment plus zero or more additional deployments; each deployment can run a different TotalAgility version and hold several environments. Administrator only for changes.
**Where:** **Configuration > Data Centers** > **On Premise Datacenter**.

| Field | Notes |
|---|---|
| **Name** | Unique, max 50 characters |
| **System Session ID** | Validates connection from the TMS website to the data center; max 32-character GUID |
| Production deployment details | Host URL, installed version, environment |
| **Service Profiles** | Core Worker Service profile and Transformation Service profile for the deployment. Default **None (Default System Settings)**: Core Worker then uses its configuration file; Transformation uses default system settings |
| **Additional Deployments** | Shown only if configured |

Additional deployment (**Create** for Additional Deployments, **Configure Deployment** dialog):
1. **Deployment Name**: the name given when installing the additional deployment from setup.exe.
2. **Host URL**: version, serial number and product code are read from it (read-only).
3. Service profile (default None).
4. **Environments**: enter a unique **Name** (e.g. Env1), **Add**; repeat.
5. **OK**, then **Save** on the Data Center page.

**Gotchas:**
- Deployments are independent: upgrading, deactivating or deleting one does not affect others.
- Host URL cannot be changed or deleted while a tenant uses it.
- Core Worker service profiles cannot be added for a TotalAgility 7.11.0 additional deployment.
- An environment can be added/edited/deleted only if no tenant is associated with it. Deleting a deployment fails while a tenant uses its environments; remove tenant access first. Environments of a deleted deployment are no longer offered when creating tenants.
- The data center is validated before it is saved.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managedatacenters.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_createadditionaldep.html

## Storage accounts
TMS manages a blob storage account per tenant; at runtime documents use the tenant's selected account.
**Where:** **Configuration > Storage Accounts**.
- Create: **Account Name**, **Account Key** (the Storage Account Access Key, obtainable from the Azure Management portal), **Create**, **Close**.
- Update: select, change, **Update**. Delete: select, **Delete**, **OK**.
**Gotchas:** After updating a key, the previous key stays active until the cache expiration period passes. The storage account chosen for a tenant at creation cannot be changed later.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managestorageaccount.html

## Message Connector pools and alerts
Shared pools of Message Connectors for the data center.
**Where:** **Configuration > Message Connector > Message Connector Pools** (Shared Message Connector Pools page, list under **All Pools**).
Create: **Create** > pool **Name** > **Data Center** (**On Premise Datacenter**) > **Create** for Message Connectors:

| Field | Notes |
|---|---|
| **Name** | Unique |
| **Active** | Each pool needs at least one active connector (Default: Active) |
| **Message Connector URL** | URL of the connector |
| **Process Password** | Optional; only if set in the Message Connector configuration |

**Test Connection**, **Save**. Status column green = connected, red = failed. Pool **Test** is green only if all connectors connect. **Refresh** reloads.
Adding connectors to an existing pool gives high availability (use a separate machine, not a second instance on the same one), load balancing and performance, but random instance selection can complicate troubleshooting. A separate pool suits a high-load customer (dedicated pool) or special set-ups such as a pool with extra tracing.
**Gotchas:** The same connector cannot be added twice to one pool, but can be in several pools.
Alerts: **Configuration > Message Connector > Message Connector Alert Notification**.

| Setting | Default |
|---|---|
| **Interval Period (In minutes)** (how often all connectors are checked) | 60 |
| **Retry Count** (max re-checks while still down) | 5 |
| **Notification Email Address** | none; config saves without it but no alerts are sent |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_messageconnectorpools.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managemcalerts.html

## Create a tenant and its general settings
**Where:** **Tenants > Create New** (Create Tenant page), tabs **General** and **Additional Environments**, then **Save**, **OK**.
Before you begin: database server name; tenant name, email, primary user; number of recurring imaging and transformation volume licences per tenant. Reserve volume cannot be allocated to a tenant.
On creation the system: creates the tenant active in the production deployment, adds it to the database server, emails login credentials and links (TotalAgility, Workspace, TotalAgility Studio), and generates the tenant session ID. A standard user can ask an administrator to recover a tenant whose creation failed.

General tab:

| Field | Notes |
|---|---|
| **Name**, **Description** | Unique name |
| **Administrator User** / **Administrator Password** / **Confirm Password** | Password should match the documented pattern: lower case, upper case, digit, special character, at least 10 characters |
| **Database Server** | |
| **Storage Account** | Defaults to the storage type set at TMS install; cannot be changed after creation |
| **Expiration Date** | Today or later; after it the tenant is deactivated in all environments. To reactivate, clear it or set a future date |
| **Tungsten Proxy Region** | US, EU, APAC, US NVT, EU NVT, APAC NVT; settable for a new tenant only |
| **Company Name**, **Company Address**, **Contact Number**, **Email**, **Country**, **Notes** | Email receives Advanced Studio and Workspace URLs |
| **Number of Tenants** | Read-only count on the chosen database server |
| **Enable Concurrent System Tasks** | Optional; in-memory system tasks with several Core Workers. Useful only for small installations (fewer than five tenants); for larger ones the docs recommend the standard round-robin approach |
| **Override Maximum Ingest Threads** / **Maximum Ingest Threads** | Max concurrent polls per import source in Import connection. Min 1 (default), max 5 |

Production environment settings:

| Setting | Notes |
|---|---|
| **Advanced Studio Access** | Allowed by default; if not allowed, Station and Volume licence details are hidden |
| **Reporting** | **Enable Reporting Feature** No (default) / Yes. With Yes: retention run time (default 00:00, UTC, daily); **Document Retention Period** 30 days; **Unprocessed Incomplete Messages** 30 days; **Database Command Timeout in Seconds** 600; **WSA Batch Size** 10000; **Max MQ2 Staging Iterations Number** 100; **ETL Batch Size** 10000; **Drop Indexes on MQ2 Staging** No; **Run Daily** (ETL transform time, run in tenant off-hours); **Purge Interval** 5 days |
| **Retention Policy** | See next topic |
| **Station Licenses and Volume Licenses** | Set max per licence type (e.g. TotalAgility Concurrent Full User), **Update**. Allocation is subtracted from overall BPO licences; over-allocation warns |

Reporting flow: data goes from the OPMT queue to the Staging database, then, inside the transformation window (default nightly), to the Data Warehouse. On upgrade from an earlier version, a tenant's Reporting settings are inherited from what it set in Advanced Studio.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_createtenant.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_configtenantgensettings.html

## Tenant retention policy (per environment)
Automatic clean-up to limit database size. Changes are audit-logged; settings survive upgrade.
**Where:** tenant General tab (and each additional environment) > Retention Policy; tabs Version, Time, Document, Execution.

| Tab | Items | Options and defaults |
|---|---|---|
| **Version** | Forms, Processes, Business Rules, Classification Groups, Extraction Groups, Folder Types, Document/Activity Variants, Data Models, Packages, Test Suites, Advanced Studio | **Custom** (default: last 10 versions, min 1) or **All** |
| **Time** | Internal Users (1 year), External Users (6 months), Audit Log Entries (1 month), KCM/TCM Packs (1 month); min 1 day each | **Custom** or **Indefinitely** |
| **Document** | Retain Documents | **Custom** (default 6 months, min 1 day) or **Indefinitely** |
| **Execution** | **Retention Chunk Size**, **Maximum Jobs** | Default 250 for documents, 1000 for jobs |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_configtenantgensettings.html

## Additional environments for a tenant
**Where:** tenant **Additional Environments** tab.
1. **Environment** list: pick an environment (from an additional deployment).
2. **Tungsten Proxy Region** (new tenant only).
3. **Separate Database**: **Yes** creates a database named after the environment; **No** (default) adds the schema to an existing tenant database chosen in **Database Name**.
4. **Advanced Studio Access** (Yes by default), Reporting and Retention policy groups as for production.
5. **Add** (shows environment name, separate database, database location, licence), repeat, **Save**.
If a tenant is created with an additional deployment, an email with the deployment link is sent.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_addenvtotenant.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_createtenant.html

## Update, disable, delete and email tenants
- Update: select the tenant (Update Tenant page). On **General**, database server, storage account and data center are read-only; the **Database Connection** group shows the production connection string read-only but copyable (e.g. to configure Insight Analytics Reporting). **Additional Environments** shows environment, deployment, database location, status, upgrade status, action status message, and delete. An environment associated with other environments cannot be deleted. **Save** emails the tenant that details changed.
- Disable: **Tenants > Upgrade** > choose **Deployment** (production by default) > **Disable Environments** > **OK**. All tenants in the selected deployment are disabled even if one is selected. The button exists only if the deployment has at least one tenant environment.
- Delete: environments must be disabled first; not possible while status is Upgrading or Active Pending Upgrade. **Tenants > View Existing** > tick tenant (expand to see additional environments) > **Delete** > **Yes**. Permanent.
- Email: **Tenants > Send Email** > tick tenants (or header **Name** box for all) > **Subject**, **Body** > **Send**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_modifytenant.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_disabletenants.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_deletetenant.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_sendemailtotenants.html

## Tenant actions (retry, recover, activate, move database, separate environment databases)
Create/update/delete run asynchronously as background tasks. Administrator only. Statuses: Creating, Updating, Deleting; failures: Create Failed, Update Failed, Delete Failed with text in **Action Status Message**. Only one action at a time per tenant.
**Where:** **Tenant Actions** menu.
- **Retry**: rerun a failed action.
- **Recover**: if retry fails, restore the previous working configuration. For Create Failed it deletes the tenant data.
- Activate/deactivate: Activate/Deactivate Tenant page, pick **Tenant**, **Activate** / **Deactivate** for production or development status. Bulk options **Activate All Tenants** / **Deactivate All Tenants** (enabled when at least one tenant exists).
- **Update Tenant Database Server**: deactivate the tenant first; IT must copy and restore the tenant database to the new server; then pick **Tenant**, **New Database Server**, **Update**.
- **Separate Tenant Environment Databases**: split an environment schema (e.g. Live, Dev1, Dev2 in one database) into its own database, so one environment can be rolled back alone. Before: back up the tenant database; create `TotalAgility_<tenantCode>_<EnvironmentName>`; restore the backup into it; run `Drop_Schema_Objects.sql` on the new database (replace `<DevEnvironment>` and `<DevEnvironmentReportingStaging>` with the schema names, e.g. Live and reportingstaginglive). Script path under the install directory: `\\Tungsten\TotalAgility\Agility.Server.Web\TenantManagement\Scripts\Drop_Schema_Objects.sql`. Then pick the **Environment**, **OK**, **Update**. Wait five minutes after dropping schemas before browsing the tenant (cache).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_tenantactions.html

## Licensing: activation and statistics
Licensing is defined per deployment; each tenant gets licences per environment.
**Where:** **Licensing > Activation** (License Activation page) and **Licensing > Statistics**.
Activation: pick **Deployments**; if not preconfigured at install, enter **Server Name** and **Port Number** for **Primary Server** and **Backup Server** and select **Set Primary & Backup License Servers**. Activation type **Automatic** (**Serial Number**, **Product Code**) or **Manual** (**Activation Code**); Machine Id and Activation Code Version are generated. **Activate**, **Close**. The page says to activate the backup license server if the primary server is disabled (it does not say failover is automatic).
Statistics: tabs **Primary** (default), **Backup**, **Tenants** (production deployment tenants). **Show Expired Term Licenses** lists expired term licences. Per tenant: System Licenses (start/expiry), Station Licenses (available, max, dates), Volume Licenses (annual pages, remaining, renewal date). For additional deployments pick the deployment and optionally **Environment**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managelicensing.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_activatelicense.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managelicensestats.html

## TMS settings: email template, analytics, users, auto upgrade, tenant retention
**Where:** **Settings** menu.
- **Email Configuration** (Manage Email Template): subject and body sent to new tenants with links for production and additional environments, via the configured SMTP server. Placeholders include `{HeaderImageURL}`, `{BannerImageURL}`, `{FooterImageURL}`, `{DesignerURLs}`, `{WorkspaceURLs}`, `{IntelligentDocumentProcessingDesignerURLs}`, `{IntelligentDocumentProcessingWorkspaceURLs}`, `{UserName}`, `{Password}`, `{IntegrationServerURLs}`. Placeholders can be rearranged; image URL placeholders may be changed, the URL placeholders should not be. The password sent is temporary.
- **Application Analytics**: telemetry is sent by default; tick **Opt out** (default clear), **Save**.
- **Users** (Manage Users): account lockout policy **Maximum Number of Logon Attempts** (default 5) and **Account Lockout Duration (Mins)** (default 30). Create user: **Name**, **Username**, **User Type** (**Administrator** can edit database servers; **Standard** cannot), password 8 to 64 characters, printable ASCII and Unicode allowed, **Account Locked** (default clear). Delete is permanent.
- **Auto Upgrade Configuration**: when the OPMT deployment version is higher than the Integration Server and an upgrade is detected on restart of the Core Worker Service, the Auto Upgrader utility upgrades Transformation Designer automatically; Integration Server must be upgraded by running Auto Upgrader manually. Settings: **Setup path** URL of the installer repository, **Username**, **Password**, **Secured connection** (SFTP instead of FTP).
- **Retention Period**: **Retention Period (Post Expiry)** default 60 days; a daily system task permanently deletes tenants expired longer than that (example: expiry 1 Jan 2025 + 60 days, deleted 2 Mar 2025).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/c_managesettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managemailconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageappanalytics.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageusers.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_configautoupgrade.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageretentionpolicy.html

## Upgrade tenants: standard process
Two routes: the TMS (standard upgrade) or the OPMTDBUpgrader utility (zero-downtime). If OPMT is installed with the Integration Server, stop all services before upgrading a tenant or the upgrade fails.
Before you begin: tenant databases are upgraded per deployment. Upgrading the TMS servers upgrades only the MasterTenants database, not DataCenterTenants or tenant databases. Upgrade the deployment servers first; a newly installed deployment server needs a manual DataCenterTenants upgrade.
**Where:** **Tenants > Upgrade** (Upgrade Tenants page: data center, **Deployment** list, read-only Host URL and Version, tenant table with status, upgrade status, result).
1. Pick the deployment.
2. Expand a tenant to see who uses the deployment's environments (icon not shown in text).
3. Tick tenants, **Upgrade Environments**, **Yes**, **Refresh**; read the Result column.
4. **Close**, then check the tenants work (e.g. log in to Advanced Studio).
**Gotchas:** If the deployment server is still on the old version, the tenant databases are not upgraded and the result says the TMS and deployment versions do not match. Log file `TungstenTotalAgilityTMSInstallLog.txt` in `\\ProgramData\Tungsten\InstallationLogs`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_upgradetenants.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_upgradeprocess.html

## Upgrade tenants: zero-downtime process (OPMTDBUpgrader)
Tenants are upgraded with the OPMTDBUpgrader utility while their system keeps running; no extra servers needed. Advanced Studio is disabled for all tenants during the server upgrade so new features are not used while old-version servers still run.
1. Run `TotalAgility.Install.OPMTDBUpgrader` from `\\TotalAgility\Utilities\OPMTDBUpgrader` on an Application server as administrator (it reads DataCenter connection details from that server's config; elsewhere you enter them).
2. **Next**; Databases window: MasterTenants and DataCenter connection strings (pre-upgrade of master/datacenter tables); **Next**, **Yes**.
3. **Select deployment to upgrade**; pick one, several or all tenants; **Pre Upgrade**; **Yes**. Each tenant is deactivated during its data upgrade; Advanced Studio access is off for all until the end. **Refresh** shows Upgrading; **View Results**; status becomes Post Upgrade Pending.
4. Databases are now backward compatible; close the utility.
5. Upgrade all OPMT deployment servers (`\\TotalAgility\\OnPremiseMultiTenancyInstall`, run Setup.exe) and the TMS server (`\\TotalAgility\\TenantManagementInstall`, run Setup.exe).
6. Test by re-enabling Advanced Studio access for one tenant on the tenant update screen.
7. Reopen the utility, **Post Upgrade**: runs clean-up scripts for tenant, master and datacenter tables and re-enables Advanced Studio. Each tenant is again deactivated during this data upgrade. After this the tenants are no longer backward compatible with the previous version.
**Gotchas:** Rollback is only to the backup taken before the upgrade started. Zero-downtime is supported only from the immediately preceding supported version; the page's example says 2026.1 supports it only from 2025.2, and another version gives an error.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_zerodowntimeupgradetms.html

## Trace logging per tenant
Detailed low-level trace logs for product components, enabled per tenant and environment with per-component levels, to troubleshoot specific tenants while keeping log volume down. Administrator only. Set the output location first; it is shared by all tenants.
**Where:** **Trace Logging > Output Settings** and **Trace Logging > Tenant Logging Settings** (Trace Logging Configuration page).
Output settings (Trace Logging Output dialog): **Output format** **File** (default); **File path** including file name (e.g. C:\Logs\Log1.txt), which overrides the configuration file setting (without a file name the configuration file settings are used); **Use File Rollover** with **Max File Size in KB** and **Max Number of Files** (min 2). Files are named with the prefix plus component and process ID, e.g. `Log1.Agility.Server.Core.WorkerService.<ProcessID>`; existing files are appended to.
Add configuration: **Add Tenant Logging Configuration** > **Tenant** > **Environment** > **Apply to components** > **Component Logging Level** per component > **Save**, **OK**.
Components: BPM, BPM Unity, Transformation Server, Transformation Server Performance, Transformation Configuration, Capture Data Layer, Capture Data Layer Imaging, Capture Data Layer Extensions, Capture Data Layer Logical Extensions, Capture Document services, Reporting.
Levels: **None** (default), **All**, **Critical**, **Error**, **Warning**, **Information**, **Verbose**.
Edit: select tenant (Update Tenant Logging Configuration; **Tenant** and **Environment** read-only), change levels or **Clear all** (all to None), **Save**; **Refresh** if the table does not update. A duplicate tenant/environment entry prompts to replace (Yes/No).
Delete: tick tenants (or header box for all) > **Remove Logging Configuration**.
**Gotchas:** At least one level must be set. Any filter on BPM Unity needs a system restart to take effect. The docs suggest trace logging is often not needed for dev/test/staging, short-lived, non-critical or low-activity tenants. Example: Transformation Server components at All for a tenant whose activities never finish and Error for one that is only slow.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/c_managetracelogging.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/c_scenariosofusingtracelogging.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_configureoutputsettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_addtraceloggingconfiguration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_edittraceloggingconfiguration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_deletetraceloggingconfiguration.html
