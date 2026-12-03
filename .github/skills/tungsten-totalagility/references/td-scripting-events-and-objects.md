# Transformation Designer: scripting, Events and objects

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Scripting help: scope and support rules
- Script editor user interface
- WinWrap engine considerations in TotalAgility
- Core objects: XDocument, XDocField, Project
- Script logic: project script vs class script
- Server processing: event sequence and process boundaries
- Document separation (overview)
- Standard Document Separation events
- Trainable Document Separation (TDS) events
- Document processing and Document_BeforeProcessXDoc
- Project field extraction sequence
- Classification events
- ForceClassificationOnlineLearning (script-only property)
- Reclassify method
- Extraction events and class-hierarchy order
- Script Locator
- OCR reread events
- Sample: locator results drive Standard Document Separation

## Scripting help: scope and support rules
The Transformation Designer scripting help covers the WinWrap Basic script editor, the scripting events fired during separation, classification, extraction and validation, and sample scripts. Topic groups: Get started (scripting objects), Script application (by function), Script samples.
- Language: WinWrap Basic, described as a VBA-compatible script engine integrated in TotalAgility. Scripts are developed, tested and run in the WinWrap Basic editor.
- Only objects, methods and properties documented in the separate **Scripting Object References Help** are available for script programming. Undocumented methods or properties are not supported or recommended (unpredictable behaviour).
- Exception: if a help sample uses an undocumented method, it is supported, but only when restricted to the use shown by that sample.
- The CASCADE component suite document model is available in script; the API docs for the object libraries are in the Scripting Object References Help (not in this lane).
- The engine allows low-level instructions such as `Sendkey`, but using them in a script is not supported (unpredictable behaviour during processing).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_Introduction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_Overview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_TheWinWrapBasicEngine.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_GetStarted.html

## Script editor user interface
**Where:** open the editor by any of: **View** menu > **Show Script**; **Show Script** on the project or class shortcut menu; the **Show Script** toolbar icon.

| Area | What it does |
|---|---|
| Menu, Toolbar, Context-menu, Edit area, Status Bar | Standard editor parts |
| Immediate, Watch, and Stack panes | Debugging windows listing variables, functions or expressions |
| Object and Proc lists | Object list: pick `Document` for document extraction events, a field name for field extraction events, a locator name for a locator method. Proc list: pick the event; the editor inserts the stub (for example `Field1` + `After_Extract` inserts `Field1_AfterExtract`) |
| Sheets Tab | One sheet per class or folder. The first sheet is always the project-level script (classification events). Other sheets show class scripts (extraction and script locator events). Up to ten sheets can be shown. Double-click a tab to close that class's script area |

