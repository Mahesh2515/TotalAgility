# Form actions and events: Actions e to z

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Delete row action
- Display rule action
- File upload action
- Fuzzy search action
- Generative AI action
- Hide action menu action
- JavaScript action
- Redirect action
- Refresh capture action
- Refresh page rendition action
- Reset form variables action
- RESTful service action
- RPA action
- Same page action
- Set device action
- Set focus action
- Set language from job action
- Show action menu action
- Show message action
- Show navigation action
- Update control action
- Enumerations for query controls (Chart, Job list, Work queue, Workload)
- Update control properties action
- Update row action
- Web capture action
- Web service action
- Form batch actions (server vs client actions, performance)
- Configure multilingual actions
- Work with an action (modify, copy, delete)

## Delete row action
Deletes the selected row of a form table (for example on **Cancel Leave**).
**Where:** **Type** = **Delete row** (default `DeleteRow1`); choose **Selected table**. No Multilingual step.
**Gotchas:** With the table's **Multi-select** enabled you can delete selected rows or all rows.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiondeleterow.html

## Display rule action
Changes display states of controls at runtime from conditions on field values (for example show an extra job-title field only when **Other** is chosen).
**Where:** **Type** = **Display rule** (default `DisplayRule1`); right-click in the rule editor, **Validate**; then **True outcome** and **False outcome** lists (Name = control, Display = state).
| Element | Allowed |
|---|---|
| Field in a condition | form field, form variable, global variable; controls Label, Textbox, Dropdown, Radio button list, Checkbox, Calendar |
| Not usable in a condition | Button, Toolbar, Table, Image button, Hyperlink, Tab, Horizontal rule |
| Operators | `<`, `>`, `=`, `< >`; combine with AND / OR |
| Value | static or dynamic (field, form variable, global variable) |
| Display states | Read-only, Enabled, Disabled, Hidden, Mandatory, Optional, Visible (cells also **Collapse**) |
- Table columns can be used in outcomes; one state can be applied to many fields.
- Rules can be copied/pasted between display rules.
- Execution order = order of the rules in the event; the last one wins (rule 2 setting Field2 Optional overrides rule 1 Mandatory).
**Gotchas:** Values must match field data type; a rule may have no condition but needs at least one display state; at least one outcome with all fields complete, else warnings. Fields can also be hidden through Document/Activity variants.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiondisplayrule.html

## File upload action
Uploads files chosen in File Upload controls to their configured location.
**Where:** **Type** = **File upload** (default `FileUpload1`); **Add** for **Fields**, pick File upload controls, **Done**.
**Gotchas:** Only on forms that already contain a File Upload control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionfileupload.html

## Fuzzy search action
Non-exact lookup against a fuzzy database (a single table/view exported from a relational DB, indexed for fuzzy matching) from a document validation form; the chosen record fills mapped form fields.
**Where:** **Type** = **Fuzzy search** (default `FuzzySearch1`). Document validation forms only.
| Setting | Default / notes |
|---|---|
| **Data source** | listed only if the DB is configured in Search and Matching Server and Transformation Designer |
| **Number of records to return** | 10 |
| **Relative screen position X** / **Y** | 50% / 50% (0/0 top left, 100/100 bottom right) |
| **Search default text** | global/form variable, form control or custom value |
| Mapping table | per column: **Value** (form field to fill) and **Filter** (form field or custom value) |
| **Width mode** | **Fixed** (default) or **Percentage** |
| **Dialog width** / **Dialog height** | 75% (667 px fixed) / 450 px |
| **Show confidence** | cleared; shows match % column |
| **Results columns** | per column **Display**, **Display name**, **Width** (20%, 100 px fixed), order |
**Gotchas:**
- A remote fuzzy database in Tungsten Search and Matching Server or Transformation Designer is mandatory.
- Actions after the Fuzzy search do not wait for the user to finish the search.
- After a record is picked, the **Field Confirmed** event fires for only one mapped field: the first mapped document field in the fuzzy results' internal column order (hidden columns count), not form order or mapping order. Only that field's Field Confirmed actions run.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionfuzzysearch.html

