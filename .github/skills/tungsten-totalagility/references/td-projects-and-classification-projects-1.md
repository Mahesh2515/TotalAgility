# Transformation Designer: projects and classification, Projects (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Transformation Designer: purpose, authentication, sessions
- Paper form design for capture (paper, drop-out colors, field positioning)
- Transformation Designer modes (full vs Limited to Online Learning)
- TotalAgility connections (connect Transformation Designer to a TotalAgility system)
- Ribbon: File menu and Project tab
- Ribbon: Documents tab
- Ribbon: Design tab
- Ribbon: View tab, windows and layout
- Project Tree: structure, items and bulk editing
- Quick Access toolbar
- Documents window: layout, set types and toolbar
- Document set and subset shortcut menus
- Documents window views: List, Hierarchy, Thumbnail
- Create, open, save a project; Transformation Designer options; project details
- Export to / import from a file-based project
- Read and write protection (passwords)
- Project protection (encrypt training documents)

## Transformation Designer: purpose, authentication, sessions
Desktop administrative tool to set up, store and test projects for document separation, classification, extraction and validation. Not used by end users.
- Authentication: only manual and Windows authentication are supported (because it is an administrative tool).
- Four main aspects: document separation, classification, extraction, validation. Also project settings, country-specific settings (for example several tax rates per country) and scripting.
- A project may contain classification only. A project with validation must also have classification and extraction configured.
- Sessions: after inactivity the session locks; select **Unlock** and re-enter credentials. If not unlocked in time, the session is terminated.
**Gotchas:**
- Unlocking sessions in Transformation Designer requires WebView2 installed on the server where Transformation Designer is installed.
- A session timeout changed in Advanced Studio takes effect in Transformation Designer only after Transformation Designer is restarted.
- Session timeout values themselves: Not stated in the docs (refers to Advanced Studio Help).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/c_Introduction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/All_Shared/Overview/shared_c_Overview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/000_Overview/c_UserSessions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_ProjectBuilder.html

## Paper form design for capture (paper, drop-out colors, field positioning)
Guidance for designing paper forms that extract well.
| Aspect | Guidance from the docs |
|---|---|
| Paper size | Nearly all sizes processable; scanner vendor decides min/max. Very large formats (A3, Ledger) are hard to display on a standard screen. |
| Mechanical quality | Follow norms such as DIN V 6723; paper weight 50 g/m2 to 130 g/m2 for A5 to A3; 50 g/m2 for A6 (postcard). |
| Optical quality | Follow norms such as DIN 66223 (part 1, chapter 3); no glossy paper; opacity at least 85%. |
| Drop-out colors | Print colors tuned to scanner lamps so lines/text vanish on the image (example: red on the CMS 1500 health form). |
| Pseudo drop-out | Very light preprinted areas removed by VRS grayscale pre-processing (VRS Advanced Clarity), e.g. laser-printed grey RGB 221,221,221, or magenta for colored forms. |
| Field positioning | Left-align fields vertically; minimum 3 mm vertical and 5 mm horizontal distance between fields; leave room for handwriting overflow; no lead text inside a field; group related fields with a frame and title. |
**Gotchas:**
- True drop-out colors cannot be used in a mixed document environment: a special-lamp scanner may lose red/green text, stamps, notes, or data from fax or email documents.
- Faxed drop-out forms produce background noise and broken lines (worse than solid black lines); pseudo drop-out does not help for fax either (no greyscale pre-processing on the sender side).
- Print field labels in a non-drop-out color so validation users can see them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/000_Overview/c_CapturePaperForms.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/PaperFormDesign/c_PaperandPrint.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/PaperFormDesign/c_DropOutColors.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/PaperFormDesign/c_FieldPositioning.html

## Transformation Designer modes (full vs Limited to Online Learning)
| Mode | Who / what |
|---|---|
| Transformation Designer | Project designers: create, configure and maintain a project. |
| Transformation Designer (Limited to Online Learning) | Users who only maintain online learning: download and maintain collected training documents, view/edit/discard them, resolve training conflicts, perform and compare benchmarks, train the project with updated training documents. No access to other project configuration. |
- The mode is decided by the user's permissions, set through a TotalAgility access type (see Advanced Studio Help). The title bar shows "Limited to Online Learning" beside the application name.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/050_ProjectMode/c_ProjectBuilderMode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/050_ProjectMode/c_LimitedtoOnlineLearning.html

