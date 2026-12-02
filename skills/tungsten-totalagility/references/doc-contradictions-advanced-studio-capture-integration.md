# Documentation contradictions and gaps: advanced studio capture integration

Tungsten TotalAgility 2026.4. The "Gaps and oddities" notes of the audit lanes, word for word: places where the official pages disagree, are silent or look odd.

## Advanced Studio: Capture part 1/2

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- Inline rule conditions and inline formatting expressions: the expression syntax, operator set and built-in function list are Not stated in the docs on these pages (only "toolbar provides operators", "right-click to insert fields or functions").
- Regular expression dialect for the Regular expression validation method is Not stated in the docs.
- Date validation method example "YYYYMMMDDD" looks malformed.
- Document type Validation and folder Validation rules run only in the Document review activity, not in Validation: easy to miss.
- Business rule validation page says child documents/folders do not inherit validation rules, while the add-document-type page says inline and multi-field rules are inherited: inheritance appears to differ by rule kind; not reconciled in the docs.
- System field group: No of pages on a document is described as "pages in the runtime folder"; Separation proceeded and Validate all performed are marked "Unused, can be removed".
- Table field page says Mask field values is to "display the field on the form at design time and runtime", contradicting its analytics-masking description.
- Date formatter test example: delimiter "_" yields "11-06-2015" (inconsistent); same example reused on the Business rule formatter page.
- Field zoom settings: concept mentions zooming to an area percentage (top 20% etc.), but the procedure shows no area setting; the without-coordinates group lists Zoom level default 1 and then 100.
- Field formatters page names `DefaultDateFormatter` / `DefaultAmountFormatter`, while the UI list shows "Default Amount Formatter" / "Default Date Formatter".
- EXCEL2PDF Print area description starts with "The bottom margin of the page" (copy error). HTML engine margins reference `EMLConversionEngine` = 2 without explanation.
- Sample XSLT: one `th` style uses `{styleLightSkyBlueColor}` without `$`.
- Scan/VRS timeout: range says minimum 0 minutes/0 seconds but also "minimum timeout value can be set to 30 seconds".
- How these items connect to DocAI Studio: Not stated in the docs (no page in this lane mentions DocAI Studio).
- No page in this lane addresses an AI or instructs the reader; nothing to flag.

## Advanced Studio: Capture part 2/2

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- eVRS rotation: the DO_90_DEGREE_ROTATION description says n=1/2/3 rotate counterclockwise, while the DO_ROTATE_90/180/270 rows say clockwise for the same values.
- eVRS keyword table names `_LoadInlineSetting_`, but examples and the Scan/VRS profile page use `_LoadSetting_`; both appear; which is canonical is Not stated in the docs.
- `_DoHoleFill` is listed without the trailing underscore used by other keywords (examples use `_DoHoleFill_`).
- Property name "CBinarize. Cleanup_Slider_Pos.Int" is printed with a space; Color.BackgroundBleach.Choice is said to have a preserved leading blank.
- MFP scan handling page says "three common ways" but describes two.
- Separation patch code: text says separator sheet deleted by default, checkbox default is Clear (retained).
- Page deletion result table mislabels the specific-type rows as "Delete page with specified bar code value".
- The Data Matrix restriction when detecting Aztec/Codabar/Code 128 is stated without reason.
- The separation profile Advanced JSON keys other than `dataMatrixPermissive` and `code39Permissive` are Not stated in the docs.
- eVRS colour-to-gray weights: text says BLUE, RED, GREEN = 4, 7, 5 but the formula uses 7*GREEN and 5*RED.
- Region clip: token order is x-offset, width, y-offset, height (15 350 25 780), but the equivalent parameters assign Top = 15 and Left = 25, i.e. swapped axes.
- eVRS example comment says "DEFAULT 0" for `CBinarize.Do_Adv_Clarity.Bool`, while the property table gives default 1.
- How these items connect to DocAI Studio: Not stated in the docs (no page in this lane mentions it).
- No page addresses an AI or gives instructions to the reader.