## Generative AI action
Sends a prompt (optionally with an image or document text) to a configured Generative AI provider at runtime and stores the response.
**Where:** **Type** = **Generative AI** (default `Generative AI1`).
| Setting | Notes |
|---|---|
| **Provider** | providers from **Integration** > **Generative AI** (e.g. OpenAI, AI Agent, Custom LLM, Azure OpenAI); or inline / control / variable. AI Agent shows standard and added input/output variables; the standard output variable fills the chat control response |
| Model (Tungsten provider) | labelled **Model**, list set to **Default** = model in **System** > **System settings** > **System** > **Tungsten AI** > **Model**; or specific model; or inline/String variable/server variable |
| Model (OpenAI Compatible) | **Override model**, free text (or a String-compatible process or server variable); empty = integration's model |
| Model (Azure OpenAI, Custom LLM, AI Agent) | not available (Azure: model is in the URL) |
| **Input** | short prompt from simple types, or the editor for long prompts (Markdown, plain text, variables shown in double curly brackets, e.g. `{{Hello}}`) |
| **Source** | **None** (default), **Image** (**Document** = Web capture control or String variable; **Mime type** GIF, JPEG, PNG; default PNG), **Text** (layout text of TIFF, JPEG, PNG, PDF; uses standard model) |
| **Use seed** / **Seed** | cleared; 0 default, max 32,767; improves consistency, not guaranteed |
| **Response** | form/global variable or control; simple types, data objects, lists within a data object; output is converted to the mapped type (String vs Date) |
**Gotchas:**
- Provider names are user-chosen; check the provider's **Type** in Integration > Generative AI.
- Inline provider requires inline model too; variables resolve at runtime.
- The model set here overrides the vision model when an image is sent, the standard model otherwise.
- Removed/invalid model names are not validated at design time; the error appears at runtime.
- Upgrade/import: Tungsten-provider components get Model = **Default**; others keep the integration's model; old **Inline image** source becomes **Image**.
- Not all models (including Custom LLM) support images.
- An audit entry records the provider and actual model used. The Web capture document need not be saved for the Document ID to be populated.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiongenerativeAI.html

## Hide action menu action
Closes/hides a chosen action menu on a touch-enhanced Phone or Tablet form on a touch device.
**Where:** **Type** = **Hide action menu** (default `HideActionMenuAction1`); pick the **Action menu**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionhideactionmenu.html

## JavaScript action
Runs client-side script with DOM access on the same page when a control triggers it.
**Where:** **Type** = **JavaScript** (default `JavaScriptAction1`); code in the **Script** box.
Predefined functions (always prefixed `Forms.SDK.`), usable on Desktop, Mobile, Tablet and all capture forms; supports the same controls/properties as the Same page action:
| Function | Example |
|---|---|
| `GetGlobalVariableValue(variableName)` | `Forms.SDK.GetGlobalVariableValue('CompanyCode');` |
| `UpdateGlobalVariableValue(variableName, value)` | `Forms.SDK.UpdateGlobalVariableValue('CompanyCode', 'comp123');` |
| `GetFormVariableValue(variableName)` | `Forms.SDK.GetFormVariableValue('CustomerName');` |
| `UpdateFormVariableValue(variableName, value)` | `Forms.SDK.UpdateFormVariableValue('CustomerName', 'TestName');` |
| `GetControlValue(controlName)` | `Forms.SDK.GetControlValue('textbox1.Label');` (control.property) |
| `UpdateControlValue(controlName, value)` | `Forms.SDK.UpdateControlValue('textbox1.Label', 'test');` |
**Gotchas:** Array form variables cannot be read/updated. Invalid variable/control names raise an error message. Form elements cannot be accessed from the form Onload event. A Logon form created with federated security gets a default non-editable JavaScript action.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionjavascript.html

