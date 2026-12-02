# System settings: System data

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- System data overview
- Server variables
- Predefined server variables
- Regular expressions
- Lookups
- Document templates
- Certificates
- Currency codes
- Error codes
- Checklist templates and checklist items
- Work types
- Tags
- Ch. 7 System data: Server variables and Predefined server variables
- Ch. 7 System data: Regular expressions
- Ch. 7 System data: Lookups, Document templates, Certificates, Currency codes, Error codes
- Ch. 7 System data: Checklist templates and Checklist items
- Ch. 7 System data: Work types
- Ch. 7 System data: Tags

## System data overview
Reusable server-level items shared by processes and forms: server variables, regular expressions, lookups, document templates, currency codes, error codes, checklist templates and items, work types, tags, data models (plus certificates, see below).
**Where:** main menu **System data**
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_data.html

## Server variables
Global variables with exactly one value at a time, usable by any business process, case or case fragment. Use them for values that change in one place (template locations, connection strings) instead of per-process variables; values can be secured.
**Where:** **System data** > **Server variables**
Create (**New**, dialog **New server variable**):
| Setting | Notes |
|---|---|
| **Category** | Default: the user's working category |
| **Name** | Unique, max 50 characters, no spaces (e.g. COMPANY_NAME); becomes the ID by default |
| **ID** | Unique, can be changed |
| **Type** | Default **String**. Options: Bool, Byte, Currency, Date, Decimal, Double, Dynamic complex, Float, JSON expression, Long, Nullable date, Nullable string, Short, String, XML, XML expression |
| **Value** | Leave empty to supply a dynamic value at runtime |
| **Secure** | Only for String / Nullable string; stores an encrypted value (decryptable inside TotalAgility) |
Maintenance: modify (filter by **Category** or **Search**, opens **Edit server variable**), **Delete** from context menu, **Associations** from context menu opens **Variable associations** with **Process** and **Activity** tabs listing where it is used.
**Gotchas:**
- Secure value is visible while creating/editing, hidden after reload; clearing **Secure** clears the value on confirmation.
- Encrypted variables are decrypted at runtime when used in an automatic activity. Do not use a secure server variable as input or output of a manual activity.
- Design-time quirk: in Email, C#, VBNET and Decision nodes, plain text matching a variable name is replaced by the variable (variable ID + text VOID becomes VO[ID]); runtime values are correct.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_variableserver.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_varservernew.html

## Predefined server variables
**Where:** **System data** > **Server variables**, **Category** = **System Category**
| Name | Type | Purpose / default |
|---|---|---|
| `AD_CHASE_REFERRAL` | Bool | Import group members that live elsewhere in AD (cross-domain). Default False. Needs Chase Referral enabled in AD too |
| `AD_DEACTIVATE_USER` | Bool | When AD sync cannot delete a user (logged in, on live activity): False (default) logs an error and routes to a review activity; True deactivates the user, no error |
| `AD_EMAIL_ADMINISTRATOR` | String | Address notified of critical errors |
| `AD_EMAIL_CONTENT_CRITICAL` / `AD_EMAIL_CONTENT_ERRORS` | String | Email body for critical / soft errors |
| `AD_EMAIL_SUBJECT_CRITICAL` / `AD_EMAIL_SUBJECT_ERRORS` | String | Email subject for critical / soft errors |
| `AD_LAST_USNCHANGED` | String | Last AD change number synced; set to 0 and run a new job on the SYSTEM Active Directory Synchronization map for a full sync |
| `AD_PASSWORD` | String | Password of the AD connection account |
| `AD_PORT` | Long | LDAP/LDAPS port; defaults 389 / 636 if not set |
| `AD_SECURITY_LEVEL` | Short | Security level required to complete the activity; 10 (default) = any, 1 = highest only |
| `AD_SERVERNAME` | String | AD server machine name (Server Name + OU combinations only) |
| `AD_SERVERNAME_CN` | String | Group to sync; case sensitive, wrong case suspends the job ("Parameter is Incorrect") |
| `AD_USE_SECURED_CONNECTION` | Bool | SSL over LDAP; default False |
| `AD_USERNAME` | String | AD account; truncated beyond 56 characters |
| `LIMITED_USER_SESSION_ID` | System | Like the system session ID but for limited users; set at runtime |
| `SKILL_LEVEL_SETTINGS` | Short | Skill level needed to take/complete the activity |
| `SPP_SMTP_SERVER` | String | SMTP server; default localhost |
| `SPP_SYSTEM_SESSION_ID` | System | Per-installation system session ID that allows any secure SDK call; used by all system processes |
| `SYSTEM_EMAIL_FROM` | String | Sender address for system mail to the administrator |
| `USE_DESIGNTIME_RESOURCES` | Bool | Used by the SYSTEM Perform Auto Work Allocation map |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_servarpredefined.html

