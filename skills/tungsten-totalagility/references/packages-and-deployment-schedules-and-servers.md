# Packages and deployment: Schedules and servers

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- System menu overview and categories
- Job schedules
- Deployment servers
- Deployment schedules (continuous deployment)
- Ch. 11 System: Categories
- Ch. 11 System: Job schedules
- Ch. 11 System: Deployment servers and Deployment schedules

## System menu overview and categories
System menu holds: Categories, Job schedules, Deployment servers, Deployment schedules, System settings, Access settings, Additional settings, GitHub file manager.
Categories group related items and control access.
**Where:** **System** > **Categories** > **New**: **Name**, **Parent category** (default None), **Description** (max 60 characters), **Category access** (default Everyone; **Add** to restrict) > **Save**. Edit: select (**Edit category**), **Associations** shows linked items (filter by **Type**). Delete via context menu.
Out-of-the-box: Default Category, System Category, TotalAgility Forms (Workspace forms, DocAI, Management Console sub-categories), Business Rule Parameters (only after upgrade or importing a logic rule from an older map; business rule parameters become server variables here).
**Gotchas:** Default and System categories cannot be deleted (description editable). No access to a category = no access to its artifacts. Management Console is on-premise only (not multi-tenant or Azure); on upgrade, "Import system Workspace package" imports both Workspace and Management Console packages; manual Management Console package import needs "Overwrite non-versioned items". Custom categories are recommended.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_systemnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_categories.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_categorynew.html

## Job schedules
Built-in Job Scheduler: a schedule = process + initialization data + frequency. Use for periodic work (DB updates, third-party sync).
**Where:** **System** > **Job schedules** > **New** (**New job schedule**).
| Setting | Default / notes |
|---|---|
| **Name**, **Category** | Category defaults to working category |
| **Active** | On |
| **Process** | Map to run; its **Initialization parameters** mapped to a server variable or static value via **Mapping** |
| **Start time** | **Now** or **Specific time** (default) |
| **Number of jobs to create** | 1 per run |
| **How often** | **Once** (default), **Every (X) minutes**, **Hourly** (with day check boxes), **Daily** (Sun-Sat, ends after 1 occurrence by default), **Weekly**, **Monthly** |
| **End at a specific time** | Clear |
| **End after number of occurrences** | Clear |
| **Create new job if one is running** | Clear it to allow only one running job at a time |
| **Use business calendar** | Clear (runs all calendar days) |
Built-in schedules (do not delete): SYSTEM (do not delete) - AUTO WORK ALLOC, SYSTEM (do not delete) - DELEGATION, SYSTEM (do not delete) - Reset Sampling.
Edit (**Edit job schedule**), delete, unlock from context menu; schedules are locked on creation.
Examples: once at a date (1 job, start time); Monday and Friday x10 (Daily, tick days, end after 10); weekly Wednesday from week 2 to week 18 (Weekly, end at time); twice every 6 months (2 jobs, Monthly, 6).
**Gotchas:** In packages, job schedules do not carry their process and server variables.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_jobschedule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_jobschedulenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/c_packages.html

## Deployment servers
Registered target environments (test, production) for one-click or scheduled package deployment and comparison.
**Where:** **System** > **Deployment servers** > **New** (**New deployment server**).
| Field | Notes |
|---|---|
| **Name** | |
| **URL** | e.g. `https://<servername>.tta.dev.[cloud-domain].com/` |
| **Windows authentication** | Use Windows credentials |
| **Credential storage** | **Local** (default): username and password. **External**: secret names for username and password in the configured external storage |
Edit by selecting the server (**Edit deployment server**); delete via the context menu. Add and delete write audit log entries under the Package category.
**Gotchas:** Read-only access shows servers but blocks create/edit/remove. The docs do not state which account type or logon method the remote server must accept for these credentials (Not stated in the docs).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_deployservers.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_deployservernew.html

## Deployment schedules (continuous deployment)
Deploys a package to one or more deployment servers on a schedule, with optional notification process.
**Where:** **System** > **Deployment schedules** > **New** (**Deployment schedule** page). Needs Write or Full control ACL permission.
General tab: **Name**, **Category** (working category), **Active** (on), **Start** (**Now** or **Time**, default Time), **How often** (Once default, Every (X) minutes, Hourly, Daily, Weekly, Monthly), **End at a specific time** and **End after number of occurrences** (clear; not for Once), **Create new job if one is running**, **Use business calendar** (clear).
Notification tab: **Process** (or **Create new process**, which creates a process with initialization variables `STATUS` (string, PASS or FAIL) and `SCHEDULE` (string, schedule name); map parameters to a server variable or inline value); **Notify on success** (clear; failure always creates a job).
Deployment tab: **Package** list; **Import options** tab as for Deploy a package.
Save > **Close** (locked) or **Close and unlock**. Context menu: modify, **Delete**, **History** (status progress/completed/failed; **View** errors per **Deployment server**, artifact name/type/version/description; failed test cases with map name and reason), **Unlock**.
Run behaviour: success logs 'Complete' in schedule history; if execute test plans is true and a test fails, nothing deploys and 'Failed' is logged; a failure on one server is logged and the next server continues; with **Allow solution rollback** on, a failed deployment is rolled back. Add/modify/delete is audited in Workspace.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysdeploymentschedules.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysdeploymentschedules.html

## Ch. 11 System: Categories
Group related items (resources to processes) and restrict or provide access. Out of the box: Default Category, System Category, TotalAgility Forms (Workspace forms, DocAI and Management Console sub-categories), Business Rule Parameters (only on upgrade or importing a logic rule in an older map; business rule parameters are imported as server variables into it). Custom categories are recommended; categories can be nested.
**Gotchas:**
- Default and System categories cannot be deleted (descriptions can be changed).
- Management Console sub-category: on a clean on-premise install it is on the Category list for Navigations and Packages; on-premise multi-tenant and Azure have no Management Console in Advanced Studio and Workspace. On upgrade, the "Import system Workspace package" option imports both Workspace and Management Console packages; when importing the Management Console package manually, select "Overwrite non-versioned items".
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Job schedules
Built-in Job Scheduler: a schedule = process + initialization data + frequency; creates jobs at set times or intervals (database updates, third-party sync).
System schedules: SYSTEM (do not delete) - AUTO WORK ALLOC (automatic work allocation), SYSTEM (do not delete) - DELEGATION (checks for completed delegation), SYSTEM (do not delete) - Reset Sampling (resets quantity counts).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Deployment servers and Deployment schedules
- Deployment servers: connect development, test and production; compare source and target servers for discrepancies, then deploy the package to the target.
- Deployment schedules: continuous deployment of packages to multiple deployment servers at a scheduled time; optional notification process for success or failure; once active, runs at the next scheduled time.
  - Success: audit log entry in the deployment schedule history with status 'Complete'.
  - If execute test plans is 'true' and a test case fails: no deployment; status 'Failed'.
  - Failure on one server: entry recorded for it and deployment continues to the next server; errors per server recorded; if the **Allow solution rollback** system setting is selected the solution is rolled back.
**Gotchas:** configuring a deployment schedule needs access control list permissions Write or Full control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
