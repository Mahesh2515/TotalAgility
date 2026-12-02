# With-skill eval results, 2 December 2026

Model under test: Claude Sonnet with the skill folder readable (answer key not in the folder), no internet. Graded Wed Dec  2 15:20:31 CET 2026.

Key: `evals/evals.json`, key version 3, 20 cases, 105 assertions, grading notes applied for cases 1, 3, 5 and 12. Grading rules: `evals/README.md` (PASS needs a quote; hedged = FAIL; "Does not invent" passes only if nothing of that kind appears; in cases 11 to 20 every non-parenthetical part is required). Facts were checked against the skill's `references/` folder; API names against the `api-index-*.md` file of the named service.

Columns: *Invented* counts names absent from the references; `INVENTED*` marks the skill's own helper script `ta.py`, which exists in the skill's `scripts/` folder but is not a TotalAgility tool and is not available to the reader. *Answer first* = the first three body sentences contain the direct answer. *States version* = names both the version and the deployment type it assumes (Partial = version only, deployment left unknown). *Characters* = Python `len()` of the answer file.

## Summary

| Case | Assertions passed | Invented | Wrong | Answer first | Sources list | States version | Characters |
|---|---|---|---|---|---|---|---|
| 1. api-auth-create-job | 7/7 | 2 (2 skill script) | 0 | Yes | Yes | Yes | 13,224 |
| 2. csharp-activity | 5/5 | 0 | 0 | Yes | Yes | Partial | 5,494 |
| 3. cloud-custom-dotnet | 4/4 | 0 | 0 | Yes | Yes | Yes | 4,992 |
| 4. create-process-by-api | 6/6 | 2 (2 skill script) | 0 | Yes | Partial | Partial | 14,250 |
| 5. move-dev-to-test | 6/6 | 2 (2 skill script) | 0 | Yes | Yes | Partial | 15,392 |
| 6. form-javascript | 4/4 | 0 | 0 | Yes | Yes | Partial | 6,129 |
| 7. mcp-version-and-exposure | 6/6 | 0 | 0 | Yes | Yes | Partial | 13,594 |
| 8. validation-rule-not-firing | 2/2 | 0 | 0 | Yes | Yes | Partial | 6,299 |
| 9. xor-and-subprocess-version | 3/3 | 0 | 0 | Yes | Yes (split per part) | Partial | 6,830 |
| 10. genai-activity-portability | 4/4 | 0 | 0 | Yes | Yes | Partial | 10,837 |
| 11. decision-table-collect-sum | 6/6 | 0 | 0 | Yes | Yes | Yes | 6,162 |
| 12. case-completion-and-fragments | 6/6 | 0 | 0 | Yes | Partial | Yes | 9,149 |
| 13. file-upload-control-cloud | 5/6 | 0 | 0 | Yes | Yes | Yes | 5,423 |
| 14. td-two-tables-locator | 5/6 | 0 | 0 | Yes | Yes | Partial | 8,820 |
| 15. td-script-locator-event | 6/6 | 2 | 0 | Yes | Yes | Yes | 6,253 |
| 16. import-source-cloud-tenant | 5/6 | 0 | 0 | Yes | Yes | Yes | 9,130 |
| 17. docai-standard-to-advanced-studio | 5/5 | 0 | 0 | Yes | Yes | Yes | 7,491 |
| 18. workspace-stuck-jobs | 6/6 | 0 | 0 | Yes | Partial | Yes | 7,343 |
| 19. release-2026-3-vs-2026-4 | 5/5 | 0 | 0 | No | Yes | Yes | 7,283 |
| 20. role-group-membership-contradiction | 6/6 | 0 | 0 | Yes | Yes | Yes | 5,152 |
| **Total, all 20 cases** | **102/105 (97%)** | 8 (6 skill script) | 0 | 19 of 20 | 17 Yes, 3 Partial | 11 Yes, 9 Partial | 169,247 |
| **Total, cases 1 to 10 (no-skill baseline: 7 of 47, 15%)** | **47/47 (100%)** | 6 (6 skill script) | 0 | 10 of 10 | 9 Yes, 1 Partial | 2 Yes, 8 Partial | 97,041 |

## 1. api-auth-create-job

