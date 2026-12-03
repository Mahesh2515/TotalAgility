# Process design: Roles and resources

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Resource assignment: concepts
- Assign resources manually or by rules
- Reuse resources (Same as previous)
- Activity notification email
- Roles and role types (fixed vs floating)
- Create and manage roles
- Chapter 3: Roles and Types of roles
- Chapter 3: Resource assignment - static/dynamic, manual/dynamic allocation, rules

## Resource assignment: concepts
- Static resources: chosen at design time (groups, individuals, roles). A map can use all roles in that map; a fragment also sees case-level roles.
- Dynamic resources: chosen at runtime. Define a String variable and assign it as a resource; at runtime it must hold the Resource ID in XML format. Typically populate it with a .NET activity placed before the dynamic activity using `DynamicResourceService` (methods `AddResource`, `AddGenericResource`, `DeleteResource`, `GetNumberOfResources`, `AddResourcesUsingServerIds`).
- Manual allocation: only for manual activities; cannot be combined with rules. Status is Awaiting Allocation (Awaiting Events first if preconditions exist), then Pending once a resource is assigned.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actresource.html

## Assign resources manually or by rules
**Where:** activity Properties > **Resource assignment** tab.
Common settings:
| Setting | Values / default |
|---|---|
| **Allocate manually** | Manual activities only (incl. manual capture); activity waits in "Awaiting allocation" |
| **Type** | **Resourcing** or **Same as previous** |
| **Resources** (**Add**) | Static (group, individual, role) or dynamic (process/server variables of String and XML types); can create a variable inline |
| **Security level** | 1 highest to 10 lowest, default 10 (10 = anyone). Level N activity can be done by resources with level N or higher (lower number). Only for ordinary activities |
| **Skill level** | 1 highest to 10 lowest |
A manual activity can be saved with no resource and assigned at runtime.
**Apply rule** (not allowed with manual allocation):
| Setting | Options |
|---|---|
| **Activity access** (default Concurrent) | **Concurrent** (any order/same time; not supported by capture activities), **Single** (one at a time, any order), **Sequential** (in set order; reorder in Resources box) |
| **Number of resources** | **All**, **Static** (count, not more than assigned), **Dynamic** (Long or Short variable) |
| **Expand group resources** | Treat each group member as an individual required resource; otherwise any member can take and complete |
| **Exclude resources** | Static or dynamic resources to exclude (e.g. job creator from expense approval). Cannot exclude a resource directly assigned as usable resource |
| **Use exit condition** | Rule-editor expression (right-click to insert process/server variables, document set properties Valid, Comment, Count when document set is on); **Validate** checks it. Completes the activity when the condition is met even if not all resources finished |
**Gotchas:** Rules apply also to Create subjob activity (one subjob per resource); there only sequential or concurrent access. Runtime group expansion does not affect the subjob activity. Turning off a document set whose properties are used raises an error.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actresourcemanual.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actresourceapplyrule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actresourcereuse.html

## Reuse resources (Same as previous)
Remove static/dynamic resources first, then **Type** = **Same as previous**, choose **Reuse resource**:
| Option | Assigns |
|---|---|
| **Previous resource** | Who did the previous activity in this job |
| **Job creator** | Creator of the job |
| **Job creator's supervisor** | Creator's supervisor; if none, the creator; if the supervisor is a group, the group |
| **Job owner** | Owner of the job |
| **Specific activity** | Who did a chosen activity; **Resource type** **User** or **Supervisor** |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actresourcereuse.html

