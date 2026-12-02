# Script locator SL_CustNo (Transformation Designer, TotalAgility 2026.4)

## Answer

Create a Script Locator named `SL_CustNo` as a **Simple field**. Its code goes in the event `SL_CustNo_LocateAlternatives`, in the **class script sheet of the class that owns the locator**. You hand the value back by creating an alternative on `pLocator` and setting its `Text` and `Confidence`. There is no `Return` statement and no function result. After the event, TotalAgility sorts the alternatives by confidence.

I assume 2026.4 on-premise. Nothing in the documented Script Locator pages differs between deployment types. No tenant profile was available, so none was checked.

## Steps

1. In the Project Tree, open the class that should extract the value. Add a locator of type **Script Locator** and name it exactly `SL_CustNo`.
   - Name characters allowed are A-Z, a-z, 0-9, underscore and the listed accented letters. Any other character is substituted in the script name, so keep to letters, digits and underscore.
2. On the **Field Definition** tab, under Extraction type, keep **Simple field** ("single", the default). You want one text value. Choose Group field only if you need subfields.
3. Open the script: **Properties > Field Definition tab > Create**, then **Show Script**. You can also right-click the class and choose **Show Script**.
4. Check the window caption. It must read `<ClassName> - Script Code` for the class that owns `SL_CustNo`.
   - The event is "only available in that class script".
   - The editor's Object list then shows `SL_CustNo`.
5. In the **Proc** list select `LocateAlternatives`. The editor inserts the event procedure `SL_CustNo_LocateAlternatives`.
6. Paste the code below inside it.
7. Close with **File > Close Window**, which saves.
8. Test (see Limits).

## Event procedure and signature

Documented form:

```
Private Sub LocatorName_LocateAlternatives(ByVal pXDoc As CASCADELib.CscXDocument, ByVal pLocator As CscXDocField)
```

For this locator the name is `SL_CustNo_LocateAlternatives`. Use the declaration the editor generates from the Proc list. The help's samples vary slightly in `ByVal` and namespace prefix (see Limits).

```basic
Private Sub SL_CustNo_LocateAlternatives(ByVal pXDoc As CASCADELib.CscXDocument, ByVal pLocator As CASCADELib.CscXDocField)
   Const KEY As String = "Cust No:"
   Dim i As Long
   Dim sLine As String
   Dim p As Long
   Dim sValue As String
   Dim oAlt As CASCADELib.CscXDocFieldAlternative

   For i = 0 To pXDoc.TextLines.Count - 1
      sLine = pXDoc.TextLines(i).Text
      p = InStr(1, sLine, KEY, vbTextCompare)
      If p > 0 Then
         sValue = Trim$(Mid$(sLine, p + Len(KEY)))
         If Len(sValue) > 0 Then
            Set oAlt = pLocator.Alternatives.Create()
            oAlt.Text = sValue
            oAlt.Confidence = 0.9      ' between 0 and 1 (0.2 = 20 percent)
         End If
      End If
   Next i
End Sub
```

How the value is handed back:

- `pLocator.Alternatives.Create()` makes a new alternative. Use `Set` when assigning the result to an object variable.
- A simple alternative needs **Text** and **Confidence**.
- Optional position fields are `Top`, `Left`, `Height` and `Width`, in pixels.
- The alternatives are the locator's result. Downstream fields and locators below `SL_CustNo` in the Project Tree, and the field you map it to, read them.
- To read another locator's result inside the script, use `pXDoc.Locators.ItemByName("<name>").Alternatives(<N>).Text`.

## Limits and caveats

- **Reading the text.** The 2026.4 notes name `pXDoc.TextLines` but do not document its members or any word or text-search API. `TextLines.Count`, `TextLines(i).Text` and the string functions are my assumption; the string functions are standard VBA-compatible Basic. Check the member names in the editor's Scripting Object References (Help menu) before you rely on them. Not stated in the TotalAgility 2026.4 documentation: whether a line break can split "Cust No:" from its value, or a regular-expression object for this engine. If the value sits on the next line or in a separate zone, a Format Locator or zone-based locator is the documented alternative.
- **Engine.** The script engine is WinWrap Basic (VBA-compatible). The Script Locator page says "Sax Basic". The official pages disagree.
- **Sheet wording.** One page lists the project-class sheet (tab 1) as the place for the general extraction script, including Script Locator. The scripting-logic page says script locator events are in the class script where the locator is defined. Both agree on one point: use the sheet of the class that owns the locator. A locator on the project class is on tab 1.
- **Samples differ.** The help's samples vary in `ByVal` and in whether `CASCADELib.` is prefixed. The date sample also omits `Set` on `Alternatives.Create`. Use `Set` as shown.
- **Testing.** Testing the Script Locator does not run its input locators. Run them first, or press F7 on a test document for full extraction. If it depends on other locators, test with Run All Previous Locators and Evaluators.
- **Order.** A locator sees only results of locators above it in the Project Tree.
- **Events.** `BeforeLocate` and `AfterLocate` also fire for the script locator.
- **Variable names.** Script variable names must use only the allowed characters above.

## Sources

- Script Locator: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ScriptLocator.html
- Configure a Script Locator: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ScriptLocator/t_ConfigureScriptLocator.html
- Script logic, project and class script: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ScriptLogic.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/ScriptDocumentation/c_ClassScript.html
- Editor and sheets: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ManageScriptResources/t_ScriptingonClassLevel.html
