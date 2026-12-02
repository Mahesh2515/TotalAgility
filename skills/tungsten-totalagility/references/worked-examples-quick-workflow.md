# Worked examples: Quick workflow

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Workflow tutorial (Quick Workflow): Enhancement Request workflow, end to end

## Workflow tutorial (Quick Workflow): Enhancement Request workflow, end to end
Goal: build a Workflow in TotalAgility Studio that routes a product enhancement request to a Product Manager group by product, then on the PM's status either calls a custom service, notifies the submitter of rejection, or loops back for more information.
**Where:** Start menu **TotalAgility Studio**, or `http://<machine name>/TotalAgility/Apps` > **Workflow** (left navigation bar) > **Create new workflow** (opens **Workflow Details** in a new browser window).
Prerequisites: TotalAgility 8.0.0 or later; the **Add Enhancement** custom service, shipped in `RequirementManagement.zip` on the documentation portal, imported into Advanced Studio by an administrator and made available via System settings.

Recipe (top-level order: set up, define data, define the workflow, add key data, publish):
1. **Set up:** **Name** "Enhancement Request"; **Days** 7 (workflow completion target); optional **Image** (pick existing or **New** > **Upload images** dialog with **Category**, **Browse**, **Overwrite existing files**, **Description**, **Save**, **Finish**; image shows next to the title in Workspace).
2. **Define data** (Workflow Details > **New**; each with **Name**, auto **Unique identifier**, **Type**, **Value**, **Initialization**, **Label**, **Input type**, **Max length**, **Mandatory**; **Add another** / **Add and close**):

| Name | Type | Value | Initialization | Input type | Mandatory | Notes |
|---|---|---|---|---|---|---|
| Title | String | blank | yes | default | yes | |
| Description | String | | yes | Multi line | yes | |
| PM Comment | String | | no | Multi line | no | |
| ID | Numeric | | no | | | receives custom service output |
| Product | String | | yes | Drop down | yes | **Data source** Custom; options Brand1 (**Default** ticked), Brand2 |
| Status | String | New | (not stated) | Drop down | yes | **Data source** Custom; options Approved, Rejected, More Info Requested |

   **Initialization** puts the field on the start form generated at runtime. **Set display order** link sets runtime order (Title, Description, Product).
3. **Define the workflow** (**Workflow** tab on the blue ribbon):
   - Under the Start node add an activity of **Type** **Condition**, **Title** "Determine Product". Conditions are written in an editor (right-click inserts a variable): Product = "Brand1" goes to new activity "Brand1 PM Review"; Product = "Brand2" to "Brand2 PM Review". The designer auto-creates the target manual activities; the first condition becomes the default branch (diagonal line on the map).
   - Each PM Review activity (Activity sidebar): **Who will perform the task** > **New Group** "Brand1 PM Group" (add yourself, save), remove **Everyone**; **Due in** 3 Days; **Display data** Title, Description, Product; **Requested data** PM Comment, Status; **State** "Under Review". Repeat for Brand2 with its own group.
   - After Brand1 PM Review add **Condition** "Determine Action": Status = "Accepted" with **Type** set to the custom service group **Requirement Management System**, **Name** "Add Enhancement", **Custom service** **Add Enhancement**; Status = "Rejected" to manual activity "Rejected"; Status = "More Info Requested" to manual activity "More Info Requested". Drag Brand2 PM Review's arrow onto Determine Action.
   - Add Enhancement: map **Input** Title, Product, Description to same-named process variables; **Output** ID to the ID variable.
   - Rejected: **How to assign task** > **Automatically assign** Yes; **Assign to** **Job creator**; **Due in** 3 Days; **Display data** Title, Description, Product, Status, PM Comment; **State** "Rejected".
   - More Info Requested: same assignment (Job creator, auto-assign, 3 days); **Display data** Status, PM Comment; **Requested data** Title, Product, Description; **State** "More information requested".
   - Add an End node after Add Enhancement; link Rejected to that End node; link More Info Requested back to Determine Product (loop).
4. **Key data** (**Key Data** tab > **Add**): Product, Title, Status, leaving **Show in Work queue** and **Show in Jobs** on. Key data shows on the workflow dashboard.
5. **Publish** tab on the blue ribbon.

Test: Workspace `http://<machine name>/TotalAgility/forms` > **Apps** > **App Type** **Workflow** > Enhancement Request card > **Start Enhancement Request** > fill Title/Description/Product > **Submit**. A job appears as "Brand1 PM Review"; open it from **Activity Name**, set PM Comment and Status "More Info Requested", **Complete**. **Activities** tab lists only unactioned items; **Jobs** tab lists all jobs in every state; **Back to Dashboard** returns.
**Gotchas:** The Status drop-down options are Approved, Rejected and More Info Requested, while the Determine Action condition and the intro say Accepted. The data step says six String variables but ID is Numeric. Several "select (icon)" steps lost their icon.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/c_overview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/c_prerequisites.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_access.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_workflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_workflownew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_definedata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_createflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_conditions_determineproduct.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_configurereviewtasks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_conditions_determineaction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_configureotheractivities.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_completeworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_addkeydata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_publishworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialQuickWorkflow/TotalAgility_Tutorial_QuickWorkflow/t_useworkflowsolution.html