## TotalAgility connections (connect Transformation Designer to a TotalAgility system)
Select or change the active TotalAgility Web Service connection, e.g. to switch between test and production systems.
**Where:** **File** > **Connections** (menu item labelled **TotalAgility Connections:** in the File menu reference) opens the **TotalAgility Connections** window.
| Action | Steps / settings |
|---|---|
| Add | **Add** > **Add Connection** window: **Name** (must be unique), **URL** (http and https only) > **OK**. |
| Activate | Select connection > **Activate**. On success a green check marks the active connection and the window closes; on failure an error message is shown. |
| Modify | Select > **Modify** > **Modify Connection** window, same **Name** / **URL** settings. |
| Remove | Select > **Remove** > confirm **Yes**. |
**Gotchas:** you cannot add two connections with the same URL, even under different names.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_ConnectToTA.html

## Ribbon: File menu and Project tab
The Ribbon has the **File** menu and the **Project**, **Documents**, **Design**, **Process** and **View** tabs, plus a Quick Access toolbar. Hover an icon for its name and description.
File menu items:
| Item | Icon | What it does |
|---|---|---|
| **New Project** | image labelled New Project icon | Opens the New Project window. |
| **Open Project** | image labelled Open Project icon | Browse to and open an existing project. |
| **Save Project** | image labelled Save Project icon | Saves all changes to the open project. |
| **Release Project** | image labelled Release Project icon | Releases the project so it can be used in TotalAgility. |
| **Protect Project** | image file ProjectTab_ProjectSaveAsProtected.png, no label | Encrypts all training documents in the project; they are no longer visible to any user. Non-protected projects only. |
| **Unprotect Project** | image file ProjectTab_ProjectUnprotect.png, no label | Decrypts training documents. Protected projects only. |
| **Import File-Based Project** | image labelled Import icon | Imports a file-based project. |
| **Export To File-Based Project** | image labelled Export icon | Exports the project in file-based format. |
| **Close Project** | image labelled Close Project icon | Closes the project and automatically saves changes. |
| **Merge Local Changes from Previous Version** | image file UpdateProjectWithOldVersion.png, no label | Opens **Choose Version with Local Changes** to merge a previous version's local changes into the current version. |
| **Options** | image labelled Options icon | Opens **Transformation Designer Options**. |
| **TotalAgility Connections** | image labelled Connections icon | Opens the connections window. |
| **Exit** | image labelled Exit icon | Exits; prompts to save unsaved changes. |
Project tab: **File** group (**New Project**, **Open Project**, **Save Project**, **Release Project**, **Close Project**) and **Configuration** group:
| Item | What it does |
|---|---|
| **Project Settings** | Global settings for the project. |
| **Validate Project** | Reviews the project and lists configuration errors. |
| **Script Resources** | Resources and their strings for use in scripts. |
| **Script Variables** | Variables and values for use in scripts. |
**Gotchas:** **Close Project** saves changes automatically.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_Ribbon.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_ProductButtonandMenu.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_ProjectTab.html

