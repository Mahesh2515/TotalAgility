# Workspace and jobs: Resources and allocation

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Manual work allocation (resource-centric and activity-centric)
- Automatic work allocation
- Delegation
- Skill levels, resource process skill levels, sampling and checking ratios
- Resource availability: calendars, debits/credits, work patterns, time categories

## Manual work allocation (resource-centric and activity-centric)
Supervisors allocate activities waiting for manual allocation.
**Where:** **To Do** > **Manual Work Allocation** > **Resource** tab or **Activity** tab.
Resource tab: **Effective Date** (when resource becomes owner), **Associated Groups**, pick resource (subordinates plus loaned resources), pick activity. Activities listed must be awaiting manual allocation, match group category and resource skill level, and have the resource (or its group) as a usable resource. Loaned resources only see activities of the group they are loaned to. Summary: **Net Time Available**, **Activities Carried Forward**, **Time For Activities Carried Forward**, **Manual Allocation Time Available**.
Activity tab: filter by Work Type, Start Date, Due Date, Process (skins and template maps included), Version, Activity; select activities (**Total Time** = sum of target durations); select resource; summary of effort, availability and current assignments.
Both: **Allocate & Leave** (resource stays in list) or **Allocate & Remove**; **Reset Resource** clears allocation. Activity then appears in the resource's work queue.
**Gotchas:** Activities appear only if their **Allocate** property is Yes in Advanced Studio. Resources appear only if added under **Resources** > **Skills** > **Resource Process Skill Level**. Usable resources need required skill and security at run time.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_allocatingwork.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_allocatingworkbasedonresource.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_allocatingworkbasedonactivity.html

## Automatic work allocation
No UI: call `PerformAutoWorkAllocation()` on ActivityService, typically from a process scheduled at intervals.
- Activities in **Awaiting Allocation** go to resources with the required auto allocation debits (time categories) in the date range and the required skill level; highest skill level wins when several qualify. Status then becomes **Pending**.
- Supplied start/end dates are truncated to beginning/end of day.
- Skill levels defined at Process or Server level.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_allocatingworkautomatically.html

## Delegation
Temporarily route a resource's new activities to another (sickness, vacation). Unlike reassign, delegated activities show in both work queues.
**Where:** **Resources** > **Delegation**: **Delegate From**, **Delegate To**, **Use End Date** > **Create**; **Remove**, **Update**, **Reset**.
**Gotchas:** User-to-group allowed, group-to-user not. Only activities assigned to the delegator individually are delegated, not those assigned to the delegator's groups.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managingresources.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_delegatingactivities.html

## Skill levels, resource process skill levels, sampling and checking ratios
Skill range 1-10 (1 highest). Activities are routed to resources with the skill level the process/activity requires.
- Display names: **Resources** > **Skills** > **Skill Level**, edit names > **Save**.
- Per resource: **Resources** > **Skills** > **Resource Process Skill Level**: **Resource**, **Category**, **Process** (processes and skins), **Skill Level** > **Create**; **Update**; **Delete**. **Process** tab: same per process across resources > **Update**.
- Ratios: **Resources** > **Skills** > **Skill Level Process Ratio**: **Category**, **Process**, checking ratio per skill level, **Sampling Ratio** (% of jobs) > **Save**. Sampling = process-centric review of a percentage of jobs; Checking = resource-specific review by skill level (example 100% / 25% / 2%). Skins appear only if enabled.
**Gotchas:** Manual work allocation lists only resources configured here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managingskillsofresources.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_modifyingthedisplaynameofaskilllevel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_managingskilllevelsforprocessesandresources.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_settingtheskilllevelofaresource.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_settingtheresourceskilllevelforaprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_settingthesamplingandcheckingratios.html

## Resource availability: calendars, debits/credits, work patterns, time categories
**Where:** **Resources** > **Resource Availability** (global calendar shown by default).
- Global calendar: **Select Date**, **Select Dates**, **Set Non-Working Dates**; working hours via **Use Custom** > **From**/**To** > **Apply**; **View Calendar**.
- Individual calendar: choose **Resource**; extra sections **Debits and Credits** and **Comments**. Pick time category in **Debit or Credit**, for loans pick **Resource Group** borrowing the resource, **Duration**, date > **Add**. **Apply Work Pattern** (default on). **Save Changes to Calendar**.
- Work patterns: **View Work Pattern** > Resource > **Create**: **Pattern Name**, **Default**, **Start Date**/**End Date** (required except default; must not overlap other non-default patterns) > **Submit** > **Save Changes**. Global work pattern: only working hours editable.
- Time categories: **Resources** > **Time Categories**: **Time Category** name, **Apply To** (Calendar, Work Pattern, Both), **Type** Debit (normal time) or Credit (overtime) > **Create**.
**Gotchas:** More debit hours than working hours raises an error. Duplicate debit/credit entries are allowed. Auto work allocation depends on these debits.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_managingresourceavailability.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_managingtimecategories.html
