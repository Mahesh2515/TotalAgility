# Transformation Designer: scripting, Samples and functions

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Script application (index)
- Script formatters
- Line Item Matching Locator from script
- Match function
- Finalize function (Line Item Matching Locator)
- Decimal separator control (Line Item Matching Locator)
- Classification Locator result details in script
- Advanced Despeckle image cleanup (CscBlobRemoval)
- Project resources (localised strings)
- Dynamically load DLLs in script (Assembly Resolver)
- Script samples index
- Sample: Access DPI
- Sample: Access preprocessed zone images of an Advanced Zone Locator
- Sample: Bar Code Locator speed/accuracy properties
- Samples: classify by blackness or by graphical lines
- Fuzzy database lookup in script (CscDatabase.Search)
- Fuzzy database filtering
- Associative Search Database: lookup and filter
- Sample: use table detection results
- Sample: suppress orientation detection for full page OCR
- Sample: reclassify on a specific classification result
- Sample: stop layout classification after the second page
- Sample: script variable sets field confidence
- Sample: relational database queries with native script objects
- Reclassify from validation script events
- Getting help and product version
- Event signatures as declared in the samples

## Script application (index)
Functions supported across several modules (module-specific restrictions are called out on each page): Formatting (script formatters), Line Item Matching Locator (Match from script for validation), Advanced Despeckle image cleanup.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ScriptApplication.html

## Script formatters
- Script formatters appear as objects in the project script and fire an event to format a field's text. Three types: Date, Double, Text; each fires a different event.
```
Private Sub MyFormatter_FormatField(ByVal FieldText As String, FormattedText As String, ErrDescription As String, ValidFormat As Boolean)
Private Sub Formatting_FormatDoubleField(ByVal FieldText As String, FormattedText As String, ErrDescription As String, ValidFormat As Boolean, ByRef DoubleVal As Double, ByRef DoubleFormatted As Boolean)
Private Sub Formatting_FormatDateField(ByVal FieldText As String, FormattedText As String, ErrDescription As String, ValidFormat As Boolean, ByRef DateVal As Date, ByRef DateFormatted As Boolean)
```
| Parameter | Meaning |
|---|---|
| `FieldText` | Text before formatting |
| `FormattedText` | Formatted text |
| `ErrDescription` | Message shown to the user in Validation on a problem |
| `ValidFormat` | Outcome flag |
| `DoubleVal` / `DoubleFormatted` | Double value and whether it is set (Double formatter) |
| `DateVal` / `DateFormatted` | Date value and whether it is set (Date formatter) |
- Sample `EmptyAmounts_FormatDoubleField`: empty text -> `DoubleVal = 0.0`, `FormattedText = "0.00"`, flags TRUE; otherwise forward to a project amount formatter via a temp field: `ValidFormat = DefaultAmountFormatter.FormatField(pfield)` then copy `pfield.Text`, `ErrorDescription`, `DoubleValue`, `DoubleFormatted`. Useful for tax fields usually absent.
**Gotchas:** the invoice validation method requires all input fields to be formatted with an amount formatter. Doing the same in `Document_AfterExtract` means you must repair all formatting flags yourself; a script formatter also gives the auto-initialisation in Validation (for example after splitting a document). The page's prose swaps the Date/Double parameter descriptions (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_Formatting.html

## Line Item Matching Locator from script
- Two script functions: **Match** (match an existing table result against the purchase order database, filling Order Number and MatchPositionIndex per line; for electronic documents or manually indexed lines in Validation) and **Finalize** (update all match remarks and, if fully matched, generate training data during Validation).
- Prerequisites: define the Line Item Matching Locator in the project and add a reference to the Tungsten Cascade Line Item Locator Type Library in the script (the sample comment calls it "Tungsten Cascade Line Item Matching Locator").
- If documents already have a table result and matching runs in Transformation Server, put the locator in a separate class that is never a classification result, or define it in the same class and set the table's Preserve flag TRUE to protect results.
- The table model must contain these global columns, or the script raises a runtime error:

