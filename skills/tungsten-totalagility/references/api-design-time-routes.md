# What the API and MCP can create at design time (evidence note)

What the documented API can and cannot create at design time. Sources: the official 2026.4
documentation, and one read-only look at the REST API page (Swagger) of a cloud tenant on
2026.3. Nothing was called on that tenant; the page was only read. (observed on a 2026.3
tenant, not in the 2026.4 documentation)

## Verdict
There is no documented API method and no MCP tool that builds a process step by step (add an
activity, connect it, configure it), and none that invokes the built-in Copilot. There ARE
documented ways to create or change design items programmatically.

## Documented ways to create or change design items

| Route | What it creates | Limits stated in the docs | Source |
|---|---|---|---|
| `ProcessService.ImportXpdl(sessionId, xpdlToImport)` | A process map (plus category, resources, roles, variables) from XPDL 2.0 or 2.1 XML of the SIMPLE conformance class. Returns element-level warnings and errors. Needs Read Write on the process ACL. | Activities become manual activities by performer; an activity with no performer, a system performer or an unknown type becomes a Synchronization node; Tool activities become Synchronization nodes; subflows become create-new-job (ASYNCHR) or create-sub-job (SYNCHR); only simple gateways; Extended Attributes and Extended References are not supported, so TotalAgility-specific activity configuration cannot be carried. | 2026.4/SDK_Documentation/class_agility_1_1_sdk_1_1_services_1_1_process_service.md; 2026.4/AdvancedStudio/All_Shared/Import/c_importxpdlktamapping.md; 2026.4/AdvancedStudio/All_Shared/Import/c_import.md |
| `DocAISolutionService.SaveSolution(sessionId, solution)` | A new DocAI Studio solution: document types, fields, training documents and a workflow configuration (`DocAIWorkflowConfig`: switches for document conversion, extraction, validation, verification, review, rescan, PDF generation, delete, and the resources assigned to each step). | Creates only; training documents go through `CreateDocAIFolder` and the streaming upload. Needs access to 'Quick App solutions' or 'Designer'. | 2026.4/SDK_Documentation/class_agility_1_1_sdk_1_1_services_1_1_doc_a_i_solution_service.md |
| `CaptureDesignService` (`GetBasicDocumentGroupForEditing`, `SaveBasicDocumentGroup`, `UpdateClassificationDescriptions`, `UpdateExtractionDescriptions`) | Edits a document group through a simplified facade, and the Generative AI classification and extraction descriptions. | "Only limited access"; flat document type hierarchy; groups updated this way "are not valid for use in Classification or Extraction capture activities" until updated in Transformation Designer. | 2026.4/SDK_Documentation/class_agility_1_1_sdk_1_1_services_1_1_capture_design_service.md |
| `PackageService` and `PackageStreamingService` (`ImportPackageFromBytes`, `ImportArtifacts`, `DeployPackage`, `ExportPackageToBytes`, `RollbackPackage`) | Anything a package or exported item can hold. | Works from an existing export (ZIP). The internal format of the ZIP is not documented. | 2026.4/SDK_Documentation/class_agility_1_1_sdk_1_1_services_1_1_package_service.md |
| `ProcessService.ReleaseProcess`, `ExportProcesses`; `ProcessTestService.ExecuteTestPlan`, `ExecuteTestSuite` | Release, export and test processes. | No authoring. | the `api-index-*` files in this folder |
| `FormVariantService`, `DocumentTypeVariantService`, `CategoryService`, `ServerService.AddSchedule` / `UpdateServerVariables`, `JobService.CreateCustomProcessForJob` | Form variants, document and activity variants, categories, job schedules, server variable values, a customisable copy of a live job's map. | Narrow items only. | the `api-index-*` files in this folder |

Search of all 883 copied API pages: 0 pages mention Copilot, 0 mention MCP, 5 mention XPDL.

## MCP
- The built-in TotalAgility MCP server "includes tools to create a new job or case, take an
  activity, get a work queue, and more"; custom tools are added one at a time from a
  synchronous process, an agent or a custom service. It is used "within TotalAgility via a
  chat control or an MCP activity" and the page states it "is not available for third-party
  applications". These are run-time tools, not design tools.
  Source: 2026.4/AdvancedStudio/All_Shared/Integration/t_mcpservertotalagility.md
- Release notes place the default TotalAgility MCP Server in 2026.4.

## REST API as shown by a 2026.3 tenant (Swagger page, read-only) (observed on a 2026.3 tenant, not in the 2026.4 documentation)
Header text: the Authorization header takes a Session ID or an OAuth access token; the token
comes from `<TotalAgility>/oauth/token` with the client credentials grant, using credentials
from the "TotalAgility OAuth clients" page. (observed on a 2026.3 tenant, not in the 2026.4 documentation)

| Group | Operations |
|---|---|
| Case | 50 |
| Job | 28 |
| Activity | 13 |
| CloudOCR | 11 |
| User | 7 |
| Tenant | 7 |
| LicenseClient | 5 |
| CloudExtract | 4 |
| AuditLog | 3 |
| MCP | 2 (`GET /mcp` for SSE connections, `POST /mcp` for MCP requests) |
| BusinessRule | 1 (`POST /services/sdk/v1/businessrules/execute`) |
| Capture | 1 (`GET /services/sdk/v1/capture/{jobId}/export`) |