## Redirect action
Sends the user to a form, URL, mail client, the previous page or a dynamic target, optionally passing data via initialization variables.
**Where:** **Type** = **Redirect** (default `Redirect1`).
| **Redirect to** | Settings |
|---|---|
| **Form** | **Target** form; map initialization variables (global variables or static). Phone/tablet versions must share control names and initialization variables with the desktop form |
| **URL** | **Target** URL; custom initialization variables (**Variable name**, **Value**). `mailto:` URLs open email; variables named subject, body, cc, bcc set defaults |
| **Origin** | back to the launching page (no origin = stay). **Use breadcrumb trail** (cleared by default; selected by default for subjob-properties and case-fragment drill-down forms): cleared = A→B→C, back from C goes to B, back from B goes to C; selected = walks back to A |
| **Dynamic** | **Target** = form variable, global variable or form field; adds `http://` prefix if needed |
| **Display in** | Effect |
|---|---|
| **Same window** | same window |
| **Popup window** | pop-up; **Type** **Modal** (default) or **Modeless**, **Width**/**Height** 800x500, **Control to return data and close**, initialization variables |
| **New window** | new window |
| **Current view** | in current view with a toolbar **Back** button |
**Gotchas:**
- Display options are not offered for Origin on non-touch/desktop forms; touch Phone/Tablet forms only offer Same window and Current view.
- Current view requires same site, header, footer and navigation.
- Dropdown **Selection changed** is not supported on touch forms redirected to same window/current view.
- **Ignore redirect confirmation**: leaves without prompt, activity not cancelled (Capture cache not cleared). Cleared: activity is cancelled for Ordinary and Capture forms and Capture documents removed from cache (only if the prompt shows and the user leaves). Must be selected for any redirect after completing, saving or cancelling an activity, else error.
- Pop-up data return works for a single pop-up only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionredirect.html

## Refresh capture action
Refreshes document field properties in a Capture form UI after they were changed on the server via SDK API.
**Where:** **Type** = **Refresh capture form** (default `RefreshCaptureFormAction1`).
| Option | Use |
|---|---|
| **Full batch refresh** | refresh whole batch structure after context-aware SDK structural changes (delete, split, merge documents) |
| **Treat refreshed fields as complete** | SDK-set field values treated as final: not re-sent for validation on confirm, custom error text not reverted |
**Gotchas:** Without Full batch refresh only fields refresh (hierarchy changes ignored). Do not combine with **Set focus**: refresh resets UI state and focus.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionrefreshcapture.html

## Refresh page rendition action
Refreshes page renditions of the selected document and enables/disables rendition buttons. Applies to Take activity, Document and Folder forms.
**Where:** **Type** = **Refresh page rendition** (default `RefreshPageRenditionAction1`); no settings.
**Gotchas:** If the displayed rendition is deleted, the source image shows.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionrefreshpagerendition.html

## Reset form variables action
Returns one or more form variables to their default values (for example after a calculation rule wrote to them).
**Where:** **Type** = **Reset form variables** (default `ResetFormvariables1`); **Add** for **Form variables**, **Done**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionresetformvariables.html

## RESTful service action
Calls an external REST service (Open API or non-Open API web service reference) from a form.
**Where:** **Type** = **RESTful service** (default `RESTfulService1`); choose **Web service**.
- Non-Open API reference: preconfigured **Base URL** and **Custom header** shown; URL parameters built in a rule editor (String variables, form fields, static).
- Open API reference: **Configure** > **Configure RESTful service action**; pick **Class** and **Method**, map parameters.
| Verb | Purpose |
|---|---|
| GET | retrieve |
| POST | insert (request body from rule editor) |
| PUT | update (as POST) |
| DELETE | delete (as GET) |
| PATCH | update specific fields (as POST) |
| Setting | Notes |
|---|---|
| **Type** | XML (default) or JSON response |
| **Custom header** | edit default values (dynamic or static) |
| **Response** | per inclusive **HTTP Status Code From**/**To** range: **Response type** **Variable** (default; whole output to variable/control; JSON can fill a data object variable) or **Expression** (xPath for XML, JSONPath for JSON, per path to a variable) |
| **Response header** | **Header Name** to variable |
| Status code | map to a variable/control; action completes even on error so users can handle it |
| **Stop on error** | cleared by default (job completes despite errors); selected suspends the job |
**Gotchas:** Only simple types; not for complex data structures. If **Allow all** is off, only whitelisted web service references work. Debugger shows data object variables as JSON strings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionrestfulservice.html

