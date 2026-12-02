# Transformation Designer: online learning and benchmarks, Benchmarks

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Ribbon: Process tab (train, test, benchmark)
- Custom test sets, attaching and benchmark use (golden files)
- Benchmark sets (golden files) and converting a test set
- Edit Fields (correct field values in test and benchmark sets)
- Document set roles: benchmark, classification, extraction and table extraction sets
- Classification benchmarks and the Result Matrix
- Benchmark statistics, saving, comparing, baseline
- Classification benchmark exceptions
- Separation benchmarks
- Extraction benchmarks
- Save, compare and export extraction benchmarks

## Ribbon: Process tab (train, test, benchmark)
**Train** group:
| Item | What it does |
|---|---|
| **Classification** / **Separation & Classification** | Trains classifiers (only if a layout or content classifier is configured and training sets have documents). Label becomes Separation & Classification when **Standard Document Separation** or **Trainable Document Separation** is enabled in Project Settings; then trains both. |
| **Extraction & Table Extraction** | Trains trainable locators from the Extraction Set; also table extraction from the Table Extraction Set when table detection is enabled. Submenu: **Extraction**, **Table Extraction**. Table training skipped if no classes have table training documents or nothing new since last training. |
| **Optimize Content Classifier** | Optimizes content classification parameters from the selected document set using the Adaptive Feature Classifier (AFC). |
**Test** group:
| Item | What it does |
|---|---|
| **Recognize** | Text recognition with the default recognition profile. |
| **Detect Tables** | Detects tables and stores them in the XDoc. Submenu: **Detect Tables for Selected Documents**, **Detect Tables Recursively**. |
| **Separate** | Document separation, results in Document Separation Results window. |
| **Classify** | Classification. |
| **Extract** | Extraction with the selected class's fields and locators. Submenu: **Extract Selected Documents**, **Extract Selected Documents without Validation**. |
| **Process** | Classification and extraction. Submenu: **Process Selected Documents**, **Process Selected Documents without Validation**. |
| **Clear Data** | Clears extraction data and classification results. Submenu: **Clear Selected Documents**, **Clear Documents Recursively**, **Clear All**. |
| **Load Data** | Loads saved extraction/classification results. |
**Benchmark** group:
| Item | What it does |
|---|---|
| **Separation** | Loads all documents of the subset, merges all pages into one document, separates it with current settings; shows **Separation Benchmark** window at 100%. |
| **Classification** | **Classification Benchmark (All Classification Settings)** or **Classification Benchmark (Specific Classifier)** on a benchmark set. |
| **Extraction** | **Extraction Benchmark (Selected Class)**: extracts all documents with the selected class, no classification first; results can be saved to file. **Extraction Benchmark (Selected Class And Children)**: classifies then extracts, counting only documents classified as the class or its children (use for a common base class). **Extraction Benchmark (All Classes)**: classifies and extracts with all classes (e.g. one class per supplier). |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/r_ProcessTab.html

## Custom test sets, attaching and benchmark use (golden files)
Manually added document sets for testing separation, classification and extraction with real examples, testing locators in the Document Viewer, and comparing against benchmark sets (golden files).
- Contents: images (*.tif, *.jpg, *.png), text (*.txt), PDF (*.pdf), XDocuments (*.xdc), optionally in a directory hierarchy matching the project layout; or an XFolder (*.xfd) holding the document set hierarchy (used for structural testing). The File Type chosen at creation decides the set's purpose.
- A new custom set gets the default (test) type; convert to a benchmark set from the shortcut menu. Custom sets can also serve as training sets.
- Not attached by default: after reopening, the set is only in Recent Documents. Attach: right-click > **Attach Document Set to Project** (or click the set icon); detach: **Detach Document Set from Project**.
- Changing a Test Set into a Benchmark Set attaches it automatically; changing back detaches it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_CustomDocumentSets.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_TestDocumentSets.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AttachingaDocumentSettoProject.html

