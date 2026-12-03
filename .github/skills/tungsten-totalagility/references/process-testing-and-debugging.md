# Process testing and debugging

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Test suites (automated testing)
- Process debugging
- Test plans (concept and test scripts)
- Test plans: execution steps and assertions
- Test plans: test data, execution and script maintenance
- Debug a business rule
- Test a business rule (quick execute)
- Ch. 15 Testing

## Test suites (automated testing)
Test plans hold test scripts saved against processes, cases, case fragments, business rules and custom services; a test suite runs the test plans of several such artifacts on demand, and test plans can also run automatically when deploying (Execute test plans).
**Where:** **Testing > Test suites** › **New** (**New test suite**): unique **Name**, **Category** (default working category), **Add** for **Workflow** › pick item › **Add another** or **Add and close**; reorder; **Save**.
**Execute:** context menu › **Execute** opens a results window; **Results** tab shows each plan's state (not started, started, pending, passed, failed) and error reason, streaming as each finishes; name links open the process.
- A failing test case stops its own test plan; other plans continue.
- **Cancel** sets all Not Started or Pending plans to Cancelled.
- After fixing an error, use **Rerun Test** on the test suite modeling bar.
**Maintain:**
- Opening a suite locks it (**Edit test suite**); saving unlocks it. New suites are saved unlocked; use **Lock** to protect them.
- **Versions** lists versions; only the highest can be opened; deleting a version deletes all lower ones; deleting a suite deletes all versions; you cannot delete a suite locked by another user.
**Gotchas:** Picking artifacts needs Advanced Studio access, category access and at least read on processes. A suite appears in a process's associations, but the process can still be deleted. How to author test plans/test cases themselves is not on these pages; command-line or API execution: Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Testing/c_testingsuites.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Testing/t_testsuite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Testing/t_testsuiteexecute.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Testing/t_testsuitemaintain.html

