# Form actions and events: Actions a to d

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Form action types (catalogue)
- Creating any form action (common steps)
- .NET method action
- Add row action
- Alternative extraction search action
- Apply form variant action
- Apply validation action
- Business rule action
- Calculation rule action
- Capture Client action
- Change stack order action
- Clear action
- Clear selection action
- Close action
- Composite action
- Custom service action
- Condition actions (Begin, Else, End condition)
- Data object action
- Ch. 4 Model the user interface: Form events and actions, Form actions

## Form action types (catalogue)
All action types the docs list, with stated restrictions. Each has its own topic below.
| Action | Purpose / restriction |
|---|---|
| **.NET method** | Call an API / .NET assembly method (create job, etc.) |
| **Add row** | Add a table row |
| **Alternative extraction search** | Document validation forms only |
| **Apply form variant** | Apply latest version of a form variant |
| **Apply validation** | Validate controls on desktop, phone and tablet forms |
| **Begin condition** / **Else condition** / **End condition** | Conditional blocks of actions |
| **Business rule** | Run a predefined business rule |
| **Calculation rule** | Calculate a field value |
| **Capture Client** | Next invalid field/document/folder; scan profile; online learning. Capture forms only |
| **Change stack order** | Reorder images in a multi-image Image control |
| **Clear** | Clear form variables and fields (deletes data) |
| **Clear selection** | Clear selection in table/dropdown/radio list, keep data |
| **Close** | Close the form or pop-up |
| **Composite** | Group several actions for reuse |
| **Custom service** | Call a custom service |
| **Data object** | Get/set values in a data object variable |
| **DB query** | View, insert, update, delete records |
| **Delete row** | Delete a table row |
| **Display rule** | Invoke the form's display rules |
| **File upload** | Upload a file at runtime |
| **Fuzzy search** | Fuzzy database lookup; document validation forms only |
| **Generative AI** | Use Generative AI in a form |
| **Hide action menu** / **Show action menu** | Touch-enhanced Phone/Tablet forms |
| **JavaScript** | Access to the DOM |
| **Redirect** | Go to another form or pop-up |
| **Refresh capture** | Refresh Capture forms so jobs with invalid fields are not completed |
| **Refresh page rendition** | Refresh page renditions, enable/disable rendition buttons |
| **Reset form variables** | Reset form variable data |
| **RESTful service** | Call external REST APIs |
| **RPA** | Run an RPA robot from a form |
| **Same page** | Retrieve data on the same page |
| **Set device** | Switch form factor Desktop/Phone/Tablet |
| **Set focus** | Focus a control |
| **Set language from Job** | Set form language to the job's language on load |
| **Show message** | Alert, prompt or confirm |
| **Show navigation** | Site navigation or a menu on touch-enhanced Phone/Tablet forms |
| **Update control** | Re-apply property values, reload the control |
| **Update control properties** | Change control properties dynamically |
| **Update row** | Update a table row |
| **Web capture** | Save pages scanned/uploaded with a Web Capture control |
| **Web service** | Call a web service |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formactions.html

## Creating any form action (common steps)
Every action page uses the same skeleton.
**Where:** form designer > form modeling bar > **Actions** > **New** (opens the **New action** dialog box).
1. Choose the action on the **Type** list.
2. Replace the default **Name** (pattern type name plus 1, e.g. `AddRow1`, `DBQuery1`); the name cannot be changed later.
3. Optional **Description**.
4. Optional **Multilingual** (most action types) to configure a separate action per language.
5. Configure type-specific settings, then **Add** (some dialogs say **Save**).
6. Attach the action to a control event (Configure actions for form control events) or to a form event (Associate an action with a form).
Inputs are mapped with "dynamic" values (form control, form variable, global variable) or "static" (inline) values.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionaddrow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionclose.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formactions.html

