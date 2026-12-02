# Workspace and jobs: Jobs

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Common buttons, job actions and viewer toolbars (icon reference)
- Create a job, case or job in case
- Find jobs and job queries
- Maintain, filter, share and sort job queries; job query columns
- Job and case job properties page (debugging a job)
- Modify live job properties (job viewer)
- Job lifecycle actions: hold, suspend, terminate, activate, recover, note, owner, state
- Re-evaluate skin, score and preconditions
- Ch. 5 Workspace: Create work
- Ch. 5 Workspace: Manage work

## Common buttons, job actions and viewer toolbars (icon reference)
Reference list of action names a user sees as icons. Useful to map a support report ("I clicked X") to a function. In brackets: the name the help gives each icon (plain text, not a UI label); "icon not named in the help" where the help gives none; "image" where the cell is an image with only alternative text.
| Group | Action names (icon name in the help) |
|---|---|
| Common | **Create** (add_circle), **Add** (icon not named in the help), **Delete** (red), **Browse** (image, alternative text "Browse"), **Actions** (gears), **Move Up** (icon not named in the help), **Move Down** (icon not named in the help) |
| Job / case job actions | **View Job** (view), **Activate** (green), **Change Owner** (icon not named in the help), **Change State** (timelapse), **On Hold** (pause_circle_filled), **Recover** (grey4), **Suspend** (radio_button_checked), **Add Note** (comment-plus-outline), **Terminate** (red), **Refresh** (grey4), **View Subjob** (view_child), **Re-evaluate Pre-conditions** (reeval_precondition), **Re-evaluate Score** (reeval_score), **Re-evaluate Skin** (reeval_skin) |
| Case job properties | **Update Value** (update_value), **Update Target Date** / **Update Actual Date** (accent-blue), **Loaned Resources** (loaned_user), **View** (view; displays the note), **Change State** (change_state), **Update View properties** (green; linked cases / associated jobs), **View Subjob** (view_child), **Unlock** (lock-open; documents or folders), **Day Ahead** (icon not named in the help), **Activities** (green), **My Work / My Jobs** (my_activity), **Productivity** (chart-areaspline), **Update** (arrow-up-bold-circle), **Edit** (icon not named in the help) |
| Activity SLA icons | **Green**, **Red**, **Amber**, **Black**, **Purple**: each an image whose only alternative text is "Green status", "Red status", "Amber status", "Black status", "Purple status". Only Green has an Action text (status of the job assigned by the user; example: can indicate the job is complete). |
| Work queue activity actions | **Take Activity** (advanced_after_processing), **Complete Activity** (icon not named in the help), **Reassign** (icon not named in the help), **Add Note / Process Design Notes** (comment-plus-outline), **View Job** (view) |
| Manual work allocation | **Reset Resource**, **Un-delegate** (one row, one icon, icon not named in the help), **Resource/User** (icon not named in the help; identifies the resource as a user), **Allocate & Leave** (grey3), **Allocate & Remove** (cancel) |
| Resources | **Associated Groups** (supervisor_account), **External User** (external_user; any valid email ID as external resource), **Resource Group** (supervisor_account) |
Job Viewer toolbar: **Job History** (historical_timing_configuration), **Information** (info; job ID, primary map name/version, creator, creation date, status, finish time), **Re-evaluate Skin** (icon not named in the help), **Expected Finish Time** (timer; editable), **Resources** (supervisor_account; Edit Floating Role Resources), **Process Design Notes** (comment-plus-outline), **Zoom Slider** (image, alternative text "Zoom slider"), **Overview** (process_viewer), **Zoom to fit** (accent-blue), **Orientation** (icon not named in the help; vertical), **Legend** (accent-blue), **Refresh** (icon not named in the help), **View Previous** (icon not named in the help).
Activity properties in Job Viewer: **Information** (info; Node ID, status, node type, automatic or not; for a Custom service activity node type = custom service group name), **Restart here** (icon not named in the help), **Restart next** (icon not named in the help; only if another activity follows), **View Process** (accent-blue), **Priority** (warm-yellow), **Due Date** (accent-blue), **Resources** (supervisor_account).
Process Viewer toolbar: **Information** (info), **Priority** (warm-yellow), **Duration** (timer), **Budget** (coin), **Expected Cost** (icon not named in the help), **Resources** (supervisor_account), **Performance** (chart_line), **Zoom Slider** (image, alternative text "Zoom Slider"), **Overview** (process_viewer), **Zoom to fit** (icon not named in the help), **Orientation** (icon not named in the help), **Legend** (accent-blue), **Refresh** (grey4), **View Previous** (icon not named in the help), **Tools** (icon not named in the help; customize a process; only with access privileges), **View Process** (accent-blue; only for an embedded process or subjob).
Activity properties in Process Viewer: **Information** (info), **Priority** (warm-yellow), **Due Date** (accent-blue), **Duration** (timer), **View Process** (accent-blue; only for an embedded process or subjob), **Resources** (supervisor_account).
**Gotchas:** Several different actions share one icon name: red (Delete, Terminate), green (Activate, Update View properties, Activities), grey4 (Recover, Refresh), accent-blue (several viewer buttons), supervisor_account (Associated Groups, Resource Group, Resources). The same action can carry different icon names in different tables: Refresh is grey4 in job actions and Process Viewer but not named in Job Viewer; Zoom to fit is accent-blue in Job Viewer but not named in Process Viewer; Re-evaluate Skin is reeval_skin in job actions but not named in Job Viewer. Red/Amber/Black/Purple SLA rows have no description at all.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_commonlyusedbuttonsandicons.html