## Regular expressions
Used for text format validation of form fields, document fields and password formats, and in format locators, validation methods and formatters. Predefined ones ship; custom ones can be added.
**Where:** **System data** > **Regular expressions**
| Setting | Limit |
|---|---|
| **Name** | max 50 characters |
| **Expression** | max 500 characters |
| **Sample** | test text; validity is indicated as you type |
Actions: **New**, modify (filter by **Category**/**Search**, dialog **Edit regular expression**), **Copy** (name becomes "CopyOf_<expressionname>1"), **Delete**.
Syntax table in the doc covers any character (period), digit (`\d`), character sets and ranges in square brackets, ? + * repetition, {n} and {m,n} counts, backslash escapes, round-bracket groups, choice with a vertical bar, and back references such as `\1`. Special ASCII characters can be matched by hex code (e.g. `\x2A` matches an asterisk), also as ranges covering hex 21 to 29.
**Gotchas:** new/updated expressions become available automatically in the **Format** property of form text fields. Before deleting, make sure no document type, locator, validation rule or process references it. The doc lists the section sign with a doubled x in its hex code, likely a typo.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_regularexpression.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_regularexp.html

## Lookups
Server-level static item lists reusable across forms and processes (and within entities), optionally multilingual.
**Where:** **System data** > **Lookups**
Create (**New**, dialog **New lookup**): **Name**, **Category** (default working category), optional **Description** and **Prompt** (e.g. "Please select."), **Multilingual** (default clear), **Lookup items** (add with **Name** + **Add**; **Default** check box marks the default selection; **Reset defaults**; reorder with arrows). At least one item required. Also **Copy** ("CopyOf_<lookupname>1"), modify (**Edit lookup**), **Delete**.
Generative AI: in **New lookup** open Copilot (**Chat with Copilot**). Input plain text, an image, or a TXT/CSV/XML file. A name alone ("Create a lookup of ten Tungsten Products") makes AI invent the items. Then **Accept lookup** (saves, writes an audit log entry that it was generated by generative AI) or **Clear & Start over**. Further chat requests modify the lookup (e.g. remove the last item). Using AI on an unsaved lookup replaces it.
Multilingual: select **Multilingual**, **Add** under **Supported languages** (**Add languages** dialog), then **Content**:
- **Translate default options for each language** (default): default-language list is the master; translations have the same items; you cannot add/delete items per language; adding/deleting on the master propagates.
- **Provide specific items for each language**: separate item list per language chosen in **Configure lookup for**; each language needs at least one item; master changes do not affect other languages.
**Gotchas:** a language chosen at design time must also be available at site level, otherwise the lookup is not shown at runtime. Deleting a supported language removes its items/prompts.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_lookup.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_lookupnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_lookupmultilingual.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_lookuptranslate.html

## Document templates
Word templates used by the Document creation activity to create documents.
**Where:** **System data** > **Document templates**
Only Microsoft Word .dotx and .dotm are supported. Upload (**New**, dialog **Upload document templates**): **Category**, **Browse** (multiple files), **Overwrite existing files**, optional **Description** (max 255 characters), **Save** then **Finish**. Maintain: modify only category and description; **Delete**; **Download**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_doctemplate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_doctemplatenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_doctemplatemaintain.html

## Certificates
Central store of certificates used only for signing JSON Web Signature (JWS) tokens in RESTful service custom headers (not for web-service authentication or SAML). Referenced by name from JSON Web Signature Token custom headers in RESTful service activities; replace once, all activities pick it up.
**Where:** **System data** > **Certificates**
Upload (**New**, dialog **Add certificate**): **Category** (default Default Category; categories control access), optional **Description**, **Certificate** file (.pfx or .p12, drag-and-drop or browse), **Overwrite existing certificate**, **Certificate password** (required), optional **View certificate**, then **Save**, **Finish**.
Maintain: modify category/description only; **Delete** (warns it may break activities using it); **View certificate** (needs password, **Get details**); **Download**.
**Gotchas:** certificate name = file name without extension and must be unique. Overwriting affects every RESTful activity that references it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_certificatemanagement.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_certificateupload.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_certificatemanage.html

## Currency codes
Associate with a form text box to mask the currency symbol/format by browser locale. Out of the box: Euro, Pound Sterling, Dollar.
**Where:** **System data** > **Currency codes**
| Field | Max |
|---|---|
| **Code** | 3 characters |
| **Name** | 40 characters |
| **Symbol** | 5 characters |
Modify edits only name and symbol (dialog **Edit currency code**); **Delete** from context menu.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_currencycode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_currencycode.html

## Error codes
Localizable text codes, e.g. for validation errors, usable in Expression nodes of business rules and as outputs.
**Where:** **System data** > **Error codes**
Create (**New**): **Name** (becomes ID by default), **Description**, **Error message** (base message used when no localization exists). Modify via **Edit error code**; delete only if unused.
Using in a business rule: create a String output variable whose **Value** is **Error code** or **Error code message** (default **Static**); add an activity with **Type** **Common** > **Expression**, choose the **Target variable**, build the expression with the error code, **Validate**, **Test** / **Execute test**, then save or release.
**Gotchas:**
- Error codes are shared with DocAI Studio (both directions).
- The message is only populated when the rule is called from a parent map. Unset or invalid code gives "error not found".
- Localization follows the browser locale for forms and the Core Worker locale for processes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_errorcodes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_manageerrorcodes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brerrorcodexpressionactivity.html

## Checklist templates and checklist items
Checklists guide users through steps; a template groups reusable checklist items and defines response columns (e.g. one column Complete, or Yes/No).
**Where:** **System data** > **Checklist items**; **System data** > **Checklist templates**
Checklist item (**New checklist item**): **Category**, **Name** (no leading integer, no special characters, max 40), **Display name** (max 255), optional **Description** (max 255).
Checklist template (**New checklist template**): **Name**, **Display name**, **Category**, optional **Description**, **Checklist items** (**Add**), **Responses** (**Name** + **Description**; each response becomes a column at runtime). Maintain: modify only category and description; **Copy** ("Copy 1 of"); **Delete**.
Use in a process: create a Checklist process variable, add it under **Input variables** and/or **Output variables** of the activity; use a **Ready for review** node to put it in review state.
States: Read only (input only), Read/write (output), Review (after Ready for review: first column read-only, second editable). Example: clerk completes, manager reviews in a second column.
Runtime: **Add Note** / **Edit note** against a response; the top check box of a response column applies that response to all items.
Query completeness: on the Checklist form control set **State** = **Mandatory** (Optional skips validation) with an **Error message** (default message if blank), or map the `AllChecked` property ("All checked" target parameter in an action) to an output: True when all checked.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_checklistemp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_checklistemp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_checklistempmaintain.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_checklistempassociateprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_checklistitem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_checklistitemnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_checklistaddcomment.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_checklistapplyresponse.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_checklistquerystatus.html

## Work types
Control which fields show on the work queue for jobs of a process. Default (standard) work type columns: Take activity button, Name, Description, Due date, Priority, Job ID, Version, Process, Resource, Job SLA status, Job state, Activity SLA status. Custom work types add fields (e.g. SUPPLIER_NAME, INVOICE_NO) that the `GetWorkQueue2` API returns and can sort, prioritize and filter on.
**Where:** **System data** > **Work types**
Create (**New**, dialog **New work type**):
| Setting | Notes |
|---|---|
| **Name** | Unique, max 40 characters |
| **Category** | Needs Full control or Read write on the category |
| **Metadata** | Optional, max 255 characters |
| **Fields** (dialog **New field**) | **Display name**; **ID** (defaults to display name in capitals, max 30, must start with a letter); **Type** (default String); **Value**; **Scope** (each case fragment keeps its own value) |
Tabs: **Associations** (lists **Associated processes** and **Process version**), **Access** > **Maintenance Access** with **Full control** (default for Everyone), **Read write**, **Read** (opens read-only with an error message). On publishing Workflow or RPA, maintenance access follows the solution.
Associate: **Workflow** > **Business processes**, open process/case map, properties panel **General** tab > **Work type**, save and release. Association creates a process variable per field (case variables for case maps). Case fragments inherit the case work type; scoped fields become case variables per fragment.
Maintain: **Edit work type**, **Copy** ("Copy 1 of"), **Delete** (blocked if a live job uses it).
**Gotchas:**
- Field count is contradictory: the concept page says up to 30 additional fields, the create page says up to 70 fields.
- Only 100 characters of a field value are stored at runtime.
- Field order is the last-saved order and cannot be changed.
- Changes to a work type apply to every map using it; check **Associations** first. Needs Read access to work types to associate.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_worktype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_worktypenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_worktypeassociation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_worktypemaintain.html

## Tags
Free-text labels that make items findable. Tags from System data can be applied to processes, skins, business rules, forms, form templates, extraction groups, classification groups, folder types and data models; tags can also be created directly on an item.
**Where:** **System data** > **Tags**
Create: **New** > **Tag text** (unique system-wide, max 30 characters, spaces allowed). Search: **Search** opens **Tag search**, **Add** tags, **Search**, results link to items; or context menu **Show tagged items**. **Delete** only if unused.
**Gotchas:** tags cannot be edited after creation.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_tags.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_tags.html

## Ch. 7 System data: Server variables and Predefined server variables
System data (server variables, lookups, entities, work types, document templates, checklist templates) is reusable across processes and forms.
Server variables hold global values usable by any process, case or case fragment; one value at a time; change once and all processes see it (unlike a process variable, which must be changed per process). Values can be secured (for example a connection string).

| Name | Type | Meaning (default) |
|---|---|---|
| `AD_CHASE_REFERRAL` | Bool | True imports a resource that sits elsewhere in AD but is a member of the synced group (False). Only works if Chase Referral is also enabled in AD; useful for cross-domain resources. |
| `AD_DEACTIVATE_USER` | Bool | When deleting a user removed from AD fails (logged in, assigned to a live activity): False (default) logs an error and routes it to a review activity for an administrator; True deactivates the user with no error or review. |
| AD_EMAIL_ADMINISTRATOR | String | Address of user or group notified of critical errors. |
| AD_EMAIL_CONTENT_CRITICAL / AD_EMAIL_CONTENT_ERRORS | String | Email body for critical / soft errors. |
| AD_EMAIL_SUBJECT_CRITICAL / AD_EMAIL_SUBJECT_ERRORS | String | Email subject for critical / soft errors. |
| `AD_LAST_USNCHANGED` | String | Last AD update sequence number synced; later syncs only check changes since it. Value 0 = full synchronization. For a full sync, reset to 0 and run a new job on the SYSTEM Active Directory Synchronization map. |
| `AD_PASSWORD` | String | Password of the AD connection account. |
| `AD_PORT` | Long | LDAP/LDAPS port; if not specified 389 (LDAP) or 636 (LDAPS). |
| `AD_SECURITY_LEVEL` | Short | Security level required to complete the activity; 10 (default) = any level; 1 = only highest. |
| `AD_SERVERNAME` | String | AD server machine name; TotalAgility only uses Server Name and OU combinations in it. |
| `AD_SERVERNAME_CN` | String | Group level to sync; only members of this group are synchronized. |
| AD_USE_SECURED_CONNECTION | Bool | Whether SSL can be used over LDAP (False). |
| `AD_USERNAME` | String | AD account used to connect; needs rights on synced items; usernames over 56 characters are truncated. |
| `LIMITED_USER_SESSION_ID` | System | Like the System session ID but for limited users; set at runtime like the System session ID. |
| `SKILL_LEVEL_SETTINGS` | Short | Skill level required to take and complete the activity. |
| `SPP_SMTP_SERVER` | String | SMTP server for sending email (localhost). |
| `SPP_SYSTEM_SESSION_ID` | System | Unique system session ID per installation allowing any secure SDK call; used by all system processes to call the SDK API. |
| `SYSTEM_EMAIL_FROM` | String | Sender address of the system account mailing the administrator. |
| USE_DESIGNTIME_RESOURCES | Bool | Whether to use design time resources; used by the SYSTEM Perform Auto Work Allocation map. |
**Gotchas:** in the `AD_SERVERNAME_CN` row the guide says these variable names are case sensitive; if you do not enter the values the same as they are created in Active Directory, the job suspends with errors such as "Parameter is Incorrect" or "Parameter is not Found" (the guide does not say whether this applies to every AD variable). Several names are split across lines in the PDF table; the full names above are reassembled.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 7 System data: Regular expressions
Used in text format validation of form fields, document fields and password formats; in capture, in format locators, validation methods and formatters. Predefined regular expressions exist; you can define custom ones for forms and validators.
Syntax summary from the guide's table (written as plain text): c = one character; period = any character; \d = any single digit; [abc] = one character out of a set; [a-z] = one out of a range; ? = previous term optional; + = one or more; * = zero or more; {n} = exactly n times; {m, n} = between m and n times (example \d{5,9}); backslash = escape special characters; () = group; (e1|e2) = choice; \n = back reference (example (\d)x\1 matches 1x1, 2x2).
Special ASCII characters: use hex codes such as \x21 (!) to \x2B (+) and \x5E (^); ranges work, for example [\x21-\x29] matches any of !"#$%&'().
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 7 System data: Lookups, Document templates, Certificates, Currency codes, Error codes
- Lookups: server-level static lists usable across forms and processes; support languages; created by default in the system language; can be created or translated in other languages. **Gotchas:** the language selected for a lookup at design time must also be available at site level, otherwise the lookup is not displayed at runtime.
- Document templates: uploaded and used in a Document creation activity. Only Microsoft Word templates `.dotx` and `.dotm` are supported.
- Certificates: specifically for signing JSON Web Signature (JWS) tokens in RESTful service custom headers (not the same as web service authentication certificates or SAML federated security certificates). Upload centrally in Advanced Studio, reference by name in JSON Web Signature Token custom headers of RESTful service activities; replace in one place. Names must be unique and are derived from the uploaded file name without extension.
- Currency codes: associate with a text box to mask symbol and entry format per browser locale. Out of the box: Euro, Pound Sterling, Dollar.
- Error codes: localizable text codes, for example for validation errors; usable in Expression nodes of business rules and as outputs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 7 System data: Checklist templates and Checklist items
Checklist templates group reusable items (example PersonalDetails: Name, Address, Telephone Number, Email ID). Columns define the response options per item at runtime: one column (Complete) gives one option; two columns (Yes, No) give two.
Checklists guide users and can show job stage. The worked example (credit card): Check Customer Details has the checklist as output; Review Customer Details has it as input and output, shown in two columns (first read-only, second editable by the reviewer); then Fix Credit Limit if approved or Notify Customer if not, then Issue Credit Card.
Checklist states:
| State | When |
|---|---|
| Read only | Checklist only an input to an activity |
| Read/write | Editable checklist is an output of an activity |
| Review | A Ready for review node marks it for review; first column read-only, second editable |
Use the **Ready for review** node to enable a checklist for review. At runtime users can comment on responses and apply one response to all questions at once. Before progressing an activity you can query a checklist to see whether all items are complete.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 7 System data: Work types
Control appearance and behaviour of fields on a work queue form. Default standard work type fields: Take activity button, Name, Description, Due date, Priority, Job ID, Version, Process, Resource, Job SLA status, Job state, Activity SLA status.
- Create under any category where you have "Full control" or "Read write" access; copy, associate with a process map, list maps using it.
- Synchronized to associated maps: a change applies to all maps using it.
- A custom work type can have up to 30 additional fields (variable names), for example SUPPLIER_NAME, DOC_ID, DOCUMENT_NAME, INVOICE_NO.
- The `GetWorkQueue2` API returns the custom fields and lets you sort, prioritize and filter work queue tasks.
**Gotchas:** at runtime only 100 characters are stored as the value of a custom field.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 7 System data: Tags
Free text that describes an item and helps find it. Tags created under System data are usable in processes, skins, business rules, forms, form templates, extraction groups, classification groups, folder types and data models; a tag can also be created directly on an item.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
