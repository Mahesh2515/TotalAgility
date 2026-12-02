# Documentation contradictions and gaps: advanced studio processes

Tungsten TotalAgility 2026.4. The "Gaps and oddities" notes of the audit lanes, word for word: places where the official pages disagree, are silent or look odd.

## Advanced Studio: basics, resources, queries, monitoring, testing, references

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- `RoundDown(number)`: the example says 13.5 rounds to 14, which contradicts "round down". `Round` examples are inconsistent at a trailing 5: (13.25,1) gives 13.2 and (13.225,2) gives 13.22 (down), but (13.335,2) gives 13.34 (up); behaviour at .5 is unclear.
- Rule editor logical operators list "AND, OR, &&, and /"; the "/" is likely a lost "||".
- Date functions page refers to an "Input type for the interval" column that is not in the table.
- Formatting functions: `MaskCreditCard(text)` example output "3456" (masking characters probably lost); `NormalizeWhitespace(text)` and `Center(text, length, char)` examples lost their spaces.
- Text predicates: `IsNullOrWhiteSpace(value)` example says "hello" is true (contradicts description); `IsTrimmed(value)` says "hello\n" is true; `IsEmpty(value)` says null is true despite "non-string returns false"; `Contains(substring, value)` signature order disagrees with its examples and with the text function `Contains(string, string)`. Typos "is fa", "is tue".
- Date predicates: `IsBetween` example ("2024-04-01" in March range) marked true; `IsWithinLastDays`/`IsWithinNextDays` (8 days, 7) marked true; `IsOlderThanDays` (5 days ago, 7) marked true; `IsNewerThanDays` second example has no result. Examples are unreliable.
- `IsCreditCardNumber(value)` checks only length (13-19 digits); no Luhn check stated.
- `IsValidAccountNumber(value)`: description says 8 to 17 digits, but the example "1234_5678_9012" (contains underscores) is marked true.
- `IsNotOneOf(value, options)`: example `IsNotOneOf(5, "[2, 5, 6]")` is marked true although 5 is in the list, contradicting the description.
- Username limit conflict: individual resource page says max 56 characters, name conventions page says 256.
- Work queue query filter fields page says SLA (Activity), Activity name and Process are selected by default and then says none are selected by default.
- Work queue query Retrieval limit default is not stated (job and system queries say 100).
- Job query **Type** options include "Equals", which looks like a doc error.
- Business alerts/targets define **Sum** as "Count of the event".
- KFXConverter PDF output table shows the PDF/A column only on its first row (merged cell lost), so per-input PDF/A support cannot be read.
- Normalization page footnote numbers do not match their notes (PST cites note 5, which is about folder import; note 4 is PST). Page title "Supported formats for document normalization" sits on a file named for document conversion.
- Bar code id 13 is missing from the list.
- No page in this lane covers creating test plans or test cases; only test suites. No API or scheduled execution of test suites is described.
- Translation page mentions export/import of languages and the Language selector control but those procedures are outside this lane.
- No page addressed an AI or contained instructions to the reader.

