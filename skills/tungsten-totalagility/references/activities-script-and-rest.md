# Activities: Script and rest

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Script activity group (Script, C#, VB .NET): shared rules
- Script activity
- C# activity
- VB.NET activity
- RESTful service activity
- RESTful service activity: per-verb configuration
- Chapter 3: Script activities - Script, C#, VB .NET
- Chapter 3: Other activities - RESTful service

## Script activity group (Script, C#, VB .NET): shared rules
For cases where expressions, .NET and Web service activities are not appropriate; kept for legacy reasons (docs hope newer features reduce custom code).
- Variable access: to read a process variable in a script, add it as an input to the activity; to set one, add it as an output.
- Insert variables by typing (e.g. [Firstname]) or right-click the rule editor; selection only inserts the variable ID. The variable must be in quotes to be valid: ["Firstname"] or ["S1 (Process variable)"].
- Copy/paste to and from a text editor (e.g. Visual Studio) works; on paste, variable IDs in double quotes are recognized as variables.
- Local and Store .NET assemblies are supported as process references for script activities.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpscript.html

## Script activity
Legacy script activity for actions such as generating/sending email, database lookups, creating word-processor letters, looping activities, saving user details to text files.
**Where:** **Type** list > **Script** > **Script**
Steps: the system's template script (if configured in the System scripting settings) appears in the rule editor; edit, insert variables via right-click, select **Validate** until valid, save.
**Gotchas:**
- Not supported in Azure or on-premise multi-tenant environments.
- Importing an older process map with a Script activity makes it read only; execution succeeds only when the activity is defined on the Integration server and **Run on Integration server** is selected.
- Decimal variables are converted to float in script activities, losing some precision.
- Script language is not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityscriptscript.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityscript.html

## C# activity
Writes .NET (C#) code that TotalAgility validates and runs without you building/deploying assemblies.
**Where:** **Type** list > **Script** > **C#** (default template script appears in the rule editor)
Script shape (from the doc sample): `using Agility.Server.Scripting.ScriptAssembly;`, a class with a method marked [StartMethodAttribute()] taking `ScriptParameters sp`; read via sp.InputVariables[...], write via sp.OutputVariables[...]. Inputs and outputs must be configured as activity inputs/outputs for the script to work.
**Gotchas:**
- Compiled at design time; needs the full path to any referenced DLL for the compiler.
- At runtime .NET loading rules apply (not the file path): GAC first, then current directory such as the .NET framework 64 folder. Use a full path (e.g. `C:\lib\helper.dll`) or put the DLL in the .NET framework 64 folder.
- Quote variables: ["Firstname"], ["S1 (Process variable)"]. Use **Validate** before saving.
- The doc's C# sample contains syntax errors (braces used as casts, mismatched quotes/brackets); do not copy it literally.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityscriptcsharp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityscriptcsharp.html

## VB.NET activity
.NET script in VB.NET, validated and run without building assemblies. Can be manual (a resource initializes it) or automatic (runs once the job is created).
**Where:** **Type** list > **Script** > **VB.Net**
Script shape (doc sample): `Imports Agility.Server.Scripting.ScriptAssembly`, method with `<StartMethodAttribute()>` taking `ByVal sp As ScriptParameters`; `sp.InputVariables("FirstName")`, sp.OutputVariables("Fullname") = ....
**Gotchas:** Microsoft .NET Framework must be installed: on the client machine for manual .NET Script activities, on the server for automatic ones. External assemblies need a .NET reference added in TotalAgility (Add a .NET assembly). Server variables appear as Variable name [Server variable]; quote variables (the concept page shows "[Firstname]", the configuration page shows ["Firstname"] and ["S1 (Process variable)"]). Select **Validate**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityscriptvbdotnet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityscriptvbdotnet.html

## RESTful service activity
Calls external REST APIs via a RESTful web service reference. Only simple RESTful services are supported (not complex data structures). Verbs GET, POST, PUT, DELETE, PATCH; expects JSON or XML responses. Request content types `application/json`, `application/xml`, `multipart/form-data` (multipart only for POST, PUT, PATCH; lets you send e.g. JSON metadata plus a binary PDF in one request).
**Where:** **Type** list > **Other** > **RESTful service**. Prerequisite: a RESTful service reference (Create a Web service reference in Integration).
| Setting | Notes / default |
|---|---|
| **Web service** | **RESTful web API** (Base URL and custom headers from the reference) or **RESTful Open API web service** (adds **Configure** for **Parameters**: pick **Class**, **Method**, map parameters) |
| URL parameters | String parameters; static text, right-click variables, or a mix; copy/paste between activities |
| **Verb** | GET (retrieve), POST (insert), PUT (update), DELETE, PATCH (update specific fields) |
| **Type** | **XML** (default), **JSON**, **Multipart Form Data** |
| **Custom header** | Defaults from the reference; edit per activity |
| **OAuth server header** | Defaults from OAuth server config; override per activity |
| **Response** | Status-code ranges mapped to variables/expressions |
| **Response header** | Name + variable pairs; plus **Status code** variable |
| **Suspend job on error** | Under **Error handling** |
Whitelisting: if the **Allow all** system setting is not selected, only whitelisted web service references can be used.
Open API document mapping: map a document variable to a binary stream or byte array parameter and specify the mime type to send/receive binary content instead of the instance ID. A document variable mapped to a string parameter offers **Data as Base64 string** or **Instance id** (default **Instance id**); base64 needs a mime type, missing mime type in the document = runtime error; `XLT` mime type not applicable. On output, if the document variable points to an existing capture document, a new document is created rather than updated.
Custom header / OAuth header editing (**Custom header** or **Header** dialog), **Type**:
- **Plain text**: **Value** variable or static.
- **JSON web signature token**: **Key ID**, optional **Load certificate from store** (Default: Clear), **Certificate** (from store list, or drag-and-drop/file browser), **Certificate password** for uploaded files, **View certificate**. At runtime a JWS token is built from Key ID and certificate.
- If no mapping or inline value is given, the reference's (or OAuth server's) default value is used.
- OAuth tokens: a new token is generated only when the previous one expires; each new token writes an audit log entry. OAuth headers are not shown if the service has no OAuth server or the OAuth server has no headers.
Response handling (**Response** dialog): **HTTP Status Code From** / **HTTP Status Code To** (inclusive range; one code = e.g. 200 to 200), **Description**, **Response type**:
- **Variable** (default): String, XML or data object variable gets the whole body; a JSON body can fill a data object by its data model (debugger shows a JSON string).
- **Expression**: add **Path** entries (XPath for XML, JSONPath for JSON) each mapped to a variable.
Response headers: **Name** (inline) + **Value** variable, e.g. Microsoft Forms Recognizer's Operation-Location. **Status code** variable: job completes even on error and the status code is available for manual error handling.
**Gotchas:** The activity's target duration controls the timeout (see Web service activity timeout behavior). Not stated in the docs: which authentication types the reference supports beyond OAuth and JWS headers.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityrestfulservice.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityrestfulservice.html

## RESTful service activity: per-verb configuration
| Verb | **Type** options | Notes |
|---|---|---|
| GET | XML (default), JSON | Response in JSON or XML; store whole output in String, XML or Data object variable. Data object fields can be used individually (e.g. `SlackUserDetails.Id` as URL parameter, `SlackUserDetails.Channels` as a list). Only matching fields are populated; unmatched fields on either side are ignored. |
| POST | XML, JSON, Multipart Form Data | Request and response can both map to data object variables; multiple request objects are combined into one request. |
| PUT | XML, JSON, Multipart Form Data | Update data |
| DELETE | XML, JSON | Delete data |
| PATCH | XML, JSON, Multipart Form Data | Modify only specific fields |
Multipart parts (**Add part** dialog): **Part name**; **Part type** **Text** (**Value** variable) or **File** (**Value** variable, **Mapping type** **Instance id** / **Data as base64 string** / **Data as binary**, **Mime type**). Parts are listed under **Multipart configuration**.
Runtime/debug info shown for the activity: **Node ID**, **Status**, **Type**, **Automatic**, **Performed On**, **Performed By**, **Duration**, **Request URL** (with query string), **Request body** ('None' for GET), **Request headers** (incl. custom), **Response body (Including HTTP code)**.
**Gotchas:** If **Suspend job on error** is selected, request URL, body, headers and response body are not displayed during process debugging.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityrestfulretrievedata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityrestfulinsertdata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityrestfulupdatedata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityrestfuldeletedata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityrestfulpatialupdatedata.html

## Chapter 3: Script activities - Script, C#, VB .NET
Kept for legacy reasons; for cases where expression, .NET and Web services are not suitable.
- Inputs/outputs: add a process variable as input to get its value, as output to set it.
- Variables typed as [Firstname] or inserted by right-clicking in the rule editor (inserts the variable
  ID); the variable must be in quotes, e.g. ["Firstname"].
- Copy/paste with a text editor such as Visual Studio works; quoted variable IDs are recognised on paste.
- Local and Store .NET assemblies supported as process references.
**Script activity** (generic): not supported in Azure or on-premise multi-tenancy. Importing an older map
with a script activity shows it read only; it runs only when defined in the Integration server with the
**Run on Integration server** property selected.
**C# activity**: compiled at design time; needs the full path of referenced DLLs for the compiler. At
runtime .NET loading rules apply (GAC first, then current directory such as the .NET framework 64 folder),
not the file path. So use a full path (e.g. C:\lib\helper.dll) or put the DLL in the .NET framework 64
folder. TotalAgility can validate and run C# and VB.NET scripts without building and deploying .NET
assemblies. Sample shape: `using Agility.Server.Scripting.ScriptAssembly;`, a class whose method carries
`StartMethodAttribute()` and takes `ScriptParameters sp`; read `sp.InputVariables`, write
`sp.OutputVariables`. Works only if the referenced variables are configured as inputs/outputs.
**VB.NET activity**: same model; a selected server variable appears as "Variable name [Server variable]"
and must be quoted (e.g. "[Firstname]"); sample uses `<StartMethodAttribute()> Public Sub Method1(ByVal sp As
ScriptParameters)`, `sp.InputVariables("FirstName")`, `sp.OutputVariables("Fullname")`.
**Gotchas:** the printed C# sample contains typos (`{string}` casts, sp.OutputVariables"[fullname]",
unbalanced brackets in a variable name); do not copy it verbatim. Multi-tenant safe scripting rules apply
(see Activity types topic).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Other activities - RESTful service
Integrates through RESTful web service references. Verbs: GET, PUT, POST, DELETE, PATCH; expects JSON or
XML responses.
- Request content types: "application/json", "application/xml", "multipart/form-data". Multipart lets
  JSON metadata and binary content (e.g. PDF) go in one request; only for POST, PUT or PATCH.
- Custom headers are supported.
**Gotchas:** only simple types of RESTful web services are supported; should not be used with complex
data structures. A data object variable can store the request/response (see Variable types).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
