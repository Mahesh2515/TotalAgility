# Business rules

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Business rules (concept and rule types)
- Work queue automation (concept)
- Business rule modeling bar and action toolbar
- Create a flow rule
- Create a decision tree
- Create a decision table
- Properties of a business rule
- Business data (business rules)
- View business rule associations
- Work with business rules (copy, lock, delete, versions, compare)
- Chapter 3: Business rules and Business rule types
- Chapter 3: Business rules - Work queue automation details

## Business rules (concept and rule types)
A business rule is a diagrammatic rule (inputs, rule conditions, output) that can use backend integrations to fetch data and decision/multi-branch logic to compute outputs. Example logic from the docs: discount 5% for 100 to 1000, 10% above 1000, else 0%.
Rule types: **Flow rule**, **Decision tree**, **Decision table**, **Work queue automation**.
| Type | Use |
|---|---|
| Flow rule | Complex rule built like a process map (decisions, branches, integrations). Designed or generated with Generative AI. |
| Decision tree | Vertical tree of rectangular nodes with conditions on paths; all outcomes traced; can be debugged and tested; designed or generated with Generative AI. |
| Decision table | Rows of conditions with outcomes; inputs, outputs, conditions, else conditions and hit policy; technical developers define inputs/outputs, citizen developers maintain rows. |
| Work queue automation | Rules that auto-complete a manual activity or reassign its resources (see own topic). |
Decision table vs tree: table is tabular, better for many condition combinations, more compact and readable when complex; tree is graphical, more intuitive for simple sequences but clutters with many decision points.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_businessrule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_businessruletypes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brflowrule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brdecisiontree.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brdecisiontable.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_br_diff_dtabledtree.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brcreate.html

## Work queue automation (concept)
Rules that, when conditions match, (1) complete a manual activity automatically, on behalf of a user or as the system, or (2) change the resources assigned to a manual activity, on behalf of a user or as the system.
- Users request automation of their tasks; if accepted via the process feedback feature, a rule is configured in the process designer to auto-complete on that user's behalf.
- System-level example: auto-reject loan applications with a low credit score, holding the threshold as business data.
- Reassignment example: leave requests over 20 days go to HR.
- Auto-completion and reassignment are recorded in auditing and job history.
- Logic is kept outside the process and can be maintained by technical or citizen developers.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brdigassistantoverview.html

## Business rule modeling bar and action toolbar
**File** tab commands:
| Command | Notes |
|---|---|
| **Info** | Last modified by/date, Status (New, Saved, Released), Version (saved = minor e.g. 0.1, released = major e.g. 1.0), Creation date, Author, Tags. |
| **Associations** | Where-used. |
| **Test** | Test a saved or released rule. |
| **Version history** | Versions with modifier, date, comments. |
| **Compare** | Not available for decision table and work queue automation rules. |
| **Documentation** | Word documentation. |
| **Test plan** | Test cases for the rule. |
| **TotalAgility Studio** | Released rules only: make available to **Workflow** and **RPA**, then **Update**; syncs with the "TotalAgility Studio" list in system settings; needs Read/Write or Full Control. |
| **Developer tools** | JSON payload; works read-only/locked; not for work queue automation rules. |
| **Save** / **Save with comments** | Minor version. Starting a job on a saved (unreleased) rule needs a development license. |
| **Release** / **Release with comments** | Major version; only released rules are for production. |
| **Close**, **Close and unlock** | Close and unlock auto-unlocks a released item. |
Other tabs: **Design** (action bar and properties panel), **Variables**, **Data model** (local data model; flow rules and trees only, not decision tables or work queue automation), **Business data**.
Action toolbar: **Zoom in and Zoom out**, **Lines** (grid), **Export image**, **Snap to grid** with **Auto placement**, **Orientation**, **Rearrange process**, **Overview**, **Find** (by name, node ID, node type), **Undo and redo** (max 30 updates; cleared by changes outside the Design tab). Only Undo/Redo is available for decision tree, decision table and work queue automation rules.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brmodelbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bractionbar.html