## Advanced Studio: Workflow part 1/4

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- Not stated in these pages: End node event types table, Configure Mark finished activity steps, OCR / Online learning copy / Save to Local Drive/Share activities, process properties tabs, variable types, business rules, MCP server connection setup, and the "Configure email server (SMTP)" page: all referenced but outside this lane.
- Activity trigger example (c_actproptrigger) has inconsistent dates (due date 2012, pending 2006, "27.00.2006").
- Image processing precondition printed as [SCANNED[ >0 (bracket typo).
- Scan runtime table: "target folder without instance ID + folder variable mapped" both fails (row 3) and creates a subfolder (row 6); contradictory.
- Expression activity variable table lost its supported/not supported headings, so which types are unsupported is unclear.
- Email activity: default SMTP port is given as 30 (unusual; reproduced as printed).
- Web service error-handling WSDL snippet contains typos (`min0ccurs`, `type="xs"string"`); do not copy it verbatim.
- .NET mapping page says "You can only provide static values for an input variable" while the procedure says dynamic or static; ambiguous.
- Insert multiple records table: "do not select Perform multiple inserts + multiple rows selected" gives two different outcomes (last row only vs one row).
- Generative AI Dynamic JSON: full schema and `RuleType` values are not documented here.
- Create new job: says output parameters cannot be passed back to the main map, yet lists output variables when a synchronous process is selected.
- Generative AI activity pages (a process activity) mention form controls, form variables and global variables for inputs, seed and outputs, apparently copied from the form-action version.
- No text addressed to an AI agent was found in these pages.

## Advanced Studio: Workflow part 2/4

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- RPA activity page: "You cannot delete the first node added an RPA node." is garbled; meaning unclear.
- Microsoft group page says Exchange server get attachments is not supported in on-premise multi-tenant and Azure, but the Exchange activity page describes Folder-only targets "for on-premise multi-tenant and Azure environments". Contradiction.
- C# activity sample code is syntactically broken (braces as casts `{string}`, `FirstName((Process variable)`, `sp.OutputVariables"[fullname]"`, `firstName` vs `firstname`). Use only as a shape reference. The quoting rule for variables (["Firstname"]) is stated, but the exact key format expected by `sp.InputVariables` (display name vs ID) is not stated precisely.
- Script activity (generic) does not state which scripting language it uses.
- CMIS update document: result **Updated document ID** is described as the identifier "of the folder".
- Hyperlink merge field example shows `MERFEFORMAT` (probably MERGEFORMAT).
- Knowledge discovery agent: "re-ranker score is between 0-4, and the score is unbounded" is self-contradictory. Static config refers to "form variable or form control" for seed and case identifier in a process activity, and says MCP tools become available "in the Generative AI activity" (copy from another page). Enum values for dynamic JSON (`QueryType`, `FilterOperator`, `RuleType`) are not stated.
- Attachment page step 2 says "annotation" instead of attachment.
- SharePoint add item: c_activityshpadditem.md says declare-as-record is local-site only, while t_activityshpadditem.md describes declaring records on SharePoint Online (Record Center or retention label). Contradiction.
- VB.NET activity: concept page quotes variables as "[Firstname]", configuration page as ["Firstname"].
- End node event types are described as visual-only, but also as ending a path versus the whole process.
- Copilot names `gpt-4-vision-preview` as the image-capable model; this may be outdated for 2026.4.
- Resource info activity: the list of retrievable resource attributes is not given.
- Sleep activity: max 59 minutes, but longer waits are not covered here (Not stated in the docs which alternative to use beyond process events).
- OCR: c_activityocr.md says OCR runs even if the PDF has text; t_activityocr.md says pages with a text layer are skipped unless Force OCR is selected.
- Bracketed script/rule syntax (for example ["Firstname"], ["S1 (Process variable)"], "[Firstname]", [StartMethodAttribute()], [nullstr] = null) is copied verbatim from the pages but left unformatted because the checker strips square brackets from source text and cannot match it.
- No page in this lane addressed an AI or contained instructions to the reader.

## Advanced Studio: Workflow part 3/4

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- SLA example: job starts 12:00:00 AM with a 2-hour duration but expected finish is stated as 2:00:00 PM (c_bppropsla.md).
- Budget location: t_bppropalerttriggers.md says Process Properties > General > Budget; c_bpproptimencost.md and t_bppropprocesstrigger.md put **Budget** on the Time and cost tab.
- Device scan/VRS profile: c_bppropcapture.md says both that the default profile settings apply and that image processing is skipped when no Device scan/VRS profile is set.
- Retention: c_bppropreporting.md offers per-process Retain fields yet says retention policy can be configured only at the system level.
- Associations: c_associations.md says saved or released maps; t_bppropassociation.md says released only.
- Business rule test command is **Test** on the modeling bar page but **Execute test** on the task page.
- t_casefragment.md repeats the Copilot chat steps twice; t_brdecisiontable.md step 3 ("Add activities, decisions, and end nodes") looks copied from flow rules.
- Copilot image support names a single model, "gpt-4-vision-preview"; whether newer models work is not stated.
- Not stated in the docs: which predictive-model operators exist besides Equals and Range; full list of exception codes beyond those tabled (EXP0001 is only mentioned); how to create or generate custom services (pages referenced but not in this lane).
- No Git, GitHub, XPDL or package features appear in these pages. Only import/export notes: process export includes category, owner, .NET assemblies, predictive model and optionally test plans (ZIP); skins export as separate XML files.
- Duration trigger parameters: the table in c_bptriggerinitparam.md lists the same five parameters as the activity trigger, but its purpose text mentions only job ID and estimated finish time; verify before relying on that row.
- AD variable naming: AD_SECURITY_LEVEL in the server variable table vs AD_SECURITYLEVEL in the AD Sync .NET mapping list; the body text misspells AD_DEACIVATE_USER.
- No text addressed to an AI was found in the pages.

## Advanced Studio: Workflow part 4/4

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- Roles: c_roles.md and c_roletypes.md say groups and other roles cannot be role members; t_rolenew.md says individuals or groups can be members. Not resolved in the docs.
- Notes: c_notes.md says process notes can only be added in Workspace; t_notes.md gives an Add procedure in Advanced Studio.
- Long minimum: t_variableprocessnew.md says -2147483647, t_varlongshortbyte.md says -2147483648.
- System variable name: c_vartypes.md and t_varsystem.md text mention `SPP_RES_JOB_Creator`, but the system variable table lists `AWF_RES_JOB_CREATOR` (no SPP_RES_JOB_Creator row).
- Unique() examples in t_docsetfunction.md are hard to reconcile with the values given (100,200,200,200,500 called "unique").
- Copilot custom service page names "gpt-4-vision-preview" as the only image-capable model; the welcome text and outputs talk about a "process", and Accept process opens it in the Process designer. Provider configuration is not stated in these pages.
- Custom service properties: **On release** (delay release pending approval via a custom service) gives no configuration detail.
- Process event preconditions (how to set "Awaiting Events") are referenced but not described in these pages.
- Data object field mappings: behaviour when a mapped variable is also output/initialization is stated only as "not updated"; direction of sync otherwise not stated.
- No business rules, cases, skins pages are in this lane despite the prompt's list; skins appear only as limits (Clear on archive and data objects cannot be overridden in skins; `SKIN_ID`).
- No page contained text addressed to an AI.

## Advanced Studio: System data, Benchmarking, Glossary part 1/2

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- Work types: concept page says up to 30 additional fields; create page says up to 70 fields.
- Regular expressions: the section sign code is written with a doubled x (xxA7), probably a typo.
- Benchmark execute and re-run steps use **Benchmarking** > **Tests** while other pages use **KB Tests** / **AI Tests**; the KB maintain page links to "K Prompts".
- AI prompt auto-populate text mentions expected references and "retrieved documents" although AI prompts have no knowledge base (copied from KB page).
- Data model GenAI page offers "generate a process or start over" options in a data model chat (likely copy text).
- Glossary: **Thread pool** is defined as a shared computer or processor, which does not describe a thread pool. **System data** lists only 8 submenus (omits tags, data models, error codes, certificates). The term "Knowlegde discovery agent activity" is misspelled in the source. "Business rule - Decision tree" starts with "Aa".
- Cloud file import source: several field texts refer to emails and a mail server (copied from email source pages).
- `SPP_SYSTEM_SESSION_ID` and `LIMITED_USER_SESSION_ID` have type "System" in the table, which is not one of the listed server variable types.
- Benchmark result filter **Score <3** is described as 3 or below.
- JSON example page types the "Personal" object as String in its table.
- Not stated in the docs: how many items a lookup may hold; size limits for document templates or certificates; how benchmark scores are computed beyond "AI evaluation".
- No text in these pages addressed an AI agent.

## Advanced Studio: System data, Benchmarking, Glossary part 2/2

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- Device **Scan/VRS profile** text contradicts itself: default profile settings apply when none is associated, yet image processing is skipped when none is specified.
- The capture page does not state the menu path to the process properties panel; Not stated in the docs.
- The inputs/outputs page names the tab both "Inputs/outputs" and "Input/Output".

## Found while testing the skill (not from the audit's lane notes)

Source set: 2026.4/AdvancedStudio help and the Case Management tutorial; see `cases.md` and `worked-examples-case-management.md` in this folder for the page links.

- Order of the completion process's initialization parameters: the Advanced Studio help says to create a Case Ref and then JobID, in that order; the Case Management tutorial sets the **Initialization order** with JobID above CaseRef. The two official sources disagree; check on the tenant which order the case passes them in.
