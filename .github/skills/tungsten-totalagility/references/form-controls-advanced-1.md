# Form controls: Advanced (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Advanced controls list
- Job list control
- Job list: Search tab
- Job list: Configuration tab and actions
- Work queue control
- Work queue: Search tab
- Work queue: Configuration tab
- Workload control
- Document set control
- File upload control
- Upload size limit (Web.config)
- Resource tree control
- Embedded page control
- HTML control
- Process viewer control (Job viewer)
- Web capture control
- Web capture toolbar buttons and page counter

## Advanced controls list
Job list, Work queue, Workload, Document set, File upload, Resource tree, Embedded page, HTML, Process viewer, Web capture, Thumbnail viewer, Mobile capture, TCM, Mobile capture barcode, Case health, Checklist, Language selector, Custom action button, Toolbar, Create new associated job, Summary, Job action button, Activity action button, Generative AI chat.
**Gotchas:** touch-enhanced phone/tablet forms support only Embedded page and File upload from this list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsadvanced.html

## Job list control
View, search and act on jobs and cases.
**Where:** Toolbox > Advanced controls > Job list. Tabs: **General**, **Design**, **Search**, **Configuration**, **Events**, **Associations**, **Actions**.
Events: **Refresh** (e.g. update dependent tiles), **RowSelected**. Selection populates `SelectedJob`/`SelectedJobs` and `SelectedCase`/`SelectedCases` (multi needs **Multi-select** on Configuration).
General: **Enabled**, **Visible** (Selected), **Security token**, **Session ID** (global/form variable or control), **Job properties page URL** (static or dynamic; empty = default workspace form).
Row/header actions: View job (single), Add note (single), Change state (single); Activate, Suspend, Terminate, Recover, On-hold, Change owner, Re-evaluate skin, Re-evaluate score, Re-evaluate preconditions, View documents, View notes (multiple jobs and cases).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controljoblist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controljoblistprop.html

## Job list: Search tab
- **Allow job/case search**: search by Job ID or case reference; when clear the search UI is hidden (upgrades show it by default).
- **Allow query edit**: create/edit/delete queries at runtime.
- **Allow query selection** (Selected): **Display queries as** Tree (default) or Dropdown; **Expand query list** (tree only); **Query types** All, Private, Shared.
- Clear Allow query selection, then **Initialize with**: **Query** (pick a query; none = empty list; dynamic query applies when its action runs) or **Custom search**.
Custom search fields: **Return query total** (Clear; performance overhead), **Retrieval limit**, **Job ID** (variable/control only), **Case reference**, **Start date**, **Completion date**, **Due date** (all three filter on All, Since, Between, today, this week/month/year; Since/Between accept `@Today +/- NUM` e.g. `<@Today - 7>`), **Created by**, **Job owner**, **Status**, **Category**, **Search in sub-categories**, **Process**, **Process version**, **Job type** (All, Job, Case, Associated job, Business rule), **Priority** (1 highest to 100), **Job state**, **Work type**, **Metadata fields**, **Score**, **Job SLA**, **Suspend reason**.
Status values: Active, Live and finished, Finished, Live, Completed, Ready for evaluation, Pending, Suspended, Terminated, On hold, Awaiting associated jobs completion, Awaiting associated case completion, Terminated awaiting associated jobs completion, Terminated awaiting associated case completion, Evaluation failed, Archiving, Terminating.
Columns: **Job list columns** > **Configure** > show/width per column; date columns get **Time format** Date or Date Time.
**Gotchas:** with Custom search, runtime query edit has no Save / Save as.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controljoblistsearch.html

## Job list: Configuration tab and actions
| Property | Default / notes |
|---|---|
| **Show header action button** | header action list for acting on all selected jobs |
| **Show resource pictures** | Clear |
| **Multi-select** | multiple selection |
| **Title** | |
| **Display actions as** | **Dropdown** or **Icon list** (icon defaults View job, Suspend, Activate, Terminate); upgrade = Dropdown, clean install or imported workspace package = Icon list |
Edit an action: **Configuration** > Actions table > select action > tick **Display** > **Confirmation message** > **OK** > save form. All actions except View Documents and View Notes display by default; Suspend and Terminate have default confirmation messages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controljoblistconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controljoblistaction.html

