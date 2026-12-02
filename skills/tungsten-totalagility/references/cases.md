# Cases

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Case completion
- Case definitions and case fragments (concept)
- Design a case / create a case fragment
- Work with case definitions
- Chapter 3: Case completion
- Chapter 3: Case definitions, Fragments, Process versus case

## Case completion
Defines what happens to jobs associated with a case when the case completes.
**Where:** case properties > **General** tab > **Completion process** list and **Associated jobs** option.
- **Leave**: associated jobs keep running with status **Awaiting Case Completion**; if the case completes first its status becomes **Awaiting Completion**.
- **Terminate**: associated jobs are terminated (status Terminated).
**Gotchas:** All associated jobs must be completed before the case completion event runs. Terminating a case always terminates its associated jobs. To know which case job raised the completion process, create a Case Ref and then JobID as initialization parameters (in that order).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropgeneralcasecompletion.html

## Case definitions and case fragments (concept)
A case definition is a workflow tying together several processes and fragments around one case (e.g. an Appeals case), sharing case milestones, roles and variables.
- Normal processes and fragments associated with a case get access to case data (milestones, roles, variables).
- A fragment is a sub-process started within a case; it has all process attributes (nodes, data, SLAs, resources), inherits case properties, has direct access to case variables and milestones, and cannot be reused by other processes or cases.
- Process versus case: a normal process runs a fixed order start to finish; a case's base process gives general flow, is tied to case information by case ID, and fragments can start at any point in the case's life.
- Milestones and roles can be used in normal processes without case management.
- Cases and fragments can be generated with Generative AI.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_case.html

## Design a case / create a case fragment
**Where:** Workflow > Case definitions > **New** (opens design view in new tab). Fragment: open a case map > case modeling bar **Fragments** > **New**, or Workflow > Business processes > **New** and set **Type** to **Case fragment** (default **Business process**).
Steps: add activities, decisions and end nodes to the Start node; configure process properties; save; release.
- Double-clicking an activity configured with a business rule, create new job or custom service opens that item in a new tab.
- A saved case appears on both the Case definitions and Business processes lists; fragments are listed by expanding their case.
- Work with fragments (open, modify, copy, delete, versions, unlock) as for cases.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_case.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_casefragment.html

## Work with case definitions
**Where:** Workflow > Case definitions list, context menu.
Same operations as processes: modify (new tab), **Copy** ("Copy 1 of"), **Unlock** (released cases are locked), **Delete** (case and all versions), **Versions** (read-only view, **Revert** with case closed then release, delete version also deletes earlier versions), **Debug** (as process debugging), associations, **Compare** (also on the **File** tab; tabs **Design**, **Properties updated**, **Milestones**, **Variables**, **Process events**, **States**, **Data models**).
**Gotchas:** The case delete section does not mention the live-job restriction stated for processes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_caseworkwith.html

## Chapter 3: Case completion
A case can terminate or leave running its associated jobs on completion, and can start a separate closing
process. All associated jobs must be completed before the case completion event runs. Terminating a case
terminates all its associated jobs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Case definitions, Fragments, Process versus case
- Case definition: complex workflow with user interaction, decisions, embedded processes and fragments;
  base case process plus normal processes or fragments sharing case data. Normal processes and fragments
  associated with a case get case milestones, roles and variables.
- Fragment: sub-process used only within its case (not reusable elsewhere); has full process attributes
  (nodes, data, SLAs, resources); inherits case properties; direct access to case variables and milestones.
- Process vs case: a process runs fixed steps start to finish; a case's base process gives general flow,
  tied to case data by case ID; fragments can start at any time in the case's life. The guide says the
  runtime instantiation of a case is a case fragment.
- Cases and case fragments can be generated with Generative AI.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
