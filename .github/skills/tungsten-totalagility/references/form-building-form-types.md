# Form building: Form types

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Manually create forms
- Create a form (New form dialog)
- Generate a form using Generative AI (Copilot)
- Build (generate) forms: overview
- Create new job form (CNJ)
- Device create new job form (MFP / phone)
- Document form
- Folder form
- Logon form
- Multiview form
- Multiview activity form
- Scan create new job form
- Activity form
- Import Files button (Scan forms)
- Request Automation Rule button (Activity forms)
- Chapter 4: Model the user interface - Generate forms automatically

## Manually create forms
Manual forms give full control over layout and behaviour. Plan first: lay a table framework (rows, columns, cells), then sections and controls, logos and graphics; always give fields a label even if hidden (labels identify fields that fail validation). Best Practices Guide: "Solution building > Building forms > Design guidelines".
You can create Desktop, Phone or Tablet versions (phone/tablet optionally touch-enabled), switch between them (switching to a missing type creates a blank version), generate with Generative AI, and browse a hierarchical layout of cells and controls to navigate, find and move items.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formmanual.html

## Create a form (New form dialog)
**Where:** **User interface** > **Forms** > **New** > Create new form dialog.

| Property | Meaning / default |
|---|---|
| **Name** | must be valid (e.g. not "Open" or "Close") |
| **Category** | default **Default category** |
| **Form type** | primary form: **Desktop** (a desktop form is created by default), **Phone** or **Tablet** (touch enabled by default) |
| **Width mode** | default from system settings. **Fixed**: default 1300px or custom **Width**. **Percentage**: Width default 100%, **Design height** default 600px |
| **Horizontal menu** | global default or a custom existing navigation (Other); not available on touch forms |
| **Vertical menu** | global default or custom; the only option for tablet/phone |
| **Header form** | default header, custom (Other) or None |
| **Layout** tab | **Template**: One column (default), Two columns, Three columns, One column, cell layout A, One column, cell layout B, Two columns, cell layout A; or **Custom** rows and columns |

**Gotchas:** the form is NOT saved automatically after **OK**. Percentage mode: control labels keep fixed width; new column/cell fills remaining space up to 98% total; cannot add a column/cell if existing items exceed 98%. A **Redirect** action to a form shows the initial parameters of the same form type if it exists, else those of the primary form; navigation menus always show the primary form's initial parameters.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formnew.html

## Generate a form using Generative AI (Copilot)
**Where:** Advanced Studio Home > **Design a form** card (opens New form Design view in a new tab) > **Chat with Copilot** icon bottom right.
Input: the default predefined request, plain text (e.g. "Create a form for onboarding a new employee"), or an attachment: images JPEG, PNG, JPG, GIF, WebP; files .xml, .csv, .txt (file text is sent to the AI provider). Stop button cancels generation.
Output: a read-only form with name, basic controls (Text box, Multi-line text field, Check box, Radio button list) and Submit and Cancel buttons, a read-only Properties panel, then options **Accept form** (saves the form with a name, opens it locked in the designer, editable like any form; an audit log entry records AI generation) or **Clear & Start over** (discard and reset conversation). Follow-up prompts modify the form (e.g. "Add employee address after phone number").
**Gotchas:** image-based generation: docs say only `gpt-4-vision-preview` is supported currently; file-based generation does not support the vision model. Unsupported image type gives an error. Using Copilot on an unsaved form replaces it; once the form is saved or released the Chat with Copilot icon disappears.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formgenAInew.html

## Build (generate) forms: overview
Generated forms come with the controls and actions the solution needs. Types: Create new job, Scan create new job, Device create new job, Document, Folder, Logon, Activity, Multiview, Multiview activity. For a capture-enabled process with Scan, Validation, Verification or Document review activities, generating Activity or Multiview forms creates the matching Capture form with its control (e.g. Validation activity > Validation form with Validation control). Capture forms can also be built per document type or folder. Best Practices Guide: "Combine Capture with non-capture".
**Where:** **User interface** > **Forms** > **Generate** list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formbuild.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformcnj.html

