# Process design: SLA triggers alerts

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Activity Time and cost tab
- Service level agreement (SLA)
- Define the SLA status indicator
- Activity triggers (escalation)
- Dependents
- Preconditions (process events)
- Branching rules (multi-path routing)
- Process properties: Time and cost tab
- Service Level Agreement (SLA statuses)
- Triggers (overview, process triggers, escalation map parameters)
- Alerts (process-level alert tasks)
- Chapter 3: Service level agreement and Time and cost
- Chapter 3: Communicate with resources - Activity notification, Resource notes, Alerts
- Chapter 3: Triggers - types and creation
- Chapter 3: Triggers - Process, Milestone and Activity triggers (worked examples)

## Activity Time and cost tab
| Setting | Details |
|---|---|
| **Priority** | 1 highest to 10 lowest. Activities sorted by due date then priority |
| **Target duration** | Time (days/hours/minutes/seconds) or Variable (Short or Long). Used for productivity (5 min target, 10 min spent = 50%) and as the automatic timeout interval |
| **Target due date** | From Target duration (+ lead time), Variable (+/- lead time), or Milestone (+/- lead time); business calendar uses working hours (1 working day = 8 hours) |
| **Lead time** | Negative (Before) or positive (After). Negative not allowed when due date is from target duration |
| **Pending delay duration** | Delays the activity becoming pending; status "On Hold" during delay, then back to Pending/Awaiting events. Not available for Synchronous maps and process debugging |
| **Service level agreement** | See SLA topic |
| Triggers | See Activity triggers |
| **Expected cost** / **Fixed cost** | Overall expected cost / cost regardless of duration |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_acttimeandcost.html

## Service level agreement (SLA)
Visual threshold status of an activity on a work queue. Max five statuses, defined at server level, titles configurable. Example: expected 2 h, Amber 1 hour Before, Red 30 minutes After: Green until 1 h before due, Amber within the last hour, Red from 30 min after due onwards.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actpropsla.html

## Define the SLA status indicator
**Where:** activity Properties > **Time and cost** > **Service level agreement**.
1. Select a threshold (e.g. Amber) and its edit button.
2. Set **Duration** (Days, Hours, Minutes, Seconds).
3. By default the status changes before the target duration; select **After** to change it after.
4. **OK**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actpropsla.html

## Activity triggers (escalation)
A trigger runs an escalation process relative to the activity due date, once the activity is pending or taken; can also fire before the due date. Never fires for a completed or on-hold activity. Once the activity completes, later triggers do not fire.
**Where:** activity Properties > **Time and cost** > **Triggers** > add for **Process**.
1. Enter target duration (days/hours/minutes/seconds); 0 = fire at the due date. Choose **Before** or **After**.
2. On the **Process** list select a process, or **Create new process** link > **Process name** > OK > **Add**: the new map gets initialization parameters for target duration and activity due, and a synchronization node.
3. Save.
Example: triggers at -1 day, 0 day, +2 days against due date fire at those offsets. A work queue alert for impending escalation can also be created (see Create an alert).
**Gotchas:** The example on the concept page has garbled dates (27.00.2006; due date 2012 vs pending 2006).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actproptrigger.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_acttrigger.html

## Dependents
Nodes (activities and decisions) on parallel incoming paths that must complete before this activity can complete/become pending. Not settable when only one path enters the activity or decision.
**Where:** activity Properties > **Dependents** tab: tick **Completion required** for each node it depends on; tick **Only when active** to use the dependent only when its path is active; Save.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actdependants.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actdependants.html

## Preconditions (process events)
Rule that must be met before an activity becomes pending (manual) or progresses (automatic); evaluated last, after dependents. The activity sits in Awaiting Events: like Pending but not on any work queue and no notification is sent; milestones etc. still update. Satisfied by raising internal or external process events (external systems use API methods). Only for activities, not decisions or embedded maps. Preconditions can be re-evaluated during a job's life (e.g. after manually changing a value).
**Where:** activity Properties > **Dependents** tab > **Preconditions**; **Validate**; Save.
Syntax rules:
- Static count: `PROCESSEVENT1=3` (pending after the event is raised three times).
- Combine: `((EVT1 >=5) OR (EVT2 = 6 and EVT3 = 4))`.
- Null check: [nullstr] = null, [nulldate] =null; lowercase null only ("Null"/"NULL" not allowed).
- Dynamic: right-click rule editor to insert a numeric process/server variable, a process event, or a document type. `PROCESSEVENT1=VAR1` requires as many firings as VAR1 holds. Document types: true only when that document type's rules are met.
- Document set: use Valid (Bool variable) and Count (Short variable) properties; works without events (activity becomes pending once uploads satisfy them).
- Preconditions can be copied/pasted for reuse.
**Gotchas:** JSON and XML expression return values of numeric/boolean type cannot be used in preconditions. Variables and events may share names, which makes event preconditions trickier than decision conditions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actdependantsprecondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actdependantsprecondition.html

