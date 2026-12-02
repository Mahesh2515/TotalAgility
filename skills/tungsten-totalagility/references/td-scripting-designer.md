# Transformation Designer: scripting, Designer

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Pass XValues to a Transformation activity (script access)
- Paragraph detection (with Classification Locator and scripts)
- Script formatter
- Scripting in Transformation Designer: editor and sheets
- Script resources
- External script variables
- Automatically export scripts
- Test runtime script events
- Classification based on extraction and reclassification via script
- Auto Extract Locator: writing descriptions, inferred fields, limits
- Line Item Matching Locator: match by script
- Script Locator
- Script validation methods (single field and multi-field)

## Pass XValues to a Transformation activity (script access)
Two ways to get values from the TotalAgility process into a Transformation Designer script:
1. Capture activity input variables: available as folder XValues named KTA.InputVariable.<name>. Example for input variable test: `pXDoc.Fields(1).Text = pXDoc.ParentFolder.XValues.ItemByName("KTA.InputVariable.test").Value`
2. Document text extensions with the XValue prefix: a text extension named XValue.MyName is readable as a document XValue: `pXDoc.Fields(0).Text = pXDoc.XValues.ItemByName("MyName").Value`
**Gotchas:** input variables are on `pXDoc.ParentFolder.XValues`; text extensions are on `pXDoc.XValues` without the XValue. prefix.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_PassXValuestoaTransformationActivity.html

## Paragraph detection (with Classification Locator and scripts)
Paragraph detection runs as part of recognition; detected paragraphs feed a Classification Locator or a script. Use cases: find specific clauses in contracts (classify paragraphs, populate a field with one paragraph or a table with several); split a dense multi-column list into records via script.
- Handles multiple columns, mixed fonts and effects, embedded images, numbered/bulleted lists.
- Classification Locator: needs a reference project with paragraph detection enabled and **Classification Mode** set to **By Paragraph (text only)**; results populate simple fields or a table field.
- Scripts can read detected and classified paragraphs (for example export them and show them in a table field).
**Gotchas:**
- Works best on text-only documents; degrades as layout complexity rises.
- Not supported: right-to-left languages, text files. Built for machine print; handwriting may fail.
- OCR errors cause split paragraphs, missed bullets merging items, or noise detected as bullets.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_ParagraphDetection.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_ParagraphsandtheClassificationLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_ScriptsandParagraphDetection.html

## Script formatter
Formatting done in script.
| Setting | Meaning |
|---|---|
| **Field data type** | **Text** (default), **Double / Amount**, **Date**; changes the generated sample code. |
| **Script Sample** | Sample code to copy (**Select**, **Copy**) into the script editor; **Show Script** opens a larger window. |
Pattern from the docs (reuses an existing amount formatter `AmountFormat` and appends a euro sign):
```vb
Private Sub ScriptFormat_FormatField(ByVal FieldText As String, FormattedText As String, ErrDescription As String, ValidFormat As Boolean)
   Dim valid As Boolean
   valid = AmountFormat.FormatField(FieldText, FormattedText, ErrDescription)
   FormattedText = FormattedText + " €"
   ValidFormat = valid
End Sub
```
Pattern: the event is named after the formatter plus _FormatField, and other formatters are callable through their own FormatField method.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Formatting/t_SettingUpaScriptFormatter.html

## Scripting in Transformation Designer: editor and sheets
Events fire during separation, classification, extraction and validation and can be filled with WinWrap Basic code. Script management covers the WinWrap Basic Script Editor, script resources and external script variables; full reference is the Tungsten TotalAgility Scripting Help.
**Where:** Script Code window: right-click the project class or a class in the Project Tree > **Show Script**, or the script icon in the Details window caption.
| Sheet | Caption | Object list | Use for |
|---|---|---|---|
| Tab 1 (project class level) | Project – Script Code | Batch handling, documents before classification, shared formatting/validation/document review objects | Batch and application events, general extraction script (Script Locator, field extraction, field validation methods), Validation and Verification form scripting, formatting (`FormatField`, `FormatDateField`, `FormatDoubleField` in the Proc list). |
| One tab per class | `<ClassName> - Script Code` | Document and its fields | Class-specific extraction and validation events. |
- Check the window caption to be sure you are on the right sheet before scripting.
- Testing documents runs class/extraction/validation code, but batch and application events do not run; test those with runtime script events (see below).
- Hidden Script Code window during a runaway script: **Pause** shows it; **Ctrl + BREAK** shows it and breaks.
- Editor help menu: Editor Help, Language Help (Shift + F1), Scripting Help, Scripting Object References, Topic Search (F1).
- Opening an older project auto-updates scripts whose field, formatter or validation method variable names changed under the new name mapping; an upgrade warning tells you.
Script variable name characters: A-Z, a-z, 0-9, underscore, áàâóòôúùûéèêíìî, äöüÄÖÜß, ÁÀÂÓÒÔÚÙÛÉÈÊÍÌÎ. Any other character makes the name be substituted, for example a field "Field-New" becomes `Field<n>` (n = its index by Project Tree position); same for script locators, script validation methods and script formatters.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/c_ManageScripts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/c_ScriptPrograms.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/c_SpecialCharactersinScript.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/t_ScriptingonProjectLevel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/t_ScriptingonClassLevel.html