## Activity notification email
Emails resources when work becomes pending in their queue. **Where:** **Resource assignment** tab > **Send email**.
| Field | Notes |
|---|---|
| **Send to** | Group and any assigned users or roles (group address only) / Group members and any assigned users/roles (each member). Addresses come from the resource definitions |
| **Subject** | Variable (dynamic) or Static icon + text |
| **Message** | Dynamic or static |
| **URL** | Link to the page to take/complete the activity |
| **Append associated file** | Appends the activity's Associated file path (Configuration tab) to the URL as the TargetForm parameter |
Save stores notification settings at process and activity level. Example URL: http://<machine name>/TotalAgility/Forms/Custom/logon.html logs the user on and redirects to the associated file.
**Gotchas:** With generated forms, update cancel behaviour to not return to origin (Work queue page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actresourcenotificationemail.html

## Roles and role types (fixed vs floating)
Roles let you assign work to a function (e.g. Finance Manager) rather than a named person. Work can be assigned to an individual, a role, an organizational group, an unknown resource via a variable resolved at runtime, or someone previously involved (job creator, previous activity performer). Roles are defined per business process.
- Members must be individuals: groups and other roles cannot be role members; an individual can belong to several roles. Changing a role's members in one process does not affect same-named roles in other processes.
- Embedded process activities use the parent map's role (if it exists); subjobs use the role created for the subjob, not the parent's.

| Type | Behaviour | Use when |
|---|---|---|
| Fixed (static) | Changes affect all existing and new jobs from any version of the process (a new member immediately sees role activities in live jobs). | Membership is stable and known. |
| Floating | Job-specific, allocated per job at runtime; changes affect only new jobs / that job. Members can be populated at runtime (e.g. via a web page). | Assignee depends on the job instance. |

Case roles: roles defined at case level are automatically available to fragments of that case and changes filter to fragment activities; roles can also be defined at fragment level.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_roles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_roletypes.html

## Create and manage roles
**Where:** (create) open the process map, Process Modeler **Roles** > **New** (dialog **New role**).

| Field | Notes |
|---|---|
| **Name** | e.g. CaseWorker |
| **Type** | **Fixed**: changes apply to all existing and new jobs on any version. **Floating**: member changes apply only to new jobs. |
| **Email** address | Role email. |
| **Supervisor** | Resource or group supervising the role. |
| **Members** | **Add** opens **Add**; select resources, **Done**, then **Add**. |

**Where:** (manage) **Workflow** > **Business processes**, open the process, **Roles** tab on the modeling bar. Select a role to open **Edit role**, change, **Update**; or context menu **Delete**, **Yes**.
**Gotchas:** Roles are independent of process versions, but the process must be released for new roles or role changes to take effect at runtime. The create page says individuals or groups can be members, contradicting the Roles concept pages (groups and roles cannot be members); see Gaps.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_rolenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_rolemaintain.html

## Chapter 3: Roles and Types of roles
Assign work to an individual, a role, an organisational group, an unknown resource (variable resolved at
runtime), or someone previously involved (job creator, previous performer).
- Roles are process-specific; members cannot be groups or other roles; an individual can be in several
  roles; same role name in other processes is unaffected.
- Embedded process uses the parent's role (if it exists); subjob uses its own role.
| Type | Behaviour |
|---|---|
| Fixed (static) | Changes affect all new and existing jobs of any version of the process (a new member immediately sees live activities) |
| Floating | Per-job membership set at runtime; changes affect only new jobs / that job |
Case-level roles are available to all associated fragments; roles can also be defined per fragment.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Resource assignment - static/dynamic, manual/dynamic allocation, rules
- Static resources: assigned at design time (roles in the map plus case-level roles for fragments, along
  with groups, individuals, variables). Dynamic: decided at runtime.
- Manual allocation: only for manual activities; cannot be combined with rules. Status **Awaiting
  Allocation** (or **Awaiting Events** first if preconditions exist), then Pending once assigned.
- Dynamic allocation: assign a String process variable as the resource; at runtime it holds the resource
  ID in XML format, usually populated by a .NET activity placed before. API `DynamicResourceService` with
  methods `AddResource`, `AddGenericResource`, `DeleteResource`, `GetNumberOfResources`,
  `AddResourcesUsingServerIds`.
- Rules: for complex requirements (e.g. several reviewers on one activity); can apply to a whole process;
  on a Create Subjob activity a subjob is created per assigned resource. Not allowed with manual
  assignment.
- Activity access: single or multiple users and completion order.
- Exclude resources (e.g. exclude the job creator from approving own expenses); cannot exclude a resource
  directly assigned as usable resource.
- Exit condition: completes the activity when met even if not all resources finished (e.g. either of two
  approvers rejects).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
