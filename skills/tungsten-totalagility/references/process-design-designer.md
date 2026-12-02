# Process design: Designer

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Workflow area overview (process kinds)
- Process designer layout
- Modeling bar: File tab commands
- Action toolbar
- Satellite and working with elements
- Process elements and BPMN support
- Start node
- End node (Advanced Studio: Workflow part 1/4)
- Decision node (Advanced Studio: Workflow part 1/4)
- Annotation and attachment nodes
- Pools and lanes
- Design a basic process (steps)
- Cut, copy and paste nodes
- Decision node (Advanced Studio: Workflow part 2/4)
- Annotation
- Attachment
- Pool
- Lane
- End node (Advanced Studio: Workflow part 2/4)
- Chapter 3: Case and business process modeling - BPMN and Start node event types
- Chapter 3: Activity, Annotation, Attachment, End node
- Chapter 3: Process paths - Decision and Branching rules
- Chapter 3: Process paths - Dependents, Preconditions, Loop
- Chapter 3: Manage process maps (designer aids)
- Chapter 3: Save and release processes, Revert and delete processes

## Workflow area overview (process kinds)
TotalAgility has four process types: **Business processes**, **Case definitions**, **Case fragments**, **Custom services**. Skins give different views of the same process (per product/customer). Business rules automate decisions without programming. Business processes, case definitions, case fragments, custom services and business rules can be generated with Generative AI and AI Knowledge Base.
A business process is a process map whose steps run in a fixed order from start to finish (example: loan request = get customer details, get approval, contact customer). You can create, view, modify, delete, copy, unlock, open a version of, and tag a process; a process can also be generated with Copilot.
**Where:** **Workflow** > **Business processes**
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_process.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bp.html

## Process designer layout
**Where:** **Workflow** > **Business processes** > **New** (Design view opens in a new browser tab).
| Area | Purpose |
|---|---|
| Modeling bar | Tabs for process and case properties (File, Design, Variables, States, ...) |
| Action toolbar | Basic design commands |
| Process elements | Basic tools; the Satellite appears when a node is selected |
| Canvas | Design area; a Start node is added by default |
| Properties | Properties of the process, case or selected activity |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bpui.html

## Modeling bar: File tab commands
| Command | What it does / gotchas |
|---|---|
| **Info** | Last modified by/date, **Status** (New, Saved, Released), **Version** (saved = minor e.g. 0.1, released = major e.g. 1.0), Creation date, Author, Tags |
| **Associations** | Where this process is used / which processes use it |
| **Export** | Export one or more process maps between installations |
| **Version history** | Per version: modifier, date, comments; open an older version (needs permission) |
| **Compare** | Visual diff of workflow and added/deleted/updated items between two versions of the same process |
| **Documentation** | Generates a document for the workflow |
| **Update resources** | Updates resource allocation without bumping the map version. If the process is in GitHub and not checked out (or checked out by someone else) a warning appears; OK updates resources without increasing the version |
| **Test plan** | Create/list test cases for the process |
| **Process cleanup** | Removes unused variables, states, milestones, roles, process events, data models |
| **TotalAgility Studio** | Makes the workflow available in TotalAgility Studio (Workflow, RPA, DocAI). DocAI needs at least one initialization folder variable. Needs Read/Write or Full Control in the ACL; only after the process is released at least once; not available for processes using a document set (they cannot be embedded/sub-processes). Syncs with the "TotalAgility Studio" list in system settings |
| **Developer tools** | Generates the JSON payload for the process or an activity for a selected API/method; works even read-only or locked by others |
| **Save** / **Save with comments** | Creates a minor version. Starting a job on a saved (unreleased) map needs a development license |
| **Release** / **Release with comments** | Creates a major version; only released maps are for production |
| **Close** / **Close and unlock** | Release locks an item by default; Close and unlock unlocks it automatically |
Other modeling bar tabs: **Design** (action bar + process properties panel), **Variables**, **States**, **Milestones**, **Roles**, **Notes**, **Process events**, **Data models** (local data model), **Document set**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bpmodelbar.html