## Script resources
Key/string pairs (error messages, field values, log entries) referenced from script instead of hard-coded text.
**Where:** **Project** tab > **Configuration** group > **Script Resources** (**Add** / **Delete** rows of **Key** and **Default String**).
```vb
Private Sub Document_BeforeExtract(ByVal pXDoc As CASCADELib.CscXDocument)
   pXDoc.Fields.ItemByIndex(0).Text = Project.Resources.GetString("Text1")
End Sub
```
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/c_ScriptResources.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/t_AddingaScriptResource.html

## External script variables
Name/value pairs stored outside the project in `<Project Name>_ScriptVariables.xml` in the project root, so values (for example confidence thresholds, log paths) can be changed in production by editing the XML without shipping a new project.
**Where:** **Project** tab > **Configuration** group > **Script Variables**: **Add** (new row named "Variable <n>"), **Delete**, **Reload** (re-reads the XML if edited while the project is open); edit a value in the **Value** cell, Enter, OK, save.
```xml
<KTM><ScriptVariables>
  <ScriptVariable key="ScriptLogPath" value="C:\Logs"/>
  <ScriptVariable key="EnableLogging" value="TRUE"/>
</ScriptVariables></KTM>
```
Read in script with `Project.ScriptVariables("EnableLogging")`.
**Gotchas:** Add and delete variables in Transformation Designer (script must change accordingly); values can be edited in a text editor. Save the XML as UTF-8; saving as ANSI (for example Notepad) can corrupt it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/c_ExternalScriptVariables.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/t_AddingaScriptVariable.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/t_ChangingtheValueofaScriptVariable.html

## Automatically export scripts
**Where:** **Project Settings** > **General** > **Scripting** group > **Auto export scripts** (default Selected): all scripts are written to a `<ProjectName>_Scripts` folder next to the .fpr project file, overwritten on every save. Useful for source control or diffing.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/t_AutoExportScripts.html

## Test runtime script events
Application and batch events do not run during normal document tests; simulate them here.
**Where:** Documents window > select test subset > **Hierarchy View** (the batch) > **Runtime Script Events** > **Configure**.
| Setting | Values |
|---|---|
| **Module** | Transformation Server Step 1, Document Review, Transformation Server Step 2 (list depends on project) |
| **Event** | `Application_InitializeScript`, `Application_InitializeBatch`, `Batch_Open`, `Batch_Close`, `Application_DeinitializeScript` |
| **Close Mode** (only for `Batch_Close`) | **Final**, **Suspend**, **Error**, **Child** (route to child batch), **Parent** (route to parent batch) |
OK runs the script for the configured event.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TestingandOptimizingaProject/t_TestingRuntimeScriptEvents.html

## Classification based on extraction and reclassification via script
Define fields at project level to extract before classification and use the result (bar code, zones, form IDs) to classify. Change the result in script with the `Reclassify` method, e.g. in `Document_AfterClassifyXDoc`:
```vb
Private Sub Document_AfterClassifyXDoc(pXDoc As CASCADELib.CscXDocument)
  If pXDoc.Fields(0).Text = "XYZ" Then
    pXDoc.Reclassify "NewClass3"
  End If
End Sub
```
- The Project Class extraction events for unclassified documents run before classification and can be used.
- Project-level fields/locators are not re-extracted later: after extraction their "Preserve" flag is set to True and saved in the document; set it to False at the start of extraction (e.g. in the BeforeExtract event) if the new class must re-extract them.
- Calling `Reclassify` in class extraction events stops extraction for that class and runs extraction for the new class. Details are in the Scripting Help (Reclassify Documents via Script).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_ClassificationBasedonExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_ReclassificationofDocuments.html