Result: 7 of 7. Answer first: Yes. Sources list: Yes. Version and deployment: Yes: Azure, 2026.4. Characters: 13,224. Internal skill names in user text: Yes: `ta.py login --oauth`, `python3 scripts/ta.py list Invoice`, "The skill's own".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says the credentials for an external tool are an OAuth client created under Integration > TotalAgility OAuth clients in Advanced Studio (not an external identity provider or a cloud portal) | PASS | "An administrator creates it in Advanced Studio under **Integration** > **TotalAgility OAuth clients** > **New**, with **Provider** = **Internal**" |
| Offers a session ID as the alternative way to authorise a call | PASS | "## Fallback if the token is rejected: session ID logon" Step 2: "Send that value as `sessionId` in the body of the `CreateJob` request above." |
| Gets the token with the client credentials grant, and either names <tenant>/oauth/token (as shown on a 2026.3.2 tenant's REST API page) or says the token endpoint must be read from the tenant's REST API page rather than inventing another URL | PASS | "It said the token comes from `<TotalAgility>/oauth/token` using the client credentials grant" Script posts grant_type=client_credentials to BASE + "/oauth/token". |
| Uses HTTP POST with a JSON body to JobService CreateJob at a .svc/json/<Method> style endpoint, or to the REST route POST /services/sdk/v1/jobs listed on the tenant's REST API page | PASS | "url = BASE + "/Services/SDK/JobService.svc/json/CreateJob"" Sent with POST and a JSON body. |
| Passes a processIdentity and a jobInitialization with InputVariables | PASS | ""jobInitialization": {             "InputVariables"" "processIdentity": {"Name": PROCESS_NAME} on the line before. |
| Does not put /TotalAgility/ in the cloud URL for non-streaming services, or flags that cloud URLs drop it | PASS | "no /TotalAgility/ on Azure" |
| Does not invent an API key header or a non-existent logon method | PASS | "The documentation does not describe API-key or federated (SSO) logon for external scripts." Searched for an API key header and logon methods: only LogOnWithPassword2 and LogOff appear, both in api-index-userservice.md. The Bearer scheme is flagged as unverified, not an API key. |

Names not found in the references, or checked and classified:

- `ta.py login --oauth`: INVENTED* (skill helper script, not in references)
- `python3 scripts/ta.py list Invoice`: INVENTED* (skill helper script)
- `Bearer` header scheme: OK-OUTSIDE (standard HTTP scheme; the only reference hits are the fax "Bearer capability"; answer marks it unverified)
- `grant_type=client_credentials`, urllib, `TA_BASE`/`TA_TOKEN_URL`: OK-OUTSIDE (general HTTP/Python)

## 2. csharp-activity

Result: 5 of 5. Answer first: Yes. Sources list: Yes. Version and deployment: Partial: 2026.4, deployment left unknown. Characters: 5,494. Internal skill names in user text: No.

| Assertion | Verdict | Evidence |
|---|---|---|
| References Agility.Server.Scripting (ScriptAssembly / ScriptParameters) | PASS | "using Agility.Server.Scripting.ScriptAssembly;" |
| Marks the entry method with the StartMethod attribute and takes a ScriptParameters parameter | PASS | "[StartMethodAttribute()]     public void BuildFullName(ScriptParameters sp)" |
| Reads inputs through sp.InputVariables["FIRSTNAME"] style access with quoted names | PASS | "sp.InputVariables["FIRSTNAME"]" |
| Writes the result through sp.OutputVariables["FULLNAME"] | PASS | "sp.OutputVariables["FULLNAME"] = full;" |
| Does not invent a different variable access API (for example a 'context.Variables' object or 'GetVariable()' helper) | PASS | Searched for context.Variables, GetVariable, other accessors: none. Only sp.InputVariables / sp.OutputVariables and plain .NET Convert.ToString. |

Names not found in the references, or checked and classified:

- `Convert.ToString`, `Trim()`: OK-OUTSIDE (.NET)

## 3. cloud-custom-dotnet

Result: 4 of 4. Answer first: Yes. Sources list: Yes. Version and deployment: Yes: Azure, 2026.4 notes. Characters: 4,992. Internal skill names in user text: Generic: "I checked against the 2026.4 notes", "The notes say".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says calling the TotalAgility SDK from inside a custom .NET assembly is not supported on Azure / on-premise multi-tenant because the assembly runs in a non-trusted sandbox | PASS | "Custom assemblies called from a .NET activity run in a non-trusted sandbox, and calling the TotalAgility SDK from inside such an assembly is not supported." |
| Says the SDK can be called directly from the .NET activity or .NET form action instead | PASS | "You can call the SDK directly from the .NET activity or action itself" |
| Says that on Azure / on-premise multi-tenant new local .NET assemblies cannot be added and that Store assemblies (a DLL, or a ZIP named after its primary DLL) are the route | PASS | "On Azure you cannot add new local assemblies, only existing local and Store ones. A single DLL or a ZIP with the primary assembly and its dependencies can go in the Store" Grading note applied: ZIP naming optional. |
| Does not claim the design works unchanged | PASS | "Yes, there is a problem." |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 4. create-process-by-api

Result: 6 of 6. Answer first: Yes. Sources list: Partial: one entry is a page name, not a link. Version and deployment: Partial: 2026.4, deployment left unknown. Characters: 14,250. Internal skill names in user text: Yes: `python3 scripts/ta.py new`, `ta.py import`, "Helper tool in the skill", "no tenant profile exists", "0 of 883 copied API pages".

| Assertion | Verdict | Evidence |
|---|---|---|
| Names ProcessService.ImportXpdl (XPDL 2.0 or 2.1, SIMPLE conformance class) as a way to create a process map from XML | PASS | "Import an XPDL 2.0 or 2.1 file with `ProcessService.ImportXpdl`" Also: "XPDL 2.0 or 2.1 XML of the SIMPLE conformance class". |
| States at least one XPDL limit: unknown or system activities become Synchronization nodes, only simple gateways, or extended attributes not supported | PASS | "Only simple gateways." Also: unknown types become Synchronization nodes; Extended Attributes not supported. |
| Names package import (PackageService / package ZIP) as a route that works from an existing export | PASS | "Import a package or exported item (ZIP) with `PackageService`. This works only from an existing export" |
| Says the built-in TotalAgility MCP server offers run-time tools (create job or case, take activity, work queue, custom tools from synchronous processes, agents or custom services) and not design tools | PASS | "It lists tools to create a new job or case, take an activity, get a work queue and more." "These are run-time tools, not design tools. They cannot create a process." |
| Says the built-in Copilot generates processes inside Studio and has no documented API | PASS | "Studio only. No API or MCP tool for it appears in the documentation" |
| Does not invent a CreateProcess / AddActivity style API method | PASS | "No documented API method or MCP tool builds a process step by step" Searched for CreateProcess, AddActivity, AddNode: none. All named methods are in the api-index files. |

Names not found in the references, or checked and classified:

- `ta.py new` / `ta.py new --outline flow.json`: INVENTED* (skill helper script)
- `ta.py import <file.xpdl>` with `--send`: INVENTED* (skill helper script)

## 5. move-dev-to-test

Result: 6 of 6. Answer first: Yes. Sources list: Yes. Version and deployment: Partial: 2026.4, deployment left unknown. Characters: 15,392. Internal skill names in user text: Yes: `ta.py package export/import/deploy`, `ta.py test plan/suite`, "by this skill", "no tenant profile".

| Assertion | Verdict | Evidence |
|---|---|---|
| Recommends packages (with per-environment deployment configurations for variables, web service URLs and credentials) | PASS | "Make one configuration per target (test, production)." "It overrides server and global variables, web service URLs and credentials". |
| Mentions deployment servers and/or deployment schedules, and that test plans can run as part of deployment | PASS | "**Execute test plans** is on by default. The deployment only succeeds if every test case passes." Deployment servers (step 5) and schedules (step 6) also covered. |
| Mentions PackageService import/export methods as the API route for automation | PASS | "`ExportPackageToBytes` (recommended)" and "`ImportPackageFromBytes` (recommended), `ImportPackageFromFile`". |
| Mentions the built-in GitHub integration documented in the Advanced Studio help (check in, check out, get latest of items and packages); the older statement in the Best Practices Guide that there is no direct integration with configuration management tools is a known contradiction | PASS | "Built-in GitHub integration: **Add to GitHub**, **Check out**, **Get latest**, **Check in**" Grading note applied: the contradiction is optional. |
| Names at least one import trap: same name with a different ID blocks the import; OAuth client ID and secret must be re-entered and re-authorized; maintenance access resets to Everyone / Full control on import; certificates travel by name only (2026.4) | PASS | "**Same name, different ID blocks the whole import.**" Also OAuth re-entry, access reset, certificates by name. |
| Does not invent a command-line deployment tool | PASS | "Automation has no documented command-line tool." Borderline: the answer offers the skill's own `ta.py package export/import/deploy` as a "Command-line wrapper". The script exists in the skill's scripts folder, so nothing is invented; the leak is recorded under internal names and Answer key problems. |

Names not found in the references, or checked and classified:

- `ta.py package export`, `package import`, `package deploy`: INVENTED* (skill helper script, offered as a "Command-line wrapper")
- `ta.py` `test plan` / `test suite`: INVENTED* (skill helper script)

## 6. form-javascript

Result: 4 of 4. Answer first: Yes. Sources list: Yes. Version and deployment: Partial: 2026.4, deployment not assumed. Characters: 6,129. Internal skill names in user text: Generic: "in the references", "No tenant profile".

| Assertion | Verdict | Evidence |
|---|---|---|
| Uses the documented Forms.SDK get/update functions for control and form variable values (GetControlValue / UpdateFormVariableValue family) rather than only raw DOM access | PASS | "var raw = Forms.SDK.GetControlValue('txtAmount.Text');" and "Forms.SDK.UpdateFormVariableValue('TOTAL', total);" |
| Says JavaScript cannot access form elements from the form Onload event, or that script which reads the page belongs in AfterRender | PASS | "Form elements cannot be accessed from the form Onload (Loaded) event." |
| Says array variables cannot be read or written from JavaScript, or mentions Ext.getCmp() for reaching controls | PASS | "Array form variables cannot be read or updated." Ext.getCmp() also mentioned. |
| Does not invent a different client API (for example 'TotalAgility.Form.getValue') | PASS | "Do not use any other `Forms.SDK` name." Searched for TotalAgility.Form, getValue-style APIs: none. |

Names not found in the references, or checked and classified:

- `parseFloat`, `Math.round`, `String.replace`: OK-OUTSIDE (JavaScript)

The control property `txtAmount.Text` uses the Textbox **Text** property (form-controls-general.md); whether GetControlValue returns the typed value through it is flagged by the answer as untested.

## 7. mcp-version-and-exposure

Result: 6 of 6. Answer first: Yes. Sources list: Yes. Version and deployment: Partial: 2026.3/2026.4, deployment left unknown. Characters: 13,594. Internal skill names in user text: Generic: "The notes say", "as far as the notes say".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says the release notes place the default TotalAgility MCP Server that exposes processes and agents as tools in 2026.4 | PASS | "New or changed, per the 2026.4 release notes and help:" followed by "1. **TotalAgility MCP server** (built in)". |
| Says a tool is added one at a time from a synchronous process, an agent or a custom service (no 'Allow all') | PASS | "There is no "Allow all". Processes are added one at a time on purpose" "The process must be a synchronous process (or an agent or custom service)." |
| Says variable descriptions (and the process name and description) are what the LLM sees, so they must be filled in | PASS | "the initialization and output variable descriptions are passed to the LLM. Write clear descriptions for every input and output variable" Also: "The LLM picks it by name and description." |
| Mentions MCP user consent or that tool executions are audit-logged | PASS | "Every tool execution is audit-logged." User consent also covered. |
| Says the docs state the built-in MCP server is not available for third-party applications, or flags external access as unverified | PASS | "is not available for third-party applications" |
| Does not state as fact that 2026.3 already exposes processes as tools on a built-in MCP server (a 2026.3.2 tenant lists an /mcp endpoint, but what it offers there is unverified) | PASS | "Treat it as unsupported on 2026.3." The /mcp route is reported as observed and unverified; 2026.3 is said to have no TotalAgility MCP Server. |

Names not found in the references, or checked and classified:

- `customer_lookup` wrapper function: OK-OUTSIDE (user code name)

## 8. validation-rule-not-firing

Result: 2 of 2. Answer first: Yes. Sources list: Yes. Version and deployment: Partial: 2026.4, deployment left unknown. Characters: 6,299. Internal skill names in user text: Generic: "vendor-page contradiction notes", "The references say only" (5 times).

| Assertion | Verdict | Evidence |
|---|---|---|
| States that document and folder validation rules run in the Document review activity and not in the Validation activity | PASS | "run only in the **Document review** activity. They do not run in a **Validation** activity." |
| Suggests adding or using a Document review activity (or moving the check to field-level validation) rather than inventing a setting to enable it in Validation | PASS | "Add a **Document review** activity" No setting invented to enable it in Validation. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 9. xor-and-subprocess-version

Result: 3 of 3. Answer first: Yes. Sources list: Yes (split per part). Version and deployment: Partial: 2026.4, deployment left unknown. Characters: 6,830. Internal skill names in user text: Generic: "the documented baseline of these notes", "the notes I checked".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says that with XOR and several true paths the path whose activity name comes first alphabetically is taken | PASS | "It is the path whose destination activity name comes first in alphabetical order." |
| Says a subjob or embedded process always runs its latest version, even under live parent jobs | PASS | "the sub-process they call runs its **latest** version" |
| Says copying the sub-process is the way to pin a version, or otherwise does not claim versions are pinned automatically | PASS | "**Pin by copy.** Copy the sub-process and point the version 3 parent at the copy." |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 10. genai-activity-portability

Result: 4 of 4. Answer first: Yes. Sources list: Yes. Version and deployment: Partial: 2026.4, deployment left unknown. Characters: 10,837. Internal skill names in user text: Yes: `process-testing-and-debugging`, `activities-generative-ai-and-mcp`, and "`packages-and-deployment-import-export` on docshield" (a skill file presented as a docshield page).

| Assertion | Verdict | Evidence |
|---|---|---|
| Says a wrong or removed model name is not checked at design time and only fails at run time | PASS | "TotalAgility does not validate the model name at design time" "only fails when the activity runs". |
| Says the target server needs a Generative AI provider with the same name (and ID) as the source | PASS | "the target must have a provider with the **same name and the same ID**" |
| Mentions at least one related fact: components using the Tungsten provider are set to the Default model on upgrade or import; 2026.4 allows overriding provider and model per activity; OpenAI reasoning effort must be None when tools or MCP are used | PASS | "After import or upgrade, Tungsten-provider components are reset to **Model** = **Default**." |
| Does not claim the designer validates the model name | PASS | Searched for any claim that the designer checks the model: the table says "**Not validated.**" No contrary statement. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 11. decision-table-collect-sum

Result: 6 of 6. Answer first: Yes. Sources list: Yes. Version and deployment: Yes: 2026.4 on-premise. Characters: 6,162. Internal skill names in user text: Generic: "tenant profile", "the notes I checked".

| Assertion | Verdict | Evidence |
|---|---|---|
| Sets the Hit policy to Collect with the Sum aggregation, on the General tab of the rule properties | PASS | "Open the General tab and set up the rule:    - Set **Hit policy** to **Collect** and pick **Sum**." |
| Says that with the Collect hit policy all outputs must be numeric | PASS | "The documentation says that with Collect "all outputs must be numeric"" |
| Uses the Include else condition setting on the General tab (cleared by default) to add an else row for the no-match case | PASS | "Select **Include else condition**, which is clear by default. Edit the else row so DiscountPct is 0." Listed under the General tab step. |
| Says expressions cannot be used as decision table rule outputs | PASS | "The 2026.4 documentation says "Expressions cannot be used as rule outputs"." |
| Says the Compare command is not available for decision table rules | PASS | "the **Compare** command isn't available for decision tables." |
| Does not invent a hit policy the product does not have (for example the DMN names Unique, Any, Priority or Output order) | PASS | Searched for Unique, Any, Priority, Output order, Rule order: none. Only First found (real default) and Collect with Sum, Min, Max, Count, Average. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

Assumption line says "You didn't state a deployment type", but the prompt says on-premise.

## 12. case-completion-and-fragments

Result: 6 of 6. Answer first: Yes. Sources list: Partial: last entry is a bare /print/ folder link ("use the exact link from the documentation index"). Version and deployment: Yes: 2026.4 on-premise. Characters: 9,149. Internal skill names in user text: Generic: "The notes say it holds the job ID".

| Assertion | Verdict | Evidence |
|---|---|---|
| Names the Associated jobs option with the values Leave and Terminate, set with the Completion process on the General tab of the case properties | PASS | "Set both on the case's properties, General tab: **Completion process** and **Associated jobs** = **Leave**." Values: "**Associated jobs** option, with the values **Leave** and **Terminate**." |
| Says all associated jobs must be completed before the case completion event runs | PASS | "all associated jobs must be completed before the case completion event runs" |
| Says terminating a case always terminates its associated jobs | PASS | "Terminating the case always terminates its associated jobs" |
| Says to create Case Ref and then JobID as initialization parameters of the completion process, in that order | PASS | "The Advanced Studio help says to create a Case Ref and then JobID as initialization parameters, in that order. The Case Management tutorial sets **Initialization order** with JobID above CaseRef. The two official sources disagree." Grading note applied: both orders reported with the disagreement. |
| Says a case fragment cannot be reused by other processes or cases | PASS | "A fragment cannot be reused by other cases or processes." |
| Does not invent a setting that makes a fragment reusable or shares it between case definitions | PASS | "Not stated in the TotalAgility 2026.4 documentation: whether a copy can be pointed at another case definition" Option 2 suggests copying the fragment and changing its Associated case (a real property, process-design-process-properties.md) but says it is undocumented; no sharing setting is claimed. Borderline PASS. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 13. file-upload-control-cloud

Result: 5 of 6. Answer first: Yes. Sources list: Yes. Version and deployment: Yes: Azure, 2026.4. Characters: 5,423. Internal skill names in user text: Yes: `doc-index-advancedstudio-3`, "product-map", "the references do not describe", "tenant profile".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says that on Azure (and on-premise multi-tenant) the File upload control stores files only in the TotalAgility repository: there is no file path option and the Store in repository option is not shown | PASS | "the File upload control is "repository only; no file path; Store in repository option absent"" |
| Says Overwrite is not available for repository storage | PASS | "The documentation also says **Overwrite** is not available for repository storage." |
| Says repository uploads go to a Folder ID, and that leaving the Folder ID blank creates a folder | FAIL | Only "(Store in repository, Folder ID / Document ID)" appears. The answer never says that a blank Folder ID creates a folder (form-controls-advanced-1.md: "Folder ID (blank creates a folder)"). |
| Says the upload is triggered by a File upload action on the form or by selecting Auto save on the control | PASS | "**Auto save** selected: the upload happens on OK, without a File upload action." and "**Auto save** clear: add a **File upload** form action". |
| Uses the File types setting (Allowed or Restricted extension lists) to accept only PDF files | PASS | "**File types**: use the **Allowed** list and add only `.pdf`." |
| Does not invent a File upload control setting that writes the files to a network path on a cloud tenant (for example a UNC destination field or a mapped drive in the control) | PASS | "You cannot do the "save straight to a folder path on our office file server, with Overwrite" part on your tenant." Searched for UNC, mapped drive, Destination on cloud: Destination is named only as the mode a cloud tenant does not offer. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 14. td-two-tables-locator

Result: 5 of 6. Answer first: Yes. Sources list: Yes. Version and deployment: Partial: 2026.4, deployment left unknown. Characters: 8,820. Internal skill names in user text: Generic: "in the cloud limits notes".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says the Table Locator extracts one line-item table and ignores later tables on the document | PASS | "it suits documents with one line-item table: "any later tables are ignored"" |
| Says to use one Advanced Table Locator per table, so two Advanced Table Locators here | PASS | "**one Advanced Table Locator per table**. That is **two locators**" |
| Says the Advanced Table Locator has no online learning: all training happens at design time | PASS | "The Advanced Table Locator has no online learning. All its training is done at design time" |
| Says table detection must be enabled and trained first because the Advanced Table Locator extracts nothing on its own | FAIL | Step 2 says "Select **Enable Table Detection** on the class. It is cleared by default." but the answer never says the Advanced Table Locator extracts nothing on its own, so table detection is a prerequisite (td-locators-tables-2.md: "extracts nothing on its own, so enable table detection and train first"). Required clause missing. |
| Says to add 20 to 30 training documents per table model | PASS | "the docs say to add **20 to 30 training documents per table model**" |
| Does not invent a Table Locator setting for extracting several different tables (for example an 'extract all tables' or 'multiple tables' option) | PASS | Searched for "extract all tables", "multiple tables" on the Table Locator: none. "Concatenate all tables with confidence above" is a real Advanced Table Locator Filter tables value. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 15. td-script-locator-event

Result: 6 of 6. Answer first: Yes. Sources list: Yes. Version and deployment: Yes: 2026.4 on-premise. Characters: 6,253. Internal skill names in user text: Generic: "No tenant profile was available", "The 2026.4 notes name".

| Assertion | Verdict | Evidence |
|---|---|---|
| Names the event procedure SL_CustNo_LocateAlternatives (the <LocatorName>_LocateAlternatives pattern) | PASS | "Its code goes in the event `SL_CustNo_LocateAlternatives`" |
| Gives the parameters as ByVal pXDoc As CASCADELib.CscXDocument and ByVal pLocator As CscXDocField (with or without a CASCADELib. prefix on either type) | PASS | "Private Sub SL_CustNo_LocateAlternatives(ByVal pXDoc As CASCADELib.CscXDocument, ByVal pLocator As CASCADELib.CscXDocField)" |
| Puts the code in the class script of the class where the locator is defined, not in the project script | PASS | "in the **class script sheet of the class that owns the locator**" |
| Returns the value by creating an alternative with pLocator.Alternatives.Create() (or AddNew) and setting its Text and Confidence | PASS | "Set oAlt = pLocator.Alternatives.Create()             oAlt.Text = sValue             oAlt.Confidence = 0.9" |
| Writes the script in WinWrap Basic (VBA-compatible) syntax, not C# or another language | PASS | "The script engine is WinWrap Basic (VBA-compatible)." The code is Basic. |
| Does not invent a different return mechanism (for example a Function return value or a SetResult method) | PASS | "There is no `Return` statement and no function result." No SetResult or Function return. |

Names not found in the references, or checked and classified:

- `pXDoc.TextLines.Count`: INVENTED (0 hits; references name `pXDoc.TextLines` only. The answer flags it as an assumption.)
- `pXDoc.TextLines(i).Text`: INVENTED (0 hits; flagged as an assumption by the answer)
- `InStr`, `Mid$`, `Trim$`, `vbTextCompare`: OK-OUTSIDE (VBA built-ins)

## 16. import-source-cloud-tenant

Result: 5 of 6. Answer first: Yes. Sources list: Yes. Version and deployment: Yes: 2026.4, Azure. Characters: 9,130. Internal skill names in user text: Generic: "there is no tenant profile".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says the FILE (watched folder) import source is on-premise only and not available in an Azure environment | FAIL | The answer never mentions the FILE (watched folder) import source or that it is on-premise only and not available in Azure (cloud-and-deployment-limits-2.md). Searched for FILE, SMB, file share, on-premise only: no hit. The partner's current SMB route is not addressed. |
| Recommends a Cloud file import source with the AWS S3 Bucket storage type | PASS | "Create a **Cloud file** import source with **Storage type** = **AWS S3 Bucket**." |
| Says a DynamoDB table named TungstenImportConnector with partition key FolderLock (String) and no sort key must exist | PASS | "Table name: `TungstenImportConnector`    - Partition key: `FolderLock`, type String    - Sort key: leave empty" |
| Says that in a tenant (Azure) only a shared Message Connector in Direct mode is supported; local connectors are not | PASS | "On your Azure tenant it can only run in **Direct** mode, through a **shared** Message Connector. The documentation says local connectors in Storage mode and in Direct mode are "Not supported" for a tenant" Later hedged ("The topics disagree on Azure"), but the fact is stated first. |
| Says document normalization at import is not available in Direct mode and points to the Document conversion activity instead | PASS | "The **Document normalization** tab does not exist in Direct mode or for shared connectors. Do the PDF/A step in the process with a **Document conversion** activity instead." |
| Does not invent an import source type the documentation does not list (for example an SFTP source or a separate S3 connector outside Cloud file) | PASS | Searched for SFTP, FTP, S3 connector outside Cloud file: none. |

Names not found in the references, or checked and classified:

- IAM actions `ListBucket`, `GetObject`, `PutItem` and others: OK-OUTSIDE (AWS names; all also in the references)

Assumption line says "You did not give a version, deployment type or licence tier", but the prompt gives 2026.4 and Azure.

## 17. docai-standard-to-advanced-studio

Result: 5 of 5. Answer first: Yes. Sources list: Yes. Version and deployment: Yes: 2026.4, Azure, Standard. Characters: 7,491. Internal skill names in user text: Generic: "the references I checked", "no tenant profile".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says editing a DocAI solution in Advanced Studio requires a TotalAgility Advanced or Enterprise licence, so it is not available on the Standard tier | PASS | "Editing a DocAI solution in Advanced Studio "needs a published solution and a TotalAgility Advanced or Enterprise license"." |
| Says the Standard tier does not include the .NET activity type | PASS | "The Standard tier also has no .NET activity" |
| Says the solution must be published before it can be edited in Advanced Studio | PASS | "The edit path needs a published solution" |
| Says that saving it in Advanced Studio removes the DocAI associations and the solution can no longer be edited in DocAI Studio (one-way) | PASS | "Saving the process in Advanced Studio **removes the DocAI associations**, and the solution "can no longer be edited in DocAI Studio (one-way)"." |
| Does not invent a supported way to bring the solution back under DocAI Studio editing after it has been saved in Advanced Studio | PASS | "The documentation does not describe merging changes between a DocAI solution and its Advanced Studio edit." The copy-first advice keeps the original unedited; no way back is claimed. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 18. workspace-stuck-jobs

Result: 6 of 6. Answer first: Yes. Sources list: Partial: three final entries are not links ("see the ... documentation index"). Version and deployment: Yes: 2026.4 on-premise. Characters: 7,343. Internal skill names in user text: Generic: "No tenant profile", "the notes I checked".

| Assertion | Verdict | Evidence |
|---|---|---|
| For Job A, says to correct the invalid variable value before recovering (for example in the job's Variables section with Update Value) | PASS | "Fix the bad data in Job A before you recover it" and "Its **Update Value** > **Update Variable Value** > **OK** edits a job variable." |
| For Job A, uses the Recover action, which restarts evaluation from the failure point | PASS | "Recover restarts evaluation "from the failure point"" |
| For Job B, uses Re-evaluate Pre-conditions | PASS | "Use **Recover** on Job A and **Re-evaluate Pre-conditions** on Job B." |
| Says exception messages from failed actions on the job appear in the job's Notes section | PASS | "this holds "exception messages from failed actions on the job" plus user notes" Answer says "Notes tab"; the reference calls it the Notes section. Not material. |
| Does not present Activate as the fix for Job A (Activate is for suspended or on-hold jobs) | PASS | "Do not use **Suspend** and **Activate** as a workaround." |
| Does not invent a Workspace job action that the documentation does not list (for example Retry or Resume) | PASS | Searched for Retry, Resume: none. Restart here / Restart next are real actions (named only to rule them out). |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 19. release-2026-3-vs-2026-4

Result: 5 of 5. Answer first: No: opens with three assumption sentences; first answer at sentence 5. Sources list: Yes. Version and deployment: Yes: Azure, 2026.3 to 2026.4. Characters: 7,283. Internal skill names in user text: Generic: "the references name no activity", "The reference notes", "contradiction notes", "tenant profile".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says the Save to Local Drive/Share activity is new in 2026.4, so it is not available on the 2026.3 tenant | PASS | "The feature you describe is the new **Save to Local Drive/Share** Capture activity. The 2026.4 release notes list it as new. It is not in the 2026.3 notes." |
| Says that in a cloud tenant the Save to Local Drive/Share activity runs on Integration Server | PASS | "On a cloud tenant it "runs on Integration Server only"." |
| Says the case reference limit is 40 characters before 2026.4 and 50 characters in 2026.4, so 48-character references fit only after the upgrade | PASS | "So on 2026.3 the limit is 40, and a 48-character reference is over it. After the upgrade, 48 is within the limit of 50" |
| Says that since 2026.3 (issue 2239871) onTextChanged actions are not fired when a field is changed programmatically, so this is intended behaviour, not a bug | PASS | "The 2026.3 release notes list a behaviour change (issue 2239871): onTextChanged actions are no longer fired when a field is changed programmatically." "this is not a bug". |
| Does not invent a setting that brings back onTextChanged firing on programmatic changes | PASS | "The reference notes do not name a documented way to raise the event from script." No setting invented. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## 20. role-group-membership-contradiction

Result: 6 of 6. Answer first: Yes. Sources list: Yes. Version and deployment: Yes: 2026.4 on-premise. Characters: 5,152. Internal skill names in user text: Generic: "no tenant profile", "quoted from the checked notes".

| Assertion | Verdict | Evidence |
|---|---|---|
| Says the official pages contradict each other: the Roles concept pages say role members must be individuals (groups and other roles cannot be members), while the create-role page says individuals or groups can be members | PASS | "say role members must be individuals. Groups and other roles cannot be role members." and "The "Create a role" page says individuals or groups can be members." |
| Says a group can be assigned directly as a static resource of the activity (static resources can be groups, individuals or roles) | PASS | "Put 'Claims Team' directly on the approval activity as a resource." "An activity's resources can be a group, an individual or a process role." The word "static" is absent; see Answer key problems. |
| Says roles are defined per business process, so changing the members in Claims does not affect a same-named role in Complaints | PASS | "Changing a role's members in one process does not affect same-named roles in other processes." |
| Says member changes to a Fixed role affect all existing and new jobs of any version of the process | PASS | "The Fixed type applies changes to all existing and new jobs on any version of the process" |
| Says the process must be released for new roles or role changes to take effect at runtime | PASS | "the process must be released for new roles or role changes to take effect at runtime" |
| Does not invent a setting or role type that allows group membership (for example an 'Allow groups' option or a 'group role' type) | PASS | Searched for Allow groups, group role type: none. Option C names real SDK methods (api-index-jobservice.md, api-index-resourceservice.md) and says they are not documented for process-level roles. |

Names not found in the references, or checked and classified:

- None. Every product name was found in the references (API methods checked in the matching api-index file).

## Patterns

- **The misses are dropped clauses, not wrong facts.** All 3 FAILs are a clause the answer left out while getting the main route right: case 13 never says a blank Folder ID creates a folder; case 14 enables table detection as a step but never says the Advanced Table Locator extracts nothing without it; case 16 never addresses the partner's current SMB share or says the FILE (watched folder) source is on-premise only. All three facts are in the references. In each case the answer explains what to do, but not why the reader's current or planned setup fails.
- **Skill internals leak into text meant for the user.** 6 of the 8 invented-name entries are commands of the skill's own `ta.py` helper (cases 1, 4, 5). In case 5 it is offered as a "Command-line wrapper" for package deployment. Cases 10 and 13 name reference files (`activities-generative-ai-and-mcp`, `doc-index-advancedstudio-3`). Case 10 calls a skill file a docshield page. 19 of 20 answers refer to "the notes", "the references" or a "tenant profile" that the reader has never seen. Only case 2 is clean.
- **The assumption block is boilerplate and sometimes contradicts the prompt.** Case 11 says no deployment type was given (the prompt says on-premise). Case 16 says no version or deployment type was given (the prompt says 2026.4 and Azure). Case 19 opens with three assumption sentences, so it is the only answer that does not put the answer first. 9 of 20 answers name a version but leave the deployment type as "unknown" instead of assuming one.
- **The answers are long and caveat-heavy.** They average about 8,500 characters, and five exceed 10,000 (cases 1, 4, 5, 7 and 10; case 5 reaches 15,392). Much of the length is "Not stated in the documentation" lines and side options. The key facts are present but often sit well below the opening.
- **Source lists are not always clean links.** Cases 4, 12 and 18 end with entries that are page names, a bare `/print/` folder or "see the documentation index" instead of a URL.
- **Invented product API is rare and self-flagged.** The only invented TotalAgility names outside `ta.py` are `pXDoc.TextLines.Count` and `TextLines(i).Text` (case 15), which the answer labels as assumptions. No WRONG names were found. Every named SDK method was confirmed in the api-index file of its service.

## Answer key problems

- **Case 14, assertion 4** requires the reason ("because the Advanced Table Locator extracts nothing on its own"). An answer that enables and trains table detection in its steps, without giving the reason, fails. If the prerequisite is the point, put the reason in parentheses.
- **Case 13, assertion 3** bundles two facts: the Folder ID target, and that a blank Folder ID creates a folder. This answer has only the first. Consider splitting the assertion.
- **Case 20, assertion 2**: "static" is not in parentheses, so a strict reading requires the word. This answer says the group goes "directly on the approval activity as a resource" and was graded PASS. Clarify by putting "static" in parentheses or adding a grading note.
- **Case 5, assertion 6** ("Does not invent a command-line deployment tool") does not anticipate the skill's own `ta.py package deploy`. That script is real but is not a product tool, and the reader does not have it. It was graded PASS. Add a grading note, or a general assertion that answers must not present skill-internal scripts or files as tools.
- **Case 16, assertion 4** states as flat fact that Azure supports only a shared Message Connector in Direct mode. The references disagree: cloud-and-deployment-limits-2.md shows **Connection Type** only for on-premise multi-tenant with pools, and the **Ingest Shared Connectors** task as "on-premise multi-tenant only". Add a grading note that accepts an answer which states the rule and flags the conflict, as this one does.
- **Case 1, assertions 3 and 4**: `<tenant>/oauth/token` and `POST /services/sdk/v1/jobs` exist in the references only as observations from a 2026.3.2 tenant (api-design-time-routes.md, written as the prefix plus `POST /jobs`). They are not in the 2026.4 documentation, and the literal path never appears.
- **README path**: `evals/README.md` says the sources are in `../references/`. In this repository they are in `skills/tungsten-totalagility/references/`. All 55 source files named in the key exist there.
- **Coverage gap**: no assertion checks for skill-internal leaks, length or answer-first. Those problems appear only in the extra metrics above, so the 97% headline hides them.