## Branching rules (multi-path routing)
Alternative to many decision nodes; supports more than two outgoing paths. Decision = exclusive two-way choice; branching rule = multiple-choice split.
Each outgoing path gets a condition (business rule); a default node runs if none match (prevents stalling). No rules on outgoing paths = all paths execute normally.
- OR (inclusive): any/all paths whose condition is true; default if none.
- XOR (exclusive): one path; if several are true, the first by alphabetical order of activity name; default if none. Required in synchronous processes.
**Where:** activity Properties > **After processing** > **Configure** for **Branching rules** > **Default path**, **Use exclusive OR (XOR)**, condition text per destination tab, **Validate**, OK; **Clear all rules** removes all.
Operands/keywords: `+ - * / < > = >= <= <> AND OR != && || true false TRUE FALSE`. Null check [nullstr] = null (lowercase only). Rules can be copied/pasted.
Map notation: small bar at arc start = default node; mini diamond = branching rule path; plain arc = normal path.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_branchingrules.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actafterprocessbranchrule.html

## Process properties: Time and cost tab
| Setting | Meaning |
|---|---|
| **Duration/Expected finish time** | Expected duration (relative to job creation). Options: **Time** (days/hours/minutes/seconds), **By a date** (Date variable), **Milestone** (relative to a milestone). Set long-running activity durations accordingly. |
| **Service level agreement** | Threshold statuses (see SLA topic). |
| **Expected cost** | Overall expected job cost; not applicable to automatic activities. |
| **Budget** | Money allocated (mainly case fragments); static or variable. Budget is typically the sum of fragments' expected costs. |
| **Duration/Budget Triggers** | Triggers and alerts (see Process triggers). |

Missing variables can be created directly from the properties panel.
**Gotchas:** Activity Overrun exception (cost) applies only to manual activities; Activity Overrun (duration) applies to all activity types.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bpproptimencost.html

## Service Level Agreement (SLA statuses)
Visual threshold status of a job on job lists/work queues relative to the expected duration.
- Max five statuses: **Red**, **Amber**, **Green** by default; Black and Purple can be added.
- Green is first and default; without extra thresholds the job stays Green until expected duration passes, then turns to the last status (Red).
- Define thresholds in decreasing order (Amber threshold larger than Red).
- Enter each threshold in Days/Hours/Minutes/Seconds; select **Post** to change state after the expected duration is met (default: before).
- Example: Amber 1 hour, Red 30 minutes, duration 2 hours: Green until 1 h before finish, Amber in the last hour, Red in the last 30 minutes and after.
**Gotchas:** The doc example's clock times are inconsistent (start 12:00 AM, finish 2:00 PM); the logic is "time remaining before expected finish".
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropsla.html

## Triggers (overview, process triggers, escalation map parameters)
Triggers are conditions that start a response automatically. Types: **Budget triggers**, **Duration triggers**, **Activity triggers**, **Milestone triggers**, **Alerts**.
- Response is either an escalation map (a job on another process) or an alert task on a work queue. Several triggers can be attached to one job or activity.
- Duration trigger: fires when a set period relative to the job due date passes (before or after). Only for active jobs: not for jobs on hold or completed.
- Budget trigger: fires when cost so far reaches a tolerance % of the budget (e.g. budget 500, tolerance 90% fires at 450; 110% of 1000 fires only at 1100). Budget spent comes from resource costs, fixed costs and actual time.

Escalation map initialization parameters (add individually, in exactly this order, or values are wrong):
| Trigger | Parameters (example names) | Types |
|---|---|---|
| Activity | pJOBID, pNODENAME, pNODEID, pEPC, pSUBJOBID | STRING, STRING, SHORT, SHORT, STRING |
| Duration | pJOBID, pNODENAME, pNODEID, pEPC, pSUBJOBID | STRING, STRING, SHORT, SHORT, STRING |
| Milestone | pJOBID, pMILESTONENAME, pMILESTONETARGETDATE, pSUBJOBID | STRING, STRING, DATE, STRING |
| Budget | pJOBID, pJOBCURRENTSPEND | STRING, DOUBLE |

Create a process trigger: **Time and cost** tab > **Duration/Budget triggers** > add on **Triggers**; choose % of **Budget** or time **Before (-)** / **After (+)** expected finish; on **Process** pick a process or **Create new process** (creates a map with the right initialization parameters and a synchronization node); **Add**, then **Save**.
**Gotchas:** A budget trigger needs a budget set first. Only a Business Process type map can be used for a duration trigger (not Case or Case fragment).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bpproptriggers.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bptrigger.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bptriggerinitparam.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropprocesstrigger.html