## Action toolbar
| Command | Behaviour |
|---|---|
| Zoom in / Zoom out | Default 100% |
| **Lines** | Shows grid |
| **Export image** | Downloads process image |
| **Snap to grid** | Aligns activity to nearest grid; Auto placement places new activities next to current one (decision branches above/below); turn it off to drag freely |
| **Orientation** | Vertical/horizontal |
| **Rearrange process** | Auto layout |
| **Pools** | Shows map in a pool |
| **Overview** | Pan/zoom panel for large maps |
| **Find** | Lists all nodes; search by name or node ID, filter by node type |
| **Copy to new process** | Creates a new process from selected nodes, copying variables, states, milestones, roles, process events, data models |
| Undo / redo | Max 30 updates; list cleared when anything outside the Design tab is updated. Covers process property, activity property and canvas changes (including popup configs, inline tables like triggers, dialog tables like Resources, check boxes like Is Dependent) |
**Gotchas:** Copy to new process needs connected nodes ("Copied nodes must be connected"); End nodes are not added automatically, select them too; only in Business processes and Case definitions (not business rules, custom services, case fragments). Multi-select with Shift or Control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bpactionbar.html

## Satellite and working with elements
The satellite is the button group shown on a selected node (Start, activity, decision, annotation, attachment, End). Buttons: Activity, Decision, End node (not shown on the Start node), Attachment, Annotation, Link, Delete.
- Move: drag; multi-select with CTRL.
- Link: satellite Link button (or drag the arrow connector between nodes); delete a link by selecting it and pressing DELETE.
- Delete element: DELETE key or X on satellite (Start node cannot be deleted).
- Loop: drag the Loop icon to the centre of an activity to loop it to itself (for always-available activities like Contact Customer); delete by selecting loop + DELETE.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bpsatellite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpworkwithelements.html

## Process elements and BPMN support
Basic elements: Start node, End node, Activity, Decision, Annotation, Attachment. BPMN supported: pools and lanes, event types for Start node, event types for End node.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bptools.html

## Start node
Beginning of a process path; added by default to new maps; renameable; cannot be deleted; its type cannot be changed. Event types are visual only (they trigger nothing). Set via **Event type** list on the selected Start node.
| Event type | Meaning |
|---|---|
| Default | Default notation |
| None | No trigger defined |
| Message | Receipt of a message starts the process |
| Timer | Specific or recurring date/time |
| Conditional | A business condition triggers it |
| Signal | External signal |
| Multiple | Any event can start it |
| Parallel Multiple | All events must occur |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_startnode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actadd.html

## End node (Advanced Studio: Workflow part 1/4)
Ends a process path or completes the job. BPMN end types (Escalation, Error, Message, and more) indicate how the job/path completes. A process can have multiple End nodes; when an End node of a type that completes the job is reached, all other parallel paths are stopped. End node type cannot be changed to an activity type. (End node event types are detailed on a page outside this lane.)
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_endnode.html

## Decision node (Advanced Studio: Workflow part 1/4)
Selects which path the process follows by evaluating one or more conditions (decision rules). Defaults: one Condition, a True Path and a False Path. At runtime the decision variable value is evaluated against another variable or value. Decision node type cannot be changed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_decision.html

## Annotation and attachment nodes
- Annotation: extra information for a process or activity; place anywhere or attach to a node; position is saved.
- Attachment: links documents (Word, Excel, PowerPoint) to the process or activities (e.g. exceptions list, T&Cs); visible to anyone opening the map; position retained on save.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_annotation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_attachment.html

## Pools and lanes
Visual only. The primary pool contains the complete process (at least one Start and one End node). You cannot delete the primary pool or add more pools; you can add lanes, nodes, annotations and attachments. A pool displays maps horizontally only. Lanes group related activities by role/area.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_poolsandlanes.html

## Design a basic process (steps)
1. **Workflow** > **Business processes** > **New** (opens in new browser tab).
2. Change the default **Name** if needed.
3. Add Activity, optionally Decision/Annotation/Attachment, and End node.
4. Configure process properties.
5. Link nodes by dragging the arrow connector.
6. Optionally set Start/End event types.
7. Save and release.
See "Process design guidelines" in the Best Practices Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpnew.html

## Cut, copy and paste nodes
Copy (CTRL+C) or cut (CTRL+X) a node and paste (CTRL+V) in the same or another process map. Cut deletes the original.
**Gotchas:** Across maps, process-related configuration, variables, preconditions and roles of activities are not copied. Copying script/rule text with variables that do not exist in the target process may behave unexpectedly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityworkwithcutcopypaste.html

