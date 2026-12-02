# Process design: States milestones events

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- States
- Milestones
- Milestone triggers and alerts
- Process notes
- Process events (wait events)
- Chapter 3: Milestones
- Chapter 3: States - Restart, Event and New Job actions
- Chapter 3: Process events and Notes

## States
States are the stages a job passes through (e.g. ORDER CONFIRMED > PACKED > DISPATCHED > IN TRANSIT > DELIVERED), each with a percentage complete, used to monitor status. A state can be associated with an activity; its actions fire when the activity becomes pending and the job state changes, or whenever the job state changes (job properties or SDK API).
**Where:** process Modeling bar **States** > **New** (dialog **New state**): **Name**, **Percentage complete**, then none, one or all actions, then **Add**.

| Action | Purpose | Configuration |
|---|---|---|
| **Restart action** | Restart the job at another point (bypass/roll back) when the state is reached, including a node inside an embedded process. Applied with the `ChangeJobState` API. | **Restart at** activity. |
| **Event action** | Raise a business event when the state changes and the activity completes (real-time reporting). | **Event** list; **State event** identifier with a variable; map variables to event **Fields** via **Mapping fields**. |
| **New job action** | Spawn an independent process when the state changes (e.g. send invoice when DELIVERED). | **Job type**: **Create new job**, **Create new case**, **Create job in case**; **Process**; map variables to its initialization variables in **Value** fields. Case Ref and Case ID only for new case / job in case types. |

Related system variables: `SPP_JOB_STATE`, `SPP_JOB_STATE_PERCENTAGE`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_states.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_statesnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varsystem.html

## Milestones
A milestone marks completion of a major activity or deadline; its target date starts recording when the job starts. Uses: interim milestones to spot slippage; scheduling activity due dates forward or backward from a milestone (e.g. -2 days); achieving a milestone when an activity becomes pending or completes; rescheduling a milestone shifts due dates of linked non-pending activities; relative milestones; linking milestones to states.
**Where:** process Modeling bar **Milestones** (dialog **New milestone**): **Name**, **Associated state**, target duration type, **Add**. Triggers and alerts on the **Triggers** and **Alerts** tabs.

| Option | Meaning |
|---|---|
| **Static** | Days/hours/minutes/seconds, or relative to job creation. |
| **Dynamic** | A date variable holds the target at runtime. |
| **Relative** | **Milestone** plus **Offset** (**After** / **Before**, days..seconds); 0 means achieved when the relative milestone is achieved. **Update target date when relative milestone met** optional. Updating a milestone reschedules all milestones relative to it. |

Once created, a milestone can drive an activity's target due date (activity properties **Time and cost**).
**Gotchas:** Milestone dates can be changed at runtime in Workspace, but changing a dynamic milestone's variable value does NOT update the milestone; call the `UpdateJobMilestone` API.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_milestones.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_milestones.html

## Milestone triggers and alerts
Triggers run an action before, at, or after a milestone due date if the milestone is not yet achieved (e.g. email a project manager).
**Where:** **New milestone** dialog > **Triggers** tab, add: **Process** (an escalation process that creates a job for corrective action), **Target duration** with **After** / **Before** (0 = fire at due date), **Add**. **Alerts** tab: add an alert task that appears on a chosen resource's work queue (see Create an alert, outside this lane).
Worked example: milestone target 2 days after job start (job at 12:00 26.09.2016, business calendar off, target 12:00 28.09.2016); triggers at -1, 0, +1 day fire 27th, 28th, 29th at 12:00. If achieved at 18:00 on the 27th only the first trigger fires.
**Gotchas:** Actual firing depends on the monitor interval: a trigger due between monitor checks fires at the next check.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_milestonetrigger.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_milestonestriggers.html

## Process notes
Comments about a process (e.g. improvement suggestions), versionless. The concept page says notes can only be added in Workspace and are viewed/actioned in Advanced Studio; the how-to page describes adding them in Advanced Studio too (see Gaps).
**Where:** process Modeling bar **Notes**. An indicator on the Notes tab shows unactioned notes.
- Add: **Add**, dialog **Add note**, type in **Note**, **Add**. Auto-saved (no save/release needed) but the process must have been saved at least once. Shows text, creator, date; also appears on the "Collaboration" tab of the TotalAgility Studio solution.
- Update: select a note (dialog **Edit note**), select **Actioned** (enables **Comment**), add comment, **Update**, then **Save**; the update is visible in Workspace. Note details show the date and name of who actioned it.
**Gotchas:** Notes are created/updated independent of process versions and cannot be added or deleted within a process map.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_notes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_notes.html

## Process events (wait events)
Synchronization points: an activity waits for a business event before it becomes pending. External events (outside TotalAgility, e.g. a signed loan agreement, a file added to a DMS) are recorded through TotalAgility API methods (see API help); internal events are raised between process maps.
Steps:
1. Create the event: process modeling bar **Process events** > **New** (dialog **New process event**), unique **Name** (e.g. SignedLoanAgreementReceived), optional **Description**, **Add**.
2. Set a precondition on the waiting activity; its status becomes "Awaiting Events" and it only becomes pending once the event is executed and the precondition is satisfied.
3. Record the event from another activity: activity properties **Advanced** tab, **Fire event** list: choose the event to fire when the activity becomes available, and/or when it completes.
Example: Deduct Payment waits until both Flight Confirmation and Hotel Confirmation events fire (Hotel Confirmation fired by Book Hotel).
**Gotchas:** Capture-enabled processes automatically get a process event named Scanned (modifiable/deletable). Precondition configuration itself is not detailed in these pages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_processevents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_processevents.html

## Chapter 3: Milestones
Mark major events/deadlines; target date recording starts when the job starts.
- Uses: track progress (interim milestones), schedule activities forward/backward from a milestone (e.g.
  -2 days), achieve on activity pending or completed, reschedule (non-pending linked activities move),
  relative milestones, link to process states.
- Types: static (duration relative to job creation), dynamic (date variable), relative to another
  milestone (after/before; 0 = achieved when the relative one is achieved).
**Gotchas:** changing a milestone variable value does NOT update the milestone; call the
`UpdateJobMilestone` API. Milestone dates can be changed at runtime in Workspace.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: States - Restart, Event and New Job actions
States are the stages of a job, usually with a percentage complete. A state can be tied to an activity;
actions run when the activity becomes pending and the state changes, or whenever the state changes (job
properties or SDK API).
| Action | Behaviour |
|---|---|
| Restart | Restart the job at another point (also an activity in an embedded process) when a state is reached; use the `ChangeJobState` API to apply it |
| Event | Raise a business event when the state changes and the activity completes; use the State event identifier; map event parameters to process variables |
| New Job | Spawn an independent process when the state changes (e.g. DELIVERED starts Send Customer Invoice) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Process events and Notes
- Process events model external and internal (inter-process) synchronisation points; an activity in a wait
  state completes when the event is recorded. External events are recorded with TotalAgility API methods.
- Notes: process notes can only be added in Workspace; viewable in Advanced Studio where you can mark that
  action was taken (date and person shown). Independent of process versions; cannot be added or deleted
  inside a process map.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
