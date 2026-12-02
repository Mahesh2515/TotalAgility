# Transformation Designer: online learning and benchmarks

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Selection and New Samples document sets
- Upgrading pre-2026.4 projects: training set and New Samples conversion
- New Samples (online learning): refresh, import, download
- Improve via the Selection document set
- Online learning overview and enabling
- Separation and classification online learning
- New Samples import and project life cycle
- Extraction online learning (concept)
- Configure extraction online learning
- Dynamic knowledge bases and the New Samples life cycle
- Automatically flag documents for extraction online learning
- Value coordinates for online learning

## Selection and New Samples document sets
**Selection:** filled dynamically (single subset, always collapsed) by classification and extraction benchmarks and other filtering actions; overwritten or emptied by the next action. Selecting a column in the Classification Benchmark **Result Matrix** or a field column in the Extraction Benchmark window loads those documents here. Cannot be added, removed, modified, pinned, saved, or filled by drag and drop.
**New Samples:** documents returned during processing for online learning. Subsets **Extraction** (Extraction Online Learning; import into the Extraction Set) and **Classification** (Classification Online Learning; import into the Classification Set). Actions: Refresh, import, filter, sort, delete, download new samples from the server. Extraction subset: List View only; other views cannot be used with New Samples. **Convert New Samples Database** appears only when an old New Samples database from a previous version exists.
Sort by vendor: select the **Extraction** subset > **Choose Details** > add vendor name/ID fields > click column header (again for descending); optional custom filter. Fields sort alphanumerically by default; change sort type (e.g. to Number) for numeric, percent or date fields. All document data must be loaded for sorting to work.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_SelectionDocumentSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_NewSamplesDocumentSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SortingNewSamplesforVendorNameandID.html

## Upgrading pre-2026.4 projects: training set and New Samples conversion
Opening a project from before 2026.4 converts the Classification Set and Extraction Set to document sets and subsets. Duplicate subset names get "_1" appended.
| Set | Conversion |
|---|---|
| Extraction Set | One subset per training directory; subdirectory contents merge into the parent's subset; documents pending editing go to subset Unsorted (the default subset); directories excluded from training become excluded subsets. |
| Classification Set | One subset per class (old per-view folder hierarchy removed; view and class-per-view folders merged); each view with training documents becomes its own subset of the same name (content and layout views each get one). |
| New Samples database | Manual: right-click **New Samples** > **Convert New Samples Database** > **OK**. Header shows it is not yet converted (empty set displayed). |
**Gotchas:**
- Documents with errors or conflicted files: the conflicts are not converted. Resolve conflicts in the old version first, or retrain after conversion to recreate them.
- New Samples conversion requires the Classification Set or Extraction Set to be converted first; it can be very slow and locks the New Samples database meanwhile, which can delay processing. Best practice: import and train all (Extraction) New Samples before upgrading.
- Leftover New Samples database may exist even after everything was imported and trained.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_UpgradedProjectsandTrainingSetConversion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_ExtractionTrainingConversion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_ClassificationTrainingConversion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ConvertingaNewSamplesDatabase.html

## New Samples (online learning): refresh, import, download
Documents marked for online learning at runtime land in the **New Samples** document set (Extraction and Classification subsets). Actions on each: refresh, import into the Extraction Set / Classification Set, filter, sort, delete, download from server.
**Where:** Documents window > **New Samples** subset; toolbar **Refresh**; toolbar **Import Documents from Extraction Online Learning**; ribbon **Documents** tab > **Document Sets** group > **Download New Samples**

**Import Extraction Online Learning Data** window:
| Setting | Notes |
|---|---|
| **Path to Online Learning files** | Directory of the project's online learning files |
| **Import into new Extraction Set subset** | Suggested unique name based on the extraction online learning generation; editable |
Status bar shows the online learning directory generation; it increments on each successful import. After OK, the New Samples Extraction subset is emptied and all samples move into the new Extraction Set subset. Then train for extraction, optionally benchmark against the previous run.

**Download New Samples from TotalAgility Server** window:
| Setting | Notes |
|---|---|
| **Connected to** | Pick the TotalAgility server; table shows server and sample count |
| **Switch Connection** | Connect to a different server |
| **Search status** | Read-only status |
| **Download New Samples** | Downloads samples found |
| **Delete from server after downloading** | Auto-deletes downloaded samples from the server |
| **Delete New Samples from Server** | Manual delete; download first |
**Close** completes; New Samples is updated.
**Gotchas:**
- All extraction samples are imported at once: review and remove unsuitable ones first.
- Best practice: a new Extraction Set subset per import so each batch can be benchmarked separately.
- Downloads may fetch fewer documents than waiting because of size and time limits; the rest come later.
- Refresh is needed to see samples added since the project was opened.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ProcessNewSamples.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_RefreshingtheNewSamples.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ImportingSpecificNewSamplesintotheExtractionSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_DownloadNewSamplesFromServer.html