## Ribbon: Documents tab
Manage document sets, subsets and documents.
| Group | Item | What it does / gotcha |
|---|---|---|
| Document Sets | **Open** | Opens **Open Document Set** to add a set. |
| | **Reload** | Reloads last saved state of the subset, discarding unsaved changes. Selection set cannot be reloaded; New Samples can only be refreshed. |
| | **Close** | Removes the set from the list; files stay in place; set remains in "Recent Documents". |
| | **Save All Documents** / **Save Selected Documents** | Save changes in the set / selected set and subset. |
| | **Download New Samples** | Downloads documents marked for online learning into the New Samples set. |
| Document Subsets | **Create**, **Add Documents**, **Rename**, **Duplicate** | Subset management. |
| | **Clustering** | Opens clustering to organize documents into clusters or classes. |
| | **Remove** | Deletes the subset from the set; files are not deleted. |
| Documents | **Previous** / **Next** | Navigate. |
| | **Assign Class** | Opens the Assign Class pane. |
| | **Train for Classification** / **Train for Separation & Classification** | Adds documents to the Classification Set of the active class. |
| | **Train for Extraction** | Adds documents to the Extraction Set of the active class. |
| | **Train for Table Extraction** | Trains table extraction for classes configured to detect tables with training documents. |
| | **Edit Training Document** | Opens **Edit Document** for an Extraction Set document. |
| | **Table Training** | Opens the document in **Table Training**. |
| | **Edit Fields** | Correct wrong field results on test/benchmark set documents (golden files). |
| | **Delete** | Removes documents from the subset. |
| | **Show Document** | Opens Document Viewer. |
| | **Convert to Black & White** | Irreversible conversion to bitonal; PDFs become bitonal TIFFs. |
**Gotchas:** (Convert to Black & White) disabled for benchmark sets and protected projects; protected documents and .txt files are skipped; cannot be undone; slight quality loss. Train the project before converting training documents, and finish configuration and testing before converting Test Sets.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_DocumentsTab.html

## Ribbon: Design tab
Create and edit Project Tree items; enabled items depend on the Project Tree selection.
| Group | Item | What it does / gotcha |
|---|---|---|
| Create | **Add Class** | Adds a class to the root Project Class or a subclass to the selected class. |
| | **Add Field Group** | Adds a field group to the selected class. Inherited field groups are read-only (no fields/tables can be added). |
| | **Add Field** / **Add Table** | Adds a field / table field; a field group is created automatically if none exists. |
| | **Add Locator** | Adds a locator to the selected class. |
| | **Add Instruction** | Adds a classification instruction to the selected class. |
| Edit | **Rename**, **Cut**, **Paste**, **Delete**, **Move Up**, **Move Down** | Cut/Paste/Move not available for all items; Delete removes item and all associated data (with confirmation). |
| | **Export** | Exports the selected class's instructions or the selected locator for another project. Only for most locators and classification instructions, and only when the class has at least one exportable item. |
| | **Import** | Overwrites the instructions in the selected class or the selected locator with previously exported items. |
| | **Import as New** | Imports an item without affecting existing items; the selected class decides where it goes. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_DesignTab.html

## Ribbon: View tab, windows and layout
**View** tab: **Layout** group **Default** (restore default layout); **Windows** group: **Project Tree**, **Details**, **Documents** (these three on by default), **Classification Results**, **Extraction Results**, **Document Viewer** (mode varies with what else is open), **Script** (Script Code window), **Classification Benchmark**, **Extraction Benchmark**.
Window handling:
| Action | How |
|---|---|
| Open | View tab > Windows group > select window. |
| Close | X in top-right of the window. |
| Float | Window Position icon on title bar > **Float**. Floated windows are not in the taskbar, cannot be minimized, stay active with the main window. |
| Dock | Drag the floating window over the main window; a positioning map shows top/left/right/bottom of the main window or of an existing window, or as a tab sharing a window. |
| Hide | **Auto Hide** on title bar; window becomes a side/bottom tab; select again to restore. |
| Revert | View > Layout > **Default**: Project Tree, Details and Documents shown, all others closed. |
| Minimize Ribbon | Right-click Ribbon or Quick Access Toolbar > **Collapse the Ribbon**. |
- Layout changes are saved automatically on exit and restored next time.
**Gotchas:** close or hide windows that block the Ribbon before using it. Do not put windows you need simultaneously into tabs of the same space.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_ViewTab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/c_ManagetheUserInterface.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/c_WorkWithWindows.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/t_RevertingtheLayout.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/t_MinimizingtheRibbon.html