| Column | GCID | Meaning |
|---|---|---|
| Order Number | 9 | Purchase Order Number |
| Description | 2 | Description |
| Quantity | 1 | Quantity |
| UnitPrice | 3 | Unit Price |
| ExtendedPrice | 4 | Total Price |
| MatchPositionIndex | 10000 | Purchase Order Item Number |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_LineItemMatchingLocator.html

## Match function
```
Public Function Match (_
    ByVal pXDoc As CASCADELib.CscXDocument, _
    ByVal sTableFieldName As String, _
    ByVal sPONumbers() As String, _
    ByVal sVendorID As String, _
    ByVal bOverwriteAll _
    ) As Long
```
| Parameter | Meaning |
|---|---|
| `pXDoc` | XDocument with the line items |
| `sTableFieldName` | Table field name |
| `sPONumbers()` | PO numbers; the PO number formatter setting is applied to each before matching |
| `sVendorID` | Optional; may be an empty string |
| `bOverwriteAll` | TRUE: clear MatchPositionIndex and Order Number then re-match all. FALSE: fill only cells that are empty or -1 |
| Return Long | Number of lines whose MatchPositionIndex is not empty and not -1 (overall matched, not just updated) |
- Failed match: MatchPositionIndex = -1. Locator columns configured to be filled from the PO database are filled for matched lines.
- Validity after match: row valid except unit price missing or scaled -> Unit Price invalid; total price scaled -> Total Price invalid; only total price found -> only Total Price valid; OCR errors or match failure -> row invalid.
- Calling pattern (sample): get the locator definition via `Project.ClassByName(sClassName)` and `pClass.Locators.ItemByName(sLocatorName)`, cast `pLocatorDef.LocatorMethod` to `CASCADELib.ICscExtractionMethod` then to `CscLineItemMatchingLocLib.CscLineItemMatchingLocator`, call `oILIMLoc.Match(pXDoc, sTableFieldName, sPONumbers, sVendorID, False)`. 0 returned = nothing matched, table unchanged.
- Samples call it from `ValidationForm_ButtonClicked` (Validation button re-matches an operator-edited table) and from `Document_AfterExtract` (table from an electronic document or another locator).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_MatchFunction.html

## Finalize function (Line Item Matching Locator)
- Called in Validation. Updates all match remarks in the Match Remark column (global column ID 16000) if the table model has it. If training-data generation is configured for the locator and all rows are matched, it creates a training document (used in addition to server-created ones). Matched = every row's MatchPositionIndex is not -1 and the matching columns (Quantity, UnitPrice, ExtendedPrice) have data with coordinates.
- Does not update existing Order Number or MatchPositionIndex data, nor columns filled from the PO database (only Match does that).
```
Public Function Finalize (_
    ByVal pXDoc As CASCADELib.CscXDocument, _
    ByVal sTableFieldName As String, _
    ByVal sVendorID As String _
    ) As Long
```
| Parameter | Meaning |
|---|---|
| `pXDoc` | Document to finalize |
| `sTableFieldName` | Table field with the line items |
| `sVendorID` | Optional; may be an empty string |
| Return Long | Rows whose MatchPositionIndex is not empty and not -1; equals the table row count when fully matched |
- All rows need a valid purchase order number (same or different per row) for all rows to be matched.
- Calling pattern is the same cast as Match, then `oILIMLoc.Finalize(pXDoc, sTableFieldName, sVendorID)`. The text says to call it from the Document_Validated event; the sample uses `ValidationForm_DocumentValidated` with `Finalize(pXDoc, "Base", "LIMLoc", "POLineItems", "")`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_FinalizeFunction.html

## Decimal separator control (Line Item Matching Locator)
- The locator auto-detects the decimal separator from document data and from the PO database order positions (helps with ambiguous values such as 1,000 vs 1.000). Mixed separators can come from poor recognition; script can control it per document.
- If detection fails for specific vendors, a Script Locator can set the separator for that vendor per document.
- To see what was used in detect mode, inspect `LastDocumentDecimalSeparator` (`LastDatabaseDecimalSeparator`) of the locator in a debugging session, for example in `Document_AfterExtract`.
- The database separator does not need setting per document; you may use `Application_InitializeScript` to set it for the whole application session.
- Sample `SetDecimalSeparator`: cast the locator definition (as for Match) and set `oILIMLoc.DocumentDecimalSeparatorMode` to `CscDot`, `CscComma` or `CscDetect`. Requires a reference to the "Cascade Line Item Matching Locator" library.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DecimalSeparatorControl.html