## RPA action
Runs an RPA robot from a form.
**Where:** **Type** = **RPA** (default `RPA1`) > **Configure** > **Configure RPA action**: **Server**, **Project** (library of robots and files), **Robot**; map input params (dynamic or inline) and return params (dynamic).
**Gotchas:** Export/import includes the action and the RPA server reference. On import, an RPA server with the same name is used; if none exists, the server shows as "Unknown" and execution fails.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionRPA.html

## Same page action
Client-side assignment: sets a target (control, control property, form variable, global variable) from a source field, variable, static value or an expression, for defaults and simple logic.
**Where:** **Type** = **Same page** (default `SamePage1`); add rows of **Target** + **Source/Value**; **fx** opens the rule editor for an expression (constants, controls, control properties, form/global variables, Math, Text, Date and Formatting functions), then **Validate**.
**Gotchas:**
- Array variables cannot be targets. Table control itself cannot be mapped; its columns' properties can.
- Button and its Text property can be targets (dynamic button text).
- File upload control and read-only properties such as FileLocation, FileSize cannot be targets.
- A Generative AI chat control can be mapped (Prompt and Conversation).
- Invalid expressions are not added. Long expressions show as *Expression* in the list.
- Controls/variables used in an expression appear in form associations and cannot be deleted.
- Multilingual: same expression config per language, but the source can differ per language.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionsamepage.html

## Set device action
Overrides the device form factor so a desktop form shows on a phone or vice versa.
**Where:** **Type** = **Set device** (default `SetDevice1`); **Device type** (variable, control or static).
| **Persistence period** | Effect |
|---|---|
| **This session only** (default) | reverts when the browser is closed and reopened |
| **Configurable period** | days, hours, minutes (default 0,0,0); reverts after expiry |
The chosen factor stays until the action is called again or the period ends.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionsetdevice.html

## Set focus action
Moves focus to one specific control (for example to Monthly Income after a DB query saves personal details).
**Where:** **Type** = **Set focus** (default `SetFocus1`); pick one **Control**.
Allowed controls: Text box, Dropdown, Calendar, Radio button, Check box, Table, Button.
**Gotchas:** Only one field. Not supported together with Refresh capture.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionsetfocus.html

## Set language from job action
Sets the form language on page load from the job's **Job Language** property.
**Where:** **Type** = **Set language from job** (default `SetLanguageFromJob1`); **Job ID** from a control or form/global variable (new value overwrites existing).
**Gotchas:** Form must already be translated (Translator interface) and resource files for the language must be on the site. Server-side action. No Multilingual option; listed as not supporting multilingual.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionsetlanguagefromjob.html

## Show action menu action
Opens a chosen action menu on a touch-enhanced Phone or Tablet form; the menu docks at the bottom of the window, and choosing an option runs its actions and closes the menu.
**Where:** **Type** = **Show action menu** (default `ShowActionMenuAction1`); pick **Action menu**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionshowactionmenu.html