## Project Tree: structure, items and bulk editing
Interactive hierarchy of all classes and related items; selecting an item shows its properties in the Details window.
Top-row controls: **Search** (matches items even inside hidden class contents), **Show Inherited Items / Hide Inherited Items**, **Hide All Details**, **Default Layout** (collapse to classes only). **Show Class Details** / **Hide Class Details** toggles class contents (hidden by default).
| Item | Meaning |
|---|---|
| **Project** | Root; read-only info and a few settings; shortcut menu: **Project Settings**. |
| **Project Class** | Parent class of the project; everything added is inherited by all classes. Shortcut menu adds **Show Script**. |
| **Default Class** | Unknown documents may be classified as this class, depending on configuration. |
| Classes collection | Expandable grouping of classes. |
| **Class** | How one document type is processed (fields, locators, instructions, structure rules, child classes). Shortcut menu adds **Show Script**, **Default Classification Result** (default: unclassified), **TotalAgility Studio – Classification Base**. |
| **Field Group** | Organizes simple and table fields. Field groups created in Transformation Designer are created automatically in Advanced Studio when the project is saved. |
| **Simple Field** | One extracted value. |
| **Table Field** | Many values; works with a table model and a locator. |
| **Locator** | Generic icon until a locator, evaluator or trainable locator method is assigned; inherited locators show the inherited-locator icon. |
| **Instructions** | Classification instructions shown in Details. |
**TotalAgility Studio – Classification Base:** marks a class as the parent of all classes added in TotalAgility Studio Classification; only one class can be this editor root; not available for the project class.
Shortcut menus (new project): Project Class: **Add Class**, **Add Field Group**, **Add Field**, **Add Table**, **Add Locator**, **Paste**, **Show Script**. Class adds **Add Instruction**, **Rename**, **Delete**, **Cut**. Field and Table Field: **Insert Field**, **Insert Table**, **Move Up**, **Move Down**, **Rename**, **Delete**; Table Field also **Select Inherited Fields**. Locator: **Insert Locator**, Move Up/Down, Rename, Delete. Field Group: Add Field, Add Table, Move Up/Down, Rename, Delete.
Selection behavior: selecting any child item of a class implicitly selects that class (so you can add a field while a locator is selected). This does not extend to parent classes: an item in a child class selects only the child class.
Reordering: only classes can be moved by drag-and-drop (multiple classes on the same level too); use **Move Up** / **Move Down** for other items such as locators.
Bulk editing: select multiple simple fields (or the Fields collection) or multiple classes (or the Classes collection) to edit common settings in a grid; changes save automatically. Class grid abbreviations: **TDS** (Trainable Document Separation), **SDS** (Standard Document Separation), **SC** (Subtree Classification).
**Gotchas:** only items of the same type can be multi-edited; table fields cannot be multi-selected for editing. Field, table and locator names have character restrictions (see name conventions; the rules themselves are not on these pages).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_ProjectTreeWindow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_ProjectTreeContextMenu.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_ProjectTreeAdditionalContextMenus.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/c_ProjectTreeSelectionBehavior.html

## Quick Access toolbar
Empty and hidden on first start (no settings assigned by default); you choose what goes on it.
| Task | How |
|---|---|
| Relocate | Right-click Ribbon or toolbar > **Show Quick Access Toolbar Above the Ribbon** or **Show Quick Access Toolbar Below the Ribbon**. |
| Add | Open the Ribbon tab, right-click the setting > **Add to Quick Access Toolbar** (added at the end). |
| Remove | Right-click the option > **Remove from Quick Access Toolbar** (stays on the Ribbon). |
**Gotchas:** **Cut**, **Paste** and **Delete** act on the current Project Tree selection, so check the selection before using them from the toolbar.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/t_RelocatingtheQuickAccessToolbar.html

