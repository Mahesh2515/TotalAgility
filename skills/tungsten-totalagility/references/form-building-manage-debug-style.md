# Form building: Manage debug style

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Form variables
- Data models on forms (local data models)
- Form debugging
- Debug an activity within a form
- Debug a form: worked example
- Work with forms (search, open, copy, delete, unlock)
- Form versions
- Regenerate a form
- Style forms: style sheets, themes, classes and inline styles
- Customize Capture forms
- View form associations (and tie a form to an activity)
- Accessibility check
- Ch. 4 Model the user interface: Form variables, Deploy forms, Form debugging, Associate a form with an activity

## Form variables
Form-level data holders used in actions like fields and global variables, avoiding hidden fields.
Types: Array, Boolean, Byte, Date, Decimal, Numeric, Data object, String.
**Where:** form modeling bar > **Form variables** > **New** (**New form variable** dialog), or from an action's field pop-up > **Form variable** tab.
| Setting | Notes |
|---|---|
| **Name** | unique; if same as a control name, the control wins |
| **Type** | default String |
| **Value** | static default; Array defines columns; empty = set at runtime |
| **Add and close** / **Add another** | one at a time / keep dialog open |
- Data object variable: **Type** **Data object**, **Value** = global or local data model or a model field; ID defaults to the name (changeable). Holds a JSON string; use whole or drill into fields. Cannot be deleted while in use. Debugger shows it as editable text.
- Date variable: calendar picker, or **fx** with `@Today` macro, e.g. `@Today+5`, evaluated on form load.
- Modify: only the value can change (not name or type) in **Edit form variable** > **Update**. Delete from the context menu.
**Gotchas:** Array form variables are not supported by JavaScript get/update functions, Same page targets, or debugger editing; not mappable to simple .NET class members.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formvariables.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_createanewformvariable.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formvariablesnew.html

## Data models on forms (local data models)
A data model can be local to one form (for one-off integrations) and later promoted to a global model. Feeds Data object form variables.
**Where:** open form > form modeling bar > **Data model** > **New** (**Add Data model**): **Name**, **Description**, add fields.
| Field setting | Notes |
|---|---|
| default field | `FIELD1` of type Text |
| **Name**, **Display name** | unique name; runtime label |
| **Type** | Text, Boolean, Date, Number, Object, List (child Column fields under Object and List) |
| **Default value** | only Boolean, Date, Number |
From JSON: **Load from external source** > **Type** **JSON expression** (default); browse/drag a file or paste into **File content**; optional **Populate defaults from sample JSON** (cleared). Field names and types are inferred; ambiguous types become string; nested objects and arrays supported.
**Gotchas:** Field names only allow the `_` special character. Unparseable JSON errors. Loading a different JSON over an existing tree overwrites it after confirmation, irreversibly. Saved as part of the form configuration.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formdatamodel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formdmlocal.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formdmlocaljson.html

## Form debugging
Run a form in debug mode: breakpoints, view/edit variables and controls, step through actions, expand server-side actions for inputs/outputs (client-side actions cannot be expanded).
**Where:** **User interface** > **Forms** > form context menu **Debug** (or **Debug** on the form Action bar); opens a new browser window with a **Form initialization** pop-up of initialization variables (dropdowns show only the selected value).
- **Pause before executing form loaded event actions** to break on load.
- **Breakpoints** dialog: tree of form/controls > events > actions. Not allowed on Before render / After render events or on Begin/Else/End condition actions; only Form Load actions are debuggable at form level.
- **Actions to skip**: marked "skipped" in the stack trace. With the pause-on-load option on first debug, the first action cannot be skipped; restart debugging.
- Panels: **Form**, **Variable values** (incl. hidden controls), **Stacktrace**, **Breakpoints**.
- Controls: **Continue** (next breakpoint), **Step over**, **Skip**, **Clear**.
- Refresh the page to hit form-load breakpoints; interact with the form for control events.
- Stack trace shows Begin/Else conditions and their true/false outcome (nested supported).
- At a breakpoint: edit form variables (**Form variables** tab > **Edit**), global variables and controls; not array form variables or advanced controls. Tables expand to all rows/columns.
- Redirect does not navigate in debug; it reports where it would go. RESTful service info shows request URL, headers, body and response body. Generative AI shows input and response; an invalid response target means no response and no Outputs data.
- Capture forms debuggable: Scan create new job, Scan, Document review, Validation, Verification. Not Document and Folder forms.
- **Request Automation Rule** button on activity forms: pop-up with process/case, activity and **Details**; adds a process note `Automation Request: description for NodeID x, EPC y`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formdebug.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formdebug.html

## Debug an activity within a form
Open an Activity form in debug mode > **Select activity to debug** lists live manual activities (name, due date, process, case reference, job ID, node ID, EPC; max 50) > **Start debugging** populates the global variables. Or type initialization data manually.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formdebugactivity.html

## Debug a form: worked example
"Book conference" form: Loaded event DB query `GetConferences` fills a table; table RowSelected/RowDeselected Same page `SelectConference` fills Date and Location; Book Now Clicked .NET action `SaveConference`. Breakpoints on all three; refresh to hit Loaded; DB query output is an array (view in the controls tab); SelectConference is client-side so not expandable; SaveConference is server-side and expandable.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formdebugexample.html

## Work with forms (search, open, copy, delete, unlock)
**Where:** **User interface** > **Forms**.
- Search: **Type** filter (e.g. Create new job) defaults to the user's working category; **Category** filter; **Search** by name.
- Open: opens in a new tab. If the requested language is not installed, the next browser language installed on the server is used, else the server default.
- Copy: context menu **Copy** gives "Copy 1 of <form name>"; Capture forms can be copied.
- Delete: deletes the form and all versions.
- Unlock: released forms are locked; **Unlock** allows edits; opening an unlocked form asks whether to lock it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formmanage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formsearch.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formopen.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formcopy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formdelete.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formunlock.html

## Form versions
**Where:** **User interface** > **Forms** > context menu **Versions**.
- View a version read-only; list shows status (Saved/Released), modifier, date, comments.
- **Revert** (form must be closed; only to a version that is not the latest) creates a new version from an older one; then release.
- **Delete** a version deletes it and all earlier versions (delete 3 removes 1 and 2).
**Gotchas:** The revert steps mention "process" and "process map", apparently copied from process versioning.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formversion.html

## Regenerate a form
Re-generates a form after process map or capture configuration changes.
**Where:** **User interface** > **Forms** > context menu **Regenerate**; prompt: **Yes** = new form (name + "New", user's working category; original untouched; manual control additions not included; updates the Take Activity form if the activity has an associated file), **No** = overwrite as a new version (keeps existing controls, merges process map changes; may affect running jobs on that version).
Picks up: changed initialization variables, activity input/output variables, extraction group/folder/classification group field changes. Removed fields disappear.
**Gotchas:** After regeneration or import from an older version, table **Title** is empty; set it for accessibility. Regenerating Capture forms re-adds removed fields. See "Form regeneration" in the Best Practices Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formregenerate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscapture.html

## Style forms: style sheets, themes, classes and inline styles
- Upload CSS: **User interface** > **Style sheets** > **New** > **Browse** for **Style sheets**, optional **Overwrite existing files**, description, **Save**.
- Theme: **User interface** > **Themes** > **New**. Default theme is the TotalAgility Workspace theme; built-in Sencha ExtJS themes can be chosen for Desktop and touch forms (Workspace works best with default; others may need configuration). **Override font/background** sets Background and Font; **Stylesheet** picks the CSS.
- Default control styles: theme **CSS** tab > **Control** (e.g. Button) > **Standard** = a class from the selected style sheet (example class `.BlueButtonStyle`).
- Per-control override: control **Design** tab > **Style** = **Class** (assign e.g. `.RedButtonStyle`) or **Inline** (text styles for that control only).
- Complex controls (e.g. Table) have their own section in the Themes Designer mapping classes to control parts (example classes `.LargeTableRow`, `.WhiteTableHeader`).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_styleforms.html

## Customize Capture forms
Generated Capture forms (Scan, Validation, Verification, Document review) show activity input/output variables as controls; add, move, remove controls.
- Re-associate: form modeling bar **File** > **Associations** > **Update associated file** > choose **Process** > **Update**.
- At runtime the latest released form version loads; variables appear on the composite Capture control's **Activity** tab.
**Gotchas:** Avoid the Web capture control on Capture forms (imported images display outside the control); if used, hide scanning buttons such as File upload. Uncommitted documents expire with a warning; cancel and retry.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_customizecaptureform.html

## View form associations (and tie a form to an activity)
Impact analysis of what a form, action or control uses.
**Where:** open form > form modeling bar **File** > **Associations**; **View associations by type**: Forms (default, links), Queries (with control), Global variables (with action or form), Processes, Integrations (incl. custom service groups), Data models.
- Activity / Multiview activity forms: read-only **Existing** group (**Process**, **Version**, **Activity**, **Node ID**) and **Update associated file** (**Process**, **Activity**, **Update**, **Save**) to re-link the form to another activity. From the process side: activity properties > Configuration > Associated file path.
- Action: **Actions** > select action > **Associations** tab lists controls calling it and controls/variables it uses.
- Control: properties panel **Associations** tab.
**Gotchas:** Renamed redirect targets need a form refresh to show; items locked by others open read-only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formassociations.html

## Accessibility check
**Where:** open form > **File** > **Accessibility check**; generates an issue report.
Checks: non-zero tab order; image alt text; heading hierarchy (at least one heading required); color contrast (4.5:1 normal, 3:1 large; hardcoded colors only, theme colors not checked); page title (warning if equal to the form name); input labels; no required fields marked; icon-only buttons; non-descriptive link text.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formaccessibilitycheck.html

## Ch. 4 Model the user interface: Form variables, Deploy forms, Form debugging, Associate a form with an activity
**Form variables** hold form-level data for use in actions etc., removing the need for hidden fields. Types: Array, Boolean, Byte, Date, Decimal, Numeric, Data object, String.
**Deploy forms**: saving creates a minor version; releasing makes the form ready for production and viewable at runtime as a major version. Runtime URL (plain text, brackets as printed): http://[servername]/TotalAgility/Forms/<formname>.form ; with a site: http://[servername]/TotalAgility/Forms/<sitename>/<formname>.form
**Form debugging** (debug mode): Automation Request, set breakpoints, view and edit variable values, step through actions or run to next breakpoint, expand server-side actions to see inputs and output. Client-side actions cannot be expanded.
**Associate a form with an activity**: via the **Associated file path** property on the activity; filled automatically when a Take activity form is generated, or manually. If blank, users go to the generic Take activity form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