12 groups, 132 operations, all run-time. No Process, Form, Package or design group. (observed on a 2026.3 tenant, not in the 2026.4 documentation)

Routes read from that page (prefix `/services/sdk/v1` unless shown otherwise): (observed on a 2026.3 tenant, not in the 2026.4 documentation)
- Job: `GET /jobs`, `POST /jobs`, `GET /jobs/{jobId}`, `POST /jobs/{jobId}/activate`, `GET /jobs/{jobId}/case-roles`, `POST /jobs/{jobId}/events`, `GET /jobs/{jobId}/history`, `POST /jobs/{jobId}/hold`, `GET /jobs/{jobId}/milestones`, `GET` and `POST /jobs/{jobId}/notes`, `PUT /jobs/{jobId}/owner`, `PUT /jobs/{jobId}/priority`, `POST /jobs/{jobId}/recover`, `GET /jobs/{jobId}/roles`, `POST /jobs/{jobId}/roles/{roleId}/members`, `GET` and `PUT /jobs/{jobId}/state`, `GET /jobs/{jobId}/sub-jobs/{subJobId}`, `POST /jobs/{jobId}/suspend`, `POST /jobs/{jobId}/terminate`, `POST /jobs/{jobId}/unhold`, `GET /jobs/{jobId}/variables`, `PUT /jobs/{jobId}/variables/{variableId}/complex-value-from-table`, `GET /jobs/{jobId}/variablevalue/{variableId}`, `GET /jobs/count`, `POST /jobs/progress`, `POST /jobs/sync`. (observed on a 2026.3 tenant, not in the 2026.4 documentation)
- User: `POST /users/sessions`, `DELETE /users/sessions/{sessionId}`, `POST /users/sessions/{sessionId}/validate`, `POST /users/sessions/email`, `POST /users/sessions/passcode`, `POST /users/sessions/single-sign-on`, `POST /users/sessions/windows`. (observed on a 2026.3 tenant, not in the 2026.4 documentation)
- AuditLog: `GET /auditlog/categorisations`, `GET /auditlog/entrytypes`, `POST /auditlog/search`. (observed on a 2026.3 tenant, not in the 2026.4 documentation)
- Case (50 operations): the same verbs as Job under `/cases/{caseId}/...` and `/cases/...`, plus `GET /services/sdk/cases/{caseId}/exists`. (observed on a 2026.3 tenant, not in the 2026.4 documentation)
- CloudExtract: `GET /services/sdk/extract/v1/documentTypesAndFields`, `POST .../extractDocument`, `POST .../generateSecret`, `DELETE .../secret`. (observed on a 2026.3 tenant, not in the 2026.4 documentation)
- Activity (13 operations) under `/activities/{jobActivityId}/...`: cancel, complete, complete/progress, complete-pending, reassign and others not captured.
Request and response bodies were not read.

## Built-in Copilot
Generates processes, case definitions, case fragments, custom services, business rules,
data models, lookups, forms and translations from plain text, an image or an .xml, .csv or
.txt file, inside Studio only. No API for it appears in the documentation.

## Not verified
- Whether `POST /mcp` accepts an external MCP client such as a coding agent. The docs say the
  server is not available to third-party applications; testing it would need an OAuth client
  and a call against the tenant, which has not been done.
- How faithfully an XPDL import reproduces a real design. Needs one import into a safe
  environment.

## XPDL import: what one cloud tenant did (observed on a 2026.3 tenant, not in the 2026.4 documentation)

Seen in four `ProcessService.ImportXpdl` calls on one cloud tenant on 2 December 2026. Each line is an observation, not a documented rule. (observed on a 2026.3 tenant, not in the 2026.4 documentation)

- Imported and read back by export: manual activities with a process role as performer; activities with no performer (they arrive as an automatic node type, as the mapping page says for Synchronization nodes); exclusive gateways with one condition and one default branch (they arrive as the same automatic node type with branching rules that carry the condition text); transitions that loop back to an earlier activity; variables of the types STRING, BOOLEAN, INTEGER and FLOAT.
- Refused: activity names of 43 and 44 characters, with the message "The Activity is blank or exceed ... characters". Names up to 36 characters were accepted. The documentation states no limit.
- Refused: a process that contained both a parallel (AND) gateway pair and a sub-process call, with the message "The Activities could not be imported as it is invalid". Which of the two caused it was not isolated.
- A file with two processes was handled one process at a time: one was created while the other was refused.
- An import that was refused still created the category named by the package.
- A later import whose package name matched an existing category added its process to that category; no second category appeared.
- Every imported process arrived as version 1, which looks released.

## Learnings

On a different cloud tenant on 2 December 2026 (product version unconfirmed), importing an XPDL package with the same name as an existing category created a second category with a different ID, and the process belonged to the new category. This contradicts the category-reuse observation above; neither observation is a documented guarantee. Before an import, retain the intended category ID; afterwards use `GetProcessesSummary` with `processesSummaryFilter.Category.Id` to verify membership and compare category IDs for duplicates. A category-name match or the helper's "Category confirmed" message alone does not establish correct placement; do not retry an import or delete categories to repair it without authorization.
