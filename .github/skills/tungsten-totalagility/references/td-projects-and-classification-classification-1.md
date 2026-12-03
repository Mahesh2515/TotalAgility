# Transformation Designer: projects and classification, Classification (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Thumbnail View editing (classify, delete, merge, split, move, rotate)
- Testing documents: Recognize, Classify, Extract, Process, Clear Data, Load Data
- Assign Class to documents
- Adding test documents to training sets of the selected class
- Clustering (concept)
- Configure and perform clustering (Clustering window)
- Preliminary tests (classification, extraction, combined)
- Classification overview and techniques
- Project-level vs class-level classification
- Configure project-level classification (Project Settings > Classification)
- Classes and the class tree
- Work with classes (add, rename, move, delete)
- Bulk edit multiple classes
- Class details groups
- Class Details > Classification group: other settings
- Define the default classification result
- Classification order of processing

## Thumbnail View editing (classify, delete, merge, split, move, rotate)
Restructure documents (fix separation and page order) so the Classification Set is correct; incorrect classification or separation in a training set degrades results.
**Where:** Documents window > **Thumbnail View**

| Task | How |
|---|---|
| Classify | Select document, choose class in the **Classification** list |
| Delete page | Right-click page > **Delete Page** > confirm OK |
| Merge | Right-click the wrongly split document or page > **Merge with Previous Document** |
| Split | Select first page of the new document > vertical toolbar **Split Document**; new document holds that page and all following pages |
| Move page | Vertical toolbar **Move Left** / **Move Right** (one position per click) |
| Rotate page | Vertical toolbar **Rotate Left** / **Rotate Right** (90 degrees) |

**Gotchas:**
- A split must be saved manually.
- Rotating a document in a document set only rotates it in memory.
- Misoriented documents cannot be classified or extracted successfully.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ClassifyingaDocumentusingtheThumbnailsView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_DeletingPagesusingtheThumbnailsView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_MergingDocumentsusingtheThumbnailsView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SplittingaDocumentusingtheThumbnailsView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_MovingPagesusingtheThumbnailsView.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_RotatingDocumentsusingtheThumbnailsView.html

## Testing documents: Recognize, Classify, Extract, Process, Clear Data, Load Data
Run the runtime steps on selected test documents from the List or Hierarchy view (right-click the selection; **Select All** or Ctrl + A selects all).

| Command | Effect |
|---|---|
| **Recognize** > submenu engine | OCR with the chosen recognition engine; needed before classification can be tested |
| **Classify** | Classifies; results shown next to each document or in the **Classification Results** window |
| **Extract** | Extracts (after recognition and classification succeed); results in the **Extraction Results** window |
| **Process** | Classification and extraction in one step; results in both results windows |
| **Clear Data** | Removes classification and extraction results; do this after changing configuration so you test from a clean start |
| **Load Data** | Loads existing classification and extraction results; needed for benchmarks, sorting and filtering |

**Gotchas:** Use Hierarchy View when testing separation. Recommended: a custom document set with several suitable test documents.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_PerformingOCRforDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ClassifyingDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_PerformingExtractionforDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ProcessingDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ClearingClassificationandExtractionDatafromDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_LoadingClassificationandExtractionDatafromDocuments.html

## Assign Class to documents
Documents in the Classification Set, Extraction Set and benchmark sets need an assigned class: training uses it, and benchmarks compare classification results against it.
**Where:** Ribbon **Documents** tab > **Document** group > **Assign Class** (also shortcut menu, or Ctrl + H); an **Assign Class** pane opens next to the view; type the class name. Select no class to remove.
**Gotchas:**
- Documents without an assigned class are not included in online learning until fully processed.
- Assigned documents are extracted using the locators and fields of that class.
- Before generating a classification or separation benchmark, store the assigned class structure on disk with **Sort Documents on Disk by Class** (Benchmark Sets shortcut menu).
- Assigned class survives converting a benchmark set to a test set: it is stored in the XDocument (*.xdc) but hidden for test sets, and reappears on converting back.
- In a benchmark set you can also assign classes from the Hierarchy View.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AssigningaClasstoDocuments.html

## Adding test documents to training sets of the selected class
Promote good test documents into training sets. Select the target class in the Project Tree first, then right-click the documents.

| Command | Views | Result |
|---|---|---|
| **Add to Training Set of Selected Class (Classification)** | List, Hierarchy | Added to the default subset of the Classification Set |
| **Add to Training Set of Selected Class (Extraction)** | List, Hierarchy | **Edit Document** window opens to set extraction values; documents go to the default subset of the Extraction Training Set |
| **Add to Training Set of Selected Class (Table Extraction)** | List or Thumbnails view only | Added to the default subset of the Table Extraction Set; then open each in the Edit Training Document window to specify columns and layout |

**Gotchas:** Extraction add requires the project to be configured for extraction online learning; table add requires the class to have table detection enabled.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AddingDocumentstotheSelectedClassforClassificationTraining.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AddingDocumentstotheSelectedClassforExtractionTraining.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AddDocumentstotheSelectedClassforTableExtractionTraining.html

## Clustering (concept)
Clustering groups a collection of unknown documents into labeled groups by layout or content, with the user confirming documents and labelling clusters over several iterations; the tool learns from each confirmation.
- Layout clustering: forms, invoices (consistent layout); also use it when the structure is unknown.
- Content clustering: emails, letters, contracts, general correspondence.
- Type is chosen on the **Configure** tab of the **Clustering** window.
- Lifecycle: unclustered > unlabeled clusters > labeled clusters; remaining documents are assigned to existing or new clusters.
- Output: documents in a directory structure matching cluster names, usable as a custom document set for: training an established project, training plus new classes for an existing project, or training plus a complete class hierarchy for a new project.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DocumentsandClustering.html

## Configure and perform clustering (Clustering window)
Organises unsorted documents into labeled clusters, optionally creating project classes from them. Supported only for test sets, benchmark sets and training sets.
**Where:** Documents window > right-click the document subset > **Clustering**. Tabs: **Configure** > **Identify** > **Review** > **Assign**.

**Configure** tab:
| Setting | Default | Notes |
|---|---|---|
| **Use project class names** | Selected | Project class names become cluster labels |
| **Cluster documents with no assigned class only** | Selected | Ignores documents with an assigned class (faster; explains count discrepancies). Clearing it overwrites existing classification results |
| **Are most of the documents unstructured?** | **No/Unknown (cluster based on layout)** | **Yes (cluster based on content)** needs recognition results (error suggests **Recognition on-demand** otherwise); layout clustering needs an image component (error otherwise) |
| **Recognition on-demand** | Cleared | Runs recognition before clustering when full-text results are missing; documents without recognition content cannot be clustered, so best practice is to select it unless recognition was done earlier. (The page says it is enabled only with layout clustering yet describes it for content clustering: contradictory) |
| **Minimum cluster size** | 10 | Minimum documents for a valid cluster |
| **Minimum confidence** | Not stated | Classification confidence needed before a document is assigned to a cluster |

Then **Start Clustering**.

**Identify** tab: three documents shown per iteration; for each, enter or pick a label in **Assign a cluster**, or **Confirm** a suggested cluster / **Assign** a different one; **Continue Clustering** for the next round. Statistics: **Total documents**, **Confirmed documents** (for layout clustering includes automatically confirmed ones), **Unconfirmed documents**, **Remaining documents**, **Labeled clusters**, **Unlabeled clusters**. Filters: **No filter** (default), **Unconfirmed documents for labeled clusters**, **Documents in unlabeled clusters**, **Unclustered documents**.

**Review** tab: all documents with cluster and status. Pick a **Cluster Label** for unlabeled clusters and unclustered documents; **Confirm** or **Reassign** unconfirmed documents; **Update Clustering** re-runs and then loads the **Assign** tab.

**Assign** tab:
| Setting | Default | Notes |
|---|---|---|
| **Create project classes from cluster labels** | Cleared | Creates a Project Tree class per labeled cluster; disabled for read-only projects |
| **Minimum content confidence** | 0 | Content-clustering confidence below this is excluded |
| **Minimum layout confidence** | 0 | Layout-clustering confidence below this is excluded |
| **Confirmed documents** | Selected | Assign manually confirmed documents |
| **Unconfirmed documents** | Selected | Assign unconfirmed documents of labeled clusters if they meet minimum confidence |

**OK** writes cluster labels as the documents' classification result (and new classes if chosen).
**Gotchas:** Labeling a cluster auto-confirms its members under layout clustering only; content clustering always needs manual confirmation.

Keyboard shortcuts:
| Key | Action | Identify | Review |
|---|---|---|---|
| Ctrl + Left/Right Arrow | Pages within a document | Yes | Yes |
| Ctrl + Up/Down Arrow | Between documents | No | Yes |
| F1 | Help in browser | Yes | Yes |
| F5 | Start or continue clustering | Yes | Yes |
| F6 | **Ignore** (no classification result after clustering) | No | Yes |
| F7 | Confirm document | Yes | Yes |
| F8 | Reassign to another cluster | Yes | Yes |
| Tab / Enter | Next field / accept list entry and move on | Yes | Yes |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ConfiguringandPerformingClustering.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_ClusteringKeyboardShortcuts.html

## Preliminary tests (classification, extraction, combined)
Run before benchmarks, from the Documents window in **List View** with a document subset selected, then **Process** tab:
| Test | Commands | Results window |
|---|---|---|
| Classification | **Classify** submenu: **Classify Selection**, **Classify Documents Recursively** | Classification Results |
| Extraction | **Extract** submenu: **Extract Selection**, **Extract Documents Recursively**, **Extract Selected Documents without Validation** | Extraction Results |
| Classification + extraction | **Process** submenu | both |
Simulating Transformation Server (everything except document separation): right-click **Process**, **Process Batch** on the ribbon, or Shift + F7. Iterate by changing the class hierarchy, Classification Set, class instructions, fields and locators; after changing the training set retrain (Train Extraction on the **Process** tab).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TestingandOptimizingaProject/c_PreliminaryTesting.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TestingandOptimizingaProject/t_PreliminaryClassificationTesting.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TestingandOptimizingaProject/t_PreliminaryExtractionTesting.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TestingandOptimizingaProject/t_PreliminaryCombinedClassificationandExtractionTesting.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TestingandOptimizingaProject/c_OtherPreliminaryTests.html

## Classification overview and techniques
Classification assigns a document to a class (document type) from the project class hierarchy; without it extraction or archiving is impossible. Methods: layout, content, generative AI; the order of processing decides the final result.
- Training: assign sample documents per class in the Classification Set (optionally clustered first), train, then test. Training documents are not needed at runtime; the project holds the learned features.
- Classification Online Learning collects training documents in production: documents manually classified during Validation are added to the Classification Set until the maximum number is reached.
- Generative AI classification collects no training documents; the LLM uses the class description.
- A document is classified only if its confidence is greater than or equal to the configured thresholds.
- Fields defined at project level: extraction results can classify a document (e.g. by bar code).
**Gotchas:** Retrain after changing classifier properties or adding/deleting training documents. If a document type in an extraction group is renamed, deleted or moved in Advanced Studio, the Transformation Designer project must be updated. Layout Classifier and Adaptive Feature Classifier both learn by example (definition of categories, sample set, feature extraction and learning, classification, incremental learning).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_SetUpClassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_ManualvsAutomaticClassificationTechniques.html

## Project-level vs class-level classification
Project level (Project Settings > **Classification** tab) defines the default result, evaluation type, and whether layout / content / generative AI classification is used with project-wide thresholds and classifier properties. Class level (class Details) selects which enabled methods each class uses and refines them.
**Gotchas:** A method enabled at project level is not used by a class unless also enabled at class level. Content and layout classification are enabled by default at project level.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_ProjectVSClassLevelClassification.html

## Configure project-level classification (Project Settings > Classification)
**Where:** **Project** tab > **Configuration** group > **Project Settings** > **Classification** tab (or Ctrl + P).

| Setting | Values / default |
|---|---|
| **Default classification result** | Class used when nothing else is determined. Default: unclassified |
| **Classification evaluation** | **Automatic evaluation** (default; confidence and distance; multipage docs classified page by page, stops at first classified page) or **Script implemented evaluation** (same page loop, your script evaluates results, breaks the loop and sets the result) |
| Layout: **Classification behavior** | **Classify first page only** (default), **Classify each page**, **Do not use layout classification** |
| Layout: **Minimum confidence** | Default 70 |
| Layout: **Minimum distance** | Best vs second best. Default 10 |
| Layout: **Layout Classifier** | **Properties** (opens Layout Classifier Properties), **Reset** (removes classifier) |
| Content: **Training behavior** | **Train first page only** (default; first page not ignored), **Train all pages** (excluding ignored pages) |
| Content: **Classification behavior** | **Classify first page only** (default), **Classify each page**, **Classify all pages at once** (merges text of all pages), **Do not use content classification** |
| Content: **Content Classifier** | **Adaptive Feature Classifier** (default, learn by example) or **Text Classifier** (deprecated; old projects only); **Properties** / **Reset** |
| Content: **Minimum confidence** | Default 50 |
| Content: **Minimum distance** | Default 10 |
| Content: **Active Classifier** | **Both** (default; content classifier + class instructions; subtree runs within content classifier), **Content Classifier only** (plus subtree; no instructions), **Instruction Classifier only** (no subtree) |
| Gen AI: **Classification behavior** | **Number of pages for classification** (default 1 page) or **Do not use Generative AI classification** (default selected) |
| Gen AI: **Run before other classifiers** | Default cleared |
| Gen AI: confidence threshold | Default 90; projects from earlier versions get 0 to keep behaviour (the table repeats the label **Run before other classifiers** for this row) |

**Gotchas:**
- **Script implemented evaluation** cannot be combined with class-level classification; selecting it ignores previous settings.
- Layout **Minimum confidence** must be lower than any class-level layout threshold.
- Ignore pages for training via the Document Viewer Thumbnails view. Switching to **Train all pages** later requires retraining (recognition then runs on all pages). Training behaviour also applies to Classification Online Learning.
- **Do not use layout classification** does not stop the page classifier of trainable document separation; it controls classification after separation.
- **Do not use content classification** avoids OCR on demand when only layout is used, and also disables instructions and subtree classification. Instructions follow the content classification page restrictions.
- **Instruction Classifier only** with no instructions configured effectively disables content classification.
- **Reset** on the layout classifier: classes with layout enabled fall back to content classification.
- Gen AI runs only if earlier methods give no confident result (unless **Run before other classifiers**); classes must also enable Gen AI in class details.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_ConfigureProjectLevelClassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_DefiningtheDefaultClassificationResult.html

## Classes and the class tree
Classes represent document types in a parent-child hierarchy; children inherit settings unless overridden. Each class can hold classification, separation and extraction settings. Root = **Project Class** (global, rarely a valid result).
- Class contents (fields, locators, validation methods, instructions) are hidden by default; toggle with **Show Class Details** / **Hide Class Details** icon next to the class.
- Selecting a class opens its Details window (general settings, redirection, subtree classification, document separation, OCR profile).
- A changed class icon indicates class settings such as default class or not-a-valid-result.
- Multi-select for delete/move; moving multiple classes only to the same hierarchy level. Selecting a child item (e.g. a locator) implies selecting its class (the Classification training set then shows that class's documents).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_ClassesandtheClassTree.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/ManageClasses/c_ManageClasses.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/ManageClasses/t_ViewingClassContents.html

## Work with classes (add, rename, move, delete)
**Where:** Project Tree + Ribbon **Design** tab.
- Add: select location > **Create** group > **Add Class**; name per naming conventions; enter a **Description** at the bottom of Details.
- Rename: **Edit** group > **Rename** (or F2).
- Move: **Cut** / **Paste** (large projects) or drag-and-drop (an arrow shows allowed drop location).
- Delete: **Edit** group > **Delete** > OK.
**Gotchas:** Deleting a class deletes all its contents: child classes, locators, fields, validation rules, structure rules, instructions, validation forms and associated scripts. Afterwards remove orphaned global formatters/validation methods. Save the project after changes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_WorkWithClasses.html

## Bulk edit multiple classes
Select the **Classes** collection item and click **Show Classes in Multi-Selection** (or double-click it), or Ctrl/Ctrl+Shift select classes in the Project Tree. The Details window shows a grid: fixed **Class** column, scrollable settings columns, and an editable top row applied to all selected classes (e.g. change recognition profile for many classes at once). Double-click a grid cell to edit one class.
**Gotchas:** Child classes of top-level classes are not shown; select the parent's **Classes** collector to see them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/ManageClasses/t_BulkEditingMultipleSelectedClasses.html

## Class details groups
Details window per class; a subset is available for all classes via the **Project Class**. A Show Script icon (top right) opens the Script Code window; multiple lines on the icon mean the class has script code. A Validation Form Layout button appears if the form was customised.
Groups: **Classification**, **Subtree Classification**, **Trainable Document Separation**, **Standard Document Separation**, **Classification Thresholds**, **Natural Language Processing**, **Table Detection**, **Key-Value Pairs Extraction**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_ConfigureClassDetails.html

## Class Details > Classification group: other settings
| Setting | Default | Notes |
|---|---|---|
| **Monitor this class for Document Separation & Classification Online Learning** | Cleared | Classification Groups only (no effect in Extraction Groups). Enabled only if a train-for-layout or train-for-content setting is on AND online learning is on in Advanced Online Learning Options |
| **Valid classification result** | Selected | If cleared and the class wins, its parent becomes the result; no parent = unclassified. Useful for base classes holding common fields/locators |
| **Available for manual classification** | Selected | Controls class list for manual classification; Advanced Studio classification group settings take precedence. A document classified to a hidden class still lists that class |
| **Redirect to class** | No redirection | Replace result with another class at the same confidence; applied exactly once per document, cannot be chained. With class-level thresholds, the target class's thresholds decide confident/unconfident |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_ConfigureClassSettingsClassificationGroupGeneralSettings.html

## Define the default classification result
**Where:** **Project** tab > **Configuration** > **Project Settings** > **Classification** tab > **Default classification result** list. Unclassifiable documents get this class (useful when extraction must run even if classification fails); the class icon changes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_DefiningtheDefaultClassificationResult.html

## Classification order of processing
Order when all enabled and training documents exist: 1 layout, 2 content, 3 generative AI. A disabled classifier or one without training documents is skipped; processing stops at the first confident result. If all fail, the document is marked invalid.
- Layout needs no recognition results. Content classification triggers recognition and includes the top-level content classifier, subtree classifiers and instructions.
- Hierarchical rules for child classes always run and cannot be disabled (e.g. **Single child wins over its parent**, **Parent represents competing children**).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_ClassificationandtheOrderofProcessing.html