## Create a flow rule
A business rule built like a process map with defined inputs and outputs.
**Where:** Workflow > Business rules > **New** > **Flow rule**.
Steps: add activities, decisions and end nodes to the Start node; set rule properties; **Variables** > **New** (opens **New variable**): **Name** (becomes ID, editable), **Type** (default String), **Input** and/or **Output** with a value; **Add another** or **Add and close**; set processing order via **Input/Output order** link (Input/Output tabs, arrows, **OK**); release.
- Variables list sortable by Name, ID, Type, Value, Input, Output; **Type** filter (default All; shows only types present).
- Dynamic complex variables are supported as input (e.g. a document table field for a running total).
- String outputs can use error codes: Value set to **Error code** or **Error code message** (default Static); the error message is populated only when the rule is called from a parent map.
**Gotchas:** Only automatic activities (except Export and Transfer); no manual activities. Save keeps work in progress, but the rule must be released before use in a process or form. Double-clicking an activity configured with a rule, create new job or custom service opens it in a new tab.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brnew.html

## Create a decision tree
Simplified visual business rule: vertical tree of condition nodes, synchronization nodes and end node.
**Where:** Workflow > Business rules > **New** > **Decision tree** (opens "Decision tree - New business rule" with Start node; default name New business rule).
Steps: set properties, create input/output variables (same **New variable** dialog as flow rules; dynamic complex inputs supported; String outputs may use Error code / Error code message), set **Input/Output order**, add condition, synchronization and end nodes, release.
**Gotchas:** Nodes are rectangular in fixed positions (cannot drag), vertical only, cannot rearrange. Only automatic activities (except Export and Transfer); no manual activities; no Capture activities.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brdecisiontree.html

## Create a decision table
**Where:** Workflow > Business rules > **New** > **Decision table** (default name New decision table; **Add input** and **Add output** available on the Design tab).
Variables: either via **Variables** > **New**, or directly with **Add input** (opens **New input variable**; **Input** and **Show in table** selected by default) and **Add output** (Name, ID, Type default String, Value; String outputs may use Error code / Error code message). Inputs and outputs appear as table columns; reorder columns with arrows (order retained).
Conditions: add a row (opens **New condition**), define conditions with process variables, server variables and business data for inputs and outputs, add **Comments**, **Add**. Rows can be modified, deleted and reordered.
Else: General tab **Include else condition** (default clear) adds an else row; edit its outputs.
Then release.
**Gotchas:** Expressions cannot be used as rule outputs. Hit policy is set on the General tab (see business rule properties). The page's step 3 ("Add activities, decisions, and end nodes") appears copied from other rule types.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brdecisiontable.html

## Properties of a business rule
Tabs: **General**, **Capture**, **Access**, **History, reporting and execution**, **Maintenance access**.
| Setting | Applies to | Meaning / default |
|---|---|---|
| **Name**, **Description** | all | |
| **Type** | all | Read-only "business rule". |
| **Category** | all | Defaults to working category. |
| **Hit policy** | decision table | **First found** (default; stop at first true row), **Collect** (aggregate true rows with Sum, Min, Max, Count or Average; e.g. rows 10 and 20 give 30/10/20/2/15; all outputs must be numeric, warning when switching), **Rule order** (outputs of every true row, e.g. films A, B, C, D for a 16-year-old). |
| **Include else condition** | decision table | Default clear. |
| **Classification group** | flow rule, decision tree | Static, String process/server variable with GUID, or business data. |
| **Initialize from scan** | flow rule, decision tree | As process Capture tab. |
| **Extraction mode**, **Word separation** | flow rule, decision tree | As process (All text default; separators "/", ":", "(", ")", "-", "#"). |
| **Available from and Available to** | all | Activation window. |
| **Max loop count** | flow rule, decision tree | Default 1000; job suspended at runtime when reached; overrides system value. |
| **.Net assemblies** | flow rule, decision tree | Exported with the rule. |
| **Maintenance access** | all | As processes. |
| **Functional access** | all | Who may edit business data. |
| **Approval process** | all | Delays final release until approved. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brproperties.html