## Benchmark sets (golden files) and converting a test set
A benchmark set is used for separation, classification and extraction benchmarks; unlike a test set its documents carry class assignments. Cannot be added directly: convert a test set (Documents window > right-click the set > **Use as Benchmark Set**). Conversion attaches it to the project automatically; converting back to a test set detaches it (then only in Recent Documents unless you save its reference).
| Benchmark | Required per document |
|---|---|
| Classification | Recognition results (if content classification is used); assigned class. |
| Separation | Recognition results (if content classification is used); assigned class; in Hierarchy View no subfolders under the Root Folder. |
| Extraction | Recognition results; assigned class; extraction results; validated extraction results. |
Golden-file selection rules: no PDF documents for separation benchmarks; combine multi-page documents into a single image file (simulates separation); correct rotation; typical, clean documents rather than obscure or blotchy ones; every document must belong to a project class. Usually a proportion of the test documents, excluding poor scans.
**Gotchas:** for classification benchmarks against a folder hierarchy, use **Sort Documents on Disk by Class** so the class structure exists on disk.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_BenchmarkDocumentSets.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ChangingaDocumentSubsetType.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_ShortcutMenu_DocumentsWindow.html

## Edit Fields (correct field values in test and benchmark sets)
Correct trained field values on test or benchmark documents so extraction benchmarks compare against ideal data.
**Where:** Documents window > **List View** > select documents > right-click > **Edit Fields**
Steps: select each field to see its value highlighted; if wrong, lasso or select the correct value on the image; **OK** saves and loads the next document; then save the document set (toolbar save icon). Toolbar: **Previous Page**, **Next Page**, **Zoom In**, **Zoom Out**, **Zoom to 100%**, **Best Fit**, **Fit to Width**, **Fit to Height**, **Help**.
**Gotchas:** Test Sets and Benchmark sets only. Prerequisite: documents must be classified to a class that has one or more trainable locators and assigned fields.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_EditFieldsCausingExtractionIssues.html

## Document set roles: benchmark, classification, extraction and table extraction sets
Right-click a document set to change its role.

| Command | Effect |
|---|---|
| **Use as Benchmark Set** | Converts a test set to a benchmark set (needed for separation, classification and extraction benchmarks; benchmark sets carry assigned classes used for comparison) |
| **Use as Classification Training Set** | Becomes the Classification Set and is auto-attached; old Classification Set becomes a Test Set and is detached |
| **Use as Extraction Training Set** | Becomes the Extraction Set, auto-attached; old one detached |
| **Use as Table Extraction Set** | Becomes the Table Extraction Set, auto-attached; old one detached |
| **Exclude Subset from Training** (on a subset) | Keeps documents but excludes the subset from training; saved automatically |

**Gotchas:** Typical use: importing a training set from a similar project. A detached former set disappears from the Documents window on next open unless its reference is saved manually.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ConvertingaCustomTestSetintoaBenchmarkSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SettingaDocumentSetastheClassificationTrainingSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SettingaDocumentSetastheExtractionTrainingSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_SetaDocumentSetasTableExtractionSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ExcludingaSubsetfromtheTrainingSet.html