## Decision node (Advanced Studio: Workflow part 2/4)
Branches the flow on a Boolean rule: the selected True path is taken when the condition is true, otherwise the other connected node.
**Where:** select a node on the map > **Satellite** > Decision icon, drag to place; enter **Name**.
Condition syntax (rule editor; right-click to insert process variables, server variables, document set metadata; type operators):
- Operators and literals: `+ - * / < > = >= <= <> AND OR != && || true false TRUE FALSE`
- Example condition: `Credit Approved?=true`
- String comparisons are case-sensitive by default; clear **Case sensitive** to make them insensitive.
- Date variable used as a string: ISO `{YYYY-MM-DD}` in double quotes, e.g. `"2016-04-25"`, or a valid date for the server locale.
- Null checks: [nullstr] = null, [nulldate] = null; lowercase `null` only (`Null`/`NULL` not allowed).
- Document set properties (Valid, Comment, Count) usable only when the document set is on; turning it off while used gives an "in use" error.
- **Validate** checks syntax. Conditions can be copied between decision nodes.
- **True path**: activity to run when true.
Decision properties tabs: **Configuration**, **Dependents**, **Advanced**, **Info**.
| Tab | Settings |
|---|---|
| **Dependents** | **Completion required** (activity can complete only once the decision rule is met), **Only when active** (use dependent only when the path is active) |
| **Advanced** | **Fire event**, **Set milestone** (when the decision becomes available), **State** (default state when pending; useful if it becomes pending a second time), **State origins** (origin-specific states; set the default state first or a message appears; actions can be tied to states) |
| **Info** | **Description**, **Color** (palette > **Apply**) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_decision.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_decisionprop.html

## Annotation
Text note on a process (**Annotation** in the **Process elements** toolbox) or on an activity/decision (select it, then the Satellite icon). Enter the text in the **Annotation** box on the properties panel; save the map.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_annotation.html

## Attachment
Linked document on a process (**Attachment** in the **Process elements** toolbox) or on an activity/decision (Satellite icon). Set **Name** and **Document path** on the properties panel; save the map.
**Gotchas:** Step 2 of the page says "annotation" (copy slip); it means attachment. Whether the path must be reachable by the server or client is not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_attachment.html

## Pool
In the Process/Case modeler, **Action** toolbar > **Pools**: the process is shown inside a pool with one default lane. Pool name defaults to the map name; rename via the **Pools** header > **Name** on the Properties panel.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_poolsnew.html

## Lane
Open the **Process elements** panel > **Lane**: a new lane appears under the existing one. Drag to reorder; rename via the **Lane** header > **Name**; adjust height; drag activities between lanes.
**Gotchas:** Whether lanes carry runtime meaning (e.g. resource assignment) is not stated in these pages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_lanesnew.html

## End node (Advanced Studio: Workflow part 2/4)
Marks the end of a path or process. Add: select an activity or decision > **Satellite** > End node icon; configure; **Save**.
| Tab | Settings |
|---|---|
| **General** | **Name**, **Type** (shows End point), **Event type** (BPMN visual), **Color** |
| **Advanced**: When end node becomes available | **Fire event**, **Set milestone** (end nodes can only have pending milestones), **State** (default job state when pending), **State origins** |
| **Advanced**: **Dependents** | **Is dependent** (activities this End node waits for), **Only when active** |
Example: in a Loan Approval map, with Form Received set as dependent, the process completes only after Form Received completes.
Event types (visual only; they do not trigger events or perform functions):
| Event type | Meaning | Ends |
|---|---|---|
| **Default** | Default notation | Entire process |
| **None** | No trigger | Path only |
| **Message** | Sends a message | Path only |
| **Error** | Ends in error | Entire process |
| **Escalation** | Error occurred, parallel paths still active | Path only |
| **Cancel** | Transaction rollback | Path only |
| **Compensation** | Undo work (e.g. cancel hotel booking) | Path only |
| **Signal** | Generates a signal | Path only |
| **Terminate** | Ends process incl. all parallel paths | Entire process |
| **Multiple** | All events must occur | Path only |
**Gotchas:** The docs say event types are visual aids only, yet they also list which types end the path versus the whole process; treat the path/process split as the documented behavior.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_endnodeadd.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_endnodeprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_endnodeventypes.html

