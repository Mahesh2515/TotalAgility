---
name: tungsten-totalagility
description: Use when designing, building, reviewing, debugging, deploying or integrating Tungsten TotalAgility (formerly Kofax TotalAgility, KTA) solutions - business processes, activities, cases, business rules, forms and form actions, capture, extraction and classification groups, DocAI Studio, Transformation Designer projects, locators and scripts, Generative AI, knowledge base and MCP features, web service, .NET and connector integrations, the TotalAgility SDK or REST API, packages, deployment and GitHub integration, Workspace jobs and work queues - or when a request names Advanced Studio, TotalAgility Studio, XPDL import or ta.py. Also use to check whether a TotalAgility feature exists in a given release (2026.1 to 2026.4) or on a cloud (Azure) tenant.
compatibility: Works by reading files only. The optional helper scripts need Python 3 (standard library, no packages).
metadata:
  version: "0.1.2"
  totalagility-baseline: "2026.4"
  notes-checked: "2026-12-02"
---

# Tungsten TotalAgility

This skill holds checked notes on Tungsten TotalAgility 2026.4 and a few helper scripts.
The notes were distilled from the official documentation; every topic ends with links to
the pages it came from. Use them so that every name, setting, method and limit you give is
one the product really has.

## Ground rules

1. **State only what the references say.** Before you name a menu path, activity, property,
   setting, default, limit, method, parameter or syntax rule, open the reference file that
   covers it and copy the name exactly. Give the link from that topic's `Sources:` line.
2. **When the references are silent, say so.** Write "Not stated in the TotalAgility 2026.4
   documentation" and point to the nearest page in a `doc-index-*.md` file. Do not fill the
   gap from memory or from another product.
3. **Version and deployment first.** If `tenant-profile.local.md` exists in the workspace,
   read it. Otherwise ask for the TotalAgility version, the deployment type (cloud tenant on
   Azure, on-premise multi-tenant, on-premise) and the licence tier, or state which you
   assume. Then check `version-notes-*.md` and `cloud-and-deployment-limits-*.md` before you
   recommend a feature.
4. **Keep observations apart from documentation.** A fact marked "(observed on a 2026.3
   tenant, not in the 2026.4 documentation)" was seen once on one tenant. Say that when you
   use it.
5. **Check the contradiction lists.** The official pages disagree with each other in places.
   Before you rely on a number, limit or keyboard shortcut, look in the matching
   `doc-contradictions-*.md` file.
6. **Never touch a tenant unless the user asks in this conversation.** Commands in
   `scripts/ta.py` that change a tenant only print the request unless `--send` is added. Do
   not add `--send` on your own. Never ask for, type, echo or store a password, token,
   session ID or client secret: the user types the password at the script's own prompt.
7. **Keep tenant content out of the repository.** Exported processes, packages, session
   files and the local tenant profile are confidential. Use made-up data in examples.
8. **Two different Copilots.** TotalAgility has its own built-in Copilot that generates
   processes, forms and rules inside Studio. Call it "TotalAgility Copilot" and never
   confuse it with the coding assistant you are running in.

## What you can do yourself, and what a person does in Studio

TotalAgility solutions are built in a browser (Advanced Studio, TotalAgility Studio) and in
Transformation Designer. No documented API adds, connects or configures activities one by
one, and none creates or lists forms (checked against the `latest` edition of the API
documentation; the `fullbuild` edition was not checked).

| You can | How | Reference |
|---|---|---|
| Write the code and text the product accepts | C# and VB.NET activity scripts, .NET assemblies, form JavaScript and CSS, rule and expression syntax, regular expressions, XPath and JSONPath, JSON for dynamic Generative AI settings, XSLT, Transformation Designer scripts | `activities-script-and-rest`, `form-code`, `variables-and-expressions-rule-editor`, `td-scripting-*` |
| Write the request text for TotalAgility Copilot | It takes plain text, an image, or an .xml, .csv or .txt file and generates a read-only result the user accepts or clears | `process-design-copilot`, `assets/copilot-request-*.md` |
| Create a process skeleton | An XPDL 2.0 or 2.1 file, imported in Studio or with `ProcessService.ImportXpdl`; `python scripts/ta.py new` writes one | `api-design-time-routes`, `packages-and-deployment-import-export` |
| Create a DocAI Studio solution by API | `DocAISolutionService.SaveSolution` | `api-design-time-routes`, `api-index-docaisolutionservice` |
| Move, release and test | Packages, deployment servers and schedules, `ReleaseProcess`, test plans and test suites | `packages-and-deployment-*`, `process-testing-and-debugging` |
| Work through Git | Built-in GitHub integration: check in, check out, get latest | `github-integration` |
| Run and inspect solutions | The SDK services for jobs, cases, activities and business rules | `api-calling`, `api-index-*`, `workspace-and-jobs-*` |
| Tell the user exactly where to click | Menu paths and setting names, copied exactly | the topic file for the feature |

