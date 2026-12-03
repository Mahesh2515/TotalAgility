# Form controls: Advanced (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Thumbnail viewer control
- TCM control (Tungsten Communications Manager)
- Case health control
- Checklist control
- Language selector control
- Custom action button control
- Toolbar control
- Create new associated job control
- Summary control
- Job action button control
- Activity action button control
- Capture Composite control
- Ch. 4 Model the user interface: Advanced controls

## Thumbnail viewer control
Thumbnails of the document in the Web capture control; highlights current page.
**Where:** Tabs: **General** (**Name**, **Tooltip**, **Enabled**, **Security token**, **Layout** Horizontal/Vertical), **Design**, **Associations**.
**Gotchas:** one per form; works only together with a Web capture control on the same form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlthumbnail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlthumbnailprop.html

## TCM control (Tungsten Communications Manager)
Interactively generates TCM documents from a form. Initialize with the process data backbone variable (e.g. manual activity input, or `GetJobVariable` API on a standard form).
**Where:** Tabs: **General** (**Session ID** etc.), **Design**, **Configuration**, **Events**, **Associations**.
**Mode of operation**: **Compose** (default), **Rerun**, **Review**.
| Mode | Initialization settings |
|---|---|
| Compose | **TCM instance**, **TCM project**, **Store pack** (zip pack stored in TotalAgility), **Tracking ID** (optional, alphanumeric), **Type** (**Document pack template**, **Document template**, **Letterbook** (Interactive mode only; one template chosen at runtime)), **Output type** (Word, PDF, Secure PDF, PDF-A, Secure PDF-A) |
| Rerun | **TCM instance**, **Pack ID** (variable/control), **Tracking ID**; outputs a **Data backbone** property from the pack snapshot |
| Review | **TCM instance**, **Pack ID**, **Tracking ID**; read-only |
Distribution (Compose, Rerun with **Distribute** selected, default Clear): **Distribute mechanism** Archive, Email, Portal (email with URL to a secure portal), Print; the TCM server distributes all pack documents via custom scripts; pass data only as metadata key/value pairs (Key free text, Value variable/control/inline).
**Gotchas:**
- One TCM control per form; not on touch-enhanced phone/tablet forms; SignDoc not supported.
- Distribution is not supported for a cloud deployment of TCM (error if such an instance is selected).
- Rerun data backbone output lacks process changes made since document creation; writing it back can overwrite or lose data.
- Reviewing needs a PDF reader plus browser add-on.
- TCM proxy installation is in the Installation guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlccmform.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlccmprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlccmconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlccmcompose.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlccmrerun.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlccmreview.html

## Case health control
Shows key case details, status and progress; also usable for other processes by passing a job ID (normal process or fragment). Appears on the Case Details page.
**Where:** Tabs: **General**, **Design**.
General: **Tooltip**, **Security token**, **Visible** (Selected), **Case/Job ID** (form/global variable or control), **Refresh interval** (0 = none), **Title text**.
**Gotchas:** Tab index and Use viewport height are not available on this control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlcasehealth.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlcasehealthprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Checklist control
Guides users through task steps; for sampling/quality checking. Bound to a process variable of Checklist type (needs a checklist template).
**Where:** Tabs: **General** (**Name**, **Tooltip**, **State** Optional default, **Enabled** Selected, **Security token**), **Design**, **Associations**.
Example flow (Review Process): Write (checklist output) -> Other > Ready for review activity (Job ID mapped, checklist selected; sets state ready for review) -> Review (checklist in/out). In Review the control shows the previous values column read-only plus a new editable column. The control stores the checklist as XML.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlchecklist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlchecklistprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlchecklist.html