## Create new job form (CNJ)
Generated job-start form for one or more process maps, named `<Form name>CNJ` (e.g. PersonalInfoCNJ).
**Where:** **User interface** > **Forms** > **Generate** > **Create new job form**, or process context menu **Generate CNJ form**.
Contents: a control per initialization variable and activity input/output variable (String = text box, Boolean = check box, Date = Calendar; Folder init variables = File upload controls); input variables read-only, outputs editable; Job/Case/Job in Case buttons by map type; Create button; Case Ref text box (case and case fragment maps only).
Variable handling: Checklist variable = CreateNewJob event mapped to the checklist control text property. Document init parameter = form variable holds the document ID; file upload **File selection mode** default "Single"; uploaded document named after the file; **Store in repository** selected by default; regenerating adds file upload controls for new document variables. Data object init variable = data model copy plus data object form variable, controls per field, a form-load action to fetch fields and generate controls, an action updating the data object on job creation.
Dialog steps: pick **Process**; **Form name** (default process name + CNJ); **Category** (default the process's); **Update process with associated form** (sets the process **Job creation form** property; reopen an open process to see it; packages include it when **Include items associated with forms** is set); **Generate and save** or **Generate and release**.
**Gotchas:** a form with a data object init variable cannot be regenerated ("You must delete and recreate the form"). Generating on a GitHub process that is not checked out (or checked out by another user) warns; OK generates without increasing the process version.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformcnj.html

## Device create new job form (MFP / phone)
Job-start form shown on a phone device or MFP, named `<ProcessName>_<Form type>` (e.g. LoanApproval_DeviceScan). Name is used in the Studio and Device management pages; title is shown on the device.
**Where:** **User interface** > **Forms** > **Generate** > **Device create new job form**, or process context menu **Generate device CNJ form**.
Process prerequisites before generating: use a Classification group; select **Initialize from scan**; use a document or folder type variable as initialization variable; set the first activity's **Precondition** to [scanned] >0 so the job waits for all images.
Editing: only Label controls can be added; controls can be moved, not added. **Offline enabled** and **Image** properties exist only on this form type. Labels present long text on Ricoh MFPs (ellipsis button opens full text); on other MFPs a label shows as a read-only field.

| Area | Supported | Not supported |
|---|---|---|
| Form properties | | Header, Navigation, Refresh interval, Width, Background, Initialization variables, Associations |
| Form variables (auto-updated) | `DocumentTypeId`, `FolderTypeId`, `ClassifcationGroupId`, `ProcessId` (String), `JobId` | |
| Controls | moving | adding new |
| Form events | **Loaded** (prefill fields), **Form validate** (final pass; all field validation actions attached by default), **Scan create new job** (only if every field's `IsValid` is true) | |
| Form actions | .NET method, DB query, RESTful service, Web service, Business rule | Global variables |
| Text box / dropdown properties | listed: ID, Value, Display value, IsValid, ErrorMessage, Tooltip, ErrorMessage, Multiline, Font style, Position, Width, Associations tab; the Supported / Not supported split of this list is not recoverable from the converted text (ErrorMessage appears twice, suggesting two cells were merged) | |
| Text box / dropdown events | Validate | |
| Extraction group / Folder fields | all fields | folder Table field |
| Auto-populated field properties | | Min value, Max value, Maximum length, Format |
| Document/folder field event | **Field validate** (on value change; validation action assigned by default) | |
| Initialization variable types | | Checklist, Complex, Dynamic complex, Entity, Nullable date, Nullable string, XML, XML expression |

**Gotchas:** not supported with synchronous processes. **Offline enabled** stops the device running field validation events. Case reference and process init variable controls have only a Field changed event and no IsValid/ErrorMessage, so they cannot block job submission. Same GitHub warning as CNJ. See "Handling MFP scans with or without image processing" for Device Scan/VRS profile behaviour (not in this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformdevicecnj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_addtlinfocnjform.html

## Document form
Customized Capture view of a document type: generate Scan, Validation, Verification and Document review forms for one or more document types at once; one form of each type per document type. Name `<DocumentName>_<FormType>` (e.g. PersonalInfo_Scan).
**Where:** **User interface** > **Forms** > **Generate** > **Document forms** > pick **Document type**, **Form types**, Form name and Category (defaults to the document type's) > **Generate and save** / **Generate and release**.
Editing: extraction-group fields become controls that appear at runtime on the "Document" tab (only fields with "Display field for verification" set). You may add/remove basic controls, move (not delete) Capture fields, change document type properties, add mini-viewers. **Enable table auto-height** and **Refresh interval** exist only on Document forms. Re-associate via form modeling bar **File** > **Associations** > Update associated document form > **Update**.
**Gotchas:** no preview (opens only in a Scan control); no Tablet/Phone copies. Document type locked by another user: forms not created; locked by you: warning, then document type properties are updated. Verification forms built before this version showed Check box/Combo box as text; after importing such a package regenerate and re-release. GitHub not-checked-out warnings apply when generating or regenerating; regenerating offers overwrite or new form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformdocument.html

## Folder form
Same as Document form but for a folder type: Scan, Validation, Verification, Document review forms; one of each per folder type; several folder types can be done at once; name `<FolderName>_<FormType>` (e.g. Employment_Scan); category defaults to the folder's (both editable).
**Where:** **User interface** > **Forms** > **Generate** > **Folder forms**, or **Capture** > **Folders** > folder context menu **Generate forms**.
Runtime: folder fields appear on the "Folder" tab; hidden if **Display field for verification** is clear on the folder type. Edit like Document forms; re-associate via **File** > **Associations** > Update associated folder form.
**Gotchas:** protected folders cannot get forms. No preview (Scan control only). GitHub not-checked-out warnings as for Document forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformfolder.html

## Logon form
Generated logon page so you do not need an external web page. Default name `LogonForm`.
**Where:** **User interface** > **Forms** > **Generate** > **Logon form** > **Type**, **Form name**, **Category** > Generate and save/release.

| Type | Behaviour |
|---|---|
| **Windows authentication** | logs the user on automatically and opens the Work queue form; calls `LogonWithPassword2`, which redirects per **System settings** > Passwords and logon > Logon > Logon state forms "Logged on" form and fills the `RedirectUrl` form variable (overwritten every time the API runs; use your own variable for a different redirect) |
| **Manual** | password login; **Use password**; **Forgot password?** link emails a reset URL (enter Username, then Email address, Submit) |
| **Federated security** | user picks an authentication provider; unknown users are added via User claim mappings or username/name/email; a **JavaScript** action is added that builds buttons/panels per configured federated provider at runtime |

Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformlogon.html

## Multiview form
Container form that shows other forms as pages switched by a navigation menu; page state is preserved when switching back.
**Where:** **User interface** > **Forms** > **Generate** > **Multiview form** > **Form name**, **Navigation**, Category > Generate and save/release.
After generation the navigation sits under **Vertical menu** in the Header and navigation menus group with **Use for multiview** selected; switch to horizontal by selecting that check box on the horizontal menu. An extra node shows the base page.
**Gotchas:** cannot release with Horizontal or Vertical menu set to None. Do not use the same form twice in the navigation (loaded only once). New menu items need cache clear or CTRL+F5. Multiple Web capture control instances not supported. Copilot (Dashboard insights, Generative AI, AI knowledge base) enabled on the parent keeps the chat window working across child forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformmultiview.html

## Multiview activity form
Activity forms for several activities displayed inside a navigation, so users can see other systems or data while working an activity. Name `<ProcessName>_<ActivityName>_<form type>`. Needs at least one navigation defined first; only one form per activity.
**Where:** **User interface** > **Forms** > **Generate** > **Multiview activity forms**, or process/case context menu **Generate multiview activity forms**.
Dialog options: **Process**; activity table (all selected by default, keep at least one); **Include embedded processes** (default selected); **Update processes with associated forms** (writes the Associated file property; default selected); **Include save button**; **Include complete and next button**; per-activity Form name/Category edit; **Navigation**; **Menu name**; **Menu position** **Top** (default) or **Bottom**.
Controls: init variables and activity inputs (read-only) / outputs (editable). Re-associate via **File** > **Associations** > Update associated file > Process and Activity > **Update**. Same menu rules as Multiview (no None).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformmultiviewactivity.html

## Scan create new job form
Generated form that creates a job and lets the user scan documents into it; process initialization variables become controls (shown at runtime on the **Process** tab of the Capture composite control). Name `<ProcessName>_<form type>` (e.g. LoanApproval_Scan).
**Where:** **User interface** > **Forms** > **Generate** > **Scan create new job form**, or process context menu **Generate scan CNJ form**.
Process prerequisites: capture-enabled with a classification group; name differs from the document type/folder used; not protected. **Update process with associated form** default selected (package inclusion via **Include items associated with forms**). A process map can be associated with only one form.
Runtime: latest released version of the form loads; the **Import Files** button is available (own topic).
Editing: properties as for the Capture Composite control, except these are not available: **Show InPlace Editor**, **Show complete and take next**, **Show complete**, **Show document confidence**, **Auto complete behaviour**, **Navigate to next error**, **Activity display text**, **Change document type**, **Activity variant**. Controls may be added to the initialization variables view inside the `ScanControl`. Drill-down and imprinter properties are available for action mapping (see drill-down topic).
Requires the Tungsten Web Capture Service (own topic).
**Gotchas:** GitHub not-checked-out warning; OK generates without increasing the process version.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformscancnj.html

## Activity form
Generates one form per activity (ordinary and Capture: Scan, Validation, Document review, Verification) of a process map; only one form per activity. Name `<Form name><Activity name>` (e.g. PersonalInfoGetDetails).
**Where:** **User interface** > **Forms** > **Generate** > **Activity forms** > Process > options > Generate and save / Generate and release. Regenerate via the form's context menu **Regenerate**.

| Option | Meaning |
|---|---|
| **Include embedded processes** | also generate for embedded process activities; a custom embedded page loads before actions run, so only selected default values are passed |
| **Update process with associated form** | writes the form name to the activity **Associated file** property |
| **Include save button** | runtime Save to work queue; not for Capture forms |
| **Include complete and next button** | complete and take next activity |
| **Include request automation rule button** | adds the **Request Automation Rule** button (own topic) |

Process initialization variables and the activity's input/output variables become controls. Variable mapping: String = text box, Boolean = check box, Date = Calendar; inputs read-only (and enabled), outputs editable. In the dialog all activities are selected by default (keep at least one); default form name is the activity name and default category the process's, both editable per activity. Output values are kept only on completing; cancel loses them.
- Data object input/output: data model copy + data object form variable, a control per field, form-load action, update action on job creation reused on activity completion; cannot be regenerated (delete and recreate).
- Folder input variable: form variable holds folder ID; runtime table of the folder's documents; selecting one shows it in a Web capture control via a **Same page** action. Only the first Folder input variable's documents show. Without a folder input there is no table/Web capture control; regenerating after adding one adds them.
- Document input variable: form variable holds document ID; one Web capture control per document variable (also for generic forms without an associated form).
- Document output variable as File upload: **File selection mode** "Single" default, **Store in repository** selected by default, document named after the uploaded file.
- Checklist variable (input/output/init): Activity and ActivityComplete events mapped to the checklist control text property; read-only as input, editable as output.
- Scan Activity form: has the **Import Files** button (own topic).
Re-associate via **File** > **Associations** > Update associated file > process and activity > **Update** > **Close**.
**Gotchas:** protected process cannot get forms (error). GitHub not-checked-out warning; OK generates without increasing the process version.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformactivity.html

## Import Files button (Scan forms)
Runtime toolbar button on Scan create new job and Scan Activity forms that imports files into the same batch without switching scanner.
Hotkey: Ctrl,Ctrl+O. With a scanner that is not File Import, "Ctrl, O" scans all files and "Ctrl,Ctrl+O" imports files.
**Gotchas:** shown only when the current scanner is not File Import; hidden for a File Import scanner.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformscancnj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformactivity.html

## Request Automation Rule button (Activity forms)
Lets a worker ask for an activity to be automated.
**Where:** set **Include request automation rule button** when generating Activity forms (added for ordinary activities). If "Display in action bar" is selected for Activity form in system settings, it shows under the More icon of the action bar.
Runtime pop-up: Process / Case name, Activity name, Details (free-text description), OK/Cancel. **OK** adds a process note: "Automation Request: description for NodeID x, EPC y". Can be opened and submitted repeatedly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformactivity.html

## Chapter 4: Model the user interface - Generate forms automatically
Forms can be desktop, mobile and tablet, optionally touch enhanced.
| Generated form | Facts |
|---|---|
| Create new job form | Controls for all initialization parameters; Create new job event configured |
| Scan create new job form | Creates the job and scans documents into it |
| Device create new job form | Same as scan create new job, for mobile device or MFP |
| Document form | Scan, Validation, Verification, Document Review forms for a document type; one of each form type per document type |
| Folder form | Same for a folder type |
| Logon form | Windows Authentication, Federated Security or manual logon (username and optional password) |
| Activity form | For ordinary and capture activities; controls for inputs/outputs plus Take activity, Complete and Cancel activity events |
| Multiview form | Container showing related forms with a navigation menu; page state preserved |
| Multiview activity form | Primary form plus other forms for multiple activities with navigation, keeping context |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