| You cannot | Why |
|---|---|
| Build a process or form step by step through an API | No documented method does it |
| Call TotalAgility Copilot from outside Studio | No documented API |
| Carry activity settings in an XPDL import | Extended attributes are not supported; unknown activity types become Synchronization nodes |
| Design through the built-in MCP server | Its documented tools run things (create a job or case, take an activity, get a work queue) and your own synchronous processes, agents and custom services |

So for most build work your output is: a design, the text and code artefacts, and numbered
steps for the user to carry out in Studio, each with its exact path and settings.

## Where to look

Open `references/INDEX.md` for the full list (one line per file). The topic headings of
every file are in the four `references/index-topics-*.md` files. File names start with the
group shown here.

| Task is about | Open the files starting with |
|---|---|
| What a part of the product is for, architecture, specifications | `product-map-` |
| A term you do not know | `glossary-` |
| Which release has a feature; changes in behaviour | `version-notes-` (start with `version-notes-summary`) |
| What a cloud tenant or a licence tier cannot do | `cloud-and-deployment-limits-` |
| A number or statement the official pages disagree on | `doc-contradictions-` |
| Process designer, process properties, roles, SLA, states, milestones, skins | `process-design-` |
| A process activity or node type | `activities-` (start with `activities-overview-and-basic`) |
| Variables, data models, expression and rule syntax, functions and predicates | `variables-and-expressions-` |
| Business rules, decision tables, decision trees | `business-rules` |
| Cases and case fragments | `cases` |
| Test plans, test suites, debugging a process | `process-testing-and-debugging` |
| Creating forms, form types, form properties, templates, navigation, themes | `form-building-` |
| A form control | `form-controls-` |
| A form action or event | `form-actions-and-events-` |
| JavaScript, CSS or .NET on forms | `form-code` |
| Extraction groups, classification groups, fields, folders, variants | `capture-groups-and-fields-` |
| Conversion, PDF, scan, separation and bar code profiles; supported formats | `capture-profiles-` |
| What an operator sees in Scan, Validation, Verification, Document review | `capture-client-` |
| DocAI Studio | `docai-studio-` |
| TotalAgility Studio: Workflow, RPA and AI Agent apps | `studio-workflow-rpa-agent-` |
| Transformation Designer projects, recognition, classification, separation | `td-projects-and-classification-` |
| Locators | `td-locators-` |
| Field validation and formatting in Transformation Designer | `td-validation-and-formatting` |
| Online learning, training, benchmarks | `td-online-learning-and-benchmarks` |
| Transformation Designer scripts | `td-scripting-` |
| Web service references, RESTful services, .NET assemblies | `web-services-and-dotnet` |
| Import sources, import connections, Message Connector | `import-sources-`, `other-connectors-message-connector` |
| Generative AI providers, AI Knowledge Base, benchmarking | `generative-ai-and-knowledge-base` |
| MCP servers, OAuth servers, TotalAgility OAuth clients | `mcp-and-oauth` |
| SharePoint, Dynamics CRM, Exchange, CMIS, SignDoc, other connectors and tools | `other-connectors-`, `activities-cmis-and-opentext`, `activities-tungsten-and-microsoft` |
| Calling the SDK: logon, URL shapes, JSON bodies, enumerations | `api-calling` |
| A method's exact name and parameters | `api-index-<service>`; a model class: `api-models-` |
| What the API can create or change at design time | `api-design-time-routes` |
| Packages, import, export, deployment servers and schedules | `packages-and-deployment-` |
| GitHub integration and the GitHub file manager | `github-integration` |
| System settings, system data, licensing settings | `system-settings-` |
| Logon, federated security, resources, access | `security-and-access-` |
| Jobs, work queues, queries, monitoring, administration in Workspace | `workspace-and-jobs-` |
| Reporting tables and views | `reporting-data-` |
| Services, logging, Integration Server, Transformation Server, tenant management | `platform-services-` |
| The vendor's own design rules | `best-practices-rules-` |
| A worked example close to the task | `worked-examples-` |
| The official page for anything else | `doc-index-` |