## .NET method action
Calls a .NET assembly method (for example a TotalAgility API to create a job/case, or your own method such as a credit-score calculator) without writing form code. Supports multiple versions of methods.
**Where:** **New action** > **Type** = **.Net method** (default name `DotNetMethod1`) > **Configure** > **Configure .Net action** dialog.
| Setting | Notes |
|---|---|
| **Assembly file path** | **Local** or **Store**; Store also accepts a packaged assembly ZIP |
| **Load assembly using full name** | Selected by default for a signed GAC assembly; only available for a Local assembly |
| **Class** / **Method** | Pick class and method (methods accepting a class as input/output are supported) |
| Parameters | Map each to form control, form variable or global variable, dynamic or static. `Boolean?`-style type = nullable |
| DataSet | Return dataset can be mapped to a **Table** control: expand **Return Parameter**, name each dataset column (same as DB column name) and consume table column |
Data mapping:
- Simple types (String, Integer, Short, GUID) map to controls.
- Simple class members: Label, Textbox, Dropdown (selected value), Check box, Hyperlink, Calendar, Radio button, form variables (not form variable arrays). Map each member individually, never the class itself.
- Complex class members: Form Variable Array, Table, Dropdown; map sub-members individually.
**Gotchas:**
- Store ZIP must be named after its primary DLL (`MyLibrary.zip` must contain `MyLibrary.dll`), else upload is refused. ZIP size and file count are limited by **Package Zip Max Size (MB)** and **Package Max Files** on the Configuration Utility **Streaming** tab.
- A .NET Core assembly shows its version (e.g. Version .Net 6). Editing an action that uses a .NET Core assembly errors if .NET 8 or higher is not installed.
- DataSet as an input parameter type is not supported; only a DataSet return value to a Table.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiondotnetmethod.html

## Add row action
Adds a row to a form table (for example record leave details when **Request Leave** is clicked).
**Where:** **Type** = **Add row** (default `AddRow1`).
- **Selected table**: pick the table; its columns appear under **Target** in the **Attributes** table. Map each target with dynamic or static values.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionaddrow.html

## Alternative extraction search action
Lets a validation user pick the right value from a locator's field alternatives when extraction picked the wrong one (for example wrong invoice number). Several such actions per form are allowed, each with its own field set.
**Where:** **Type** = **Alternative extraction search** (default `AlternativeExtractionSearch1`). Only on a Validation form for a document.
| Setting | Default |
|---|---|
| **Number of records to return** | 1 |
| **Document fields** | tick the fields to search; all columns shown at runtime |
| **Display** tab > **Width mode** **Fixed** | **Dialog width** 667px, **Dialog height** 450 px |
| **Width mode** **Percentage** | **Dialog width** 75%, **Dialog height** 450 px |
| **Results columns** | per-column **Width**; reorder columns |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionalternativeextsearch.html

## Apply form variant action
Applies a form variant at runtime so the form's appearance changes by criteria; the latest version of the variant is used, with the state and label text defined in the variant.
**Where:** **Type** = **Apply form variant** (default `FormVariant1`). Set **Form variant name** (dynamic variable or static). Associate with the **Form load** event.
**Gotchas:** Not supported on Capture forms or Device create new job forms. Unknown variant name falls back to the base form. Do not apply a variant made for one form to another form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionformvariant.html

## Apply validation action
Validates all controls on desktop, phone and tablet forms from any UI element with events, and shows errors for invalid controls.
**Where:** **Type** = **Apply validation** (default `ApplyValidation1`). No settings.
**Gotchas:** Recommended as the last action on the event; actions placed after it still execute.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionapplyvalidation.html

## Business rule action
Runs a global business rule from a control (button, text box, check box, dropdown). Business rules are like conditional branches in a process map but defined globally and reusable across processes.
**Where:** **Type** = **Business rule** (default `BusinessRule1`). Choose **Business rule**; map **Rule input** (dynamic or static) and **Rule output** (dynamic only).
**Gotchas:** Only for forms where business rules exist (create the rule first). At runtime branching conditions are auto-generated from the rule's possible outcomes. Example: CreditCheck routes loans ≤ $15,000 / up to $35,000 / > $35,000 to different approvers.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionbusinessrule.html