## Work queue control
Lets users select and complete work (activities). Event: **Refresh**. Not supported on touch forms.
**Where:** Toolbox > Advanced controls > Work queue. Tabs: **General**, **Design**, **Search**, **Configuration**, **Events**, **Associations**.
General: **Tooltip**, **Enabled**/**Visible** (Selected), **Security token**, **Session ID**, **Resource ID** (monitor another resource/group/role, e.g. supervisor).
**Gotchas:** session ID must be valid; with both mapped, Resource ID drives what is shown; taking an activity of a group you are not in fails.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlwq.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlwqprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html

## Work queue: Search tab
Same query selection options as Job list (**Allow query selection**, **Display queries as**, **Expand query list**, **Query types**, **Initialize with** Query or Custom search). **Allow query edit** is only available when Allow query selection is selected; when cleared, pick Query types and users can only view queries.
Custom search fields: **Return query total** (overhead), **Process**, **Activity name**, **Type** (All default, Normal, Alert), **Case tasks only**, **Priority type** (Activity default, Job), **Priority** (1-10, 1 highest), **Due date order** (Activity default, Job), **Assigned to** (Individual, Individual and group), **Activity SLA**, **Job SLA**, **Case reference**, **Job ID**, **Job state**, **Work type**, **Metadata fields**, **Retrieval limit**. Columns via **Work queue columns** > **Configure** (date columns: Time format Date or Date Time).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlwqpsearch.html

## Work queue: Configuration tab
| Property | Default / notes |
|---|---|
| **Display list as** | **Paging** (hundreds of records) or **Scrolling** (default) |
| **Show column names** | Selected |
| **Show resource pictures** | Clear |
| **Header label** | |
| **Sort column** / **Sort order** | client-side sort; Ascending default |
| **Display actions as** | Icon list on new forms; Dropdown on the Generalworkqueue form and after upgrade |
| **Allow auto complete** | complete an activity from the queue without input |
| **Allow reassign** | shows Reassign |
| **Include 'Everyone' group** | Selected; only with Allow reassign |
| **Allow add note** / **Allow view job** | |
**Gotchas:** if the system setting **Custom sorting** (server-side, user-defined) is on, set **Sort column** to None to avoid double sorting. Allow auto complete can skip validation; see Best Practices Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlwqconfig.html

## Workload control
Shows system query results (automatic and manual tasks, including machine name) for monitoring. Event: **Refresh**. Not supported on touch forms.
**Where:** Tabs: **General**, **Design**, **Search**, **Configuration**, **Events**, **Associations**.
General: **Session ID**, **Job properties page URL** (empty = default Workspace job properties form), **Enabled**/**Visible**, **Security token**, **Tooltip**.
Search: only system queries; **Allow query edit**, **Allow query selection** (Tree/Dropdown, Expand, Query types); clearing it lets you choose a default system query; no custom search; users can then only view queries.
Configuration: **Display list as** Paging/Scrolling, **Show column names** (Selected), **Show resource pictures** (Clear), **Header label**, **Display actions as** (upgrade Dropdown, clean install Icon list), **Allow add note**, **Allow view job**, **Allow view properties**; manual activities only: **Take activity**, **Complete activity**, **Reassign**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlworkload.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlworkloadprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlworkloadsearch.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlworkloadconfig.html

## Document set control
Shows a case/job document set: document types, received documents, rule status and comments; add/delete documents, update metadata, re-evaluate rules.
**Where:** Tabs: **General**, **Design**, **Configuration**, **Associations**.
General: **Session ID**, **Case/Job ID**, **Case reference** (global/form variable, form control, action or dynamic value), plus Enabled/Visible/Security token/Tooltip.
Configuration: **Header label**, **Allow file upload** (to the TotalAgility repository), **Allow link** (URL to the document), **Allow no file required** (physical document received).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controldocset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controldocsetprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controldocsetconfig.html