## Auto Extract Locator: writing descriptions, inferred fields, limits
Description guidance: simple words and sentences describing the data; no instructions or questions; be specific; avoid ambiguity; list expected values; put formatting and the no-result behaviour in the description; avoid data unrelated to the document. Descriptions are read literally ("The first name on the form" may return any first name; prefer "The first name of the sender").
Good examples: SSN "The Social Security Number of the person submitting the form."; UtilityBillType with allowed values Gas, Power, Water; Due Date "in the format of YYYY/MM/DD".
Bad examples and why: approval decisions (LLM cannot know your processes); "previous balance" with multiple accounts (be specific: first account); largest amount and age from date of birth (LLMs may not do maths and do not know the current date); questions or instructions instead of descriptions.
Inferred or derived fields: values not printed but derivable (utility type from words like power or sewage; document language; country from an address, for example 3-character ISO code; currency symbol or code; time zone). The highlight may not point to a useful location. More inference = lower chance of success. A field returns one value: with several utility types, the first listed is returned.
Limitations: maths is attempted but unreliable; no knowledge of the current date (cannot flag future dates); no third-party input such as reading a URL; if a description matches two items only the first is returned (be more specific or use two subfields). Experiment with wording through testing.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AutoExtractLocator/c_descriptionBestPractices.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AutoExtractLocator/c_InferredOrDerivedFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AutoExtractLocator/c_DescriptionLimitations.html

## Line Item Matching Locator: match by script
A locator can run the matching step on its own, without line item extraction (common for electronic documents, or in the Validation module where matching is a validation step). It returns a result when the extracted line items match back-end ERP data. If the Validation user edits the table, matching information (including match remarks, if enabled) is updated for that line item.
- The `Match` method is available only through script programming and uses a defined instance of the Line Item Matching Locator. Details are in the Scripting Help (not in these pages).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LineItemMatchingLocator/c_Matching.html

## Script Locator
Raises a script event in which your code fills the locator field with alternatives (from preceding locators or custom data). Alternatives are sorted by confidence after the event. The event fires for each Script Locator when Transformation Server runs.
- Extraction type: **Simple field** = "single" (default; like a Format Locator), **Group field** = "group" (subfields, like an Advanced Zone Locator; Add/Delete subfields, select to rename). Subfield names must match those used in the script.
- Testing gotcha: dependent locators are not processed when you test the Script Locator; run them first (their **Test**, or F7 on a test document for full extraction).
**Where:** Properties, **Field Definition** tab, **Create**; then **Show Script**, in the **Proc** list select `LocateAlternatives`; edit in Script Code window; **File** > **Close Window** saves.
Script pattern from the page:
```
Dim pLocator As ICscXDocField
Set pLocator = pXDoc.Locators.ItemByName(<Name of Script Locator>)
pLocator.Alternatives.Create
pXDoc.Locators.ItemByName(<Locator Name>).Alternatives(<N>).Text
pXDoc.Locators.ItemByName(<Locator Name>).Alternatives(<N>).Subfields.ItemByName(<Subfield Name>).Text
pLocator.Alternatives(<N>).Text = <Text Value>
pLocator.Alternatives(<N>).Confidence = <Confidence Value>   ' between 0 and 1
pLocator.Alternatives(<N>).Top = <Top Coordinate>     ' coordinates in pixels, optional
pLocator.Alternatives(<N>).Left = <Left Coordinate>
pLocator.Alternatives(<N>).Height = <Height>
pLocator.Alternatives(<N>).Width = <Width>
```
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ScriptLocator/c_ScriptLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ScriptLocator/t_ConfigureScriptLocator.html

## Script validation methods (single field and multi-field)
- **Single Field Script Validation**: more complex single-field checks; not fired unless all previous rules in the sequence succeed. **Script Sample** (default sample to modify; **Select** and **Copy** buttons to paste into the script editor; **Show Script** for a larger window). Test with **Sample input text** and **Validate**; **Close** saves.
- **Multi-field Script Validation**: complex invoice calculations to ensure the total is correct; if the first part of the rule fails, later parts are not executed. Settings: **Required Fields** (Add, Delete, Move Up, Move Down; the **Script Sample** updates automatically), **Script Sample**, **Please select the data type you want to use in script** (Default: Strings). Testing: enter values in **Test Value**, and because methods are not yet assigned to fields, pick a temporary formatter in **Specify a field formatting here for testing date or double values inside the script** if the script uses `DoubleValue` or `DateValue`; then **Validate**.
- Both: changing the event type changes the script sample; update your project or class script accordingly. Script signatures are not given on these pages (see Scripting Help).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/t_AddSingleFieldScriptValidationMethod.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/t_AddMultiFieldScriptValidationMethod.html
