# Workspace and jobs: Queries

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Metadata filters (job, work queue and system queries)
- Queries overview
- Job queries
- Work queue queries
- Subordinate visibility in queries (worked scenarios)
- System queries
- Query columns, sorting, access control, management
- Ch. 10 Queries

## Metadata filters (job, work queue and system queries)
Metadata stores supplementary data against work types, job queries, work queue controls and other items.
**Where:** e.g. **Queries > Job queries** › open query › **Metadata** group.
1. Select a **Work type**.
2. **Filter operator**: **AND** (default) or **OR**.
3. Add a row: metadata **Field**, **Operator**, **Value**, then **Add**.
**Operators:** **Equals**, **Greater than**, **Greater than equal to**, **Less than**, **Less than equal to**, **Not equal to**, **In**, **Like**, **Not like**.
Wildcards (with **Like**/**Not like**, on case references and String metadata):
| Wildcard | Meaning |
|---|---|
| `?` | Any single character (Bl?ck) |
| `*` | One or more characters ("North*"; "(*)" finds anything in parentheses) |
| `~` | Escape: "West~*", "West~?", "West~~" |
Date values: default `@Today` (start of day); offsets as `@Today +/- NUM`, e.g. `<@Today + 10>`, `<@Today - 7>`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/t_createmetadata.html

## Queries overview
Three query types, each a reusable saved search with columns, sorting, filter fields, metadata and access control:
| Query | Returns | Runtime control |
|---|---|---|
| Job query | Jobs | Job list |
| Work queue query | Activities (manual work for users) | Work queue |
| System query | Manual and automatic activity workload, optionally completed work | Workload (and Chart control) |
**Return query total** shows the count of matching items in brackets beside the control title, ignoring the retrieval limit; it costs performance. The count is of distinct activities (an activity assigned to you and your group appears twice in the queue but counts once).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/c_query.html

## Job queries
**Where:** **Queries > Job queries** › **New** (**New job query**): **Name**, **Category** (default working category), **Return query total**, filter criteria, **Metadata**, then tabs for columns, access control, sorting and **Filter fields**.
| Filter | Options / default |
|---|---|
| **Type** | Default All (listed options: All Job, Case, Associated job, BusinessRule, Equals) |
| **Created by**, **Job owner** | **Static** (default; pick individual/group) or **Dynamic**: None (default), Me, Me and my groups, My direct subordinates, Me and my direct subordinates, My subordinates, Me and my subordinates |
| **Score** | Equals (default Equals 0), Greater than, Greater than equal to, Less than, Less than equal to, Not equal to |
| **Priority** | 1 highest to 100 lowest; default All |
| **Category**, **Sub categories** (default clear) | |
| **Retrieval limit** | Latest N jobs; default 100 |
| **Job ID**, **Case reference**, **Process**, **Process version** (default highest; all versions possible) | |
| **Status** | Active (default), Live and finished, Finished, Live, Completed, Ready for evaluation, Pending, Suspended, Terminated, On hold, Awaiting associated jobs completion, Awaiting associated case completion, Terminated awaiting associated jobs completion, Terminated awaiting associated case completion, Evaluation failed, Archiving, Terminating |
| **Job SLA** | All (default), Green, Amber, Red |
| **Job state**, **Suspend reason** | |
| **Start date**, **Completion date** | With Since/Between, use `@Today +/- NUM` |
| **Due date** | Date by which the job is to be completed (`@Today` use not stated for this field) |
Status notes: Pending = completed but with taken activities; jobs that failed evaluation cannot be suspended; On hold delays all event processing (exceptions, milestones, triggers) until the hold expires; Archiving and Terminating are transient (huge histories, cases with hundreds of fragments).
**Filter fields tab:** fields users can filter on at runtime even without edit rights; Process, Creator and SLA (job) selected by default; tick **Show** for all; reorder with the icons on the column header.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_queryjobnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_jobqueryfilterfields.html

## Work queue queries
**Where:** **Queries > Work queue queries** › **New** (**New workqueue query**). Same general fields as job queries.
| Filter | Options / default |
|---|---|
| **Activity name** | |
| **Type** | All (default), Normal, Alert |
| **Assigned to** | None (default), Me, Me and my groups, My direct subordinates, Me and my direct subordinates, My subordinates, Me and my subordinates |
| **Activity SLA**, **Job SLA** | All (default), Green, Amber, Red |
| **Priority type** | Activity (default) or Job |
| **Priority** | Activity 1-10, Job 1-100; 1 highest |
| **Retrieval limit** | Default not stated on this page |
| **Case tasks only** | Only activities belonging to cases |
| **Job ID**, **Process**, **Case reference**, **Job state** | |
| **Due date order** | Activity (default) or Job |
| **Due date** | All, Since, Between, Today, This week, This month, This year; `@Today +/- NUM` with Since/Between |
| **Metadata** | Work type fields (see Metadata filters) |
**Filter fields tab** choices: SLA (Activity), Activity name, Priority, Assigned to, Job ID, Process, SLA (Job), Case reference, State, Due date, Documents, Pages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_queryworkqueuenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_queryfilterfields.html

## Subordinate visibility in queries (worked scenarios)
How the Assigned to options resolve with group hierarchies, using test users and groups (SuperGrp, SubordGrp, SubordChildGrp, SubordMemGrp, SubordChildMemGrp):
- **My Direct Subordinates**: the supervised resource and, if a group, its member groups and their members (not the supervised group's own subordinate groups).
- **My Subordinates**: direct plus indirect subordinates, recursively through supervised groups and their members.
- The Me and ... variants add the logged-in user's own activities.
- A user who is a member of a supervisor group (User3 in SuperGrp) sees that group's subordinates as their own (scenarios 2 and 3).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_exampleactivitiesdisplay.html

## System queries
Workload and completed-work search over manual and automatic activities, including custom service activities (also in Chart controls; filtering on a custom service grouping returns only that type).
**Where:** **Queries > System queries** › **New** (**New system query**): **Name**, **Category**, **Return query total** (default clear), **Retrieval limit** (default 100), **Completed work** (default clear).
| Filter | Options / default |
|---|---|
| **Type** | All (default), Normal, Alert |
| **Assigned to** (becomes **Completed by** with Completed work) | Anyone, Assigned resource (+ Resource), Core worker service, All, Export service, System (default: Core worker + Transformation Server + Export), Transformation Server service |
| **Activity SLA**, **Job SLA** | Green, Amber, Red; default All |
| **Work queue automation** | Tasks completed by Work queue automation; only with Completed work and Completed by Anyone/Assigned resource |
| **Pending time** | All (default), Less/More than 5, 15, 30, 60 minutes, 1, 7, 30 days |
| **Activity status** | All (default; Completed when Completed work), Awaiting events, Evaluation failed, Locked (these two only for service/System assignees), On hold, Pending, Suspended, Taken |
| **Priority type**, **Priority** | As work queue; hidden with Completed work |
| **Case tasks only** | Default clear |
| **Node type** | Default All; custom service groups appear only when Assigned to is System or Core worker service |
| **Suspend reason** | |
| **Machine name** | Default All; not available for Anyone/Assigned resource |
| **Time pending** | Free period in days/hours/minutes/seconds |
| **Time spent** | Time in taken state; only with Completed work |
| **Job ID**, **Process** (process or case), **Case reference**, **Job state**, **Due date order** | |
| **Due date** (becomes Completed date) | As work queue |
| **Metadata** | |
**Filter fields tab** choices: SLA (Activity), Activity name, Node type, Priority, Assigned to, Pending time, Suspended reason, Machine name, Activity status, Time pending, Job ID, Process, SLA (Job), case reference, State, Due date, Documents, Pages; completed-activity fields appear only when **Completed work** is set. Activity name and Process selected by default.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_querysystemnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_querysysfilterfields.html

## Query columns, sorting, access control, management
**Columns** (**Columns** tab): tick columns (or **Show** for all), reorder with the icons on the column header, set **Currency code** for Currency/Decimal columns, **Display as** for SLA columns: **Badge** (default), **Bar**, **Circle**; SLA is the first column by default; **Width** per column (runtime users can still change width). "Automated via rule" and "Time saved" columns need Completed by Anyone or Assigned resource.
**Sorting** (**Sorting** tab): only shown when the Work queue/Workload/Jobs option under **Enable custom sorting** is on (System > System settings > System > General). Defaults:
| Query | Sort 1 | Sort 2 | Sort 3 |
|---|---|---|---|
| Job | Expected duration, Ascending | None, Descending | Disabled until sort 2 is set |
| Work queue | Due date, Ascending | Priority, Ascending | Pending time, Ascending |
| System | Due date, Ascending (Completed date with Completed work) | Priority, Ascending (Pending time with Completed work) | Pending time, Ascending (None, Descending with Completed work) |
Tip from docs: the Work queue control's own sort (None on new forms) is client-side and applied after server-side sorting; set it to None when using server-side sorting.
**Access control** (**Access control** tab): maintenance access is separate from functional (run) access, so Full control does not imply run.
| Maintenance type | Allows |
|---|---|
| Full control | Use, edit, delete, change permissions |
| Edit | Use, edit, delete |
| Read | View |
Creator gets Full control and run access by default. Functional Access grants run permission. After upgrade: owner, assigned and selected resources get Full control; Full control holders get run; former run holders get run plus maintenance Read.
**Manage:** modify, **Copy** (creates "Copy 1 of <name>"), **Delete** (recorded in the audit log), **Associations** tab lists forms using the query (links open the form).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_querymanagecolumns.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_querysortcolumns.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_queryaccesscontrol.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Queries/t_querymanage.html

## Ch. 10 Queries
Job queries (find jobs), work queue queries (find activities) and system queries (workload of automatic and manual tasks, completed work). Share with individuals or groups; permissions to run, view, edit or delete. Choose and order runtime columns, custom sort order with ascending/descending per field.
A query can show the count of items regardless of its retrieval limit, where count is distinct activities (an activity assigned to you and to your group shows twice in the work queue but counts once). In Job list, Work queue or Workload controls, the total count appears in brackets beside the title above the table.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