- To insert a classification event: switch to sheet 1, pick `Document` in the Object list and, for example, `AfterClassifyImage` in Proc to insert `Document_AfterClassifyImage`.
- Event naming pattern: object name, underscore, event (for example `Document_BeforeExtract`, `Field1_AfterExtract`, `ScriptLocatorName_LocateAlternatives`).
**Gotchas:** further UI details are deferred to the separate script editor help (not in this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ScriptEditorUserInterface.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ExtractionEventsinClassHierarchy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ScriptLocator.html

## WinWrap engine considerations in TotalAgility
- **No relative path for "include" and "uses" directives**: script calls go through the engine API, so use absolute paths in `include` and `uses` directives.
- **Restricted number of loaded script sheets**: when a batch's project is loaded, its project and class script sheets are loaded up to the maximum number of sheets the WinWrap version allows. When the maximum is reached, all scripts are stopped and the least-used sheet is unloaded to load the next.
- When a script is stopped, global variables are no longer available, so global variables cannot be relied on. The docs advise implementing variables instead, for example one that holds the database connection string, so the value is always available.
**Gotchas:** wording of the second point is ambiguous (it says "implement variables" without saying how they differ from globals); see Gaps.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ConsiderationsfortheUsagewithKofaxTransformationModules.html

## Core objects: XDocument, XDocField, Project
| Object | Type | What it is |
|---|---|---|
| XDocument | `CscXDocument` (CscXDocument library) | Core document representation: pages, text lines, words with geometry, fonts, location; graphical elements (lines, logos, textures). Created by recognition (scanned) or a conversion filter (electronic, for example PDF). Also the container for extraction and analysis results through to export or archiving. Can hold several representations (for example a second recognition alternative) |
| CDocument | `CDocument` | Compound document defining the page structure of all representations and source-file info. Source files can be TEXT, PDF, TIFF or Microsoft Word, or plain text snippets; each added source file is analysed into Pages |
| Project | `CscProject` | Complete definition of the processing workflow; accessed in script as `Project` |
| XDocField | object model shown as image | Field object model |

- `XDocField.Create()` should only create fields that already exist in the class; creating other fields may cause an error.
- Object model diagrams for XDocument and XDocField are images only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_GetStarted.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_XDocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_XDocumentObjectModel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_XDocFieldObjectModel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_Project.html

## Script logic: project script vs class script
- The script hierarchy mirrors the project structure.
- **Project script** (first sheet, open from the project node shortcut menu): classification events, events for document handling before classification, and shared objects for classification and extraction including formatting (script formatters live here).
- **Class script** (open from the class shortcut menu): all events for extraction of a document and its fields, plus script locator events.
- Inheritance: class-related events on the `Document` object run from the Project Class down to the calling class. Field events run from the class where the field is defined down to the calling class. The calling class is the classification result.
- To add any event: pick the object in the Object combobox and the event in the Proc combobox, on the sheet where the object is declared.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ScriptLogic.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ProjectScript.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassScript.html

## Server processing: event sequence and process boundaries
- All events in a single task run in a single process. Tasks can be distributed across processes, so no shared information is available between processes.
- Order: Document Separation (optional, batch preparation step; events in project script) -> Document Processing = Classification (events in project script) then Extraction (document, field and script-locator events in the class script).
- The overall task figure is an image.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ServerScriptEvents.html

## Document separation (overview)
- Runs once per batch, at document level. Loose pages in a batch are combined into one document; multiple documents are processed in parallel by Transformation Server.
- Because separation can run in parallel, no XFolder data can be modified during separation.
- Pages to split are marked before separation; script can change which pages are marked.
- Off by default; enable in **Project Settings**. Two algorithms: **Standard Document Separation** (uses single-page classification results to find first pages) and **Trainable Document Separation (TDS)** (enhanced algorithms; details in the Transformation Designer Help).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DocumentSeparation.html

## Standard Document Separation events
Fired by the splitting algorithm (project script):
```
Document_BeforeSeparatePages( _
    ByVal pXDoc As CscXDocument, _
    ByRef bSkip As Boolean
    )

Document_XDocPageRotated( _
    ByVal RotationBy As CASCADELib.CscAutoRotation, _
    ByVal pXDoc As CASCADELib.CscXDocument, _
    ByVal PageNr As Long, _
    ByVal Rotation As CASCADELib.CscXDocRotationTypeEnum, _
    ByRef bCancel As Boolean
    )

Document_SeparateCurrentPage( _
    ByVal pXDoc As CASCADELib.CscXDocument, _
    ByVal PageNr As Long, _
    ByVal bSplitPage As Boolean, _
    ByRef RemainingPages As Long _
    )

Document_AfterSeparatePages( _
    ByVal pXDoc As CscXDocument
    )
```
| Event | When / use |
|---|---|
| `Document_BeforeSeparatePages` | Before separation. The page says separation is disabled by setting "the pXDoc" to TRUE; the only Boolean is `bSkip` (see Gaps) |
| `Document_XDocPageRotated` | If separation happens before the first page is classified. Unclassified page is rotated 90 degrees clockwise and reclassified until classified or back to original orientation; event fires when a rotation step classifies. `RotationBy` = `CscAutoRotationByDocumentClassifier`. Setting `bCancel` TRUE cancels that rotation and the remaining directions are tried. A second firing with `CscAutoRotationByOCR` can occur when content classification and recognition are required; cancelling it re-runs recognition without rotation |
| `Document_SeparateCurrentPage` | Per page (`PageNr`). `bSplitPage` is TRUE if the page is recognised as a first page; set it TRUE to force a split. Set `RemainingPages` to skip a fixed number of pages for fixed-length document types; event is skipped for those pages. Note: the signature declares `bSplitPage` ByVal |
| `Document_AfterSeparatePages` | Final event; whole document defined before splitting. Set `pXDoc.CDoc.Pages(...).SplitPage` to flag split pages |

**Gotchas:**
- In Transformation Designer, the rotation event cannot access the `CscXFolder` object. To avoid abnormal termination, check `Project.ScriptExecutionMode=CscScriptModeServerDesign` (the page names the event `Document_XDocRotated` here).
- Sample pattern: bar code info stored per page as a CustomStorageString before server processing, then used in `Document_AfterSeparatePages`:
```
If pXDoc.XValues.ItemExists("AC_CSS_PAGE" & CStr(i) & "_Split") Then
   pXDoc.CDoc.Pages(i - 1).SplitPage = True
```
(loop `i = 1 To pXDoc.CDoc.Pages.Count`; the sample indexes `Pages` zero-based).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_StandardDocumentSeparation.html

## Trainable Document Separation (TDS) events
Same `Document_BeforeSeparatePages`, `Document_XDocPageRotated` (same rotation rules and the same Transformation Designer `CscXFolder` caveat) and `Document_AfterSeparatePages` as standard separation, plus:
```
Document_BeforeTDS( _
    ByVal pXDoc As CASCADELib.CscXDocument, _
    ByRef bSkip As Boolean
    )
```
- Order: BeforeSeparatePages -> XDocPageRotated (classifier, then OCR-suggested for unclassified pages) -> `Document_BeforeTDS` -> `Document_AfterSeparatePages`.
- `Document_BeforeTDS` receives each document processed by TDS with the page-level `PageClassificationConfidence` that TDS uses; modify it before TDS runs by setting the `SplitPage` flag for pages where a split occurs.
- `Document_AfterSeparatePages` is the final TDS event; set `pXDoc.CDoc.Pages(...).SplitPage` to flag pages.
- Event sequence figure is an image.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_TrainableDocumentSeparation.html

## Document processing and Document_BeforeProcessXDoc
- Two steps: classify, then apply that class's settings to extract data.
- Every document is introduced by `Document_BeforeProcessXDoc` in the project script (the document is still unknown); use it to control recognition.
- Order: project field extraction events first, then classification events (both project script), then extraction for the classified class, with inherited locator and field events fired for parent classes.
- Use project field extraction for classification, for example classifying by a bar code result.
**Gotchas:**
- Page recognition cannot be called from script when using the Tungsten Clarity recognition engine.
- If foldering is enabled with folder fields, folder fields cannot be changed in any document processing event such as DocumentValidated (documents run in parallel; changes cannot be saved to the root Xfolder).
- Sample "Suppress OCR After Third Page": sets `pXDoc.CDoc.Pages(i).SuppressOCR = True` for `i = 3 To Count - 1` in `Document_BeforeProcessXDoc`. Side effect: bar code recognition does not work on suppressed pages, so the Bar Code Locator finds nothing there.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ProcessDocuments.html

## Project field extraction sequence
- Per document: BeforeProcessXDoc -> (if project-level fields exist) document BeforeExtract -> BeforeLocate/AfterLocate per project-level locator -> BeforeExtract/AfterExtract per project field -> document AfterExtract.
- No field inheritance for project fields. The Validated event is not available for project fields even though it is listed for them.
- All project fields are set to `.Preserve = TRUE` after classification, so a class redefinition does not overwrite their results. To let extraction overwrite, set Preserve to FALSE in the class's `Field_BeforeExtract` event.
- Sequence figure is an image.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ProcessProjectFields.html

## Classification events
- Which events run depends on whether layout classification and content classification are activated. Content classification triggers recognition; if recognition is not restricted to the first page it runs for the whole document.
- `BeforeClassifyText`/`BeforeClassifyImage` and `AfterClassifyText`/`AfterClassifyImage` can be limited to the first page; otherwise they run for each page per the classification settings.
- Rotation event (same signature as in separation):
```
Document_XDocPageRotated( _
    ByVal RotationBy As CASCADELib.CscAutoRotation, _
    ByVal pXDoc As CASCADELib.CscXDocument, _
    ByVal PageNr As Long, _
    ByVal Rotation As CASCADELib.CscXDocRotationTypeEnum, _
    ByRef bCancel As Boolean
    )
```
  Fires only when the Layout Classifier or Content Classifier is active and allowed to rotate pages. Layout rotation: `CscAutoRotationByDocumentClassifier`; OCR-suggested rotation: `CscAutoRotationByOCR`; `bCancel` behaves as in separation.
- Classification events occur during server processing only. Event-sequence figure is an image.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_Classification.html

## ForceClassificationOnlineLearning (script-only property)
- `ForceClassificationOnlineLearning` forces classification online learning for a document. Script-only; not in the UI.
- Usable in any event or module that supports xDoc and xDocInfo, including Thin Client Correction, Thin Client Validation and Thin Client Verification.
- Works as long as classification online learning is enabled for the project; class-level classification settings are not required, so you can force collection for some classes and rely on class settings for others. FALSE means the property is ignored.
```
pXRootFolder.DocInfos.ItemByIndex(0).ForceClassificationOnlineLearning = True   ' in Batch_Open
pXDoc.ForceClassificationOnlineLearning = True                                   ' in Document_Validated
```
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassificationOnlineLearning.html

## Reclassify method
- `Reclassify` changes a document's class from script: extraction for the current class stops immediately and extraction runs for the new class.
- Works for unclassified documents too: Project Class script events run before classification events, so extraction results (bar code, form ID) can drive classification.
- Can run many times per document but only once per class executing extraction (extraction stops for that class when called). Example: child -> parent -> another class.
- Supported in: `Document_BeforeExtract`, `Document_AfterExtract`, `Document_AfterProcessXDoc`, `Document_Validated` (also executed during validation), `<FieldName>_BeforeExtractField`, `<FieldName>_AfterExtractField`, `<FieldName>_AfterFieldReread`, `<FieldName>_AfterCellReread`.
- Field results are cleared and re-initialised for the new class. Set a field's `Preserve` to TRUE to keep its result: if the field exists in the new class, extraction is skipped for it and only formatting and validation apply.
- Project-level fields and locators get Preserve = TRUE after extraction and are not re-extracted by default; if needed in the new class, the docs say you should set Preserve to FALSE at the start of extraction (for example in BeforeExtract).
**Gotchas:** in the Thin Clients, `Reclassify` called from the DocumentLoaded event is limited to 10 executions in sequence. See also the reclassify-in-validation topic in this file.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ReclassifyDocumentsviaScript.html

## Extraction events and class-hierarchy order
- Extraction events occur only during server processing; `Validated` can occur in server and validation processes.
- For a child-class document, `Document_BeforeExtract`, `Document_BeforeLocate`, `Document_AfterLocate`, `Field<n>_BeforeExtract`, `Field<n>_AfterExtract` and `Document_AfterExtract` also fire for all parent classes, from the base class down to the class where the field or locator is defined.
- `BeforeLocate`/`AfterLocate` exist for all locators including the script locator, support inheritance, and also fire when a locator is tested. Use them to prepare the document for a locator or adjust its results.
- Documented order for a SubSubClass document (ProjectClass > BaseClass > SubClass > SubSubClass):
  1. Project-level: ProjectClass `Document_BeforeExtract`, BeforeLocate(project script locator), `ProjectClassScriptLocator_LocateAlternatives`, AfterLocate, project field BeforeExtract, AfterFieldReread, AfterExtract, ProjectClass `Document_AfterExtract`.
  2. Classification events.
  3. `Document_BeforeExtract` top-down (ProjectClass to SubSubClass).
  4. BeforeLocate bottom-up (SubSubClass to defining class), then `_LocateAlternatives` in the defining class, then AfterLocate top-down.
  5. Per field: `_BeforeExtract` top-down from the defining class, `_AfterFieldReread` in the defining class only, `_AfterExtract` top-down.
  6. `Document_AfterExtract` top-down; `Document_Validated` top-down; `Document_AfterProcess` top-down.
- Footnotes: field property changes can be monitored in the starred events (turn on in project settings); Validated events fire only when the document is valid; reread events require the reread setting on the field or table column (**Field Properties** window).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_Extraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ExtractionEventsinClassHierarchy.html

## Script Locator
- Custom locator whose logic is a script event (VBA-compatible) or a call to a custom locator DLL. Event lives in the class script where the locator is defined, named `ScriptLocatorName_LocateAlternatives`, and is only available in that class script.
```
Private Sub LocatorName_LocateAlternatives(ByVal pXDoc As CASCADELib.CscXDocument, ByVal pLocator As CscXDocField)
   Dim oAlt As CscXDocFieldAlternative
   Set oAlt = pLocator.Alternatives.Create()
   oAlt.Text = "text of alternative"
   oAlt.Confidence = 0.2
End Sub
```
- A simple alternative needs Text and Confidence (0.2 = 20%).
- Sample: split an Advanced Zone Locator full name into subfields: reads subfield `SF_FullName` of locator `AZL` (`Alternatives(0).SubFields.ItemByName`), creates `pLocator.Alternatives.AddNew`, and fills subfields `FirstName` and `LastName` (Text and Confidence).
- Sample: newest date before today: loops the alternatives of a format locator named "Date", formats each into a temp `New CscXDocField` with a date formatter (`StandardDatumsFormatierer.FormatField pTmpFeld`), keeps the max `DateValue` <= Now, and copies Text, Left, Top, Width, Height, PageIndex, Words and Confidence into a new alternative. Adjust locator and formatter names before running. Works only for current documents.
**Gotchas:** the page attributes the script locator to "the Sax Basic script engine" while the rest of the help says WinWrap Basic (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ScriptLocator.html

## OCR reread events
- If an OCR reread profile is assigned to a field (or a table column), the field is read again by that profile after page recognition (for example a numeric-only profile for amounts). Configure in the field's properties with a minimum confidence to accept the reread.
```
FieldName_AfterFieldReread(ByVal pXDoc As CASCADELib.CscXDocument, ByVal pField As CASCADELib.CscXDocField, ByRef pNewText As String, ByVal Conf As Double, ByRef pbReplaceText As Boolean)
TableField_AfterCellReread(ByVal pXDoc As CASCADELib.CscXDocument, ByVal pCell As CASCADELib.CscXDocTableCell, ByRef pNewText As String, ByVal Conf As Double, ByRef pbReplaceText As Boolean)
```
| Parameter | Meaning |
|---|---|
| `pNewText` | Reread result; script can change it |
| `Conf` | OCR confidence |
| `pbReplaceText` | Whether the (modified) text becomes the field result; the page says this happens when the given confidence is higher than the confidence in the field properties. Initially TRUE (accept per field reread properties) |
- Sample: if `Conf < 0.5 And pNewText = ""` set `pNewText = "Illegal text"` and `pbReplaceText = True`.
- Per-field OCR settings can be defined when a document is classified locally for a class.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_OCRReread.html

## Sample: locator results drive Standard Document Separation
- Recommended: put the separation locators (for example a Bar Code Locator) in a "dummy" class (for example "DocSep") used only for separation and excluded from classification.
- In `Document_BeforeSeparatePages` (fires before any page classification or separation), for each page: `oTmpXDoc.CopyPages pXDoc, lPage, 1` into a `New CscXDocument`, `Project.ClassByName("DocSep").Extract oTmpXDoc`, read `oTmpXDoc.Locators.ItemByName("BL_Barcode")`; if an alternative has `Confidence > 0`, set `pXDoc.CDoc.Pages.ItemByIndex(lPage).SplitPage = True`.
- For locators needing OCR you must call OCR directly (`MpsPageRecognizing`, `PageRecognizer.Recognize` with `Project.RecogProfiles.ItemByName("OmniPage")`) and add the Memphis Forms 4.0 reference from **Edit** | **References...**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_UseLocatorResultsforStandardDocumentSeparation.html