## Create a job, case or job in case
A job is a running instance of a process.
**Where:** **Jobs** > **Create**.
| Type | Fields |
|---|---|
| Job (process) | **Category**, **Process**, **Create Job Synchronously** (single thread; use when all activities are automatic and the map is synchronous), **Submit** |
| **Case** (case definition) | **Category**, **Process**, **Case Ref** (unique), **Submit** |
| **Job in Case** (case fragment) | **Category**, **Process**, **Case Ref**, **Business Process Maps** (lists all process and case maps), **Submit** |
Result shows the new ID as a link to its properties.
**Gotchas:** A case created without a case reference uses the job ID as case reference; searches (e.g. associated jobs) must then use the job ID as case reference.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managingjobs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_creatingajob.html

## Find jobs and job queries
**Where:** **Jobs** > **Find**. Query panel plus list of live jobs; per-job actions **View Job**, **Suspend**, **Terminate**, **Activate**; **Refresh**. Search box: choose **Job** or **Case** (default Job), enter job ID or case reference, Enter or **Search**.
Shared job queries: **Active Cases**, **Live Jobs**, **Live Jobs Created Today**, **SLA - Amber**, **SLA - Green**, **SLA - Red**, **Suspended Jobs**. **Fav** sets default. Panel requires **Allow query selection** in the Search properties of the Job list control.
Create job query (**Add**) filters:
| Field | Values |
|---|---|
| **Status** | Active, Live And Finished, Finished, Live, Completed, Ready For Evaluation, Pending Completion (completed but has taken activities), Suspended (failed-evaluation jobs cannot be suspended), Terminated, On Hold, Completed Awaiting Associated Jobs Completion, Completed Awaiting Associated Case Completion, Terminated Awaiting Associated Jobs Completion, Terminated Awaiting Associated Case Completion, Job Evaluation Failed, Archiving (long job histories), Terminating (e.g. case with hundreds of fragments) |
| **Created By** | Me, subordinates variants, Me and My Groups (excluding Everyone), or a named resource; **Clear** |
| **Category** + **Search sub categories**, **Process**, **Version**, **Process Type** (Job, Case, Associated Job, Business Rule), **Work Type**, **Job ID**, **Case Reference**, **Due Date**, **Start Date**, **Completion Date** | |
Advanced: **Job Owner** (Me, Me and My Groups, subordinate variants), **Job SLA**, **Job State**, **Priority**, **Suspend Reason**, **Score** (Equals default 0, Not equal to, Less than, Greater than, Less than equal to, Greater than equal to), **Maximum Results** (system limit set in Advanced Studio; tick the checkbox to override), **Show query result count** (performance overhead). Then **Run**, **Save** (to **Personal**).
**Gotchas:** On Hold delays all event processing; exceptions, milestones and triggers are affected; on expiry the job becomes active and activities pending.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_findingaJob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managejoblistquery.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_creatingajoblistquery.html

## Maintain, filter, share and sort job queries; job query columns
Same mechanics as work queue queries, on **Jobs** > **Find**.
- **Edit Query** > **Save as New** / **Save** / **Revert** / **Cancel**; **Delete** > **Yes**.
- **Columns**: **Display as** editable for Due Date, Creation Time, SLA (Job), Completion Time; widths persist for the session.
- **Filter** > **Filter Options**: only filters selected in Advanced Studio ("Job query filter fields"); same operators and wildcards; **Apply Filter** / **Clear Filter**; opening **Edit Query** with the panel open clears the filters.
- **Share**: query lands in the **Shared** folder of each selected resource.
- **Sorting**: up to three fields; not on Job SLA / Activity SLA. Requires **Enable custom sorting** > Jobs (System > System settings > System > General). Defaults: **Sort Order 1** Expected Duration, Descending; **Sort Order 2** None, Descending; **Sort Order 3** Disabled (only available when Sort Order 2 has a column). None on all three = no sorting.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_job_querymaintain.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_columnsinjoblist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_addfilterstojobquery.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_sharingqueries.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_sortcolumnsinJLquery.html

