# Can an external tool or AI agent create a TotalAgility business process by API or MCP?

## Answer

Partly. No documented API method or MCP tool builds a process step by step (add an activity, connect it, set its properties). Nothing documented lets an external caller invoke TotalAgility Copilot either. There are three documented ways to create or change a process (or something near it) from outside Studio:

1. Import an XPDL 2.0 or 2.1 file with `ProcessService.ImportXpdl`. This is the only documented way to create a new process map from scratch with code. It carries a skeleton only, not activity configuration.
2. Import a package or exported item (ZIP) with `PackageService`. This works only from an existing export, and the internal ZIP format is not documented.
3. Use the Copilot chat inside Studio. It generates a process from text, but only a person in Studio can use it.

The built-in MCP server runs things. It does not design anything.

Assumption: TotalAgility 2026.4 documentation. You have not said which version or deployment type you run (Azure cloud tenant, on-premise multi-tenant, or on-premise), and no tenant profile exists. Check the points marked "check on your deployment" below against your own tenant before you build on them.

## Every documented option and its limits

### 1. XPDL import: `ProcessService.ImportXpdl(sessionId, xpdlToImport)`

- **Creates:** a process map, plus category, roles, resources and variables, from XPDL 2.0 or 2.1 XML of the SIMPLE conformance class. It returns element-level warnings and errors.
- **Needs:** Read Write on the process ACL.
- **Also available:** Studio import (Advanced Studio import page), the same function from the UI.
- **Mapping (from the XPDL mapping page):**
  - XPDL Package becomes a Category.
  - Workflow Process becomes a process map.
  - Human participants become fixed roles. A participant at package level becomes a Worker Group or Worker Resource.
  - A system participant is not imported at package level, and its activity is treated as automatic.
  - An activity with no performer, a system performer or an unknown type becomes a Synchronization node. The unknown resource is assigned to the Everyone group.
  - Tool Activity and Route become Synchronization nodes.
  - Subflow ASYNCHR becomes Create new job (CNJ). Subflow SYNCHR becomes Create sub job (CSJ). A self-reference, package reference or partial detail becomes a Synchronization node instead.
  - A block activity or embedded subprocess becomes a new process plus a Create subjob activity in the parent.
  - Formal parameters become initialization variables. Parameter Mode maps In, OUT and INOUT onto initialization and output parameters (async subflows take In only).
  - SchemaType becomes an XML variable. ArrayType, DeclaredType and ExternalReference are ignored.
  - BasicType Time and Reference become String.
  - A Deadline becomes an Activity Due Date trigger (asynchronous only; variables ignored).
  - Duration Unit year or month is converted to days (x365, x30).
  - Version absent becomes 1.0 (released) or 0.1 (saved), depending on publication status.
- **Limits:**
  - Only simple gateways.
  - Extended Attributes and Extended References are not supported. TotalAgility-specific activity configuration (scripts, forms, rules, web service calls, Generative AI settings and so on) therefore cannot travel in the file. A person must configure each activity in Studio afterwards.
  - Many attributes are ignored or unsupported (Vendor, Created, Documentation, Access Level, Working Time, lane performers, Start and Finish mode, and others).
  - Two official pages disagree on what the import accepts. The import page says only ZIP and XPDL are supported, but the process export page says skins are separate XML files that are re-imported by selecting XML files. It is unclear whether XML is importable directly. Two rows in the XPDL mapping page are also incomplete (Valid To, Lanes Name).
- **Helper tool in the skill:** `python3 scripts/ta.py new <Name> <Step> ...`, or `ta.py new --outline flow.json` (roles, variables, exclusive gateways, next steps), writes an XPDL file. `ta.py import <file.xpdl>` prints the request and sends only with `--send`.
- **Verification status:** `ImportXpdl` worked once from an earlier script, with a hand-written two-step file, on a 2026.3 cloud tenant. A file written by `ta.py new` has never been imported. Gateways and sub-processes in generated files follow the documented mapping but are not verified by an import. Whether a second import of the same file duplicates the process is an expectation, not an observation. Test in a safe environment first.