## Classification benchmarks and the Result Matrix
Benchmark against a benchmark set (documents with an Assigned Class, separate from training/test) or the Classification Set. Produces a Result Matrix by class: green correct (centre), red wrong, yellow unclassified; exception-overridden cells darker.
**Where:** Documents window > select benchmark set > **Process** tab > **Benchmark** group > **Classification** > **Classification Benchmark (All Classification Settings)** (with hierarchical rules; includes project settings, class details, all classifiers, instructions, classification script events) or **Classification Benchmark (Specific Classifier)** (without hierarchical rules; layout, top-level AFC or a subtree classifier).
Toolbar: **Perform Benchmark**, **Do not use Project Classification** (toggle; when off choose **Classifier**, **Minimum confidence**, **Minimum distance**), **Unclassified** column, **Save**, **Compare**, **Info**, **Zoom In**, **Statistics**, **Exceptions**.
Column shortcut menu: **Display in Selection**, **Display in Document Viewer**, **Add Benchmark Exception (Valid)**, **Add Benchmark Exception (Unclassified)**, **Remove Benchmark Exception**.
**Gotchas:**
- A normal custom test set cannot be benchmarked (no Assigned Class); convert it to a benchmark set.
- Before a classification or separation benchmark, store the assigned class structure on disk with **Sort Documents on Disk by Class** (Benchmark Sets shortcut menu).
- For child classes / complex hierarchies use the All Classification Settings benchmark.
- Train before benchmarking; content classification needs recognition results first.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_ClassificationOptimizationwiththeResultMatrix.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_GeneratingaClassificationBenchmarkUsingAllClassificationSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_GeneratingaClassificationBenchmarkforaSpecificClassifier.html

## Benchmark statistics, saving, comparing, baseline
- **Statistics** window: per class and project total: Class name, All docs, Correct, Exported, Imported, Rejected, Precision, Recall; menu to **Save statistics** / **Save classification details**.
- **Save Benchmark**: Name, Comment (include date and changes), optional **Baseline**; saved as XML; then drag a crosshair over the Result Matrix to attach a screenshot. Locations: `<Project Path>\Benchmarks\Classification\Reference` (reference set) and `<Project Path>\Benchmarks\Classification\Training\<Classifier/View>` (training set).
- **Compare** (enabled after two saved benchmarks of the same type) opens Classification Benchmark Comparison: Date, Precision/Recall, Comment (read-only), **Baseline**, **Result Matrix** (shows saved screenshot), **Delete**; Project Statistics Comparison (Recall, Precision, Threshold) and Class Statistics Comparison.
- Change baseline: baseline loads in Benchmark 1 pane, latest in Benchmark 2; clear **Baseline**, pick another in Select Benchmark 1, tick **Baseline**. With only two saved, clear it from pane 2 first.
**Gotchas:** Cannot compare a benchmark set run with a training set run, nor an all-settings run with a specific-classifier run (e.g. Layout vs AFC).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_ViewClassificationBenchmarkStatistics.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_SavingClassificationBenchmarkResults.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_CompareClassificationBenchmarkResults.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_ComparingTwoBenchmarkFiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_ChangingtheBenchmarkBaseline.html

## Classification benchmark exceptions
Make the Result Matrix count specific mismatches as valid or unclassified, e.g. child class returned where a parent is the Assigned Class, or two look-alike classes (draft vs certified) whose confusion should not count as false positives. Affects only the benchmark window statistics.
**Where:** Classification Benchmark toolbar > **Benchmark Exceptions** (available once the project has two or more classes) > **Add** / **Delete**.
| Field | Meaning |
|---|---|
| **Desired Result** | Class the document should be |
| **Classification Result** | Class returned (must differ from desired) |
| **Exception Status** | Count as valid or unclassified |
| **Comment** | Shown as tooltip on affected cells |
**Gotchas:** Specific exceptions beat general ones. Deleting a class removes its exceptions. Matrix, Document Evaluation and Project Statistics update automatically.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_AddingClassificationBenchmarkExceptions.html

## Separation benchmarks
Loads all pages of a benchmark set into memory, merges them into one large document, classifies and separates it with project settings, and compares with assigned classes and page counts.
**Where:** Documents window in **Hierarchy View** (only for test/benchmark sets with the default subset; select **<All Documents>**) > **Process** > **Benchmark** > **Separation** (or Ctrl+F9).
Preparing a set without golden files: open set (**Open Document Set**) > **Select All** > **Process** > **Test** > **Classify** > **Save All Documents** (saves class assignments) > right-click set header > **Use as Benchmark Set**.
Results window groups: **Separation Result**; **Page Separation Results** (**Page count**, **Correct pages**, **Additional splits**, **Missed splits**); **Document Separation and Classification Results** (**Document count**, **Correct documents**, **Incorrect documents**, **Rejected documents**); **Analysis of Incorrect Documents** (**Incorrect classification**, **Additional splits**, **Missed splits**). Red text = inconsistency with actual structure. Click a group statistic to filter the Separation Result list; double-click a document to open it in the Document Viewer (also highlights it in the Documents window).
**Gotchas:** No separation benchmarks for PDF or TXT documents. The benchmark set must have no subfolders under the Root Folder. Documents need assigned classes or golden files.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_SeparationBenchmarks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_SeparationBenchmarkingwithTestDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_FilteringSeparationBenchmarkResults.html