If Python is available, `python scripts/tta_find.py <term>` (from this skill's folder)
prints every reference line that contains the term, with its file and topic heading. The
command may be `python3` or `py` on some machines.

## Working methods

Use the matching template from `assets/` for the output.

### Create a process (workflow) on a tenant: use the API, not the browser
When the user asks to create, import or export a process on a tenant, use `scripts/ta.py`
in this skill folder. Do not open or click through Studio in a browser, and do not write
your own HTTP calls: the script already holds the request shapes that worked.

1. Write an outline file (JSON). Start from `assets/xpdl-outline-example.json` (small) or
   `assets/skill-factory-outline-example.json` (approvals, decisions, automatic placeholder
   steps). Keep activity names at 40 characters or fewer. Use made-up data.
2. `python scripts/ta.py new --outline <file>.json` writes the XPDL file. Nothing is sent.
3. `python scripts/ta.py check`. If there is no valid session, ask the user to run
   `python scripts/ta.py login <UserId> --base https://<tenant>` in their own terminal and
   type the password there. Never handle the password yourself.
4. `python scripts/ta.py import <file>.xpdl` prints the request. Show the user the process
   names and the category, and ask for a go-ahead.
5. Only after the user says to send it: add `--send`. Report every "Created" line and the
   "Category confirmed" or "Category NOT confirmed" line exactly as printed.
6. `python scripts/ta.py export "<process name>"` reads it back as proof.
   For an existing destination category, also verify membership by its pre-import ID with
   `GetProcessesSummary` filtered by `Category.Id`, and check for duplicate category IDs.
   A category-name match alone is insufficient: another cloud tenant created a duplicate
   same-name category (product version unconfirmed; see `api-design-time-routes` Learnings).

Limits to state up front: the import gives plain manual steps, automatic placeholder steps,
exclusive gateways, roles and variables. Activity settings, forms, a parallel gateway together
with a sub-process call (refused once on a 2026.3 tenant) and everything else are done by a
person in Studio. `python scripts/ta.py --help` and `python scripts/ta.py new --help` list
every command and the outline format.

### Design a process
1. Confirm version, deployment type and licence tier (ground rule 3).
2. Fill `assets/process-design-sheet.md`: trigger, roles, variables with types, activities,
   decisions, sub-processes, exception path.
3. For each activity open its topic in `activities-*`; check it is supported on the user's
   deployment type in `cloud-and-deployment-limits-*`.
4. Decide synchronous or asynchronous and read the rules for each in
   `best-practices-rules-processes-forms-rules` and `process-design-process-properties`.
5. Design exception handling on purpose: by default a job that errors is only suspended.
6. Write the build steps for Studio with exact paths, or an XPDL skeleton when the user wants
   a starting map (manual steps, roles and variables only).
7. Add test plan cases from `assets/test-plan-checklist.md`.

### Build a form
1. Pick the form type and how it is generated (`form-building-form-types`).
2. Choose controls from `form-controls-*`; check touch and phone support there.
3. Put server-side actions next to each other in an event; a client-side action between
   them costs an extra round trip (`form-actions-and-events-events`).
4. For JavaScript use only the functions in `form-code`; start from
   `assets/form-javascript-skeleton.js`.

### Set up capture and extraction
1. Decide where it is built: DocAI Studio, Advanced Studio groups, or Transformation
   Designer. Editing a DocAI solution in Advanced Studio or Transformation Designer is
   one-way (`docai-studio-solutions`).
2. Classification and extraction: `capture-groups-and-fields-*`, `td-locators-*`.
3. Validation: field rules in `td-validation-and-formatting` or
   `docai-studio-formatting-and-validation`. Document and folder rules run only in the
   Document review activity.
4. Check supported file formats in `capture-profiles-formats`.

### Add an integration or custom code
1. Find the integration in `web-services-and-dotnet`, `mcp-and-oauth`, `import-sources-*` or
   `other-connectors-*`.
2. For C# or .NET on a cloud tenant read the custom-code section of
   `cloud-and-deployment-limits-*` first. Start from `assets/csharp-activity-skeleton.cs`.
3. For an SDK call: find the method in `api-index-<service>`, the calling pattern in
   `api-calling`, and never invent a parameter.

### Move a solution between environments
1. Use `assets/deployment-checklist.md`.
2. Read `packages-and-deployment-packages` and `-import-export` for what travels and what
   the import options do; `-schedules-and-servers` for the built-in pipeline.
3. Warn about the import traps listed below.

### Debug a job that is stuck or wrong
1. Where to look at run time: `workspace-and-jobs-jobs` and `-monitoring`.
2. Process debugger and its limits: `process-testing-and-debugging`.
3. Logging and services: `platform-services-logging`.

### Review a design
Use `assets/design-review-checklist.md` and cite the rule's chapter from
`best-practices-rules-*`.

## Traps the documentation states

Each line is from the checked notes; open the named file before you repeat it.

- A job that errors is only suspended and nobody is told, unless exception handling is
  designed (`best-practices-rules-solution-building`).
- With XOR branching rules and several true paths, the path whose activity name comes first
  alphabetically runs (`process-design-designer`).
- A subjob or embedded process always runs its latest version, even under live parent jobs
  (`best-practices-rules-processes-forms-rules`).
- A Generative AI model name is not checked at design time; it fails at run time. The
  target server needs a provider with the same name and ID (`activities-generative-ai-and-mcp`).
- Document and folder validation rules run only in the Document review activity
  (`capture-groups-and-fields-document-types`, `capture-groups-and-fields-folders-and-variants`).
- Clearing the whitelist's Allow all breaks every unlisted URL and connection string
  (`system-settings-system-card-and-user-behavior-2`).
- Delete from knowledge base with the identifier left at None deletes every document in the
  index (`activities-knowledge-base-and-custom-service`).
- Changing a milestone's date variable does not reschedule the milestone; an API call is
  needed (`process-design-states-milestones-events`).
- Deleting a version of a process also deletes all earlier versions (`process-design-designer`).
- Secure global variables must only be updated by server-side form actions
  (`form-building-templates-navigation-themes`).
- Session validation on forms is off by default (`form-building-form-properties`).
- Package import: for a listed set of item types, an item with the same name but a
  different ID blocks the whole import; OAuth client IDs and secrets are entered again at
  import; importing resets maintenance access to Everyone with Full control on several item
  types (`packages-and-deployment-import-export`).
- On Azure and on-premise multi-tenant, custom assemblies run in a sandbox and may not call
  the SDK from inside the assembly; the .NET activity or form action calls the SDK directly
  (`cloud-and-deployment-limits-*`, `api-calling`).

## Helper scripts

Run from this skill's folder. All need only Python 3; `--help` on each explains the rest.

| Script | Use |
|---|---|
| `scripts/tta_find.py <term>` | Search the references |
| `scripts/ta.py` | Command line for the JSON SDK services: `login`, `check`, `list`, `new`, `import`, `export`, `call`, `package`, `process`, `test`, `job`, `logout`. The tenant address comes from `--base` or `TA_BASE`. Changing commands print only, unless `--send`. Its help lists which commands have run on a tenant and which are unverified |
| `scripts/package_inspect.py <zip>` | List what is inside an exported package or item |
| `scripts/build_local_docs.py` | Build a local text copy of the public documentation and the full API reference, for the user's own reading |

If scripts cannot run in this environment, everything above still works by opening the
reference files directly.

## Answering

Write the answer in this shape:

1. **The answer first.** One or two sentences that settle the question: what to do, or
   yes or no with the reason. If a restriction decides it ("not supported on Azure",
   "new in 2026.4"), say that here.
2. **The steps or the code.** Numbered steps with the exact path and setting names in each,
   or the code with the documented names. Only what the user needs to act.
3. **Limits that apply.** The version and deployment type the answer assumes, and any
   restriction or documentation conflict that touches it.
4. **Sources.** The official links from the `Sources:` lines of the topics you used.

State a documented fact as a fact. Write "Not stated in the TotalAgility 2026.4
documentation" only where the references themselves say something is not stated, or where
you looked and found nothing; write "not verified on a tenant" only for things the
references label that way. If two official pages disagree, give both and say so.

The user reads the answer, not this skill:

- Do not mention "the notes", "the references", a tenant profile or any file name of this
  skill. Cite the official page links instead.
- `scripts/ta.py` is "the helper script that comes with this skill", not a TotalAgility
  feature. Use it whenever the user asks to create, import, export or list something on a
  tenant; leave it out of answers that are only about how the product works.
- If the user gave the version or deployment type, use it and do not restate it as an
  assumption. If they did not, add one closing line that says what you assumed.
- If the task has a reason why the user's current or planned setup will not work, say that
  reason in a sentence of its own.
- If code needs a member, method or event name you cannot find in the references, do not
  write a guess: say which name has to be looked up and where.
- Keep it short: the answer, the steps or code, the limits, the sources. Leave out background
  the user did not ask for.