## Improve via the Selection document set
Click a yellow (unclassified) or red (wrong) column: its documents load into the Selection document set while the benchmark window stays open. Add them to the Classification Set, train (**Process** > **Train** > **Classification**, or **Separation & Classification** when separation is enabled), re-run the benchmark.
**Gotchas:** A new benchmark clears the Selection set.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_OptimizingClassificationResultsusingtheSelectionDocumentSet.html

## Online learning overview and enabling
Uses production corrections to improve future documents. Two kinds:
- Document Separation and Classification Online Learning: whole project; trained from the Classification Set; restricted to projects with a Classification Group (the overview says also with document separation configured; other pages describe classification-only online learning).
- Extraction Online Learning: only for trainable locators; trained from the Extraction Set.
**Where:** Project Settings > **General** tab > **Online Learning** group > **Enable Online Learning**, which enables **Advanced** (Advanced Online Learning Options window: separation/classification and extraction online learning).
**Gotchas:** A user with the **Limited to Online Learning** access type (set in Advanced Studio) can change only online learning settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_SetUpOnlineLearning.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/t_EnablingOnlineLearning.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_AdvancedOnlineLearning.html

## Separation and classification online learning
Documents manually separated, restructured or reclassified in production (Document Review, Validation, Thin Client Validation), or flagged by script, are collected. Two modes:
1. Dynamic (default, recommended): the Tungsten TotalAgility system task (Knowledge Base Learning Server) creates the dynamic classifiers; Transformation Server uses them together with the Classification Training Set, so collected documents help before the next manual training. A copy goes to the **New Samples** Classification subset. (The concept page instead says that at regular intervals Transformation Server takes the accumulated documents in the training folder, imports them and trains the project.)
2. Basic: collected documents only go to **New Samples**; they help only after import, retrain and republish.
A new project with no training documents can go live and learn; a new class can be added and republished to learn from production. A few documents are collected per class, or until separation and classification results are confident.
**Where:** Project Settings > **General** > **Online Learning** > **Advanced** > Advanced Online Learning Options > **General** tab.
| Setting | Default | Notes |
|---|---|---|
| **Group by field** | Classification Result | Field value saved in an additional data field to tag/sort groups (e.g. supplier name) |
| **Use Classification Online Learning** / **Use Document Separation & Classification Online Learning** | | Label includes separation only if separation is enabled |
| **Maximum documents stored for import** | 2000 | 100 to 20,000; cap for the New Samples Classification subset |
| **Use dynamic classifiers during classification** / **Use dynamic classifiers during document separation and classification** | Selected | |
Class prerequisites for collection: Classification Group project; online learning enabled in Advanced options; class has a train-for-layout or train-for-content setting and **Monitor this class for Document Separation & Classification Online Learning** selected. Otherwise mark documents in script with `ForceClassificationOnlineLearning` (e.g. collect correctly classified documents below a confidence threshold); see the Scripting Help.
**Gotchas:** Only for projects created with the Classification Group template. Separation online learning needs separation enabled. Large accumulations hurt performance; follow the life-cycle schedule. The configure page states dynamic classifiers cannot be used in combination with document separation, while the dynamic online learning page describes dynamic classifiers performing separation and classification (contradiction).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ClassificationOnlineLearning.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/t_ConfigureClassOL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ClassificationOnlineLearningandTrainingDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_DynamicOnlineLearningforClassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_MarkDocumentsforClassificationOnlineLearningviaScript.html

## New Samples import and project life cycle
Import collected classification samples into the Classification Set, then retrain and republish.
**Where:** Documents window > **List View** > **New Samples** set > **Classification** subset > toolbar **Import Documents from Classification Online Learning** (or **Import Documents from Document Separation & Classification Online Learning**) > Import Classification Online Learning Data window: **Path to Online Learning files** (read-only), **Import into new Classification Set subset** (suggested unique name, editable) > OK. Files move from New Samples into the new subset.
Recommended import-and-retrain intervals after go-live: 1, 2, 3, 4 weeks; 2, 3, 6 months; 1 year; then about every six months.
**Gotchas:** Finish in-progress batches before importing and retraining. Without dynamic classifiers, collected documents have no effect until imported, retrained and published.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ClassificationNewSamplesandProjectLifecycle.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/t_ImportingTrainingClassificationDocuments.html