## File upload control
Upload one or many files to the repository or a server path.
**Where:** Tabs: **General**, **Display**, **Design**, **Configuration**, **Events**, **Associations**.
General: **Session ID** (mandatory if system setting **Require session ID** is on), Enabled/Visible/Security token.
Display: label (**Show label**, **Text**, **Width** 100, **Position** Left, **Style**); button (**Button only** Clear, desktop only, not with Drag and drop; **Button text** Browse, desktop only; **Width** 78; **Height** 32; **Style**).
Configuration:
| Property | Default / notes |
|---|---|
| **Auto save** | Clear; uploads on OK without a File upload action |
| **Drag and drop** | Clear; height default 150 px |
| **File selection mode** | Single or Multiple |
| **Store in repository** | Clear = save to **Destination** path (+ **Overwrite**); selected = **Folder ID** (blank creates a folder) and **Document ID** output (hidden for Multiple) |
| **File types** | **Allowed** (default) or **Restricted** extension lists; desktop forms only; imported forms default to Restricted; if a restricted type is included at upload, a message asks whether to upload only the allowed files (Yes) or cancel (No) |
**Gotchas:**
- Max file size 2GB, changeable in Web.config.
- On-premise multi-tenant and Azure: repository only; no file path; Store in repository option absent.
- Not context-aware: cannot add documents to the current folder during a capture activity (folder locked).
- iOS multi-upload names every image "image"; without Overwrite later uploads fail, with Overwrite only the last survives silently.
- Overwrite not available for repository storage.
- Configuration is stored in the database and read server-side by form ID and control ID.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlfileupload.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlfileuploadprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlfileuploadconfig.html

## Upload size limit (Web.config)
On-premise: edit `Web.config` in the site folder (default `C:\Program Files\Tungsten\TotalAgility\Agility.server.web`), `<appSettings>` key `MaxAIImageFileSizeKb` (example value 20480; default 20MB, max 2GB), save, then close the browser and restart the session.
**Gotchas:** the key name refers to AI images while the page is linked from File upload; whether it governs File upload is ambiguous. Cloud handling Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_fileuploadsizelimit.html

## Resource tree control
Resource picker.
**Where:** Tabs: **General**, **Label**, **Design**, **Configuration**, **Events**, **Associations**.
General: **State** (Optional default, Mandatory, Hidden), **Enabled** (Selected), **Show label** (Selected), **Security token**, **Session ID**.
Configuration (display): **Show icons**, **Show categories**, **Include All category** (needs Show categories), **Category**, **Show groups**, **Show workers**, **Resource type** (**All**; **Supervisors only** with **Supervisor level**; **Subordinates only** with **Include user**, **Subordinate type** Direct / Direct and Indirect, **Supervisor** default current user or **Specific**), **Show external users**, **Show roles**, **Process**, **Show role members**.
Configuration (selectable at runtime): **Groups**, **Workers**, **External users**, **Roles**, **Role members**, **Categories**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlresourcetree.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlrestreeprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlrestreedisplay.html

## Embedded page control
Embeds a form, an external URL, a runtime-chosen URL, or an insight view.
**Where:** Tabs: **General**, **Design**, **Associations**.
**Target type** options:
| Option | Setup |
|---|---|
| **Form** | pick form; map its initialization variables to form fields or form/global variables |
| **URL** | default www.tungstenautomation.com; define initialization variables (static or dynamic) and map fields/variables |
| **Dynamic** | a form field or global/form variable holds the URL; define and map initialization variables |
| **Insight** | pick an Insight view or chart |
Design: **Border** (Without border default).
**Gotchas:** for URL/Dynamic targets, form fields used as dynamic values must already exist on the same form. Supported on touch-enhanced phone/tablet forms. Pasting onto another form may remap to same-named items.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlembeddedpage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlembeddedpageprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsadvanced.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementscopypaste.html

## HTML control
Displays HTML returned from external sources or set inline at design time; rendered inside the control at runtime.
**Where:** Tabs: **General**, **Design**, **Associations**.
General: **Name**, **Security token**, **Visible** (Selected), **HTML text**: static (enter HTML) or dynamic from **Form control**, **Form variable** or **Global variable** (global value change applies to all forms using it).
**Gotchas:** JavaScript cannot be displayed with the HTML content; use this for markup only. No Events tab.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlhtmlprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlhtml.html

