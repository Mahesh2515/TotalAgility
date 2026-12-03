# Workspace and jobs: Workspace

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Workspace overview, log on, navigation
- Notes between users (Workspace mailbox)
- User profile, persona, MCP tool permissions
- Grids: columns, copy cells and rows
- Metadata filters (work type fields in queries)
- Work queue and shared queries
- Create, maintain, share, filter and sort work queue queries
- Take, complete, reassign, annotate an activity

## Workspace overview, log on, navigation
Workspace is the run-time web app: view/take/manage activities (including case activities), create and find jobs, manage resources and work allocation, administration. It can be customized or extended.
**Where:** URL form `http://server name/Workspace` (example given in the docs).
- Log on with username and password, then **Log in**. With Federated Security, browsing a TotalAgility form URL without a valid session ID redirects to the Federated Security logon screen.
- Default landing page is the Work Queue (private and shared queries). If the user's profile has a persona, **Home** or re-logon shows that persona's landing page instead (see profile topic).
- Header: **Home** (Work Queue), **Pending Notes** / **Read Notes** (notes inbox indicator), **Help**, plus an unnamed user icon for profile and log out.
- Main menus: **To Do** (activities), **Jobs**, **Resources**, **Administration**, **Apps** (solutions created for use).
**Gotchas:** Header icons and the profile/logout icon are images with no text in the converted pages (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_intro.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_gettingstarted.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_logintokofaxtotalagilityworkspace.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_gettingfamiliarwiththetotalagilityworkspaceinterface.html

## Notes between users (Workspace mailbox)
Internal messaging between resources without a mail server.
**Where:** header **Notes** icon (**Pending Notes** when unread exist) > Mail Box > **Create** > Notes - Add New.
Steps: choose user in **To**, enter **Subject** and **Body**, **Send Note** (**Clear** empties).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_sendingannotetoanotheruser.html

## User profile, persona, MCP tool permissions
**Where:** top-right user icon > **Profile**.
Shows **Full Name**, **Username**, **Password**, **Email Address**, **Supervisor Name**, **Work Allocation Rule**, **Working Group**, **Persona**.
- **Change Password** link: **Old Password**, **New Password**, **Confirm Password**. Only logged-on users can change it. On Windows the Microsoft Virtual keyboard is disabled in password-mode boxes.
- **Browse for Profile Picture** to add, modify or delete a picture.
- Work allocation rule: clear, open the **Work Allocation Rules** dialog, pick **Category** then rule, **OK**.
- **Working Group**: changing group makes that group's jobs available to you and activates the group's work allocation rules (queue re-prioritised).
- **Persona**: determines landing page on **Home** / logon; none = general work queue. Personas are defined in Advanced Studio ("Manage Personas").
- **Save**.
**MCP Tool Permissions** section: lists MCP tools the user has approved, grouped by server (filter by **MCP Server**). Select tools (or header checkbox for all) > **Revoke Approval** > **Yes**. Revocation is immediate; user is asked for consent again next time the tool is needed.
**Gotchas:** The icon that opens the Work Allocation Rules dialog is missing in text.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_updatingtheuserprofile.html

## Grids: columns, copy cells and rows
- Column header arrow > **Sort Ascending** / **Sort Descending**; **Columns** menu checkboxes hide/show (all visible by default).
- Copy: in Work queue and Workload controls, Job list control and Table: CTRL+C or right-click **Copy cell** (string) / **Copy row** (comma-separated values).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_managingcolumns.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_copytextfromcellorrow.html

## Metadata filters (work type fields in queries)
Metadata = work type fields used as filters in Work queue control, job queries and so on.
**Where:** (job query example) **Jobs** > **Find** > **Add** > expand **Metadata filters**. Metadata filters appear only after a **Work Type** is selected in the query.
| Setting | Default |
|---|---|
| **Filter Operator** (combine filters) | OR |
| Field | e.g. a work type field |
| **Operator**: =, >, >=, <, <=, IN, NOT IN, LIKE, NOT LIKE | = |
Then enter value > **Add** (adds row to table) > **Save**.
Wildcards (with LIKE / NOT LIKE, for case references and String metadata): question mark matches one character (Bl?ck), asterisk matches one or more characters (North*), tilde escapes a literal question mark, asterisk or tilde (West~* finds West*, West~~ finds West~).
Date fields: default `@Today` (start of day); relative form `@Today + 10`, `@Today - 7`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_createmetadataws.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_creatingajoblistquery.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_workqueuequery.html

## Work queue and shared queries
Work queue lists tasks assigned to you and to your groups. A custom work queue form can be built in Advanced Studio.
**Where:** **To Do** > **Work Queue**, or **Home**. Query panel has **Personal** (your queries) and **Shared** (out of the box).
Out-of-the-box shared queries: **Alerts**, **All Activities**, **All Work Due This Week**, **All Work Due Today**, **Me and My Groups (excluding Everyone)**, **Me and My Groups Work**, **Me and My Subordinates Work**, **My Activities**, **My Work**, **My Work Due This Week**, **My Work Due Today**.
- "excluding Everyone" hides activities assigned to the Everyone group; **Me and My Groups Work** includes them.
- **Fav** sets the selected query as default on opening.
- Query panel only shows if **Allow query selection** is on in the **Search** properties of the Work queue control (Advanced Studio). Clearing it hides the panel and shows the summary directly. Users can also hide it with a panel icon and restore with **Show Queries**.
- Summary columns: **Activity Name**, **Process**, **Priority** (1 highest, 100 lowest), **Due Date**, **Assigned To**, **SLA (Activity)**, **Actions**.
**Gotchas:** Personal queries are described as created in Advanced Studio on one page, but the create page shows creating them in Workspace (both apply). Priority range stated as 1-100 here but activity priority filter accepts 1-10 (see next topic).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managingactivities.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managingworkqueues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_querypanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_hidequerypane.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingthewqsummary.html

## Create, maintain, share, filter and sort work queue queries
**Where:** Work Queue > query panel **Add** (create) or select query > **Edit Query**.
Filters:
| Field | Notes |
|---|---|
| **Assigned To** | System (pending automatic tasks), Me, Me and My Groups (excluding Everyone), My Direct Subordinates, Me and My Direct Subordinates, My Subordinates, Me and My Subordinates |
| **Due Date**, **Activity SLA**, **Activity Name**, **Process**, **Job ID**, **Case Reference**, **Case Tasks Only** | |
| **Work Type** | enables metadata filters |
Advanced filters and display settings:
| Field | Notes / default |
|---|---|
| **Job SLA**, **Job State** | |
| **Priority Source** | Activity or Job (default Activity) |
| **Priority** | Activity 1-10 (1 highest); Job 1-100 (1 highest) |
| **Activity Type** | All, Standard, Alert Task |
| **Due Date Order** | Activity or Job (default Activity) |
| **Maximum Results** | number of latest activities retrieved |
| **Show query result count** | badge with total count regardless of limit; performance overhead |
- **Run** previews (the Edit Query tab shows pending automatic tasks; activity link opens job viewer). **Save** stores under **Personal**. **Save as New**, **Revert** (enabled only after changes), **Cancel**, **Delete** (confirm **Yes**).
- **Columns** dialog: move between **Available** and **Selected**; edit **Width (px)** by double-click; **Display as** editable for Due Date, SLA (Activity), SLA (Job), Pending Time; **Up**/**Down** reorder; at least one column. Resized widths persist for the session only.
- **Filter** (run-time filter panel, **Filter Options**): only filters enabled in Advanced Studio appear; none if query has no filter fields. Operators =, >, >=, <, <=, IN, NOT IN, LIKE, NOT LIKE with wildcards; multiple processes selectable. **Apply Filter** / **Clear Filter**. Opening **Edit Query** while the filter panel is open clears all filter values.
- **Share**: **Edit Query** > **Share**; find resource (**Find** or **Advanced Search**), **Add** to **Selected Resources**, **OK**. Query appears in the **Shared** folder of those resources. Users cannot see other users' personal queries.
- **Sorting**: up to three fields (**Sort Order 1**-**3**), Ascending/Descending, on displayed columns and work type fields; not on Job SLA or Activity SLA. Requires **Enable custom sorting** for Work queue in Advanced Studio (System > System settings > System > General). None on all three = no sorting regardless of design-time sort. Custom sorting enabled but no order at design or run time = default sort order.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_workqueuequery.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_wq_querymaintain.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_workqueuecolumns.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_workqueueaddfilters.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_workqueuesharingquery.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_sortcolumnsinWQquery.html

## Take, complete, reassign, annotate an activity
**Where:** Work Queue, **Actions** column.
- Select activity name > enter comment > **Complete**; or **Take Activity** then **Complete**; or **Complete Activity** directly (removed from queue).
- Complete-and-take-next: a **Complete** button with a .NET action that uses the global variable `WORKQUEUE_FILTER` takes the next activity according to the user's filtered/sorted work queue rather than default system sorting. Unmodified forms return to the work queue after completion.
- **Reassign** (single activity): pick resource in **To** > **Reassign**.
- **Add Note**: Note box > **Add**.
- **View Job**: opens job viewer; live job properties can be modified there.
- Bulk reassign: **To Do** > **Reassign**: **Reassign From** (individual or group you are responsible for), filter by work type, due date, process, version, activity (list includes skinned versions of template processes), select tasks, **Reassign To**, **Reassign**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_takingandcompletinganactivity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_reassigninganactivity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_addinganotetoanactivity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingthejobdetailsofanactivity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_reassigningactivities.html