## Advanced Studio: Integration part 1/3

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- The Integration overview links to Linked servers, OpenText Content Manager, CMIS, Azure Storage, Recognition providers, SharePoint, Dynamics CRM, Exchange, ControlSuite, OAuth servers, TotalAgility Rest API, SDK JSON payload, OAuth clients and MCP servers; none are in this lane (parts 2 and 3).
- Generative AI concept page says TotalAgility supports "OpenAI and Azure OpenAI", but the provider Type list names the first option OpenAI Compatible (any OpenAI-API-compatible endpoint). The Copilot-for-extraction note recommends "a tested Azure OpenAI Compatible model", a name that is not a provider type.
- Generative AI: "supported API key version is 2024-10-21" is stated for OpenAI Compatible keys; the meaning of an API key "version" for a non-Azure endpoint is not explained.
- Generative AI: which header name is used by default for API key auth is not stated.
- Store .NET assembly page still requires merging dependent assemblies with ILRepack, while the Add page now allows a ZIP with dependent assemblies; the docs do not say whether merging is still needed with a ZIP. The concrete limits for Package Zip Max Size (MB) and Package Max Files are not stated (Configuration Utility guide).
- Custom service group web references list RESTful as mapping "four HTTP methods: GET, PUT, POST, and DELETE" while the main RESTful page lists five (incl. PATCH); group references also lack RESTful Open API and OAuth/certificate options.
- POP3 is documented with Max concurrent polls "only for direct mode", but POP3 is not available in Direct mode.
- MS Graph and EWS Mode help text refers to "IMAP servers" (copy-paste from IMAP).
- FoIP codec Max packet interval default is given as "20 mins"; the unit is questionable for a packet interval and the docs give no other unit.
- IMAP secure port 585 for "IMAP4-SSL" is as stated in the docs.
- Import settings metadata table spells several internal names inconsistently (ImportSourceReceipients, MessageAttchmentList, MessageReceptionTimeRecieved) in the Message MetaData Xml list; use the exact names when parsing.
- Archive subfolder field list names "OK" for all three outcomes although the examples use {PARTIAL} and {REJECTED}.
- Import failure list repeats one scenario twice (normalization + concatenate + password-protected attachment).
- Concurrency limits for the Tungsten AI provider and the token limit of the OpenAI Standard model are not stated.
- No page in this lane contained text addressed to an AI.

## Advanced Studio: Integration part 2/3

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- SMTP page intro calls SMTP "(EWS)"; cloud and FILE pages say poll cycle checks the "mail server" and that cloud sources import "emails": copy-paste template wording.
- AWS S3 sample IAM policy is invalid JSON as printed (unquoted DynamoDB ARN) and hard-codes `testbucket` with spaces in Statement2 instead of `<BUCKET>`.
- Credential storage on the S3 page says Local needs Access key + Secret access key, External needs Access key ID + Secret access key; the secret-name fields for External are not named, unlike other sources.
- The Max concurrent polls note says it is available on Azure only with Override Maximum Ingest Threads, while the FILE source is entirely unavailable on Azure.
- Google Cloud Storage page lists no File mask, Max concurrent polls or Credential storage rows; unclear whether these are absent or just undocumented.
- External fax server: the unit of the Multiple instance delay "(Default: 60)" is not stated.
- Handle import events example: map name mismatch between Step 1 and Step 2; Terminate Job .Net activity repeats steps 11 to 16 (which select `UpdateJobVariables`) and no terminating method is named; Variable Type 8 unexplained; the 30-minute default and the configured timer both appear but the relation is only implied.
- Audit log page says **Resource Name** is the user who performed the activity, which is an odd label for that meaning.
- The Kofax XML page title is "Tungsten XML format" though the file name says kofaxxmlformat; Batch Totals mapping to process variables is not explained further.
- No page in the corpus text addressed an AI or contained instructions to the reader.

## Advanced Studio: Integration part 3/3

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- REST API page is only a pointer to Swagger: no base URL, endpoint list, session ID handling or JSON envelope is given in these pages.
- TotalAgility OAuth clients: token endpoint URL, grant type used for token request, and request body format are not stated; header is described only as "authorization header".
- TotalAgility MCP server is stated as not available for third-party applications; nothing in these pages documents an externally reachable MCP endpoint for AI agents.
- MCP user consent page has no UI paths or setting names.
- MCP maintain page says both that a connection can be deleted and "You cannot delete the MCP server connection".
- OpenText Content Manager, Dynamics CRM and Exchange are on-premise only, yet their event pages say events can be configured on the Integration Server with actions executed on Azure.
- Copy errors: recognition provider edit dialog named **Edit CRM system configuration**; SharePoint action pages tell you to save the **Edit Exchange site configuration** dialog; Exchange outcomes describe "a folder is created"; the OAuth authorization code page's Redirect URI row says "preset Tungsten TotalAgility Administrator's Guide URI".
- CMIS: descriptions of Object service and Navigational service appear swapped (Object = navigating hierarchy, Navigational = operations on an individual object).
- Dynamics CRM overview mentions a CRM version choice (Pre 2011 / Post 2011) that does not appear in the link procedure.
- Direct-mode text references `MaximumIngestImportThreads`, which is not defined anywhere else on the page.
- No text addressed to an AI agent was found in the pages.