## Classification Locator result details in script
- Full classification results per alternative of the Classification Locator are stored. With the **Classification Mode** setting at the **Complete document (hierarchical)** value, they are available to script.
- Sample (in `Document_AfterLocate`): read the XValue `__LayoutClassificationResult__` (and `__ContentClassificationResult__`) from `Alternatives(0).XValues` of the Classification Locator in `pXDoc.Locators`, and load each into a `New CscResult` via `LoadFromXmlString`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassificationAdditionalInformation.html

## Advanced Despeckle image cleanup (CscBlobRemoval)
- Removes unwanted blobs from an image or detects blobs (for example handwritten signatures). In the Transformation Designer UI, image cleanup methods are usable only for the Advanced Zone Locator; via script it can be applied elsewhere.
- Requires a reference to the CscForms library (the sample comment says "Tungsten Cascade Forms Processing"); object `CSCFORMSLib.CscBlobRemoval`.
```
AddBlobRule (MaxMass As Long, MaxProportion As Long, MinWidth As Long, MaxWidth As Long, MinHeight As Long, MaxHeight As Long, MinSeparation As Long, bDiagonal As Boolean)
Public Sub AddBlobRule2 (MinMass As Long, MaxMass As Long, MinProportion As Long, MaxProportion As Long, MinWidth As Long, MaxWidth As Long, MinHeight As Long, MaxHeight As Long, MinSeparation As Long, bDiagonal As Boolean)
Public Sub DetectBlobs (pImage As ICscImage)
Public Function RemoveBlobs (pImage As ICscImage) As ICscImage
Public Function DetectAndRemoveBlobs (pImage As ICscImage) As ICscImage
Public Function BlobCount () As Long
Public Function GetBlob (Index As Long) As CscBlobInfo
```
| Member | Behaviour |
|---|---|
| `AddBlobRule` / `AddBlobRule2` | Add a rule (several rules allowed). Rule2 adds MinMass and MinProportion |
| `DetectBlobs` | Detects blobs matching any rule; does not remove; stores info |
| `RemoveBlobs` | Detects and removes; returns modified image, original unchanged; stores no info |
| `DetectAndRemoveBlobs` | Detects and removes; returns modified image, original unchanged; stores info |
| `BlobCount` | Count after DetectBlobs or DetectAndRemoveBlobs; zero after RemoveBlobs |
| `GetBlob` | Blob by Index, 0 to BlobCount-1 |