## Documents window: layout, set types and toolbar
Docked below the Details window by default. Left pane: document sets (preconfigured and manually added), expand to see subsets; the default subset has its own icon. Right pane: **List View**, **Hierarchy View** or **Thumbnail View**. Ctrl + H opens the **Assign Class** pane (with a filter text field for long class lists).
- Only one document set is expanded at a time; to keep several open use the **Auto Hide** (pin) setting.
- **Hierarchy View** only for test sets or benchmark sets with the default / <All Documents> subset selected.
Document set types:
| Set | Purpose |
|---|---|
| **Classification Set** | Classification training documents for classes. |
| **Extraction Set** | Training documents for group locators and the Text Content Locator, in training subsets. |
| **Table Extraction Set** | Table training documents. |
| **New Samples** | Documents returned from production (online learning) to improve the project. |
| **Benchmark Set** | Separation, classification and extraction benchmarks; attached to the project automatically; detach via **Detach Document Set from Project** (then shown only in Recent Documents after reopening). |
| **Test Set** | Configure and test; removed on project close and put in Recent Documents. |
| **Attached Test Set** | Test set attached to the project; shown every time the project opens. |
| **Selection** | Listed as providing separation, classification and extraction benchmarks (same wording as Benchmark Set). |
Toolbar (availability depends on set type):
| Button | Notes |
|---|---|
| **Open Document Set**, **Recent Document Sets** | All sets. |
| **Reload** | Classification, Extraction, Table Extraction, Test, Benchmark sets; discards unsaved changes. |
| **Refresh** | New Samples: picks up recently added documents. |
| **Save Document Set** / **Save Selected Documents** | Save changes. |
| **Table Training** | Table Extraction Set. |
| **Train for Classification / Train for Separation & Classification**, **Train for Extraction**, **Train for Table Extraction** | Add to / train sets. |
| **Edit Training Document**, **Resolve Conflicts** | Extraction Set; Resolve Conflicts compares conflicting documents and fixes field data. |
| **Import Documents from Extraction Online Learning** / **Import Documents from Classification Online Learning** / **Import Documents from Online Learning** | New Samples; opens **Import Extraction Online Learning Data** or **Import Classification Online Learning Data** to import into a training directory; disabled when the subset has no training documents. |
| **Select All** | Select all documents in view. |
| **Runtime Script Events** > **Configure** | Test Set only: configure and test runtime script events (see Scripting Help). |
| **List View**, **Hierarchy View**, **Thumbnail View** | Views. |
| **Choose Details** | Test and Benchmark sets: pick fields shown as List View columns. |
| **Document Filter** | Predefined or custom filter. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/r_DocumentsWindow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_Toolbar_DocumentsWindow.html

## Document set and subset shortcut menus
Document set menu (varies by set):
| Item | What it does |
|---|---|
| **Close** / **Reload** | As on the Ribbon; Selection cannot be reloaded; New Samples only refreshed. |
| **Convert New Samples Database** | New Samples only: converts a New Samples database from an upgraded project with online learning to the new document set format. |
| **Create Document Subset**, **Clear Selection** | Subset creation; clear documents from the set. |
| **Detach Document Set from Project** | Detach a benchmark or regular set. |
| **Use as Classification Training Set**, **Use as Extraction Training Set**, **Use as Table Extraction Set**, **Use as Test Set** | Convert the set to that role. |
| **Sort Documents on Disk by Class** | Benchmark set: sorts documents by assigned class and stores them in class-named folders created where the documents physically are. Required to compare assigned class with project classification in a classification benchmark. |
| **Upload Benchmark Set to Server for TotalAgility Studio – Classification** | Makes the benchmark set available in TotalAgility Studio Classification. |
| **Remove Quick Classification Benchmark Set from Server** | Removes it from Studio Classification. |
Document subset menu:
| Item | What it does |
|---|---|
| **Use as Default Document Subset** | For the Extraction Set, the default subset receives all newly added training documents. |
| **Exclude Subset from Training** / **Include Subset for Training** | Toggle a subset's use in training. |
| **Add Documents**, **Rename**, **Duplicate**, **Clustering**, **Remove** | Remove leaves files on disk. |
| **Copy & Split** | Opens **Copy & Split Subset** to split a subset into smaller subsets. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_ShortcutMenu_DocumentsWindow.html

## Documents window views: List, Hierarchy, Thumbnail
**List View** (flat). Columns (choose via **Choose Details**):
| Column | Notes |
|---|---|
| **Filename** | Asterisk marks unsaved changes; cannot be hidden. |
| **Use** | Include/exclude-for-training state (training sets). |
| **Trained** | Whether used for dynamic training; No if used only for another kind of extraction online learning; blank if excluded or not yet trained. |
| **Layout ID** | Integer; documents with the same layout (e.g. same vendor) share an ID. |
| **Conflicts** | Fields with a conflict. |
| **Validation Information** | Whether validation information exists. |
| **Classification Result** / **Confidence** | Classifier output; may differ from Assigned Class. |
| **Assigned Class** | Assigned class; cannot be hidden. |
| **Fallback Reason** / **Fallback Engine Name** | Why / which fallback recognition engine was used (add the column to see it). |
| **Resolution (DPI)** / **Dimensions (px)** / **Color Depth** | Color depth values: N/A (text, PDF, protected documents), 1 (black and white), 8 (grayscale), 16/24/32/64 (color), - (not loaded). |
**Gotchas:** (pre-2026.4 data) document sets from projects created before 2026.4 show - for resolution, dimensions and color depth. Select each document to load it, or close the set and reopen it with **Source files** to rebuild the XDoc. Selecting such a document marks it modified; save the set to keep the values.
Document shortcut menu (List View; Hierarchy and Thumbnail views have similar menus, differences below): **Show Document**, **Add to Training Set of Selected Class (Classification)** (adds, assigns the selected class and confirms), **Add to Training Set of Selected Class (Extraction)** (opens **Edit Document**), **Add to Training Set of Selected Class (Table Extraction)** (runs recognition and table detection on demand if missing), **Edit Fields** (test/benchmark sets), **Assign Class**, **Rename**, **Delete**, **Recognize** (choose recognition engine), **Detect Tables**, **Classify**, **Extract**, **Process**, **Convert to Black & White**, **Clear Data**, **Load Data** (reads the XDoc; required for sorting, filtering and benchmarks), **Resolve Conflicts** (only when a conflict exists), **Open in XDoc Browser**.
- **Rename** (XDoc): saves the document set automatically (with any other changes); in a training set you must retrain for it to take effect; XDoc names must be unique.
Differences: Hierarchy View has no top-level **Edit Fields**, **Rename** or **Delete** (uses the **Edit** submenu instead); Thumbnail View has no **Edit Fields**, **Rename**, **Delete** or **Convert to Black & White**.
**Hierarchy View** (Test and Benchmark sets only): documents as XDocuments (.xdc) expandable to pages; hyphen for irrelevant/empty columns. Document **Edit** submenu: **Cut**, **Paste**, **Copy**, **Delete**, **Add Document Before**, **Add Page**, **Merge**, **Normalize Source File Structure** (converts image sources to TIFF; text and PDF cannot be normalized), **Split** (selected page starts the new document). Page **Edit** submenu: Cut, Paste, Copy, Delete, **Create Document**, **Add Page(s) Before**, Split, **Rotate Left**, **Rotate Right**. Edit is not available for PDF documents.
**Thumbnail View**: one thumbnail per page with document boundaries; **Assign Class** list per document. Page hover toolbar: **Rotate Left**, **Rotate Right**, **Move Left**, **Move Right**, **Delete Page**, **Split Document**. Page right-click: **Create Document** (new document at end of the job with selected pages and documents), **Ignore for Classification and Separation** (excludes the document from classification and separation training).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_FlatView_DocumentsWindow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_HierarchyView_DocumentsWindow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_ThumbnailView_DocumentsWindow.html

## Create, open, save a project; Transformation Designer options; project details
Create: prerequisite: an active TotalAgility connection. **Project** tab > **File** group > **New Project** > **Name**, **Select category** (new categories are added in TotalAgility Designer / Advanced Studio) > **OK**. Result: an empty shared project with default settings. A classification training set can speed up building the class hierarchy.
Open: **File** > **Open Project** > **Select category** (Default: Default Category) > **Select project** (a revision or a released version of a shared, classification or extraction project) > **OK**.
Save: **File** > **Save Project**. Saves a new revision; the previous revision is no longer available. Saving only creates revisions; release versions are created in Advanced Studio. An asterisk in the title bar marks unsaved changes. To copy a project, export it under a different name.
Options: **File** > **Options** > **Transformation Designer Options** > **Language**: only English and Japanese. Restart required after a language change.
Project details (select root **Project** node; mostly read-only): **Project path**, **Project category**, **Project name**, **Project version** (Transformation Designer version last saved with), **Project type** (shared, or classification- or extraction-specific), **Number of classes** (includes child classes), **Project protection** (not activated, protected, or not protected), **Description** (editable, saved as you go), **Set read password**, **Set write password**.
**Gotchas:**
- First open of a project created before 2026.4 loads the extraction.dat file, which must be upgraded to updated encryption (better performance): just save the project.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_CreatingAStandardProject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_OpeninganExistingProject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_SavingaProject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_ConfigureProjectOptions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/t_ViewingProjectDetails.html