## Calculation rule action
Computes the value of a form field, form variable or global variable (for example Total = (17/100)*Subtotal + Subtotal).
**Where:** **Type** = **Calculation rule** (default `CalculationRule1`). Pick **Output** (control, form variable or global variable); right-click in the rule editor to build the **Rule**; **Validate**.
**Gotchas:**
- Only text box and calendar controls can be calculated fields; only String, Numeric and Date data types.
- Numeric output can use Numeric controls (radio button, text box); String output can use dropdown, label, radio button, text box values.
- Calendar output: first operand must be a Date text box or calendar, second numeric (e.g. `Calendar1=DueDate - Days`).
- Rules can be copied and pasted into another calculation rule.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actioncalculationrule.html

## Capture Client action
Capture-form-only action with three sub-actions.
**Where:** **Type** = **Capture Client** (default `CaptureClient1`).
| Sub-action | Behaviour |
|---|---|
| **Auto navigate** | Go to next invalid field in current document, or next invalid document/folder; if all valid, the activity finishes |
| **Select scan profile** | Use multiple scan profiles in the same Scan activity (Scan create new job and Scan activity forms); **Profile name** from dynamic value, Scan/VRS profile or inline |
| **Mark for online learning** | **Document ID** (control, String variable or inline); **Mode**: **On** (default) marks, **Off** unmarks, **Toggle** flips |
**Gotchas:** The overview says scan forms only; the action page says Capture forms only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actioncaptureclient.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formactions.html

## Change stack order action
Reorders (and filters) images in an Image control that has multiple images.
**Where:** **Type** = **Change stack order** (default `ChangeStackOrder1`). Pick **Image** control; set **Stack order** dynamically (form variable/control) or static (e.g. 2, 4, 6).
**Gotchas:** No effect on a single-image Image control. Images not listed disappear: with 5 images and order 2,4,5, image 2 is at the bottom, 5 on top, 1 and 3 not shown. Higher stack order is in front.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionchangestackorder.html

## Clear action
Deletes data from controls and form variables at runtime.
**Where:** **Type** = **Clear** (default `Clear1`); **Add** under **Fields/Form variables**, pick items, **Done**.
Effects: dropdown loses its whole list; table loses all rows; check boxes become indeterminate; all other fields blank.
**Gotchas:** To keep the data and only drop the selection, use Clear selection.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionclear.html

## Clear selection action
Clears the selection (not the data) of dropdown lists, table fields and radio button lists.
**Where:** **Type** = **Clear selection** (default `ClearSelection1`); **Add** under **Fields**, **Done**.
Dropdown: selected value cleared, list stays selectable. Table: clears current field and row. Radio list: left blank.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionclearselection.html

## Close action
Closes the current form or pop-up at runtime.
**Where:** **Type** = **Close** (default `Close1`); no settings, no Multilingual option.
**Gotchas:** In Chrome it works only when the window was opened by script or TotalAgility, not when the user typed the URL.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionclose.html

## Composite action
Runs several actions as one reusable action, usable on multiple controls.
**Where:** **Type** = **Composite** (default `Composite1`); **Add** for **Actions** opens **Add form action**; pick actions, **Done**, order them.
- Enabled inner actions run in the set order. An action may appear more than once; a composite may contain another composite but not itself.
- From an event: in the **Event** dialog Ctrl+click consecutive actions > **Create composite action**; New action dialog opens with type Composite, name `Composite 1`. You can rename and redescribe it but not reorder its actions. Not available for Capture actions; only for consecutive selections.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actioncomposite.html

## Custom service action
Calls a custom service from a control.
**Where:** **Type** = **Custom service** (default `Customservice1`); choose **Custom service group** and **Custom service**; map **Service input** (dynamic/static) and **Service output** (dynamic).
**Gotchas:** A custom service in use cannot be deleted. No Multilingual step listed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actioncustomservice.html

