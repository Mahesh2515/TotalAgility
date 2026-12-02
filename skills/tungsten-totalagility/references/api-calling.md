# Calling the API

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Generate the JSON payload (Developer tools)
- Generate the JSON payload for a business rule
- TotalAgility REST API and SDK JSON payload
- User sessions and session IDs (API authentication relevance)
- API scope, support rule, SOAP vs JSON, cloud URL and sandbox restrictions
- Concepts overview
- Session id: what it is and how to obtain one
- Sample App (.NET console client, SOAP)
- Collections
- Identity
- Custom dll for package import/export (byte arrays)
- Capture SDK Samples package
- Examples index and exceptions concept
- HTTP JSON services: URL pattern, envelope, examples (jQuery)
- Update values and properties of document fields (CaptureDocumentService)
- Ch. 11 System: User sessions settings

## Generate the JSON payload (Developer tools)
Produces sample JSON request and response for an SDK API call bound to the current process, case definition, fragment or one of its activities.
**Where:** process **File** tab > **Developer tools**.
Steps: (**Process ID** shown read-only) optionally choose an **Activity** (manual activities only; filter by activity or node ID) > **API type**: **SDK REST API** (default) or **SDK JSON API** > choose from the **API** list > **Generate JSON payload** > **JSON Payload** pop-up with Request and Response > **Copy**. Reuse e.g. in Data models.
**Gotchas:** The activity section is not shown for synchronous processes. No request body = no Request tab. Real SDK responses contain "_type" on each object, hidden in the pop-up; code can ignore those nodes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_payloadjson.html