## Alerts (process-level alert tasks)
An alert is a task put on resources' work queues to warn of an impending escalation; can be created for a milestone, process or activity.
**Where:** process properties > **Time and cost** > **Duration/Budget triggers** > add on **Alert** (opens **New alert**).
| Field | Notes |
|---|---|
| **Activity name** | Static or String variable. |
| **Description** | Optional; static or variable. |
| When | % of **Budget** spent, or **Target creation date** relative to expected finish with **Before (-)** / **After (+)**; no expected finish set = raised at due date. |
| **Priority** | Static 1 to 10 or variable. |
| **Resource** | Group, individual or role; system variable (job creator / job creator supervisor / job owner); process or server String variable. |
| **Associated file** | Optional link. |
| **Duration/Expected finish time** | **Lead time only** (job target duration), **By a date** (Date variable), **Milestone** (milestone target date). |
| **Lead time** | Positive or negative window; due date = duration + lead time, or variable/milestone +/- lead time (Business Calendar applies). |
Then **Add**; the target duration can later be changed and **Update**d.
**Gotchas:** The page says the budget lives at Process Properties > General > Budget, while the Time and cost page places **Budget** on the Time and cost tab.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropalerttriggers.html

## Chapter 3: Service level agreement and Time and cost
**SLA**: visual threshold status of an activity on the work queue. Max five statuses, defined at server
level, titles configurable. Example: expected 2 hours, Amber 1 hour before, Red 30 minutes after: green
until 1 hour before due, amber within the last hour, red 30 minutes past due.
Process time and cost:
| Setting | Meaning |
|---|---|
| **Duration/Expected finish time** | Static (days, hours, minutes), dynamic (date variable) or a milestone |
| **Expected cost** | Overall expected job cost |
| **Budget** | Money allocated (mainly case fragments), static or dynamic; differs from expected cost (budget = sum of fragments' expected costs) |
| **Duration/Budget Triggers** | See Triggers |
Activity time and cost:
| Setting | Meaning |
|---|---|
| **Priority** | 1 highest to 100 lowest; activities sorted by due date, then priority |
| **Target duration** | Static (days, hours, minutes, seconds) or dynamic (Short or Long variable); drives productivity rating (10 min vs 5 target = 50%) |
| **Target due date** | From target duration (+ lead time), a variable (+/- lead time) or a milestone (+/- lead time); business calendar makes it working time (guide example: one working day = 8 hours) |
| **Lead time** | Window to take the activity; negative (Before) or positive (After); negative not allowed when due date comes from target duration |
| **Expected cost** / **Fixed cost** | Expected cost on completion; fixed cost regardless of duration |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Communicate with resources - Activity notification, Resource notes, Alerts
- Activity notification: email to usable resources when work is pending; set on a process (inherited by
  manual activities added afterwards) or an activity; custom subject/body with embedded URL to the work.
  Only works if the SYSTEM Process Email Activity process map is installed.
- Resource notes: notes between resources in the Resource Mailbox in Workspace, no mail server needed;
  full API to read, create, delete; Pending notes icon in the header.
- Alerts: shown on the work queue for impending escalations; for a milestone, process or activity.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Triggers - types and creation
User-defined conditions that start a response (e.g. budget trigger at 90% used).
| Type | Guards against |
|---|---|
| Budget triggers | Cost violations |
| Duration triggers | Process target duration breach |
| Activity triggers | Activity target duration breach |
| Milestone triggers | Deadline violations |
Response: an escalation map creates a job for the trigger (assign variables as initialization parameters
of the escalation map to track the source), or an alert task on the work queue.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Triggers - Process, Milestone and Activity triggers (worked examples)
Several triggers can be attached to a job or activity (e.g. one 2 days before and one 2 days after a
milestone).
- **Process triggers** (Duration, Budget) manage SLAs.
  - Duration trigger fires when the set period relative to the job due date has passed. Triggers only run
    for an active job, never for jobs on hold or completed.
  - Budget trigger fires when cost so far reaches the tolerance % of the budget (can be above 100%);
    typically for processes with resource costing (resource costs, fixed costs, actual time). Guide
    examples: £300 budget, 10% -> fires at £30; £500, 90% -> fires at £450; £300, 50% with £140 spent ->
    not yet (needs £150); £1000, 110% with £1090 -> not yet (needs £1100); £100, 120% -> fires at £120.
- **Milestone triggers**: before, at or after the milestone due date. Example: milestone 2 days after job
  start with triggers -1, 0, +1 day fire on day 1, 2, 3 if the milestone is not achieved; once it is
  achieved, later triggers do not fire.
- **Activity triggers**: relative to the activity due date; fire when the period has passed and as soon as
  the activity is pending or taken; can be set before the due date; never for completed or on-hold
  activities. In the guide's example, completing the activity after the first trigger means later triggers
  do not fire.
**Gotchas:** actual firing time depends on the monitor interval (an hourly monitor that last checked at
12.20 fires a 12.30 trigger at the next check). The activity trigger example has inconsistent dates
(2012 vs 2006, "27.00.2006").
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