## Extraction benchmarks
Measure extraction accuracy against golden files (documents whose stored classification and extraction values are correct).
**Where:** Documents window, **List View**, open the golden files / benchmark set > **Process** tab > **Benchmark** group > **Extraction Benchmark** submenu

| Scenario | Behaviour |
|---|---|
| **Extraction Benchmark (Selected Class)** | Extraction only for the selected class, no classification; documents of another class show blank results |
| **Extraction Benchmark (Selected Class And Children)** | Classify, then extract for the class and its children; documents classified elsewhere are excluded |
| **Extraction Benchmark (All Classes)** | Classify, then extract for the whole project |

Result categories (letters A to D used for sorting):
| Result | Meaning | Colour | Former name |
|---|---|---|---|
| **Correct valid fields** (A) | Value equals stored value, status valid | green | OK |
| **Correct invalid fields** (B) | Equal but invalid (failed validation rule or confidence threshold); manual validation in production | blue | part of Reject |
| **Incorrect invalid fields** (C) | Not equal and invalid | yellow | part of Reject |
| **Incorrect valid fields** (D) | Not equal but valid: false positive, never shown in Validation; fix before production | red | Error |

- Window: **Legend:**, **Summary:** (an "All Fields" column plus one column per field; each column sums to 100%; sort rows by A/B/C/D, **Revert to Default Sort Order**; clicking a field cell loads matching documents into the Selection document set), **Details:** (one row per document; Class column hidden for selected-class runs; first five or six columns fixed).
- Detail cells: blank = field not in that class; `-/-` = field in class but not found on document; desired value shown in brackets for mismatches. Click a cell to select the document; double-click to open it in the Document Viewer.
- Progress bar shows processed, total and skipped documents. **Start** reruns after changes made outside the window.
- Avoid: lowering thresholds to get more green; raising thresholds to hide red (masks the cause); tuning a recognition profile for one field (can hurt other locators). Prefer: right recognition engine, better classification, better Format Locator regular expressions, Advanced Zone Locator image cleanup/anchoring/registration, project and class scripts, up-to-date databases and queries, Table Locator settings, other locator settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OptimizingExtraction/c_ExtractionBenchmarks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OptimizingExtraction/t_PerforminganExtractionBenchmark.html

## Save, compare and export extraction benchmarks
- **Save** (after the run) opens **Save Benchmark**: **Name** (benchmark XML file), **Date** (read-only), **Comment** (record settings, view, training and reference sets), **Baseline** (others compare to it; saving a second baseline asks to overwrite or cancel).
- Comparison tab: with two saved benchmarks both load automatically (baseline on the left); with more, the baseline loads left and you pick the other in **Select Benchmark:**. Fields: **Date:**, **Precision/Recall:** (read-only), **Comment:**, **Baseline:**, **Delete:** (removes the benchmark file), **Summary Statistics Comparison:**, **Details Statistics Comparison:**. Cells show the non-baseline value with the percentage difference in brackets. Red when A drops or D rises; green when A rises or D drops; B and C changes shown without highlighting.
- **Export** writes a `.csv` file (for example for Excel) via a Save As window.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OptimizingExtraction/t_SavinganExtractionBenchmark.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OptimizingExtraction/c_ExtractionBenchmarkComparison.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OptimizingExtraction/t_ExportinganExtractionBenchmark.html