## Extraction online learning (concept)
Improves field recognition in production for trainable locators only; needs geometric field information; needs no manual training; suited to invoices.
Production flow: document stored in documents database > Transformation Server extracts > Validation operator (Thin Client - Document Services) corrects fields > Thin Client copies modified documents to the online learning folder > at scheduled intervals Transformation Server trains them into the Dynamic Knowledge Base and copies them to **New Samples** > next extractions use the Dynamic Knowledge Base.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ExtractionOnlineLearning.html

## Configure extraction online learning
Production-collected documents improve extraction in later batches without project changes.
**Where:** Project Settings > **General** > **Online Learning** > **Advanced** > Advanced Online Learning Options > **General** tab: set **Group by field** (default Classification Result), then **General Settings** group > **Use Extraction Online Learning**.
| Setting | Default | Notes |
|---|---|---|
| **Maximum documents stored for import** | 2000 | 100 to 20,000 |
| **Use dynamic Knowledge Base during extraction** | Selected | System task builds a specific dynamic knowledge base used at next extraction; if cleared, admin must import, review and update the project first |
| **Automatic training after Validation** | Cleared | Flags documents automatically when an extracted field's confidence is below a level or field coordinates were changed; requires **Monitor for automatic learning** on fields (field details), only for fields assigned to a trainable locator |
**Gotchas:** Only for projects created with the Extraction Group or Shared templates. Online learning must be enabled first. Large accumulations hurt performance; follow the extraction life-cycle recommendations (on another page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/t_EnablingExtractionOnlineLearning.html

## Dynamic knowledge bases and the New Samples life cycle
Documents marked for extraction online learning are added by the TotalAgility system task to a dynamic knowledge base and copied to the New Samples "Extraction" document subset. Transformation Server reloads the dynamic knowledge base each time the system task updates it.
- Importing New Samples into Transformation Designer leaves the dynamic knowledge bases in place; after training, the newly published project holds the same information as the current dynamic knowledge bases.
- Training documents in the Dynamic Specific Knowledge Base are only consulted when other extraction methods fail, so (1) extraction quality may suffer until they are moved into the Extraction Set and (2) performance degrades as that knowledge base grows.
- Recommended import, resolve conflicts and retrain cadence for a new project: after 1, 2, 3 and 4 weeks, 2, 3 and 6 months, and 1 year; afterwards about every six months (new vendors or forms are then the main source of training documents).
- Two configurations (page c_ExtractionOnlineLearningandTrainingDocuments):
  1. Dynamic knowledge base not used during extraction: the system task still builds it (to decide whether a document is required) and adds required documents to New Samples; training data only affects production after you train and publish.
  2. **Use dynamic Knowledge Base during extraction** selected in the **Advanced Online Learning Options** window: training data improves extraction directly in production; the system task builds the dynamic knowledge base and collects New Samples.
- Documents are flagged for extraction online learning three ways: manually during production, by script, or automatically with **Automatic training after Validation**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_DynamicKnowledgeBases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_NewSamplesandProjectLifecycle.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ExtractionOnlineLearningandTrainingDocuments.html

## Automatically flag documents for extraction online learning
Monitors fields mapped to trainable locator subfields and flags documents automatically.
**Where:** **Project** tab > **Configuration** group > **Project Settings** > **General** tab > Online Learning group > **Advanced**
1. Ensure online learning is enabled (the page sentence is truncated: "Ensure the Enable Online Learning").
2. **Advanced** opens **Advanced Online Learning Options**; in **General Settings** ensure **Use Extraction Online Learning** is selected.
3. In **Extraction Online Learning Settings** select **Automatic training after Validation**.
4. For each field mapped to a trainable locator subfield: open its field details, **General** tab, select **Monitor for Automatic Learning**.
5. **OK** to save.
Script alternative: a script can evaluate a document and mark it for extraction online learning; event details are in the TotalAgility Scripting Help (not in these pages).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/t_AutomaticallyFlaggingDocumentsforExtractionOnlineLearning.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ScriptsandOnlineLearning.html

## Value coordinates for online learning
Extraction online learning needs each field's position, not just its value; without coordinates the specific training algorithm cannot train.
- Typing in a field shows auto-completion of document words starting with the typed characters (in page order, highlighted on the image); the field takes the coordinates of the first match. Pick the item with the correct position (matters when e.g. Subtotal equals Total).
- To fix an OCR error while keeping the position: select the correctly positioned item, press Esc to turn auto-completion off, then edit. Editing with auto-completion on loses the coordinates (and highlighting). Shift + Esc re-enables auto-completion.
- Without extraction online learning the position is irrelevant.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ImportanceofValueCoordinates.html
