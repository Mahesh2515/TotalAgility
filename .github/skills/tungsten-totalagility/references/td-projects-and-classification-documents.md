# Transformation Designer: projects and classification, Documents

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Documents window views (List, Hierarchy, Thumbnail)
- List View columns, sorting and filtering
- Opening a document (Document Viewer, Windows Explorer, XDoc Browser)
- Custom document set for testing (Open Document Set)
- Document subsets: create, default, duplicate, split, rename, save, remove
- Adding, deleting, copying and moving documents; multiple open sets

## Documents window views (List, Hierarchy, Thumbnail)
The Documents window shows a document subset in one of three views; switch with the view buttons on the Documents window toolbar after selecting a document set and subset (the most recently opened subset is selected by default).
**Where:** Documents window > select set in left pane > subset > **List View** / **Hierarchy View** / **Thumbnail View**

| View | Used for | Actions available |
|---|---|---|
| **List View** | Testing; extraction, classification and separation benchmarks | Customize, sort and filter columns; Recognize, Classify, Extract, Process (classify+extract in one step); clear or load classification/extraction data; add to Classification Set / Extraction Set of selected class; open in Windows Explorer, Document Viewer, XDoc Browser |
| **Hierarchy View** | Testing runtime script events; testing document separation | Same document actions as List view plus normalize the source file structure. The **Root Folder** corresponds to the Project in the Project Tree |
| **Thumbnail View** | Classification and separation restructuring, testing content operations | Classify a document, delete page, merge documents, split document, move page, rotate page |

**Gotchas:**
- **Hierarchy View** is only available for test sets or benchmark sets AND only when the default document subset is selected; with any other subset the toolbar button is unavailable.
- Rule of thumb repeated across task pages: use Hierarchy View when testing separation, otherwise List View.
- Thumbnail View offers only a subset of the Hierarchy view's content editing operations: **Delete Document**, **Add Page**, **Merge with Previous Document** (the page lists Delete Document twice).
- Sorting is not possible in Thumbnail View; filter by class with the custom filter instead.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DocumentSetViews.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SwitchingtheDocumentSetView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DocumentsFlatView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DocumentsHierarchyView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DocumentsThumbnailView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_CEBPM_EditaBatchintheThumbnailView.html

## List View columns, sorting and filtering
Add field data as columns to see at a glance whether documents extracted correctly.
**Where:** Documents window > **List View** > toolbar **Choose Details**; Filter list on the toolbar

**Choose Details** columns:
| Column | Default |
|---|---|
| **Filename** | Selected |
| **Classification Result** | Selected |
| **Confidence** | Selected |
| **Assigned Class** | Cleared |
| **Fallback Reason**, **Fallback Engine Name**, **Resolution (DPI)**, **Dimensions (px)**, **Color Depth** | Not stated |
| Every field in the project | Not stated |

Per selected column: **Move Up**/**Move Down**, **Width of selected column (in pixels)** (default 150), **Sort type of selected column** (default Text; choose a numeric/date/percentage-appropriate type otherwise sorting is alphabetical).

Sorting: default order is ascending by file name; clicking a header sorts descending, clicking again ascending. One column at a time only.

Filtering (Filter list on toolbar):
- Training sets: filter by class selected in the Project Tree (updates as you navigate), show only documents with no assigned class, show only one assigned class, or **<custom>**.
- Test and benchmark sets: only **<custom>** filters (class/extraction info not available).
- Remove with **<no filter>**.

Custom filter (**Create a Custom Filter** window, opened from the button next to the Filter list after choosing **<custom>**): one entry per visible column (including custom columns). an asterisk is a wildcard for one or more characters at start or end only ("United" + asterisk, "G" + asterisk, asterisk + "y" work; a wildcard in the middle such as A-asterisk-Computing does not). Filters are case sensitive. **Save** applies, **Clear** wipes settings, **Reset** reverts to last saved.
**Gotchas:**
- Default columns cannot be removed; extra columns can be added for custom document sets only, never for training document sets.
- Sorting and filtering need classification/extraction data loaded: select all, right-click > **Load Data** first.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_CustomizingColumnsintheFlatView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SortingColumnsintheFlatView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_FilteringColumnsintheFlatView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_CreatingaCustomFilterintheFlatView.html

## Opening a document (Document Viewer, Windows Explorer, XDoc Browser)
From the List or Hierarchy view, right-click a document:
- **Show Document** (or double-click): opens the Document Viewer window; depending on other open windows it may appear as the Table Viewer or Zone Viewer.
- **Open in Windows Explorer**: opens Explorer with the file highlighted.
- **Open in XDoc Browser**: opens Tungsten TotalAgility - XDoc Browser; use it to view and copy document object names to call from script (see the Scripting Help for script events).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_OpeningaDocumentintheDocumentViewer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_OpeningaDocumentinWindowsExplorer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_OpeningaDocumentinXDocBrowser.html

## Custom document set for testing (Open Document Set)
Load a folder of documents as a test set; optionally build subsets, assigned classes and the class hierarchy from subfolders.
**Where:** Documents window toolbar > **Open Document Set**
Source file types: images (*.tif, *.jpg, *.png), text (*.txt), PDF (*.pdf). Source files are turned into XDocuments (*.xdc) holding layout information (words, geometry, fonts, location, lines, logos, textures) used by extraction.

| Setting | Default | Notes |
|---|---|---|
| **Path** | - | Folder with the documents |
| **File Type** > **Automatic** | Selected | Loads the richest available: folder.xfd first, then *.xdc, then image or text. If *.xdc is in the parent and *.tif in subfolders, only *.xdc show. Folders shown only if folders are enabled in project settings |
| **Batch (Folder.xfd)** | - | Loads an XFolder hierarchy |
| **XDocuments (*.xdc)** | - | Loads all XDocuments |
| **Source files**: **Image files (*.tif, *.jpg, *.png)** / **Text files (*.txt)** / **PDF files (*.pdf)** | Cleared / Selected / Cleared | One or more |
| **Include subdirectories** | Cleared | Only if Path has subfolders |
| **Create subset for each subdirectory** | Cleared | Subset per subfolder, named after it |
| **Assign subdirectory as class for each document** | Cleared | Subfolder name becomes assigned class |
| **Create classes in Project Tree** | Cleared | Needs both settings above; subfolder names become classes (Path folder itself is not added) |

**Gotchas:**
- If a document set already exists for the folder, no settings are available; changing the file type of an existing set overwrites it.
- Missing document set folder: Cancel adds a dummy read-only training set so you can re-map the path; OK tries to recreate the folder, and if that fails the project cannot be loaded.
- A newly opened set is not saved in the project's list unless you right-click > **Attach Document Set to Project**; otherwise it appears under recent documents.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AddingaCustomDocumentSet.html

## Document subsets: create, default, duplicate, split, rename, save, remove
Subsets let one document set serve several purposes without duplicate sets. Right-click commands:

| Command | Notes |
|---|---|
| **Create Document Subset** (on set header) | Added at bottom; set marked with * until saved |
| **Use as Default Document Subset** | Online learning documents marked during Validation go to the default subset of training sets; drag-drop into an unpinned set lands in its default subset |
| **Duplicate** | Reference copy within the same set (files not copied); test sets only |
| **Copy & Split** | Opens **Copy & Split Subset**: two new subsets. **Split type to add documents to the first subset**: **Percentage of documents per class** (1-100) or **Number of documents per class** (integer > 1; if larger than a class's count, all of that class goes to the first subset). Unclassified documents count as one class. Names mandatory, follow naming conventions |
| **Rename** | Name becomes editable |
| **Save Selected Documents** (toolbar) | Saves subset changes |
| **Remove** | Confirm Yes; files stay on disk |
| **Close** (on a document set) | Removes a custom set from the list; files stay on disk |

**Gotchas:**
- Copy & Split not allowed for Selection or New Samples document sets; requires at least two subsets in the set.
- Duplicate only for test sets because other set types track document information.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SettingaDefaultDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AddingaDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_DuplicatingaDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SplittingaCopiedDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_RenamingaDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SavingaDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_RemovingaDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_RemovingaDocumentSet.html

## Adding, deleting, copying and moving documents; multiple open sets
- **Add Document** (subset shortcut menu): browse and add files. Or drag files from Windows Explorer onto a subset. Changed items marked with * until saved.
- Alternative for training: **Add to Training Set of Selected Class (Classification)** / **(Extraction)** assigns the Project Tree class automatically, so the document is confirmed and trained immediately.
- **Delete** (document shortcut menu, multi-select allowed): confirm Yes; the page says the document is permanently deleted.
- Copy: drag documents to a subset in another set. Move: hold Shift while dragging. A grey overlay shows the drop target.
- Pin a set open with **Auto Hide** (pin icon) to keep several sets open and compare or move documents; only one set is open by default.
**Gotchas:**
- Dropping within the same document set is always a move, never a copy.
- If the target set is not pinned open, documents go to its Default subset.
- Unsaved changes must be saved or discarded before moving or copying.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AddingDocumentstoaDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AddingDocumentstoaDocumentSubsetUsingDragandDrop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_DeletingDocumentsfromaDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_CopyingDocumentsusingDragandDrop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_MovingDocumentsusingDragandDrop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_WorkingwithMultipleDocumentSets.html