## Business data (business rules)
Named values used in rule decisions (discount rates, max loan amount) that authorised business users can change without redesign.
**Where:** business rule modeling bar > **Business data** > **New** (opens **New business data**).
- **Name** (unique; becomes ID), **Type** (Bool, Date, Number, String; default String), **Value** (leave empty for a dynamic runtime value), **Add and close** / **Add another**, then **Save**.
- Usable in all rule types (decision table conditions, tree and flow rule nodes).
- Modify: only name and value; ID and type are fixed (**Edit business data** > **Update**).
- Delete: context menu **Delete**; not allowed while used in any rule.
- Associations: context menu **Associations** shows rules and activities using it.
**Gotchas:** Tests use the inputs plus business data default values. Number precision truncates: with 2 decimals, 1.999 becomes 1.99.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brbusinessdatamanage.html

## View business rule associations
**Where:** open the rule > **File** tab > **Associations**; **View associations by type** (default **Process**).
Types: Processes (including workflows using the rule), Forms, Form templates, Server variables, Resources, Capture (classification groups, extraction groups used as document type and field validation, folder types used as folder type and field validation, field formatters, separation, Scan/VRS, PDF generation and document conversion profiles), Integrations (SharePoint, CMIS, RESTful Open API web service references and more; custom service groups). Links open items in new tabs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bruleassociation.html

## Work with business rules (copy, lock, delete, versions, compare)
**Where:** Workflow > Business rules list, context menu (also tagging).
- Modify (opens design view in new tab), **Copy** ("Copy 1 of"), **Unlock** (released rules are locked; reopening asks to lock), **Delete** (rule and all versions).
- **Versions** (or **File** > **Version history**): open any version read-only; only the latest can be modified. **Revert** discards latest changes, saves the chosen version as latest; release to create a new version. Deleting a version deletes all earlier versions too.
- **Compare** (not for decision table or work queue automation): tabs **Design**, **Properties updated**, **Variables**, **Business data**, **Data models** (not for decision table or work queue automation). Green new, blue updated, red deleted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brworkwith.html

## Chapter 3: Business rules and Business rule types
Build logic without programming; elements: Inputs, Rule conditions, Output. Types: Flow rule, Decision
tree, Decision table, Work queue automation.
| Type | Facts |
|---|---|
| Flow rule | Uses all backend integration and the decision/multi-branching logic of process maps; designed or generated with Generative AI |
| Decision tree | Vertical tree of rectangular nodes with text on paths; can debug and test; designed or generated with Generative AI; Condition activity defines branching |
| Decision table | Rows = condition with outcome; made of inputs, outputs, conditions, else conditions and hit policy; developers define inputs/outputs, citizen developers edit logic |
| Work queue automation | Rules that auto-complete a manual activity or change its resources, on behalf of a user or at system level |
Decision table vs tree: table is tabular, better for many condition combinations and more space-efficient;
tree is graphical, better for simple decision sequences, can get cluttered.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Business rules - Work queue automation details
- Auto-complete a manual activity (e.g. approve half-day leave, loans < $1000, pure acknowledgements),
  either on behalf of a user or by the system (e.g. reject low credit score loans, with business data kept
  in a decision table or updated by a process).
- Users can request automation of their tasks; if accepted via the process feedback feature, a work queue
  automation rule is configured in the process designer.
- Update resources: route to a better user or group when a rule matches (e.g. leave > 20 days goes to HR).
- Auto-completion and resource changes are shown in auditing and job history.
- Rules are maintained independently of the process (decoupled).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