## Job and case job properties page (debugging a job)
**Where:** **Jobs** > **Find** > select job or case. Standard job: Properties page (Job ID, creator, process, creation time...). Case job: overview (reference, owner, creator, created date, progress %), activity list with **Assigned to** **Me** / **All** (All shows group activities; you can only take those assigned to you). The job and case properties forms live in the TotalAgility forms category and can be reused to build custom forms.
| Section | What it shows / does |
|---|---|
| **History** | subjob properties, process, version, node, status, creator, date, time spent, cost. Business rule history if business rule logging is enabled: select rule activity > **View Business Rule**; **View Parent** returns |
| **Documents** | folders (with child folders) and capture documents; click to preview in right pane |
| **Document Set** | tree of required documents and **Document Rules** (status **Passed**, **Not Run**, **Failed**); enter metadata under **Document Data** > **Save**; **Add** > **Add Document**: **Document Type**, optional **Name** (defaults to document set name), **Upload Document** (**Browse**) / **Link** (URL) / **No Document Required**; **Re-evaluate** rules after design-time rule changes; **Delete** documents |
| **Variables** | job variables; **Update Value** > **Update Variable Value** > **OK** |
| **Milestones** | **Update Target Date** / **Update Actual Date** |
| **Notes** | exception messages from failed actions on the job plus user notes; **Add** (**Type**, default System), **View**, **Update** |
| **Events** | events raised for the job |
| State history | **States** list; **Change State** (not for subjobs) |
| **Roles** | role members with email; add/delete members only for floating roles (job-specific, run-time); fixed roles view only |
| **View job** | process map viewer (see icon reference); selecting a flow line highlights the path |
| **Ad hoc task** | name, description, due date, priority, assignee (default: you) > **Add** |
| **Unlock** | documents/folders locked by a taken manual Capture activity (Scan, Validation, Verification, Document review); **Unlock**; auto-unlocked on completion |
| **Associated jobs** | for a case: **Create** > Type **Fragment** or **Process** (Category only for Process), Process, initial parameters > **Create** |
| **Linked cases** | **Add** > **Case Reference** (or **Search**), **Link Description** > **OK**; bidirectional link |
**Gotchas:**
- Document set is empty at run time if the process does not use it; read-only for completed/archived job history; editable again after restarting an archived job; Job Clear down records no document set entries.
- Milestone: manual target-date change always updates relative milestones' target date; actual-date change updates them only if **Update Target Date** was set to **On Completion** at design time.
- Note update allowed only for Administrators group members, the note creator, or the creator's supervisor. If the creator was deleted, an Administrator updating becomes the creator.
- Ad hoc tasks: only on active jobs/cases (not suspended, on hold, terminated, completed). Case can complete without them; pending ones are removed when the case completes.
- Read-only job viewer in an imported Workspace site: set `IsReadOnly` to True on the CaseDetailsViewProcess form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingthepropertiesofajobandcasejob.html

## Modify live job properties (job viewer)
Change properties of live, suspended or on-hold jobs: pending activities, floating role members, static resources/roles/groups per live activity. Requires correct access privileges.
**Where:** **Jobs** > **Find** > **View Job** (process map).
Button icons are given in brackets as the help names them (plain text, not UI labels).
Job toolbar: **Show Job History** (historical_timing_configuration), **Information** (info), **Re-evaluate Skin** (icon not named in the help), **Expected Finish Time** (timer; edit > **Update**), **Resources** (supervisor_account; floating roles: add **Resources** (internal) or **External Users**; drag from **Available Resources** to **Role Members** > **Update**), **Process Design Notes** (comment-plus-outline; notes editable only in Advanced Studio), **Zoom Slider** (image, alternative text "Zoom slider"), **Overview** (process_viewer), **Orientation** (icon not named in the help; vertical default), **Legend** (accent-blue), **Refresh** (icon not named in the help), **View Previous** (icon not named in the help).
Activity toolbar: **Information** (info), **Restart here** (icon not named in the help), **Restart next** (icon not named in the help), **View process** (accent-blue), **Priority** (warm-yellow; > **Update**), **Due date** (accent-blue), **Resources** (supervisor_account; drag to **Selected Resources** > **Update**; the Delete control for removing a resource has an icon not named in the help).
Step 2's **View Job** control also has an icon not named in the help.
**Gotchas:** Activity members can only be modified when the activity does not use workflow rules at design time. To open the viewer read-only: in the JobSearch form, set `ShowMapViewerInReadOnly` to True on the Joblist control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_modifyinglivejobproperties.html