Rule parameters: Mass = pixel count (MinMass/MaxMass); Proportion = percent of black pixels in the bounding rectangle (MinProportion/MaxProportion); MinWidth/MaxWidth/MinHeight/MaxHeight in pixels; MinSeparation = minimum distance in pixels to neighbours; bDiagonal TRUE counts diagonal connections, FALSE only horizontal/vertical.
Typical proportions: handwritten signatures 5-30%, handprinted text 20-50%, machine-printed text 30-80%.
`CscBlobInfo` fields: x and y (bounding rectangle left/top), `Width`, `Height` (pixels), `Mass` (black pixels), `Proportion`.
- Signature sample (200 DPI image, in `Document_BeforeExtract`): `br.AddBlobRule2(250, 0, 5, 30, 40, 500, 10, 300, 0, True)` then `br.DetectBlobs(pXDoc.CDoc.Pages(0).GetBitonalImage(Project.ColorConversion))`, loop `GetBlob`. Suggested constraints at 200 DPI: minimum mass 250 pixels, width 40-500, height 10-300.
**Gotchas:** the sample passes MaxMass 0 and reads `bi.Prop`, while the CscBlobInfo page names the field `Proportion` (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_AdvancedDespeckleImageCleanup.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_AddBlobRule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_AddBlobRule2.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DetectBlobs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_RemoveBlobs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DetectAndRemoveBlobs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_BlobCount.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_GetBlob.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_CscBlobInfo.html

## Project resources (localised strings)
- `Project.Resources` gives access to key/value string resources defined and administered in Transformation Designer; multi-language projects can attach a translation per language.
- Syntax: `Project.Resources.GetString("MyKey")`. Use for message boxes and for scripted Formatters, Validation Methods or Document Review Methods returning translated error messages.
- Sample (project script):
```
Private Sub ValidationMethod_Validate(ByVal pValItem As CASCADELib.ICscXDocValidationItem, ByRef ErrDescription As String, ByRef ValidField As Boolean)
   ErrDescription = Project.Resources.GetString("ValidationMethodError")
```
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ProjectResources.html

## Dynamically load DLLs in script (Assembly Resolver)
The Assembly Resolver loads a COM DLL or COM-enabled .NET DLL in script. A registration-free COM DLL can become part of the Classification/Extraction Group and is transported with the CG/EG when released.
1. **Create a registration-free COM DLL and manifest file**: build an ordinary COM DLL without registering it; a .NET-based COM DLL also needs a manifest (sample manifest: `assemblyIdentity` for the app plus a `dependentAssembly` with `processorArchitecture="x86"`). For .NET, select **Register for COM interop** in the Visual Studio project properties; you can unregister it before deploying.
2. **Place the DLL**: go to where the project is stored (in Transformation Designer, hover over the **Extraction Training Set** to see the temp folder holding the CG or EG project), create a directory called `Custom`, copy the DLL and manifest there, then release the project. Releasing the Classification Group or Extraction Group transports the Custom directory.
3. **Invoke the assembly** in `Application_InitializeScript`:
```
Set m_AssemblyResolver = New Transformation_Extensions.AssemblyResolver
m_AssemblyResolver.Init(m_ProjectFolder & "\Custom", Project.ScriptExecutionMode = CscScriptModeServerDesign)
Set m_ManifestActivator = CreateObject("Microsoft.Windows.ActCtx")
m_ManifestActivator.manifest = m_ProjectFolder & "\Custom\dl.manifest"
Set m_myObject = m_ManifestActivator.CreateObject("MyCompanyName.My.COM.Example.TestObject")
```
The project folder is derived with `FileSystemObject`: `fso.GetFile(Project.FileName).ParentFolder.Path`; the sample guards with `If m_myObject Is Nothing`.
**Gotchas:** the sample does not declare `m_ProjectFolder`; the manifest file name in the sample (`dl.manifest`) is an example. The required script reference for `Transformation_Extensions` and `FileSystemObject` is not stated.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DynamicallyLoadDLLsinScript.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_CreateaRegistrationFreeCOMDLLandManifestFile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/t_PlacetheDLL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_InvoketheAssembly.html

## Script samples index
Samples provided: Access DPI; Accessing preprocessed zone images of Advanced Zone Locator; Bar Code Locator sample to improve recognition; Classification by blackness for single classes; Classification by graphical lines; Database Lookup in specific columns; Database Lookup with an Associative Search Database; Dynamically suppress orientation detection for full page OCR; Filter with an Associative Search Database; Reclassify if the classification result has a specific value; Skip layout classification after second page; Use a Script Variable to set field confidence; Use locator results for Standard Document Separation; Database queries using native script objects. (Use table detection results also exists as a page.) Each is summarised below.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ScriptSamples.html

## Sample: Access DPI
Read resolution per page: `pXDoc.CDoc.Pages(PAGENUMBER).XRes` (horizontal) and `.YRes` (vertical). Normally 300 for scan and 200 for fax.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_AccessDPI.html

## Sample: Access preprocessed zone images of an Advanced Zone Locator
- Zone images are not available to script by default (memory). Set the locator's `SaveXDocImages` = True in the class script `Document_BeforeExtract` (get it via `Project.ClassByName`, `Locators.ItemByName` and `LocatorMethod` as `CscAdvZoneLocator`).
- After extraction (for example `Document_AfterExtract`) read `pXDoc.Representations.ItemByName("AdvZoneLoc")`, `.Images(0)` (first defined zone), `.Image`, then for example save it with `oImg.Save`. Registered coordinates, original coordinates and preprocessed image per zone are available; not saved to disk.
- Requires a reference (**References** from the **Edit** menu) to Tungsten Cascade Advanced Zone Locator 4.0 on the script sheet.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_AccessPreprocessedZoneImagesofanAdvancedZoneLocator.html

## Sample: Bar Code Locator speed/accuracy properties
With the OmniPage recognition engine the Bar Code Locator exposes:

| Property | Values |
|---|---|
| `BarTradeOff` | `CscBarcodeLocTradeOffBalanced` (balance), `CscBarcodeLocTradeOffMostAccurate` (accuracy, slower), `CscBarcodeLocTradeOffFastest` (speed, may lower accuracy) |
| `BarScanInterval` | Scan lines (1 pixel high) skipped when analysing a candidate. Default: 5 (every fifth line); 1 = every line |
- Lower interval increases detection time; a higher interval is recommended when performance matters or image quality and size are good. Test thoroughly so small bar codes are still detected.
- Sample sets them in `Document_BeforeLocate` when `LocatorName` matches, via `Project.ClassByName`, `Locators.ItemByName(LocatorName).LocatorMethod` as `CscBarcodeLocator`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_BarCodeLocatorSample.html

## Samples: classify by blackness or by graphical lines
For documents with no typical layout or content. Both run in project script `Document_AfterClassifyXDoc`, check the first 3 pages via `pXDoc.CDoc.Pages(i).GetBitonalImage(Project.ColorConversion)`, and call `pXDoc.Reclassify` with the target class and confidence 1.0 when detected.
- Blackness (scanned photos, class "Pictures"): split the page into 5 x 7 tiles ignoring a half-tile border, `pImage.GetBlackness` per tile; a tile is black if > 0.4; more than 3 black tiles = photo. Checks distribution to avoid false hits from logos.
- Graphical lines (charts/diagrams with grids, class "Charts"): `New CscLinesDetection` with `DetectHorLines`/`DetectVerLines` True, `MinHorLineLenMM`/`MinVerLineLenMM` 40, skip 5% border, `DetectLines`; requires more than 8 horizontal and 8 vertical lines (`HorLineCount`, `VerLineCount`). Requires bitonal image (`BitsPerSample` and `SamplesPerPixel` = 1) and a reference to Tungsten Cascade Forms Processing 2.0.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassificationbyBlacknessforSingleClasses.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassificationbyGraphicalLines.html

## Fuzzy database lookup in script (CscDatabase.Search)
- `CscDatabase.Search()` and derivatives such as `Search2()` or `Search3()` are supported for fuzzy databases only.
- Pattern: `Set DB = Project.Databases.ItemByName("German")`, `DB.Search(Fields, FieldIDs, CscEvalMatchQuery, 5)`, then `DB.GetRecordData64(DBResItems(0).RecID64)` and `DBResItems(0).Score`.
- `FieldIDs` choose the column for each search value; 0 = search all columns. Indexes apply only to the subset of columns checked in the DB import dialog (check 5 of 8 columns -> index 1 to 5). Useful when columns hold similar or interchangeable data (first/last name).
- `GetRecordData64` replaces the deprecated `GetRecordData`, which is no longer supported.
**Gotchas:** database import preprocessing (additional delimiters, ignore characters, substitution pairs) is applied by a Database Locator but not when you search the database directly in script. Apply it to the query yourself: replace each char of `DB.AdditionalDelimiterChars` with a blank and `Split`; remove `DB.RemoveChars`; apply each `DB.GetSubstitutionPair(i,value,substitute)` for `i` up to `DB.SubstitutionPairCount-1`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DatabaseLookupinSpecificColumns.html

## Fuzzy database filtering
- Filtering limits records for fuzzy search; fuzzy databases only. The column must have the **Filter** option selected in the **Import Settings for Database** window.
```
void AddFilteringItem(string FieldName, string filterText);
void RemoveFilteringItem(string FieldName);
void GetFilteringItem(uint Index, out string pFieldName, out string pFilterText);
uint GetFilteringItemCount();
void ClearFilteringItems();
```
- Callable any time. Filter changes are kept in memory and used by every fuzzy search until a clear function is called or the project is reloaded. Sample clears then adds items in `Document_BeforeExtract`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DatabaseLookupwithFiltering.html

## Associative Search Database: lookup and filter
- Results come back as a `CscXDocField`. Get the object via `Project.Databases.ItemByName("InvoiceVendors").AssociativeSearch` (`CscAssociativeSearchDatabase`).
- `SearchText(VendorName)` searches a string; `SearchDocument(pXDoc)` searches a whole document.
- Filtering: the column must have its **Filter** setting selected in the **Associative Search Database Properties** window. Call `ClearFilterAttributes()` then `AddFilterAttribute strFilterColumn, strFilterText`; the sample does this in `Document_BeforeLocate` when `LocatorName = "DBLoc"`, filtering on a "Client" field value.
- The filter sample needs a reference to the Cedar Associative Search Engine Library on its script sheet.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DatabaseLookupwithanAssociativeSearchDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_FilterwithanAssociativeSearchDatabase.html

## Sample: use table detection results
- With table detection enabled (no training documents needed), all results are saved in the XDoc and can be read by script: `pXDoc.Representations.Default.Tables(i)` (`CscXDocTable`), `table.StartPage`, `HeaderCells`, `IsRepeatedOnPage`, `PageBoundingBoxes.ItemByPage`, `PageWords`, `LineIndex`, `pXDoc.TextLines`.
- Sample (`Document_AfterExtract`) finds the topmost header cell of each table and checks the text line just above it for "operating expenses", reporting the page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_UseTableDetectionResults.html

## Sample: suppress orientation detection for full page OCR
- The Automatic Rotation setting for full-text OCR is project-wide; it cannot be switched off per class at extraction time.
- Workaround in `Document_AfterClassifyXDoc`: if `pXDoc.ExtractionClass = "MyClass"`, change each page's `Rotation` from `Csc_RT_Unknown` to `Csc_RT_NoRotation`.
- Only needed when the document is classified without layout classification or OCR (default classification result, classification in script, or manual classification in Document Review).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DynamicallySupressOrientationDetectionforFullPageOCR.html

## Sample: reclassify on a specific classification result
- `pXDoc.Reclassify("ClassB", 1.0)` in `Document_AfterClassifyXDoc` when `pXDoc.ExtractionClass = "ClassA"`. The confidence parameter is optional; 0 if not specified.
- To detect endless loops, Reclassify is limited to once per classification step and up to 100 times per extraction step. Extraction data can also be used to redirect.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ReclassifyifClassificationResultHasaSpecificValue.html

## Sample: stop layout classification after the second page
- **Classify first page only** (Project Settings) restricts classification to page 1; a document can stay unclassified if minimum confidence and distance are not reached. **Classify each page** classifies page by page until a result or all pages are done.
- To stop after page 2: select **Classify each page**, then in the project script:
```
Private Sub Document_AfterClassifyImage(pXDoc As CASCADELib.CscXDocument, ByVal PageNr As Long, bExit As Boolean)
     If PageNr >= 2 Then
     bExit = True
   End If
End Sub
```
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_SkipLayoutClassificationAfterSecondPage.html

## Sample: script variable sets field confidence
- Script variables are stored in an XML file external to the project and can be updated separately (configured in Transformation Designer; see its help).
- `Project.ScriptVariables.ItemByName("Threshold").Value` read as string, then set `LocatorThreshold` = `CDbl(sThreshold)` on field `Surname` of class `ClassA` (via `Project.ClassByName` and `Fields.ItemByName`) in `Document_BeforeExtract`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_UseaScriptVariabletoSetFieldConfidence.html

## Sample: relational database queries with native script objects
For a relational database defined in Project Settings (sample "TestDB", columns NAME and ID): `Project.Databases.ItemByName("TestDB")` -> `db.SQLTable.CreateQuery` (`CscSQLQuery`) -> `query.SetCustomWhere("ID=1")` -> `query.ExecuteQuery` (`CscSQLRecordset`) -> `Result.Rows` (`CscSQLRows`) -> `rows.ItemByIndex(0)` (`CscSQLRow`) -> `row.CellByName("NAME").Value`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_HowToRunDatabaseQueriesUsingNativeTransformationScriptObjects.html

## Reclassify from validation script events
Events supporting `Reclassify` in validation (* = also supported by the Thin Clients):

| Event | Thin Clients |
|---|---|
| `Document_Validated` | yes |
| `ValidationForm_DocumentLoaded` | yes |
| `ValidationForm_AfterFieldConfirmed` | yes |
| `ValidationForm_AfterTableCellConfirmed` | yes |
| `ValidationForm_AfterTableRowAdded` | yes |
| `ValidationForm_BeforeTableRowDeleted` | yes |
| `ValidationForm_ButtonClicked` | yes |
| `ValidationForm_AfterFieldChanged` | no |
| `ValidationForm_AfterTableCellChanged` | no |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ReclassifyValidationEvents.html

## Getting help and product version
- Knowledge Portal: https://knowledge.tungstenautomation.com/ (articles, docs, Community, Customer and Partner Portals, support policies).
- Product version: in Transformation Designer select **About** (upper-right) or press Alt + F1; in a tool or rich-client user module use **Help** menu > **About**; in a Thin Client user module select **About** (upper-right) or press CTRL, I. Copy the About window contents for support.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/All_Shared/shared_c_gettinghelp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/All_Shared/shared_t_GetProductVersion.html

## Event signatures as declared in the samples
These are the declarations used in the help's samples (not a formal reference). `ByVal` usage differs between samples for the same event (for example `Document_BeforeExtract` and `Document_AfterExtract` appear both with and without `ByVal`).
```
Private Sub Document_BeforeProcessXDoc(pXDoc As CASCADELib.CscXDocument)
Private Sub Document_AfterClassifyXDoc(pXDoc As CASCADELib.CscXDocument)
Private Sub Document_AfterClassifyImage(pXDoc As CASCADELib.CscXDocument, ByVal PageNr As Long, bExit As Boolean)
Private Sub Document_BeforeExtract(ByVal pXDoc As CASCADELib.CscXDocument)
Private Sub Document_AfterExtract(ByVal pXDoc As CASCADELib.CscXDocument)
Private Sub Document_BeforeLocate(ByVal pXDoc As CASCADELib.CscXDocument, ByVal LocatorName As String)
Private Sub Document_AfterLocate(ByVal pXDoc As CASCADELib.CscXDocument, ByVal LocatorName As String)
Private Sub Document_Validated(ByVal pXDoc As CASCADELib.CscXDocument)
Private Sub Batch_Open(ByVal pXRootFolder As CASCADELib.CscXFolder)
Private Sub ValidationForm_ButtonClicked(ByVal ButtonName As String, ByVal pXDoc As CASCADELib.CscXDocument)
Private Sub ValidationForm_DocumentValidated(ByVal pXDoc As CASCADELib.CscXDocument)
Public Sub Application_InitializeScript()
```
- `Document_BeforeLocate`/`Document_AfterLocate` are document-level events that receive the locator name; samples branch on `LocatorName`.
- `Document_AfterClassifyImage`: set `bExit` True to stop classifying further pages.
- `Application_InitializeScript` is used for once-per-session setup (decimal separator for the database, loading DLLs).
- Separation, rotation, OCR reread, script locator, formatter and validation method signatures are in their own topics.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ProcessDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassificationbyBlacknessforSingleClasses.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_SkipLayoutClassificationAfterSecondPage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_AdvancedDespeckleImageCleanup.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_AccessPreprocessedZoneImagesofanAdvancedZoneLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_MatchFunction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_UseTableDetectionResults.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_BarCodeLocatorSample.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassificationAdditionalInformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassificationOnlineLearning.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_FinalizeFunction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_InvoketheAssembly.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_DecimalSeparatorControl.html