### 2. Package and item import: `PackageService` and `PackageStreamingService`

- **Methods:** `ImportPackageFromBytes(sessionId, packageData, importOptions)`, `ImportArtifacts`, `DeployPackage`, `ExportPackageToBytes`, `RollbackPackage`.
- **Creates:** anything a package or exported item can hold, including processes, forms, rules, and so on.
- **Limits:**
  - It works from an existing export (ZIP). The internal format of the ZIP is not documented, so an agent should not generate one by hand. The realistic use is to export from a development environment and import into another.
  - Import traps: for a listed set of item types, an item with the same name but a different ID blocks the whole import. OAuth client IDs and secrets are entered again at import. Importing resets maintenance access to Everyone with Full control on several item types.
  - A solution built in TotalAgility Studio can be deployed from Advanced Studio, but this is a Studio UI feature. A higher version already on the target blocks the import.
- **Related:** deployment servers and schedules (`ServerService.AddSchedule`) and the built-in deployment pipeline move content. They do not author it.

### 3. Git (GitHub) integration

- Built-in check in, check out and get latest for packages and items, configured in System settings.
- This is source control for content that already exists. It does not author a process.
- Max check-in file size is 100 MB.

### 4. DocAI Studio solutions: `DocAISolutionService.SaveSolution(sessionId, solution)`

- **Creates:** a DocAI Studio solution, which is a capture solution and not a business process. It holds document types, fields, training documents and a workflow configuration (`DocAIWorkflowConfig`: switches for conversion, extraction, validation, verification, review, rescan, PDF generation, delete, and the resources assigned to each step).
- **Limits:** it creates only. Training documents go through `CreateDocAIFolder` and the streaming upload. Needs access to "Quick App solutions" or "Designer". Editing a DocAI solution later in Advanced Studio or Transformation Designer is one-way.

### 5. Narrow design-time methods