## Job lifecycle actions: hold, suspend, terminate, activate, recover, note, owner, state
All from **Jobs** > **Find**: per job in **Actions** column, or tick several (or header checkbox for all) and use **Actions** on the Action bar. The docs show the Action bar (bulk) route for On Hold, Suspend, Terminate, Activate, Recover and Change Owner; **Add Note** and **Change State** are documented per job only.
| Action | Behaviour |
|---|---|
| **On Hold** | **Select Date and Time** or **Select Period** (Weeks, Days, Hours); **Reason for Hold**; delays all event processing; affects exceptions, milestones, triggers; on expiry job becomes active and activities pending; expected finish time and duration are extended by hold time |
| **Suspend** | manual, via API, or automatic on job failure; optional reason (max 50 characters) shown in **Suspend Reason** column (not shown by default; add the column); reason cleared on successful reactivation; does not affect exceptions, milestones, triggers |
| **Terminate** | terminates all activities and removes the job; confirm **Yes** |
| **Activate** | for suspended or on-hold jobs; continues from where it stopped |
| **Recover** | for failed jobs in **Ready For Evaluation**; restarts evaluation from the failure point (example: dynamic resource variable with invalid data); success sets Active |
| **Add Note** | free-text note on job |
| **Change Owner** | only current owner, supervisor, or supervisor group member; first owner is the creator |
| **Change State** | pick from **States**; updates percentage complete (set per state in Advanced Studio) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_placingajobonhold.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_suspendingajob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_terminatingajob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_activatingajob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_recoveringajob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_addinganotetoajob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_changingthejobowner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_changingthestateofajob.html

## Re-evaluate skin, score and preconditions
- **Re-evaluate Skin** (Actions or Job Viewer): after changing process template data, re-apply skin rules without recreating the job. Options **Update Variable Values** (job variables from skin) and **Update Live Activities** (live activity properties from skin). Job is recreated on the relevant skin overwriting the existing job; already completed activities are kept and the job continues in the new skin's context.
- **Re-evaluate Score**: for jobs with a predictive model (score 0 if none). Update score variables on **Variables** tab (**Update Value**), then **Properties** > **Re-evaluate Score** > **OK**.
- **Re-evaluate Pre-conditions**: for activities in **Awaiting Events** (precondition evaluation failed, e.g. database connection issue; like Pending but in no work queue and no notification) or after a precondition value was changed manually.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_reevaluatingaskin.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingandreevaluatingascore.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_reevaluatingpreconditions.html

## Ch. 5 Workspace: Create work
Workspace is the web application for activity lists, cases, processes, work and resource management and administration; it can be customised or extended.
- Create jobs, cases and fragments: generic form in Workspace, shows the process's initialization parameters. For a case or case fragment, the case reference must be supplied. Alternative: generate a process-specific form in Advanced Studio (**User Interface** > **Forms** > **Generate**).
- Job or case properties: general properties, milestones, states, variables, notes, events, roles and documents.
- Find jobs or cases: search by criteria such as Priority, Due Date, Creator with the **Show Query** option.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 5 Workspace: Manage work
- Work queues: your tasks and your group's tasks. Queries panel: see Chapter 10 Queries.
- Take and complete activities: a resource assigned directly or through a group takes an activity, updates output parameters, completes it, and the workflow proceeds.
- Delegate work: allocates new activities from one resource to another for a time period (sickness, holiday); delegated activities appear on both work queues.
- Reassign work: moves the activity; it no longer appears on the original work queue.
- Manual work allocation: Activity Centric (best resource for an activity) or Resource Centric (best activity for a resource).
- Reset taken activities: administrator resets activities taken by others to pending. A taken activity stays taken until the user cancels/saves/completes it, it is reset to pending, the user logs out of all sessions, the user logs in with no other active session, or session timeout.
- Modify live jobs and activities: view/change properties of Live, Suspended or On Hold jobs; modify pending activities, floating role members, and static resources/roles/groups of each live activity. Needs the correct access privileges. Activity members can only be modified when workflow rules are not used for the activity at design time.
- Place jobs on hold: up to 52 weeks; no activities on any work queue and no event processing during the hold; after it the job becomes active and activities pending; or **Activate** the job early.
- Business calendar: global calendar of working/non-working days and hours; resources can have personal calendars derived from it; when on, used for due dates, SLAs and more. Business calendars only consider data for the past five years or the next five years.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