## Show message action
Alert, prompt, confirmation or toast message with follow-up actions.
**Where:** **Type** = **Show message** (default `ShowMessage1`); **Message type**.
| Message type | Settings |
|---|---|
| **Alert** (default) | **Title**, **Message text** (dynamic or static), **Actions on OK** |
| **Prompt** | **Title**, **Prompt** text, **Multiline text field** (cleared = single line), **Default value**, **Input value** (control/variable receiving the input), **Actions on OK**, **Actions on CANCEL** |
| **Confirmation** | **Title**, **Confirmation message**, **Actions on YES**, **Actions on NO** |
| **Toast** | **Title**, **Toast text**, **Show progress indicator** (shrinking blue bar), up to two buttons via **Display action button** with **Action text** and **Actions** |
**Gotchas:** A Show message cannot contain another Show message. A Composite without a Show message may be nested; adding a Show message to that Composite later causes unexpected behaviour.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionshowmessage.html

## Show navigation action
Opens site navigation or a custom menu on a touch-enhanced Phone or Tablet form.
**Where:** **Type** = **Show navigation** (default `ShowNavigationAction1`).
| Setting | Options |
|---|---|
| **Navigation** | **Default** (**Site horizontal** by default; or **Site vertical**) or **Other** (custom navigation) |
| **Direction** | **Left** (default), **Top**, **Right**, **Bottom** |
**Gotchas:** Only top-level menu items show; nested child items are ignored.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionshownavigation.html

## Update control action
Reloads and refreshes the results of a Job list, Work queue or Workload control, applying dynamic query and filter properties set earlier (for example by a Same page action).
**Where:** **Type** = **Update control** (default `UpdateControl1`); **Control** = Job list, Work queue or Workload only.
Drill-down properties on those controls: `DynamicQueryId`, `DynamicFilterField`, `DynamicFilterValue`, `DynamicQueryName`, `DynamicQueryType`, and read-only `CurrentQueryID`, `CurrentQueryName`, `CurrentQueryType`.
- Query ID beats QueryName/QueryType; no query type = control's own type.
- Several dynamic filters can be set; they apply together only when UpdateControl is called. Example: activity name and priority 3 = DynamicFilterField 5 / DynamicFilterValue 'ActivityName', then 7 / 3.
- Current* properties fill when the user picks another query with **Allow query edit** cleared.
**Gotchas:** Not available on touch-enabled Phone/Tablet forms. Filter field value must match the field in the Query editor; invalid combinations error. To show a different query change the query ID. Queries not shared with the resource are not listed in the **Queries** panel.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionupdatecontrol.html