## Advanced Studio: Packages, Import, Export, System part 1/2

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- No API or command-line route for automated export/import is documented in these pages; both the import and export package pages only refer to "Automated export and import of packages" in the Best Practices Guide. Solution rollback page mentions "auto-import and deployment APIs" without naming them.
- Deployment server credentials: which account types or logon methods (federated, cloud) the target accepts is not stated.
- Import page says only ZIP and XPDL are supported, yet process export says skins are separate XML files re-imported by selecting XML files. Unclear whether XML is importable directly.
- XPDL mapping: "Valid To" row reads "Need to populate DB with this field"; Lanes Name row ends mid-sentence ("If the name is blank, TotalAgility.").
- Password format example 2 claims `pASS1234` is valid although the regex requires a special character.
- Overwrite defaults conflict: process import says work types, role members, checklist templates, entities, lookups and profiles are overwritten by default, while package import says non-versioned overwrite defaults to No.
- Archive finished jobs page says the "Archive finished jobs" setting is selected by default and a system task archives jobs, while Database settings says manual archiving needs Archive mode Manual; the relationship between the two is unclear.
- Allow solution rollback default value is not stated.
- Same-version package import conflict: t_importpackage.md says a whole package imports only if its version is greater than the target's; t_additionalinfoimport.md says the same package with the same version imports without error or warning and differing artifacts are imported.
- Retention: Benchmark test runs row says available only in on-premise and Azure; minimum not stated. Version-based retention page says the extraction group is "not removed even if there are documents that reference it", wording that reads inverted.
- Deploy package page in "Work with packages" names the check box **Execute test cases**, other pages name it **Execute test plans**.
- MCP tool approvals: what the TotalAgility MCP server exposes is not described here.
- No text addressing an AI agent was found in these pages.

## Advanced Studio: Packages, Import, Export, System part 2/2

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- No pages in this lane cover packages, import/export, deployment servers or deployment schedules beyond the note that the **Scheduling** system task runs both job and deployment schedules; these are in part 1 of the lane.
- GitHub: the docs do not state which item types can be checked in (beyond packages, processes, forms and the variants note), the file format stored in GitHub, branching/merge or pull-request behaviour (the GitHub App asks for Pull requests permission but no page explains what TotalAgility does with it), or conflict handling.
- Federated security, User claims mappings: one line says the mappings determine how an existing user is found, another says they apply if the user does not exist in TotalAgility.
- Recovery mode: the recovery session ID is said to live in **System Settings** > **User sessions**, but no page in this lane documents a User sessions setting.
- Access control list page says the lowest group permission wins, yet direct user privileges override group privileges; and a group deny always denies. How an explicit user grant interacts with a group deny is not stated.
- Devices page path (System > System settings > Capture > Devices) disagrees with the Additional settings Capture card that lists Devices.
- Scan forms page lists both "Set Tungsten VRS Elite profile from scan profile name" and "Set Kofax VRS elite profile from scan profile name" with the same description; likely a rename leftover.
- Security prompt example says the final request sent is the system prompt, which reads as if the user prompt is dropped; actual merge behaviour not stated.
- Chunking table for Microsoft Word overlap has a garbled default ("D for Sectionis 20%").
- General settings: defaults are not stated for several checkboxes (Use business calendar, Allow duplicate email addresses, Enable multilingual processes, Restrict job access, Reject documents on exceptions).
- System tasks table entry for OAuth Server Token Refresh says it checks "after every minute"; no default interval for most tasks is given.
- License decrementation: "if you use 102 tokens, only one unit is deducted" implies partial blocks are rounded down; not otherwise stated.
- No text addressed to an AI was found in these pages.