## Process debugging
Runs a real job of a process in a debug window to step through it. Works on synchronous/asynchronous business processes, cases, case fragments and skin templates.
**Where:** Workflow > Business processes > context menu **Debug**, or **Debug** on the process modeling bar.
Steps: enter initialization values (Document/Folder variables: **New** upload, one document for Document or several for Folder; or **Existing** instance ID, empty creates an empty folder/document; Data Object variables show field controls) > **Start** > set breakpoints (**Set breakpoint** / **Remove breakpoint**) > **Go** > when stopped use **Restart next** (run current node, stop at next) or **Restart here** > **Close**.
Debug toolbar (tool name, the help's icon name, notes):
| Tool | Icon | Notes |
|---|---|---|
| **Go** | icon not named in the help | Debugs the process |
| **Show Job History** | historical timing configuration |  |
| **Show Variables** | update value | edit values; embedded process shows parent and child variables; subjob only its own; per-activity inputs/outputs; upload documents for Scan activity |
| **Show Milestones** | accent-blue | edit target/actual dates |
| **Show States** | change state | change state |
| **Show Events** | arrow-up-bold-circle | raise events |
| **Information** | info | job summary; for a Generative AI activity shows input and response |
| **Re-evaluate Skin** | icon not named in the help |  |
| **Expected Finish Time** | timer |  |
| **Resources** | supervisor account | floating roles |
| **Process Design Notes** | comment-plus-outline |  |
| **Zoom Slider** | an image (Zoom slider), not an icon |  |
| **Overview** | process viewer |  |
| **Zoom to fit** | accent-blue |  |
| **Orientation** | icon not named in the help |  |
| **Legend** | accent-blue |  |
| **Refresh** | icon not named in the help |  |
| **View Previous** | icon not named in the help |  |
Execution rules:
- Manual activities and the Export activity run as Synchronization nodes.
- Automatic activities, business rule activities, embedded processes and subjobs run normally until the next breakpoint.
- SignDoc and TCM activities run only if a breakpoint is set on them (otherwise treated as Synchronization nodes); the breakpoint waits for the server callback.
- A failing Generative AI activity shows provider details with input and response (also as a job note at runtime).
- Business rules and synchronous processes are debugged as an asynchronous job.
**Gotchas:** No breakpoints on Start node, End node or Decision. Advanced workflow rules (including concurrent activity access) are not supported in debug jobs. Unsupported variable types in debug: Complex, Dynamic complex, Checklist, Data backbone, System. Nodes always show default blue in debug. Removing or restarting a breakpoint skips the first breakpoint. Integration Server pool activities are skipped when debugging from on-premise multi-tenant and Azure (see Integration Server topic).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_debugprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_processdebug.html

## Test plans (concept and test scripts)
A test plan is a set of test cases (test scripts) per business process, case definition, fragment, business rule or custom service. Aim: one test per independent path, with data and assertions.
**Where:** open item > **File** tab > **Test plan** > **New test script** (opens new tab).
- Test scripts only on the latest saved or released, valid version (e.g. not with missing end node, missing link, invalid rule configuration). Locked item: list view only. Creating a test script writes an audit log entry.
- Tabs before start: **Initialization data** (defaults; Document/Folder **New**/**Existing** upload as in debugging), **Case data** (case fragment only: case variables, states, events), **Server data** (server variables with current values). Edited values are used in the test; they cannot be changed during execution; after editing use **Restart test**.
- **Test name** (unique), **Description**, **Job creator** (job owner for the test) > **Start** creates a job and the test case viewer with tabs **Execution path** and **Test data**; changes save automatically.
- Case fragment tests: enter **Case ref ID**, on **Case data** pick one **State** and add **Event**s with counts.
- Viewer toolbar: **Show Job History**, **Show variables** (change adds an execute step), **Show States**, **Show Events** (both add steps), **Information**, **Re-evaluate Skin**, **Expected Finish Time**, **Resources**, **Process Design Notes**, **Zoom Slider**, **Overview**, **Orientation**, **Legend**, **Refresh**, **View Previous**.
- Uploaded test documents are saved as customer assets, not viewable in the Studio; Capture initialization values are kept for later runs.
- Test plans can be included when exporting an individual process and imported if in the ZIP file.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_testplan.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_testplan.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_testcase.html

## Test plans: execution steps and assertions
Execution steps: **Add execute step** > **Node** > **Save** adds "Execute: <activity>" under **Steps/Assertions**; the job evaluates to that point and completes the activity. Add steps through to the end node, then **Restart test** to get Play buttons; Play on step N runs steps 1..N.
- Activity not in the execution path = test fails. Editing a step executes to that point; restart after every edit.
- Node test data configurations are used in order each time the node becomes pending; not enough configurations = fail. No activity to execute or assertion to check = fail.
Assertions (**Add assertion**, types **Activity**, **Event**, **State**, **Variable value**):
| Type | Checks |
|---|---|
| Activity | Activity is pending (parent job, active subjob or embedded process; not case job activities); optional **Test resource assignment**. Shows "Assert: <activity> Pending". |
| Event | Event count (process or case tab). |
| State | Current process or case state. |
| Variable value | Process, embedded, subjob, case and server variables; not Complex, Dynamic complex, Checklist, Data backbone. |
Several assertions can be added; different types cannot share one assertion. Assertions in a subjob use subjob data. Editable when execution is stopped; deletable.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_testexecute.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_testaddexecuteplan.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_assertion.html

## Test plans: test data, execution and script maintenance
Test data (select activity > **Test data** > **Activity configuration**):
| Option | Meaning |
|---|---|
| **Apply for all iterations** | Same data for every iteration. |
| **Skip execution** | Automatic activities only. |
| Resource data **Configure** | Drag resources to **Selected Resources**. |
| **Complete as system** | Manual activities only; TotalAgility completes it, skipping usable-resource assignment. Default: clear. |
| Variable data **Configure** | Set output variable values. |
Run all: **File** > **Test plan** > **Execute**; results stream one at a time on the **Results** tab (not started, started, pending, passed, failed, with reason). **Cancel** sets Not Started/Pending tests to Canceled; **Rerun** on the toolbar runs again.
Maintain: open the test case link to modify; context menu **Copy** ("Copy 1 of" prefix) or **Delete**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_testdataconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_testplanexecute.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_testscriptworkwith.html

## Debug a business rule
**Where:** Workflow > Business rules > open rule > **Debug** on the modeling bar.
Same flow as process debugging: initialization values (Document/Folder **New** or **Existing**), **Start**, breakpoints, Go, **Restart next** / **Restart here**, job history, **Close**. Runs as an asynchronous job.
**Gotchas:** Unsupported variable types in rule debug: Complex, Dynamic complex, Checklist, Data backbone, JSON expression, System, XML, XML expression. Flow rule nodes show horizontally, decision tree vertically (no orientation option for trees). SignDoc and TCM need breakpoints to execute. Removing/restarting a breakpoint skips the first breakpoint.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brdebug.html

## Test a business rule (quick execute)
Runs a saved or released rule with given inputs and shows outputs.
**Where:** Modeling bar **File** tab > **Execute test** (the modeling bar page calls the command **Test**); fill the **Inputs** group; **Execute test**; check the **Outputs** group.
Example: purchase 12,000 with 10% discount should output discount 1200 and payable 10,800.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brtest.html

## Ch. 15 Testing
Create a test plan and save test scripts against processes, cases, case fragments, business rules and custom services; run them on demand or before deploying to a live environment. A test suite executes the test plan for one or more artifacts. (Deployment schedules in part 2 also refer to test plans.)
**Gotchas:** this chapter is one paragraph; how scripts are recorded or what they assert is Not stated in the docs here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