## Enumerations for query controls (Chart, Job list, Work queue, Workload)
Numeric codes used for Group by, `DynamicQueryType`, `DynamicFieldType` and filter values.
Chart Group by, Job query: 1 Job status, 2 Job creation time, 3 Job creator, 4 Job completion time, 6 Job process Id, 7 Job process version, 8 Job priority, 9 Job state, 10 Job SLA, 11 Case reference, 12 Job owner, 13 Job type, 15 Job work type, 21 Job suspend reason, 23 Job due date.
Chart Group by, Workqueue/System query: 1 Activity status, 2 Activity assigned to, 3 Activity process name, 5 Activity name, 6 Activity due date, 7 Activity priority, 8 Activity SLA, 9 Job SLA, 10 Job state, 11 Case reference, 12 Activity type, 14 Pending time, 16 Work type, 21 Completed date, 22 Job priority field, 23 Machine name and 24 Suspend reason (both not for Work queue queries).
DynamicQueryType (all controls): 0 `JobList`, 1 `WorkQueue`, 2 `All`, 3 `System`.
Job list DynamicFieldType: 0 `JobStatusField`, 1 `JobCreatorField`, 5 `JobIDField`, 6 `JobProcessNameField` (process ID), 7 `JobProcessVersionField` (needs process ID), 8 `JobPriorityField` (0-10), 9 `StateField`, 10 `SlaField`, 11 `CaseRefField`, 12 `JobOwnerField` (resource ID), 13 `Type`, 14 `Score`, 15 `WorkType` (ID), 16 `WorkTypeField` (only if work type set).
JobStatus: 0 `Active`, -1 `Live`, 1 `Completed`, -2 `LiveAndFinished`, 2 `Terminated`, 3 `Suspended`, 4 `PendingCompletion`, 5 `Locked`, 6 `ReadyForEvaluation`, 7 `OnHold`, 8 `AwaitingCompletion`, 9 `AwaitingCaseCompletion`, 10 `AwaitingCompletionTerminated`, 11 `AwaitingCaseCompletionTerminated`, 12 `EvaluationFailed`, 13 `Archiving`, 14 `Terminating`.
JobSLA and ActivitySLA: 0-4 = `SlaStatus1`-`SlaStatus5`. JobType: 0 Normal job, 1 Case Instance, 2 Associated job, 3 Subjob.
Work queue/Workload DynamicFieldType: 1 `ActivityStatusField`, 2 `ActivityAssignedToField`, 3 `ActivityProcessNameField`, 5 `ActivityNameField`, 7 `ActivityPriorityField` (1 highest, 10 lowest), 8 `ActivitySlaField`, 9 `JobSlaField`, 10 `JobStateField`, 11 `CaseReference`, 12 `ActivityType` (one or more), 13 `WorkType`, 14 `PendingTime`, 15 `DesignActivityType`, 16 `WorkTypeFields`, 23 `Workload`.
ActivityStatus: -1 `None`, 0 `Pending`, 1 `Active`, 2 `Offered`, 3 `Suspended`, 5 `ActiveActivityPendingCompletion`, 7 `OnHold`, 8 `AwaitingEvent`, 9 `AwaitingAllocation`, 10 `Saved`.
ActivityType: 0 `None`, 1 `ManualOrdinary`, 2 `ManualCom`, 4 `ManualScript`, 8 `ManualCreateNewJob`, 1024 `ManualDotNet`, 2048 `ManualWebService`, 262144 `ManualAdhoc`, 524288 `ManualMobile`, 131073 `ManualCSharp`, 131075 `ManualVBnet`, 131089 `ManualScanCapture`, 131090 `ManualValidationCapture`, 131091 `ManualVerificationCapture`, 131092 `ManualDocumentReviewCapture`, 1048576 `AlertTask`.
PendingTime: 0 all (no filter); 1/2 less/more than five minutes; 3/4 fifteen minutes; 5/6 thirty minutes; 7/8 sixty minutes; 9/10 one day; 11/12 one week; 13/14 one month.
DesignActivityType: 0 None, 1 Ordinary Activity, 2 Decision, 3 Embedded Process, 4 Library, 5 Start Point, 6 End Point, 7 Script, 8 COM, 9 Transactional, 10 DotNet, 11 Web Service, 12 XML, 13 CSharp, 14 VBNet, 15 Create New Job, 16 Create Sub Job, 17 Data Access, 18 Design, 19 Event, 20 Resource Info, 21 Job Owner, 22 Job Variable Info, 23 Sleep, 24 Synchronization, 25 Extraction Capture, 26 Separation Classification Capture, 27 Scan Capture, 28 Validation Capture, 29 Verification Capture, 30 Document Review Capture, 32 Loop (31 skipped deliberately), 33 Expression, 34-40 SharePoint (Create Site, Create Folder, Add Item, DeleteItem, UpLoader, Move Item, Get Document), 41 PDF Generation, 99 Custom, 101 Business Rule, 102 Email, 103 Customer Data, 104 RESTful Service, 105 Document Generation, 106 Dynamics CRM, 107 Ready For Review, 108 Image Processing, 109 Composite, 110 CMIS Get Document, 111 Content Manager Create Folder, 112 Content Manager Add Document, 113 CMIS Add Document, 114 CMIS Update Document, 115 Content Manager Get Document, 116 CMIS Create Folder, 117 CMIS Check In Document, 118 CMIS Cancel Checkout Document, 119 CMIS Find Document, 120 Exchange Server Get Attachments, 121 Capture Delete, 122 Capture Export, 125 RPA, 126 Transfer Activity, 131 Sign Documents, 132 TCM Compose, 133 TCM Distribute (each "... node").
**Gotchas:** The page heading says "DynamicFieldType" while the Update control page names the property `DynamicFilterField`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/r_actionenumerations.html