## Export to / import from a file-based project
Export (database project to file-based project under another name; prerequisites: classification and extraction set up): **File** > **Export To File-Based Project** > **Export Project** window: **Name**, **Root Folder** (type or Browse), **Full project path** (read-only, Root Folder + Name) > **OK**.
Import (file-based project into the TotalAgility database; prerequisite: no project open): **File** > **Import File-Based Project** > **Import Project** window:
| Setting | Values |
|---|---|
| **Name** | Project name. |
| **Project file** | Path to the project file. |
| **Project type** | **Extraction Group** or **Shared Project**. |
| **Select category** | Existing category (add new ones in Advanced Studio). |
The imported project opens automatically.
**Gotchas:** file format and extension of a file-based project: Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_ExportingaProject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_ImportFileBasedProject.html

## Read and write protection (passwords)
Set on the root **Project** node: **Set read password** (opens **Read Protection Password**: **Enter new password**, **Re-enter new password**; any alphanumeric characters) and **Set write password** (opens **Write Protection Password**: **Enter old password** blank the first time, **Enter new password**, **Re-enter new password**). Save the project afterwards.
| Read pw | Write pw | Result |
|---|---|---|
| Not set | Not set | Full edit |
| Not set | Correct | Full edit |
| Not set | Wrong | Does not open |
| Not set | Cancel | Read-only |
| Correct | Not set | Full edit |
| Wrong or Cancel | any | Does not open |
| Correct | Correct | Full edit |
| Correct | Wrong | Does not open |
| Correct | Cancel | Read-only |
- Read password is asked first, then write password.
- Best practice: read-protect projects with secure data (training documents, sample data); write-protect projects ready for production.
**Gotchas:** without a read password, users can still save a copy of a write-protected project.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_ReadandWriteProtectingaProject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/t_ViewingProjectDetails.html

## Project protection (encrypt training documents)
Encrypts all existing training documents; the project stays fully functional but users cannot see training images or text by any means, including script.
**Where:** **File** > **Protect Project** > **Create Password** window: **Password**, **Confirm password** (10 to 64 characters; spaces and special characters allowed; needed to unprotect). Undo: **File** > **Unprotect Project** > enter **Password** > **OK** > then **Release Project**.
Allowed in a protected project: select/unselect/delete protected documents (shown with a lock icon; dummy image, illegible text, no meaningful XDoc Browser or tooltip text); add your own unencrypted documents (sets may mix both); add/remove/rename classes, fields, locators; train the project; benchmark with non-protected documents.
Not allowed on protected documents: test extraction, recognition, classification, processing, Extraction Benchmark, clustering, resolving conflicts between a protected and a non-protected document (only fix: delete the protected one), converting a Training Set into a Test Set. If a set mixes protected and unprotected documents none of these actions work on that set; a set with only unprotected documents allows all.
Locators: **Advanced Zone Locator**: no protected sample, no anchors or anchor/zone properties on protected samples, Zone Wizard disabled, Test button disabled. **Table Locator**: no protected sample, Test button disabled. Clustering on a fully encrypted training set is impossible; on a mixed set only unencrypted documents are clustered.
**Gotchas:**
- Cannot protect a project with external training sets: make them internal or remove them first.
- Documents added after protection are not encrypted.
- Wrong unprotect password locks the project for five seconds. Back up the project before unprotecting.
- Protected projects are not supported by the Project Merge Tool (neither as source nor destination).
- **Convert to Black & White** is disabled for protected projects.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ProjectProtection/c_ProjectSecurity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ProjectProtection/c_ProtectaProject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ProjectProtection/t_ProtectaProject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ProjectProtection/t_UnprotectaProject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ProjectProtection/c_LocatorsandProtectedProjects.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ProjectProtection/c_TrainigDocumentsandProtectedProjects.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_DocumentsTab.html