## Chapter 3: Case and business process modeling - BPMN and Start node event types
Scope of the chapter: create/edit/delete processes, cases, case fragments, business rules, simulation
templates and skins; manage variables, milestones, states, resources, translations; import and export
processes, work allocation rules and languages. Process design uses BPMN.
Start node event types are visual aids only: they do not trigger events or perform functions.
| Event type | Meaning |
|---|---|
| Default | Default notation |
| None | No trigger defined |
| Message | Receipt of a message (e.g. customer request) starts the process |
| Timer | Specific date/time or recurrence (e.g. every Monday 9 AM) |
| Conditional | A business condition (e.g. balance below a value) |
| Signal | External signal (e.g. new customer added) |
| Multiple | Any event can start the process |
| Parallel Multiple | All of multiple events must occur |
**Gotchas:** the BPMN notation symbol column is empty in the text (LOST IMAGE).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Activity, Annotation, Attachment, End node
- Activity: an individual step (service). Can call a script (automatic or needing user feedback such as a
  form), call a third-party component (e.g. send email), or be an ordinary activity that passes variables.
  Double-clicking an activity configured with a business rule, create new job or custom service opens
  that rule, process or custom service in a new tab.
- Annotation: extra information on a process or activity for whoever implements the site.
- Attachment: link Word, Excel or PowerPoint files to a process or activity; visible to all users who
  open the map.
- End node: ends a path or completes the job; BPMN types such as Escalation, Error, Message. A process
  can have several end nodes; when one of a type that completes the job is reached, all other parallel
  paths stop.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Process paths - Decision and Branching rules
**Decision** node default contents: one Condition, a True Path and a False Path. At runtime the decision
variable value is evaluated against another variable or value. Use for an exclusive choice between two
paths.
**Branching rules** model multiple-choice splits into two or more paths; neater than many decision nodes.
- Each destination path needs a condition (business rule); two or more can be true.
- A default node runs if no condition is met (stops the flow stalling).
- If no business rules are set on the output paths, all paths are executed.
| Mode | Behaviour |
|---|---|
| OR (inclusive) | One, several or all paths taken; default path if none true |
| XOR (exclusive) | Only one path; if several are true the first by alphabetical order of activity name is taken; default if none; applicable for all process maps |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Process paths - Dependents, Preconditions, Loop
- **Dependents**: nodes (activities and decisions) that must complete before the current activity becomes
  pending, used where parallel paths converge (example: Post Form and Email Form as dependents of Forms
  Received). Cannot be set if only one path goes into the activity or decision.
- **Preconditions**: rule that must be met before an activity becomes pending (manual) or progresses
  (automatic). Evaluated last, after dependents. An activity with a precondition is a "waiting" activity
  and sits in **Awaiting Events** status: like Pending but not on any work queue and no notification sent;
  everything else (e.g. milestone updates) happens as if pending.
  - Can use process events; satisfied by raising internal or external events (external systems use API
    methods to tell TotalAgility an event fired). Once satisfied the activity moves on automatically.
  - Combines variables and events, which may share a name, so it is more complex than decision conditions.
  - Only for activities, not decisions or embedded maps.
  - Preconditions can be re-evaluated during a job's life (e.g. after manually changing the value).
- **Loop**: drag from the centre of an activity to loop it to itself, for always-available activities
  (e.g. Contact Customer).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Manage process maps (designer aids)
| Aid | Behaviour |
|---|---|
| Orientation | Switch map layout vertical/horizontal; map is redrawn |
| Rearrange process | Automatically redraws the map for readability |
| Lines | Assist with the layout of the process |
| Snap to grid | Aligns an activity to the nearest grid |
| Auto placement | Places new activities on the grid relative to the current one; activities added to decisions go above/below. Turn off to drag freely |
| Zoom | Pan and zoom |
| Undo/redo | Action bar buttons; max 30 updates; list cleared when an update is made outside the Design tab |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Save and release processes, Revert and delete processes
- Save = minor version (v0.01); jobs on a saved map only with a development licence. Release = major
  version (v1.0); only released maps in production.
- Control release with the `OnRelease` event: an event handling map does approvals etc., then must release
  the map itself by calling the `ReleaseProcess` method of the `ProcessService` SDK.
- Revert: creates a new version from an earlier one (variables, activities, resources, properties, skin
  rules).
- Delete: latest or specific version; deleting a specific version also deletes all earlier versions
  (deleting v3 deletes v1 and v2).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