## Language selector control
Lets the user pick the form display language; auto-filled with the site's supported languages.
**Where:** Tabs: **General** (**Type** read-only, **Tooltip**, **Enabled**/**Visible** Selected, **Security token**), **Design**, **Associations**.
To read the browser language, create a global variable named Language manually and use it; the LANGUAGE variable works in actions such as Same Page and Begin (e.g. show a calendar in Spanish).
**Gotchas:** only one per form; multiple cause unexpected behavior and the language is not set. **Height** and **Use viewport height** are not available on this control (Design tab).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controllanguageselector.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controllanguageselectorprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Custom action button control
Button with a dropdown or image list of options, each running its own actions; on a form or inside a table (Action list column). Desktop, phone and tablet non-touch forms; for touch use the **Show action menu** action.
**Where:** Tabs: **General**, **Design**, **Configuration**, **Associations**.
General: **Text**, **Enabled**/**Visible** (Selected), **Security token**, **Tooltip**, **Load image from store** / **Image path** (custom names must match the database name).
Configuration: **Default style** and **Hover style** (Theme or Class), **Show image** (Clear), **Menu items**: **Text**, **Load image from store** (Clear), **Causes validation** (Clear), **Confirmation message** (static or dynamic), **Add** actions and order them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlcustomactionbutton.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlcustomactionbuttonprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlcustomactionbuttonconfig.html

## Toolbar control
Groups buttons (hierarchical), separators and spacers; desktop, phone and tablet forms.
**Where:** Tabs: **General** (**Enabled**/**Visible** Selected, **Security token**, **Items** > **Configure**), **Design**, **Associations**.
**Toolbar items** dialog: root toolbar > add items (first is button1) > child items under buttons. Item properties: **Type** (Item default, **Separator**, **Spacer**), **Name**, **Text**, **Tooltip**, **Enabled**, **Security token**, **Load image from store**, **Causes validation** (Selected), **Confirmation message** (Form control, Form variable, Global variable or static). Reorder with header icons.
**Gotchas:** changing a button to Separator/Spacer deletes its children; child items can be separators but not spacers. Inline style for the Toolbar is background color only. Buttons with children show a drop-down arrow.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controltoolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controltoolbarprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controltoolbarconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Create new associated job control
Lists processes relevant to the current job (fragments and associated processes) to start an associated job.
**Where:** Tabs: **General** (**Name** default createNewAssociatedJob1, **Session ID** incl. inline, **Enabled**, **Security token**, **Tooltip**), **Design**, **Configuration**.
Configuration: **Case reference**, **Case/Job ID** (variable, control or static), **Allow business process creation**: when on, runtime shows Case reference, Type (Process or Fragment), Category (default Working category; Process type only), Process; when off, Case reference and Process (fragments of the case definition only).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlcreatenewjob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlcreatenewjobprop.html

## Summary control
Day-ahead overview for a resource: planned hours (calendar/work pattern, debits, credits), pending/overdue activities and workload, owned pending/overdue jobs, achievements (jobs created, activities completed, time spent), notifications (alerts, unread resource notes).
**Where:** Tabs: **General**, **Design**, **Associations**.
General: **Title text** (no special characters), **Session ID**, **Resource ID** (field, variable, inline or action; overrides session for display), **Work type** (None default), **Refresh interval** (0 = none), Enabled, Security token, Tooltip.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlsummary.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlsummaryprop.html

## Job action button control
Button with a dropdown of predefined job/case actions; desktop and non-touch mobile/tablet forms.
**Where:** Tabs: **General**, **Design**, **Configuration**, **Associations**.
General: **Text**, **Resize to fit**, **Load image from store**, **Session ID**, **Job ID** (static or dynamic), Enabled/Visible, Security token, Tooltip.
Configuration items (shown depending on job state; unticked = hidden): **View job**, **Place on hold**, **Suspend**, **Terminate**, **Activate**, **Recover** (re-evaluates a Ready for evaluation job from the failure point), **Add note**, **Change owner** (only current owner or their supervisor), **Change state**, **Re-evaluate skin**, **Re-evaluate score**, **Re-evaluate preconditions** (for Awaiting events activities), **Create job**, **Add task**, **Suggest redesign**, **Change priority**, **Escalate to supervisor**, **Manage documents**.
**Gotchas:** no events, so it cannot be wired to form actions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controljobaction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controljobactionprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controljobactionconfig.html

## Activity action button control
Button with a dropdown of predefined activity actions; desktop and non-touch mobile/tablet forms.
**Where:** Tabs: **General**, **Design**, **Configuration**, **Associations**.
General: **Text**, **Resize to fit**, **Load image from store** / Image path, **Session ID**, **Job ID**, **Node ID** (field, variable or static), **EPC** (Embedded Process Count, identifies the embedded process node), Enabled/Visible (Selected), Security token, Tooltip.
Configuration items (state-dependent; unticked = hidden): **Add note**, **Change due date**, **Change priority** (of the job), **Complete activity**, **Engage supervisor** (adds the supervisor, or supervisor group, as a valid resource; message if none), **Manage documents**, **Reassign**, **Take activity**, **View job**.
**Gotchas:** no events; cannot be wired to form actions. Activity is identified by Job ID + Node ID + EPC.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlactivityaction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlactivityactionprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlactivityactionconfig.html

## Capture Composite control
Added automatically when a Capture form is generated from Capture activities (Scan, Document review, Validation, Verification) in a process.
**Where:** Tabs: **General**, **Design**, **Configuration**, **Events**, **Associations**.
General tab, with the source's "Property available for the form type" columns:
| Property | Default / notes | Scan | Document review | Validation | Verification |
|---|---|---|---|---|---|
| **Type** | type of the control | yes | yes | yes | yes |
| **Name** | unique name | yes | yes | yes | yes |
| **State** | Optional, Mandatory, Hidden (Optional) | yes | yes | yes | yes |
| **Enabled** | Selected | yes | yes | yes | yes |
| **Security token** | secures the form information | yes | yes | yes | yes |
| **Layout** | layout for the control; available even if no layout is defined | yes | yes | yes | yes |
| **Lock layout** | prevents runtime customization (Clear) | yes | yes | yes | yes |
| **Viewer zoom preference** | **Last used zoom value**, **Best fit**, **Fit page to width**, **Fit page to height** | yes | yes | yes | yes |
| **Disable field navigation** | Clear | yes | yes | yes | yes |
| **Show InPlace Editor** | Clear; cycles through document and folder fields | no | no | yes | no |
| **Show complete and take next** | Clear | yes | no | yes | yes |
| **Show complete** | Selected; after upgrade select only if Show complete and take next is clear | yes | yes | yes | yes |
| **Show document confidence** | Selected; described as hiding the "Confidence" column on a Document review form | no | no | no | no |
| **Auto complete behaviour** | only when both Show complete options are selected | no | no | yes | yes |
| **Enable document fields** | Selected | yes | yes | no | no |
| **Enable folder fields** | Selected | yes | yes | no | no |
| **Hide empty fields tab** | Clear; text says Document review and Validation forms only | no | yes | yes | no |
| **Prevent creating an empty job** (first row) | disables Create Job (and its shortcut) when the batch has no pages or source files | yes | no | no | no |
| **Rejection reasons** | text says they appear when you take a Scan, Validation, or Verification activity | yes | yes | yes | yes |
| **Allow empty rejection reason** | Selected; if clear, a reason is required and a warning shows | no | yes | no | no |
| **Preserve document type** | Clear; keeps type, field values, properties on split | yes | yes | yes | no |
| **Document type auto complete match type** | **Contains match** (default) or **Starts with** | yes | yes | yes | yes |
| **Navigate to next error** | | no | yes | no | no |
| **Document display text** | Document tab title | yes | yes | yes | yes |
| **Folder display text** | Folder tab title | yes | yes | yes | yes |
| **Activity display text** | Activity tab title | yes | yes | yes | yes |
| **Process display text** | Process tab title | no | no | no | no |
| **Prevent creating an empty job** (second row) | prevents unintended empty jobs (Clear) | no | no | no | no |
| **Disable hotkeys** | Clear | yes | yes | yes | yes |
| **Save document source file with** | **ID-based name** (default) or **Import file name** | yes | yes | yes | yes |
| Confirmation prompts (not available for a Verification form): | | | | | |
| **Merge document** | Show | yes | yes | yes | no |
| **Split document** | Show | yes | yes | yes | no |
| **Change document type** | Show | no | no | yes | no |
| Variant settings: | | | | | |
| **Document variant** | String global/form variable, control or static | yes | no | no | no |
| **Activity variant** | variable, control or static | yes | yes | yes | yes |

Design: **Tab index**, **Width**, **Min Width**, **Expand to fit**, **Margins**.
**Gotchas:** **Show document confidence**, **Process display text** and the second **Prevent creating an empty job** row are marked unavailable on all four form types. **Rejection reasons** is marked available on Document review although its text names only Scan, Validation and Verification.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlcomposite.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlcompositeprop.html

## Ch. 4 Model the user interface: Advanced controls
Advanced form controls listed: Job list, Work queue, Workload, Document set, File upload, Resource tree, Embedded page, HTML, Process viewer, Web capture, Thumbnail viewer, Mobile capture, TCM, Mobile capture barcode, Case health, Checklist, Language selector, Custom action button, Toolbar, Create new associated job, Summary, Job action button, Activity action button, Generative AI chat. Also a Capture Composite control (auto-added).
**Gotchas:** a phone or tablet form with the **Touch enhanced** property only supports the Embedded page and File upload controls.

| Control | What it does | Limits / notes |
|---|---|---|
| Job list | View, search and act on jobs; predefined query or user-modifiable query; configurable properties, metadata and actions. Events: Refresh, RowSelected. Selection populates `SelectedJob`/`SelectedJobs` and `SelectedCase`/`SelectedCases`. | Multi-select needs the **Multi-select** checkbox on the **Configuration** tab. Row action acts on one job; header action acts on several jobs or cases. |
| Work queue | Users select and complete work; predefined or modifiable query. Refresh event. | Not supported on touch forms. |
| Workload | Shows results of a system query (workload of automatic and manual tasks). At runtime only system queries appear in the Queries panel; searches for locked or evaluation failed activities show machine name. Refresh event. | Not supported on touch forms. |
| Document set | Views and operations on document types and documents in a document set. | |
| File upload | Upload one or many files to the document repository or a specified location on the TotalAgility server. | |
| Resource tree | Resource selection. | |
| Embedded page | Embed an external web page (URL), an existing form, or an insight view. Opens automatically when the site loads. | |
| HTML | Display HTML returned from external sources or set inline at design time. | |
| Process viewer (also "Job viewer") | With a Job ID: runtime progress of a job, path taken, node status by colour, some live properties editable with permissions. With a Process ID (optional version): design view of a process version outside the designer, some operational properties editable. | Not supported for touch-enabled forms. No version number means latest version. |
| Web capture | Create, scan and view documents. Sources: Capture document repository, plus custom sources Local path on the Web server, Windows file share, HTTP GET URL. | See below. |
| Thumbnail viewer | Thumbnails of documents loaded in the Web capture control; highlights the current page. | |
| TCM | Interactively generate documents in Tungsten Communications Manager. Modes: Compose, Rerun, Review. Distribute documents through the TCM server (email, print). | To include previously collected data, you should initialize it with the data backbone variable of the process (for example a manual activity with the backbone variable as input, or retrieve it with the GetJobVariable API in a standard form). |
| Mobile capture | Capture an image to add to an existing document or create a new document in a new or existing folder; the document can be used in a Document review or Validation activity. | Only for a phone or tablet form that is not touch-enhanced; only works on a phone device with the Mobile SDK, not in a standard browser. |
| Mobile capture barcode | Capture a bar code; populates the bar code value property and raises an event (for example to pass into a CompleteActivity call). | One instance per form. Same Mobile SDK / non-touch restriction. The event only fires if a bar code is found. |
| Case health | Key details, overall status and progress of a case; pass the job ID of a normal process or fragment (Case/Job ID) to show its current state. | |
| Checklist | List of items guiding inexperienced users; use with sampling and checking for quality. | |
| Language selector | Controls the display language of the form. | Only one per form; more than one gives unexpected behaviour and the language is not set at runtime. |
| Custom action button | Button with a dropdown list or image list of options, each running a configured action; usable on a form or inside a table. Desktop, phone and tablet (non-touch). | For touch, use the **Show action menu** action. |
| Toolbar | Groups buttons in one control, with hierarchy, separators and spacers; text, image, or both per button. Desktop, phone and tablet. | |
| Create new associated job | Lists processes relevant to the current job (fragments and associated processes) to start an associated job. | |
| Summary | Day overview for a resource: planned hours (calendar/work pattern, debits and credits), activity status, owned pending/overdue jobs, achievement status, notifications (alerts, unread resource notes). | |
| Activity action button | Button with dropdown of predefined actions on an activity. | Desktop and non-touch mobile and tablet forms. |
| Job action button | Button with dropdown of predefined actions on a job or case; list of actions configurable. | No events, so cannot be directly associated with actions. Desktop and non-touch mobile and tablet forms. |
| Capture Composite control | Added automatically to a Capture form generated from one or more Capture activities (Scan, Document review, Validation, Verification). | |
| Generative AI chat | Sends requests to the AI provider to help complete activities. | Desktop forms only. |

Web capture control capabilities: create multi-page documents; create a new document in a new folder or in an existing folder/subfolder; scan and view a document (view by document ID); set the type of a new document or folder; add pages to an existing document; view all pages; delete wrongly scanned pages; hide selected toolbar buttons at design time; undock the viewer into a separate browser window (second monitor); permanently alter the image to remove sensitive information; add sticky notes.
**Gotchas:** documents from custom sources (all types, images and eDocs) are rendered as images if **Use eDoc rendering** is enabled; for documents from a custom source some toolbar buttons (such as Save, Delete Page) are disabled. Web capture can add pages but cannot replace the document. Not supported on touch enhanced phone and tablet forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