- `CaptureDesignService` (`GetBasicDocumentGroupForEditing`, `SaveBasicDocumentGroup`, `UpdateClassificationDescriptions`, `UpdateExtractionDescriptions`) edits a document group through a simplified facade. Limited access, flat document type hierarchy. Groups updated this way are not valid in Classification or Extraction capture activities until they are updated in Transformation Designer. `GetBasicDocumentGroupForEditing` locks the group.
- `FormVariantService`, `DocumentTypeVariantService`, `CategoryService`, `ServerService.UpdateServerVariables`, `JobService.CreateCustomProcessForJob` (a customisable copy of a live job's map). None of these author a process from scratch.

### 6. Release, export and test (no authoring)

- `ProcessService.ReleaseProcess`, `ProcessService.ExportProcesses`, `ProcessTestService.ExecuteTestPlan`, `ExecuteTestSuite`. They act on processes that already exist.

### 7. TotalAgility Copilot (Studio only)

- **Where:** Workflow > Business processes > New > Chat with Copilot icon.
- **Input:** plain text, an image (JPEG, PNG, JPG, GIF, WebP; only some models support images, and the doc names `gpt-4-vision-preview`) or an .xml, .csv or .txt file. URLs are treated as plain text.
- **Output:** a read-only generated process that a person accepts (Accept process) or clears (Clear & Start over). It also covers case definitions, case fragments, custom services, business rules, data models, lookups, forms and translations in their own Studio dialogs.
- **Limits:**
  - Studio only. No API or MCP tool for it appears in the documentation (0 of 883 copied API pages mention Copilot).
  - Only for a new, unsaved process. After you save or release, the Copilot icon disappears.
  - Needs an AI provider configured under Integration and the Core Worker Service running.
  - Provider rate limits apply.
  - Accepting writes an audit log entry that it was generated with generative AI.
- **Use for an external agent:** the agent can write the request text (and a file in an allowed format) for a person to paste into Copilot. It cannot run it.

### 8. MCP

- **Built-in TotalAgility MCP server** (new in 2026.4; MCP use in chat started in 2026.1 and the MCP activity in 2026.2). It lists tools to create a new job or case, take an activity, get a work queue and more. You add custom tools one at a time, each exposing a synchronous process, an agent or a custom service.
  - These are run-time tools, not design tools. They cannot create a process.
  - The page states it is not available for third-party applications. The only documented consumers are TotalAgility's own chat control and MCP activity. What this means for an external MCP client (for example a coding agent) is not stated in the 2026.4 documentation.
  - Same user-consent rules as any MCP server. Every tool execution is audit-logged. A missing permission on the tool's process returns an error. The process must support documents.
- **External MCP servers** (Integration > MCP servers) let TotalAgility call out to other servers from its chat control or MCP activity. This is the opposite direction and does not help an outside agent build anything.
- **Observed on a 2026.3.2 tenant, not in the 2026.4 documentation:** the REST API page lists `GET /mcp` (SSE) and `POST /mcp`. Whether an external MCP client may use them has not been tested.

### 9. REST and SDK JSON calls (for context)

- The documented SDK services are called as JSON (`Service.Method`) with a session ID. Most documented services cover run time: jobs, cases, activities, business rules, users.
- Observed on a 2026.3.2 tenant, not in the 2026.4 documentation: the REST API page shows 12 groups and 132 operations, all run-time (Case 50, Job 28, Activity 13, CloudOCR 11, User 7, Tenant 7, LicenseClient 5, CloudExtract 4, AuditLog 3, MCP 2, BusinessRule 1, Capture 1). It has no Process, Form, Package or design group. The Authorization header there takes a Session ID or an OAuth access token from `<TotalAgility>/oauth/token` (client credentials, credentials from the "TotalAgility OAuth clients" page).
- Searches of the API documentation (the `latest` edition; the `fullbuild` edition was not checked) found no method that adds, connects or configures activities one by one and none that creates or lists forms.

## What an agent can do today

1. Design the process (trigger, roles, variables with types, activities, decisions, exception path). A job that errors is only suspended unless you design exception handling.
2. Generate an XPDL skeleton (manual steps, roles, variables, simple gateways) with `ta.py new --outline`, and review the dry-run request from `ta.py import`.
3. Import it into a development environment with `ImportXpdl` (only with the user's go-ahead in that conversation, using `--send`; the user types the password at the prompt).
4. Write all the code and text that each activity needs: C# or VB.NET scripts, form JavaScript and CSS, rule syntax, Copilot request text.
5. Hand the user numbered Studio steps with exact paths for everything the import cannot carry: activity settings, forms, business rules, web service calls, Generative AI settings.
6. Then use the SDK or MCP to run, test and release: `ReleaseProcess`, test plans, jobs, packages.

## Limits that apply to your situation

- Version and deployment type are unknown. The answer assumes 2026.4 documentation. Check which version your tenant runs; the built-in TotalAgility MCP server is new in 2026.4.
- Check on your deployment: on Azure and on-premise multi-tenant, custom assemblies run in a sandbox. Tier limits on a cloud licence can restrict activity types (the Standard tier has no .NET, SharePoint, web services or RPA activities, for example), which matters for what a process built by import can contain.
- Never import to production blind. Test the import in a safe environment, because the fidelity of an XPDL import to a real design has not been verified.
- Anything not listed above is "Not stated in the TotalAgility 2026.4 documentation". The nearest doc pages are the Package, XPDL mapping and MCP server pages below.

## Sources

- XPDL mapping: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_importxpdlktamapping.html
- Import overview: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_import.html
- SDK reference for `ProcessService`, `PackageService`, `DocAISolutionService`, `CaptureDesignService` (2026.4 SDK_Documentation: class_agility_1_1_sdk_1_1_services_1_1_process_service and its siblings)
- Built-in MCP server: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpservertotalagility.html
- MCP servers: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_mcp.html
- Copilot process generation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpnewusecopilot.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bptipscopilot.html
- TotalAgility Studio deploy: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/TAApps/t_qaworkwith.html