## Generate the JSON payload for a business rule
**Where:** rule **File** tab > **Developer tools** (shows **Rule ID**, API type, API list).
Choose **SDK JSON API** or **SDK REST API** (default), pick the API, **Generate JSON payload**, **Copy**. Reuse e.g. in the "Request" box of the RESTful service activity.
**Gotchas:** Not available for work queue automation rules; works on read-only or locked rules (both stated on the modeling bar page, not on the task page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brjsonpayload.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_brmodelbar.html

## TotalAgility REST API and SDK JSON payload
REST APIs for external systems, documented with Swagger. The SDK JSON payload utility generates the JSON request and response bodies for TotalAgility SDK methods so they can be called as RESTful JSON.
**Where:** **Integration** > **TotalAgility Rest API** (Swagger docs); **Integration** > **TotalAgility SDK JSON payload**

Generate a payload:
1. **Class**: pick an SDK service (all services listed).
2. **Method**: pick a method of that service.
3. **Generate JSON payload**: the **JSON Payload** pop-up shows request and response JSON.
4. Copy manually or with **Copy**.

**Gotchas:** only documented SDK functions are supported, although the Method list shows all. The pages do not state base URLs, endpoint paths, or how to pass a session ID (see OAuth clients for token auth).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_sysrestapi.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_sdkjsonpayload.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_generatesdkjsonpayload.html

## User sessions and session IDs (API authentication relevance)
**Where:** **System** > **System settings** > **Logon and authentication** > **User sessions**. Read-only users see fields editable but cannot save.
| Setting | Default / notes |
|---|---|
| **System session ID** | Unique GUID per installation; allows any secure SDK call. Set manually (must be a GUID) or **Generate** |
| **Limited user session ID** | Mandatory, editable; **Generate** |
| **Recovery mode session ID** | Unique per install; logs on to Advanced Studio when federated security fails or license server changed; requires Read write or Full control ACL on settings |
| **Session lock timeout** | 0 Hrs 15 minutes, max 12 hours (upgrades: 0 = disabled). Needs Administrator; restart services; regenerate generated logon forms |
| **Session timeout** | Invalidates session; needs Process Session Timeouts system task and TotalAgility Core Worker Service. Must be greater than lock timeout |
| **Batch session timeout** | 0 Hrs 30 Mins; applies to capture work (scanning and creating jobs, Scan or Validation activity); can time out independently of the session timeout. Page wording: "If you want Capture batches to timeout, set the appropriate value or disable the "Process Capture Timeouts" system task" (the sentence reads as if a "not" is missing; the effect of disabling the task is not stated more clearly) |
| **Timeout warning period** | 5 Mins |
| **Session timeout form** | Form shown on timeout (SessionTimeout) |
| **Resource idle timeframe** | 0 Hrs 0 Mins |
System session ID change: when regenerated, manually update `<add key="SystemSessionId" value="" />` under `<appSettings>` in `Agility.Server.Core.ExportService.exe.config`, `Agility.Server.Core.WorkerService.exe.config` (both in `C:\Program Files\Tungsten\TotalAgility\CoreWorkerService\`) and `RegAscSc.exe.config` (`C:\Program Files (x86)\Tungsten\TotalAgility\ExportConnectors\bin\`). Use cases: regenerate after a breach; set the same value in dev and production when moving solutions.
Unlocking a locked session: **Unlock**, then Windows, manual, federated (identity provider redirect) or MFA authentication; import the latest Workspace package to get the "VerifyPasscode" form. All tabs of the session unlock together; reaching session timeout while locked logs out.
**Gotchas:** On a Take activity form, timeout cancels the activity with one session; keeps it taken with multiple sessions. Batch timeout loses unsaved capture changes. How an external script authenticates against a cloud tenant (OAuth clients, federated logon) is Not stated in the docs on these pages; only the system session ID for secure SDK calls is described.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysusersession.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syssessionidchange.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syssessionlockconfigure.html

## API scope, support rule, SOAP vs JSON, cloud URL and sandbox restrictions
The SDK documentation covers supported APIs only (deprecated methods excluded), per-service method lists, inputs/outputs with required fields and enumerations, some code examples and concept pages.

- Support rule: only APIs documented in the SDK documentation are supported; anything undocumented is unsupported and may change without notice.
- Two transports: HTTP SOAP XML services and HTTP JSON services. JSON services use no SOAP/XML; every request is an HTTP POST with a JSON payload. Services and methods are similar to the SOAP ones. Not strictly RESTful: only POST is used (no GET/PUT/DELETE). Any client that cannot do SOAP can use them if it can POST JSON.
- Custom .NET code in On-premise Multi-Tenancy and Azure: calling the TotalAgility SDK API from inside custom .NET assemblies executed through .NET activities or .NET form actions is NOT supported, because those custom assemblies run in a non-trusted sandbox. You CAN call the SDK API directly from the .NET activities or .NET actions themselves (that is, point the activity/action at the SDK method, not at your own dll that calls the SDK).
- Azure URL difference: TotalAgility Azure instances do not have `/TotalAgility/` in the URL (on-premise does). Exception: the streaming services `DocAISolutionStreamingService`, `CaptureStreamingService` and `PackageStreamingService` still need it on Azure.

| Deployment | Example URL |
|---|---|
| On-premise (from sample App.Config) | `http://localhost/TotalAgility/Services/SDK` |
| Azure, normal services | http(s)://<cloudInstance>/Services/SDK/<Service>.svc (no /TotalAgility/) |
| Azure, streaming service: does NOT respond | http(s)://<cloudInstance>/Services/SDK/PackageStreamingService.svc |
| Azure, streaming service: responds | http(s)://<cloudInstance>/TotalAgility/Services/SDK/PackageStreamingService.svc |

**Gotchas:** the docs do not explain functionally how streaming services differ from normal services beyond this URL rule. The Azure "normal services" row is inferred from the statement that Azure omits /TotalAgility/; no literal non-streaming Azure URL example is given.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/index.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sampleapp.html

## Concepts overview
Concept list for SDK users: session ids (needed by most methods, valid until log off), collections, identities (minimum name and id of the referenced object), personas (an object that specifies the landing page a user sees on log in), exceptions.
**Gotchas:** APIs called from TotalAgility Forms do not support arrays within arrays; with array instances only class properties at the first hierarchy level are supported.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/concepts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/pages.html

## Session id: what it is and how to obtain one
Most SDK methods need a valid session id. It is generated at log on and is valid until log off or timeout.
- System session id: can be used instead of a user's session id; stored in server variable `SPP_SYSTEM_SESSION_ID`.
- In the collection form example, each action's sessionId parameter is mapped to the server variable `SESSION_ID`. What that variable holds is not stated in the docs.
- Three ways to get a session id: process map, form, code.

Logon methods shown in the lane's pages (all on UserService unless noted):

| Method | Seen in | Inputs as shown |
|---|---|---|
| `LogOnWithWindowsAuthentication2` | sample app, collection code | (logOnProtocol short = 7, unconditionalLogOn bool = true); returns `Session2` with `SessionId`. Logs on the current Windows user |
| `LogOn2` | session id code, form, process map | `UserIdentity` with `UserId`, `UnconditionalLogOn`, `LogOnProtocol` = 7; returns `Session2` |
| Logon3 | process map page (named as an alternative) | not detailed |
| `GetSession` | custom dll and simple process map pages | UserId + LogOnProtocol 7; simple process map page calls it a ResourceService method |
| `LogOff` | code samples, JSON page | sessionId |
| `LogOnWithPassword2` | JSON page | `userIdentityWithPassword` { LogOnProtocol, UnconditionalLogOn, UserId, Password } (see JSON topic) |

Code pattern (C#, on-premise, references Agility.Sdk.Model.dll + TotalAgility.Sdk.dll):
```
TotalAgility.Sdk.UserService userService = new TotalAgility.Sdk.UserService();
string sessionId = userService.LogOnWithWindowsAuthentication2(7, true).SessionId;
...
userService.LogOff(sessionId);
```
The `LogOn2` sample sets `UserId`, `UnconditionalLogOn` and `LogOnProtocol` on the `UserIdentity`; no password field appears in the sample.
Process map: a node calling Logon2 (its configuration is shown only as a screenshot; the node type is not stated on the page) with the result in a String variable SessionId, which holds the session id assuming the user exists; then use it (e.g. `DoesResourceExist`) and log off with it.
Form: blank form UserLogOn, text boxes for user name and session id, button whose Events tab runs an action calling Logon2 and writing the session id into the text box.
**Gotchas:** apart from the JSON `LogOnWithPassword2` example, no page in this lane describes federated/SSO, OAuth or API-key logon, or cloud-specific logon. Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/webservicecallusingjson.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sessionID.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sessionidcode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sessionidform.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sessionidprocessmap.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sampleapp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/collectioncode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/collectionform.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/simpleprocessmap.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/customdll.html

## Sample App (.NET console client, SOAP)
Builds a C# console app that calls the SDK.
1. New Console Application in Visual Studio, .NET Framework 4.5.1 ("latest at time of writing").
2. Add references from the `Agility.Server.Web\bin` folder of the install: **Agility.Sdk.Model.dll** and **TotalAgility.Sdk.dll**; also System.Runtime.Serialization (Assemblies tab).
3. App.Config: appSettings `IsMultitenantDeployment` = false and `SdkServicesLocation` = `http://localhost/TotalAgility/Services/SDK`; a basicHttpBinding named `BasicHttpBinding_Service` (security mode `TransportCredentialOnly`, transport clientCredentialType `Windows`, maxReceivedMessageSize 2147483647); one client endpoint per service, named Sdk<Service>ServiceEndpoint with contract Agility.Sdk.Model.Interfaces.Services.I<Service>Service (e.g. `Agility.Sdk.Model.Interfaces.Services.IUserService`).
4. Code has two parts: parameter/result objects from namespace `Agility.Sdk.Model`, service objects from namespace `TotalAgility.Sdk`.

Endpoints configured in the sample: Case, Activity, Client, Job, Process, Server, Tenant, User, Resource, Category, Security, BusinessCalendar, DynamicResource, CaptureDocument, CaptureProject, CaptureKfs, Asset.
**Gotchas:** the sample config is on-premise, Windows-authenticated, non-multitenant. No Azure client configuration is shown.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sampleapp.html

## Collections
A collection is one class holding many instances of another (e.g. ResourceIdCollection holds ResourceId objects). Usable from process maps, forms and code.
- Code: build the collection object and `Add` items, e.g. fill a `ResourceIdentityCollection` from the `Identity` of each `ResourceSummary` returned by `GetResources2` (filter `ResourceFilter2`, member SearchText), then pass it to `GetResourcesEmailAddresses`, which returns a `ResourceIdentity2Collection` (read `EmailAddress`).
- Process map: parameters that take a collection show a + symbol by their type; click it once per item to add.
- Form: .Net Method action (assembly TotalAgility.Sdk.dll, class ResourceService, method GetResources2), sessionId mapped to server variable SESSION_ID, return mapped by dragging the table onto Return Parameter and columns onto Identity->Name / Identity->Id. A second action calls **GetResourcesEmailAddresses** (the page says the call needs either the Id or the Name of each resource) with **All Rows** selected for the table, return mapped into a dropdown. Both actions go in the form's **Loaded** event; order matters (the email action must run second). Exposed through a navigation menu item under **WorkspaceMenu**.
**Gotchas:** the form page misspells the dll as **ToalAgility.Sdk.dll**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/Collection.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/collectioncode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/collectionform.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/collectionprocessmap.html

## Identity
Identity classes (e.g. ResourceIdentity, CategoryIdentity) identify resources, categories etc.; they hold at least name and id.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/Identity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/concepts.html

## Custom dll for package import/export (byte arrays)
Package import/export SDK methods take or return a `byte` array, which the Process Designer cannot supply directly, so a wrapper class library is needed.
- Wrapper methods: importPackageFromFile(sessionID, filename, `PackageImportOptions3`, Int16 importType) reads the file and calls ServerService `ImportPackage3` (sessionID, bytes, importOptions, importType), returning `ImportPackageResult` (the wrapper returns null when the file does not exist); exportPackageToFile(sessionID, filename, `PackageExportOptions2`, overwrite) calls `ExportPackage2(sessionID, exportOptions)` and writes the bytes, returning true (it returns false without exporting when the file already exists and overwrite is false).
- Register: **Integration** page > **.Net Assemblies** > + button, type the dll path by hand, then Ok.
- Process map: node 1 calls `GetSession` into a String variable SessionId; node 2 calls the wrapper (the page writes ImportPackageFromFile) with SessionId, filename, importOptions, importType.
**Gotchas:** this pattern (a custom assembly that itself calls the SDK) is exactly what the index page says is unsupported on On-premise Multi-Tenancy and Azure. Reader's observation, not stated in the docs: the sample's import code reads the file into the array returned by `memstream.ToArray()` and then passes a second `memstream.ToArray()` to ImportPackage3, so the file bytes may not reach the call as printed; test the sample before reusing it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/customdll.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/index.html

## Capture SDK Samples package
Sample package demonstrating CaptureDocumentService methods via a class library called from .NET activities and a form action.
**Gotchas:** not designed for Microsoft Azure or OPMT installations.
- Location: Capture SDK Sample Package folder under the installation's Sample Processes folder: Capture SDK Sample Package.zip, folder Kofax.TotalAgility.Sdk.Samples (holds the SdkSamples Visual Studio 2013 solution with the class library project CaptureDocumentServiceSample), Sample Images.
- Deploy: import the zip via the Designer Packages screen (**Import Package**); brings process maps, forms, document/folder types and the dll. Put Sample Images on the app server C: drive or change process variables FilePath1, FilePath2, FilePath3.
- Process **Capture SDK Samples** (non-interactive, category SDK Samples): embedded processes Create / Modify Documents / Modify Folders / Validate / Get / Delete Objects, each running .NET activities that call sample wrappers (e.g. CreateDocumentSample, SplitDocumentAndClassifySample, UpdateDocumentFieldValuesSample, GetPageRenditionSample, DeletePagesSample).
- Process **Capture SDK UI Test**: activity "Test API Methods" form takes a server image path and mime type; button calls SavePageImage via SavePageImageSample.
- Building the solution outputs CaptureDocumentServiceSample.dll, added through **.Net Assemblies** under Integration.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/capturesdksamples.html

## Examples index and exceptions concept
Examples page links: build an application, reference a custom dll, simple process map, call a web service from jQuery with JSON, CaptureDocumentService samples, update values and properties of document fields.
Exceptions: events outside normal running; each can have a process mapped. Levels: system (applies to every process on the server) and process (overrides system). Full list on the **Exceptions** tab of System Settings or of a process config page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/examples.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/exceptions.html

## HTTP JSON services: URL pattern, envelope, examples (jQuery)
The JSON body has the same structure as the method's input parameters in the SDK documentation, expressed as JSON: one top-level key per parameter name (e.g. `sessionId`, `processIdentity`), whose value is the input class with its property names (PascalCase, e.g. `Id`, `Name`, `Version`).

URL pattern (on-premise, as in every example): http://<server>/TotalAgility/Services/Sdk/<Service>.svc/json/<Method>
Examples: `http://localhost/TotalAgility/Services/Sdk/UserService.svc/json/LogOnWithPassword2`, `http://localhost/TotalAgility/Services/Sdk/JobService.svc/json/CreateJob`, `http://localhost/TotalAgility/Services/Sdk/ActivityService.svc/json/GetWorkQueue2`.
Cloud (Azure): drop /TotalAgility/ from the path (index page), except for the three streaming services. No literal Azure JSON example is given.

Request: HTTP POST, `contentType: "application/json; charset=utf-8"`, body JSON.stringify(payload), dataType json. Response: the samples read the result from `result.d`.
The session id travels in the JSON body as the `sessionId` key (no header or cookie is shown).

Log on (UserService `LogOnWithPassword2`), the only password logon shown in this lane:
```
{ "userIdentityWithPassword": { "LogOnProtocol": "7", "UnconditionalLogOn": true,
    "UserId": "User1", "Password": "..." } }
```
Log off: { "sessionId": "<id>" } to UserService.svc/json/LogOff.

CreateJob (JobService):
```
{ "jobInitialization": { "InputVariables": [ { "DisplayName": "FirstName", "Id": "FIRSTNAME",
      "Value": "...", "VariableType": { "FormattedAsText": null, "Value": "" } } ], "StartDate": null },
  "processIdentity": { "Id": "<32-hex process id>", "Name": "BP", "Version": 0 },
  "sessionId": "<id>" }
```
Input variable values in the sample: string, date as ISO text ("2016-01-05T10:19:00.000Z"), decimal as a JSON number.

Other examples and their key shapes:

| Method (service) | Top-level keys | Notes from the sample comments |
|---|---|---|
| `CreateJobWithDocumentsAndProgress2` (Job) | `jobWithDocsInitialization` { InputVariables, `RuntimeDocumentCollection`, StartDate }, processIdentity (Id, Name, Version all marked required), `variablesToReturn` [ {Id required, Name} ], sessionId (required) | RuntimeDocument: `Data` required byte array as a plain JS number array (not Uint8), or `Base64Data` or `FilePath` (server-side path) as alternatives; `MimeType` required; also DocumentTypeId/Name, FolderId, FolderTypeId, FieldsToReturn, PageDataList, PageImages, `ReturnAllFields`, RuntimeFields, DeleteDocument, DocumentGroup |
| `CreateJobSyncWithDocuments` (Job) | jobWithDocsInitialization { InputVariables, `Documents`, StartDate }, processIdentity, variablesToReturn, sessionId | Note the document array key is Documents here, RuntimeDocumentCollection above. RuntimeDocument adds `ReturnFullTextOcr`. The sample sets processIdentity Id to null and only Name; the docs do not state that Name alone is enough (the CreateJobWithDocumentsAndProgress2 sample marks Id and Name required). The sample also sets Base64Data to null and leaves Data and FilePath null. PageDataList item shape, if used: Base64Data (alternate to Data), MimeType (required), RuntimeFields. Response (result.d): ReturnedDocumentFields[0].ClassificationConfident, ReturnedDocumentFields[0].ClassificationResults[0].DocumentTypeName, ReturnedDocumentFields[0].PageTextOcrs[0].FullTextOcr[0] (full-page OCR text line by line when ReturnFullTextOcr is true) |
| GetWorkqueue2 (Activity), URL method `GetWorkQueue2` | `jobActivityFilter` (MaxActivitiesCount 100, `UseCombinedWorkQueue`, StatusFilter, Resource, LoanResource, WorkQueueDefinition, MetaDataFilter, Process, Case, Category, ScoreFilter, Priority -1, etc.), sessionId | Sample sets only MaxActivitiesCount and UseCombinedWorkQueue = true |
| `TakeActivity` (Activity) | sessionId, `jobActivityIdentity` { NodeId, EmbeddedProcessCount, JobId, SubNodeId, Automatic, ActivityName } | |
| `CompleteActivity` (Activity) | jobActivityIdentity, `jobActivityOutput` { OutputVariables, SetTime, Cost }, sessionId | |

**Gotchas:** the samples set `crossDomain: true` but the docs say nothing about CORS configuration. JSON path segment is written `Sdk` in these examples and `SDK` in the SOAP config and the Azure examples. Authentication headers, OAuth or API keys for JSON calls: not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/webservicecallusingjson.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/index.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sampleapp.html

## Update values and properties of document fields (CaptureDocumentService)
C# sample calling `UpdateDocumentFieldPropertyValues` with (sessionId, null, docId, a FieldPropertiesCollection).
- Each FieldProperties item has an Identity: `RuntimeFieldIdentity` built from a field id or name, or from (id or name, row, column); the page calls these the row and the column of the field to be updated.
- Its PropertyCollection is a FieldSystemPropertyCollection of FieldSystemProperty items; each names the system property through a FieldSystemPropertyIdentity Name and sets a Value.
System property names used: `Value`, `ErrorDescription`, `ExtractionConfident` (bool), `Width`.
**Gotchas:** an invalid session id raises an exception; unhandled exceptions stop the process map from progressing through remaining nodes (sample rethrows).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/valuesandpropertiessdk.html

## Ch. 11 System: User sessions settings
Needs sufficient access permissions to view or edit.
| Setting | Facts (default) |
|---|---|
| System session ID | Allows any secure SDK call; unique per installation; can be regenerated or set manually. |
| Limited user session ID | Shows the default limited session ID; can generate a new one. |
| Session lock timeout | Inactivity time after which the UI is locked by an overlay until re-authentication, keeping session state. Lock/unlock state applies to all tabs of the session. If Session timeout is reached while locked, the user is logged out. |
| Session timeout | Time after which the session is invalidated; only effective when the Process Session Timeouts system task is active and the TotalAgility Core Worker Service is running. |
| Batch session timeout | Timeout of the capture batch (temporary storage of document/folder changes in capture forms) for Scan, Scan create new job, Validation etc. (0 Hrs 30 Mins). If it expires, changes are lost and you restart the form or retake the activity (you can cancel the taken activity and take it again). To control it, set the value or disable the "Process Capture Timeouts" system task. Independent of session timeout. |
| Timeout warning period | Warning before timeout (5 Mins). Example: batch 30 min, warning 5 min: warning after 25 min idle. |
| Session timeout form | Form shown on timeout with a link to log in again (SessionTimeout form); OK on the warning resets the session. |
| Resource idle timeframe | How long a resource may be idle before an event is raised, for example to re-offer a declined activity (0 Hrs 0 Mins). |
**Gotchas:** Session lock should occur before Session timeout; Session timeout must be greater than Session lock timeout. Generated logon forms must be regenerated to support Session lock timeout. If a Take activity form session times out, the activity is cancelled with one session, or stays taken with multiple sessions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