## Condition actions (Begin, Else, End condition)
Make a block of actions conditional on an event firing.
- A block = **Begin condition** + regular action(s) + **End condition**, optionally an **Else condition** between them. Create in any order, then arrange: Begin > regular > (Else > regular) > End.
- Nesting is allowed; nested actions are indented; conditions can be expanded/collapsed (expanded by default).
- Only one Else per Begin/End pair; an Else can be reused inside another Begin/End.
- You cannot move or delete an action while its Begin condition is collapsed.
**Begin condition** (default `BeginCondition1`): right-click in the rule editor to build the condition from global variables, form variables, form controls and operators; **Validate**. **Add else condition** generates `BeginCondition1Else`; **Add end condition** is selected by default and generates `BeginCondition1End`. Duplicate condition gives a message. Conditions can be copied/pasted into another Begin condition.
**Else condition** (default `ElseCondition1`) and **End condition** (default `EndCondition1`): no settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_conditionactions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionbegincondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionelsecondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionendcondition.html

## Data object action
Gets or sets fields of a data object variable.
**Where:** **Type** = **Data Object** (default `DataObject1`); choose **Data object variable** and **Operation**.
| Operation | Mapping |
|---|---|
| **Get Fields** | **New Target**: **Source/Value** = data object field path (e.g. Customer.Address.Addressline1); **Target** = control, form or global variable |
| **Update Fields** | **Source/Value** = field to update; **Target** = control, form/global variable, inline value or expression supplying the new value |
**Gotchas:** For a list field only table controls are allowed, and table columns map to list columns. Add several mappings to get/update many fields in one action.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiondataobject.html

## Ch. 4 Model the user interface: Form events and actions, Form actions
A form and each control have a predefined list of events; you consume actions into an event. Several actions can run on one event, in sequence (example: Credit Check button runs a DB query, then a Web service, then a Redirect).
**Gotchas:**
- If an action fails, a message appears and no further actions are called.
- Guidance (box type lost): to reduce maintenance complexity and cost, make sure no event fires more than 10-20 actions.
- Use clear display names for actions; you cannot change the names once created.

Action types (verbatim names):

| Action | Purpose |
|---|---|
| .NET method | Call an API, for example create a new job |
| Add row / Delete row / Update row | Table row operations |
| Alternative extraction search | On a document validation form, alternative extraction search in a validation activity |
| Apply form variant | Apply latest version of the form variant (state and label text) |
| Apply validation | Validate controls on desktop, phone and tablet forms |
| Begin condition / Else condition / End condition | Conditional blocks; Else actions run if the Begin condition is not met |
| Business rule | Use a predefined business rule |
| Calculation rule | Calculate a field value |
| Capture Client | Go to next invalid field / document / folder; finishes the activity if all valid. Only for scan forms |
| Change stack order | Change stack order or move an element toward the bottom |
| Clear / Clear selection | Clear form variables and fields / clear selections of a table or dropdown |
| Close | Close the current form or pop-up |
| Composite | Multiple actions reusable on multiple controls |
| Custom service | Use in a control such as a button or text box |
| Data object | Get or set values in a data object variable |
| DB query | View, insert, update or delete database records |
| Display rule | Invoke the form's display rules |
| File upload | Upload a file at runtime |
| Fuzzy search | Match strings against a fuzzy database (one table or view exported from a relational database). Only on document validation forms |
| Generative AI | Use Generative AI within a form |
| Hide action menu / Show action menu / Show navigation | Touch-enhanced Phone or Tablet menus and navigation |
| JavaScript | Access to the DOM |
| Redirect | Go to another form or pop-up |
| Refresh capture | Refresh Capture forms (Scan, Verification, Validation, Document review) and Capture take activity forms to prevent completing jobs with invalid fields |
| Refresh page rendition | Refresh page renditions and enable/disable rendition buttons |
| Reset form variables | Reset one or more form variables |
| RESTful service | Integrate with external applications |
| RPA | Run the RPA Robot from a form |
| Same page | Retrieve data on the same page |
| Set device | Switch form factor Desktop / Phone / Tablet |
| Set focus | Focus a control |
| Set language from Job | Set the form language to the job's language at page load |
| Show message | Alert, prompt or confirm |
| Update control | Apply current property values, reload and refresh results |
| Update control properties | Dynamically change display or behaviour of a control |
| Web capture | Save pages scanned or uploaded with a Web Capture control |
| Web service | Call a web service |

**SaveChanges action**: auto-generated Capture action that persists field changes on a form so later actions can use them. You cannot add it; you can only assign it to the Capture events on a form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