## Process viewer control (Job viewer)
Shows either a live job's progress (path taken, node status colors; live properties editable with permission) or a process version's design (operational properties editable with permission).
**Where:** Tabs: **General**, **Design**, **Configuration**. Not supported on touch-enabled forms.
General: **Type** (read-only), **Name**, **Visible** (Selected), **Session ID**.
Configuration:
| Property | Notes |
|---|---|
| **View** | **Job** or **Process** |
| **View ID** | job or process ID; can change at runtime via Same page to refresh; not required for job (as documented) |
| **Version** | optional static/dynamic; blank = latest released version |
| **Read only** | display only |
| **Orientation** | Horizontal, Vertical, None (as designed) |
| **Zoom** | 100% |
**Gotchas:** Tab index is not available on this control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlprocessviewer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlproviewprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Web capture control
Create, scan, view and annotate documents in a form. Sources: Capture document repository, plus local path on the Web server, Windows file share, HTTP GET URL.
**Where:** Tabs: **General** (**Name**, **Tooltip**, **Security token**, **Session ID**), **Design**, **Configuration**, **Events**. Not supported on touch-enhanced phone/tablet forms.
Capabilities: multi-page documents; new document in new or existing folder/subfolder; view by document ID; set document/folder type; add pages (cannot replace a document); delete mis-scanned pages; hide toolbar buttons; undock viewer to a second window; permanent redaction; sticky notes.
Configuration:
| Property | Notes |
|---|---|
| **Folder type** | used for new folders; default folder type if empty |
| **Folder ID** | variable/control or static; ignored if Document ID is mapped; mapped-without-value creates new folder + document and fills both |
| **Document type** | for new documents; default if empty |
| **Document ID** | variable/control or static; a static ID creates a new document |
| **Scan/VRS profile** | default if empty |
| **Display image format** | PNG or JPG |
| **Use eDoc rendering** | render Office/PDF (and custom-source docs) as images |
| **Save document source file with** | **ID-based name** (default) or **Import file name** |
| **Toolbar buttons** | Configure |
Toolbar buttons (button name and the help's icon name):
| Button | Icon |
|---|---|
| File Import | file import |
| Add Page From File | add pages |
| Save | save |
| Select Scanner | scan settings |
| Scan | icon not named in the help |
| Add Page From Scanner | add from scanner |
| Previous Page | page previous |
| Page Counter | Icon not available |
| Next Page | page next |
| Delete Page | page delete |
| Move page up | move page up |
| Move page down | move page down |
| Zoom In | zoom in |
| Zoom Out | zoom out |
| Full Size | icon not named in the help |
| Best Fit | view full image |
| Fit To Width | icon not named in the help |
| Draw Highlight | highlighter |
| Draw Line | draw line |
| Draw Freehand | draw freehand |
| Draw Rectangle | draw rectangle |
| Draw Text | field group |
| Add sticky note | file import (same icon name as File Import) |
| Draw Mask | add mask |
| Draw Permanent Redaction | permanent redaction inverted |
| Hide Highlight Zone (for documents opened from Generative AI chat) | red |
| Download | icon not named in the help |
| Print | print |
| Undock | icon not named in the help |
| Help | help |
Events named: **DocumentChanged**, **IngestionCompleted**, **Page index changed**.
**Gotchas:**
- Pages are not persisted until **Save**; to auto-save, attach the **WebCapture Save** action to an event such as DocumentChanged or IngestionCompleted.
- Docs from custom sources disable Save, Delete Page and some other buttons.
- Static document ID disables Enable scanning and Import at runtime.
- PDF annotations not supported.
- Undock is hidden by default on upgraded forms; undocked window matches the control size; closing it re-docks.
- Download of selected pages names the file `<Source File name>(modified).<extension>`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlwebcapture.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlwebcaptureprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlwebcaptureconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlwebcapturetoolbar.html

## Web capture toolbar buttons and page counter
**Where:** Web capture **Configuration** > **Toolbar buttons** > **Configure** > **Toolbar buttons** popup. By default all buttons are displayed, each with its own image.
- Hide: select button > edit > clear **Show button** > **OK**.
- Custom icon: edit > **Theme** = **Custom** > **Image path** (name/URL; must match database name; on-premise in `<Installation location>\Tungsten\TotalAgility\Agility.Server.Web\Forms\Images`) or **Load image from store**; all image types are supported.
- Allow editing existing annotations (Draw highlight, Draw line, Draw freehand, Draw rectangle, Draw text, Add sticky note): clear **Show button**, keep **Allow edit** selected; users can edit but not add those annotations.
- Page counter elsewhere: add a label, add a Same page action on the control's **Page index changed** event, map `WebCaptureControl.PageCounter` to the label.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlwebcapturetoolbar.html