## Update control properties action
Sets properties of Tile, Chart, Work queue, Workload or Job list controls at runtime to change what they show.
**Where:** **Type** = **Update control properties** (default `UpdateControlProperties1`); **Control**; for Chart/Tile choose **Query type** (**Job query**, **Work queue query**, **System query**); add rows of **Property** + **Source/Value** (control, form/global variable, filter field, or inline).
Properties include `DynamicFilterField`, `DynamicFilterValue`, `DynamicQueryID`, `DynamicQueryName`, `DynamicQueryType`. Choosing DynamicFilterField adds a **Filter field** tab.
Dynamic work-type filtering: assign the work type in the work queue query; call this action on a Work queue control with work type field names in DynamicFilterField/DynamicFilterValue; on the control **Search** tab set **Initialize with** to **Query** and choose the query; release.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionupdatectrlproperties.html

## Update row action
Updates the selected table row with mapped values (for example on an Update button).
**Where:** **Type** = **Update row** (default `UpdateRow1`); **Selected table**; map target attributes (dynamic or static).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionupdaterow.html

## Web capture action
Runs Web Capture control toolbar functions from any button or event.
**Where:** **Type** = **Web capture** (default `WebCaptureAction1`); pick the **Web capture** control and one entry of **Actions**:
**Save**, **Import**, **Add page(s) from file**, **Select scanner**, **Scan**, **Add page(s) from scanner**, **Previous page**, **Next page**, **Delete page**, **Move page up**, **Move page down**, **Zoom out**, **Zoom in**, **Full size**, **Best fit**, **Fit to width**, **Draw highlight**, **Draw line**, **Draw freehand**, **Draw rectangle**, **Draw text**, **Undock** (viewer to a separate browser window, e.g. second monitor), **Draw mask**, **Permanent redaction**, **Add sticky note**.
**Gotchas:** Import, Add page(s), Select scanner, Scan and all Draw actions are interactive; do not combine them with other custom actions. Next/Previous page only scroll; they do not change the selected page index.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionwebcapture.html

## Web service action
Calls a method of a web service reference (SOAP/XML, or an Open API RESTful service).
**Where:** **Type** = **Web service** (default `WebService1`) > **Configure** > **Configure webservice action**: **Web service**, **Class**, **Method**, map parameters (dynamic or static). For an Open API RESTful service a **Configure** link for **Parameters** appears.
**Gotchas:** Add the web service reference first.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionwebservice.html

## Form batch actions (server vs client actions, performance)
Consecutive server-side actions on an event are batched into one HTTP request; a client-side action in between splits the batch.
- Server-side: Business rule, DB query, .NET method, RPA, RESTful service, Set language from job, Web service. All others are client-side.
- Example: DotNet×3, SamePage, WebService×2, SamePage = 2 requests; DotNet×3, WebService×2, SamePage×2 = 1 request.
- Group server actions together unless client actions must set values that the server actions need.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formbatchaction.html

## Configure multilingual actions
One action can behave differently per language (for example Redirect to a News form in the user's language). Language comes from the user's selection or the browser.
**Where:** New action > tick **Multilingual** > **Add** for **Supported languages** (**Add languages** dialog) > choose per language on **Configure action for** > **Save**.
**Gotchas:** Not supported for Close, End condition, Set language, Delete row.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formactionsmultilingual.html

## Work with an action (modify, copy, delete)
- Modify from **Actions** page (filter by capture, non-capture or individual) or from an event: properties panel **Events** tab > **Configure** > action context menu **Edit**. For a Tab control select the tab first.
- **Copy**: creates a copy prefixed CopyOf_ (e.g. `CopyOf_Clear1`) with all settings.
- **Delete** from the context menu with confirmation.
**Gotchas:** Capture actions cannot be modified, copied or deleted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionworkwith.html
