# Variables and expressions: Variables

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Variables: process variables and initialization variables
- Variable types overview
- Create process variables (New variable dialog)
- Expression activity: creating a target variable inline
- Checklist variable
- Complex and dynamic complex variables
- Currency, decimal, double and float variables
- Data backbone variable (Tungsten Communications Manager)
- Data object variable
- Document variable
- Folder variable
- Date and nullable date variables
- JSON expression variable
- String and nullable string variables
- System variables
- Long, short and byte variables
- XML variable
- XML expression variable
- Using document and folder variables in activities and nodes
- Manage process variables
- Chapter 3: Variables - process variables, initialization variables
- Chapter 3: Variable types

## Variables: process variables and initialization variables
Variables store and move data between activities and decide execution paths. They exist at server level and process level. Process variables are private to the map they are created in; process and case variables can be simple (one value) or complex (array).
- Initialization variable: a process variable whose value must be supplied when the job is created (for example the loan amount). The order of initialization variables is configurable.
**Gotchas:** Process variables are not visible outside their map; use server variables for shared values.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_variablesprocess.html

## Variable types overview
Simple types listed: Bool, Byte, Currency, Decimal, Double, Float, Long, Short, Text (the New variable list also shows String, Nullable string, Date, Nullable date). Special types:

| Type | Holds / use | Key limits |
|---|---|---|
| Checklist | Checklist items for quality checking and sampling; several items per variable. | Built on a checklist template. |
| Complex (static) | Array/table of values of possibly different types; cell mappings to process variables persist for the whole job. | Process only; cannot be a server variable. |
| Dynamic complex | Table whose size and values change during the job; mappings kept only until updated. | Max 1000 cells at design time (e.g. 1000x1, 500x2, 5x200); no runtime limit. Can be a server variable, but then no Process Initialization option. |
| Data object | A global or local data model, usable in processes and forms; can hold RESTful service request/response. | Multiple variables may point to same/different models. |
| Data backbone | Maps to a Tungsten Communications Manager (TCM) project's data backbone (XML of field sets). | Only single fields usable directly; repeating data needs custom code. |
| Date / Nullable date | Date in a process or business rule; supports @Today macro. | Initialization value time set to midnight. |
| Document | One document instance (typically known type); stores the runtime document instance ID. | Usable as initialization, activity input/output; document fields usable directly as parameters. |
| Folder | Folder instance with multiple documents of different types; stores the runtime folder instance ID. | Same usage as Document. |
| JSON expression | Extracts values from a JSON string via JSON path. | Source can be a data object variable. |
| String / Nullable string | Text used in processes and forms; display properties set the runtime control in generated forms. | |
| System | Read-only info gathered at job creation, e.g. `SPP_RES_JOB_Creator` (creator user ID), `AWF_JOBID` (job ID). | Non-editable. |
| XML | All or part of an XML document, selected via XPath. | Server-level shareable across maps; process-level local. |
| XML expression | XPath expression over an XML document. | Same scoping as XML. |

Syntax notes:
- @Today macro: `@Today`, `@Today-7` (7 days ago), `@Today+5`.
- JSON path: the dollar sign is the root member object; dot notation ($.name) or bracket notation ($['name'] or [name]).
- XPath examples given: `//number` (first number element), `xmlDoc.selectNodes("/bookstore/book")` (all book nodes).
- Data backbone field path: `<VariableName>.Address.Country.Name`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_vartypes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_vardateandnulldate.html

## Create process variables (New variable dialog)
**Where:** process modeling bar **Variables** > **New** (dialog **New variable**). Also creatable inline from process properties (e.g. **Time and cost**), from activity configuration windows (.NET, Web Service, Expression, Data Access, SharePoint add item metadata) and from activity properties (input/output, **Resource assignment**, time and cost); an inline-created variable is auto-assigned to the property.

| Field | Notes |
|---|---|
| **Name** | Unique; also becomes the ID (ID editable). |
| **Type** | Default **String**. |
| **Label text** | Only for String, Nullable string, Bool, Byte, Decimal, Double, Float, JSON expression, Long, Date, Nullable date, Short. Used as the label in generated Take activity / Create new job forms and in runtime input/output variables. Not for Data object. |
| **Description** | Optional; used when the process is exposed as a tool on the MCP Server so the LLM knows what data is required. Empty for variables upgraded from earlier versions. |
| **Initialization** | Marks an initialization variable. Not available for business rules or complex variables. |
| **Value** | Static value, or empty for a runtime value. |

Display properties (defaults):

| Type | Display properties |
|---|---|
| Byte | **Min value** 0, **Max value** 255 |
| Decimal, Double, Float | Min -900719925474, Max 900719925474, **Decimal precision** 2 |
| Long | Min -2147483647, Max 2147483647 |
| Short | Min -32768, Max 32767 |
| Date, Nullable date | **Show time**; **Min date** / **Max date** via calendar or fx with @Today (e.g. @Today+5) |
| Data object | **Value** = server or local data model |
| String, Nullable string | **Input type**: **Single line**, **Multi line**, **Drop down** (data source **Lookup** or **Custom** values with **Add another** / **Default**), **Email**; **Max number of characters** (default 10,000); **Mandatory** |

- **Add and close** or **Add another** (keeps dialog open).
- List sortable on Name, ID, Type, Value, Initialization; **Type** filter (default All) shows only types present.
- **Initialization order** opens **Initialization variables** to reorder; **OK**.
- **Data object field mappings**: map a simple data object field (any level) to a simple process variable via **New data object field mappings** (**Mapped variable**, **Data field**), **Save**. Mapped process variables tied to work type fields show values in work queue queries and at runtime, and update automatically.
**Gotchas:**
- One process variable cannot map to several data fields (error); several process variables may map to the same field.
- If a mapped variable is used as output or initialization, the data model field value is not pushed into the process variable.
- Deleting a mapped variable deletes the mapping too.
- In Email, C#, VBNET and Decision nodes, design-time plain text matching a variable name is replaced (typing VOID with a variable ID gives VO[ID]); runtime is unaffected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_variableprocessnew.html

## Expression activity: creating a target variable inline
From the Expression activity **Configuration** tab: open the **Expression** dialog, choose **Target variable** (process or server variable, can be created inline), optional **Description**, right-click the rule editor to build the expression from process/server variables and Math, Text, Date, Formatting Functions and Predicates (toolbar gives operators/keywords), **Validate**, optional **Test**, then **Add**; the expression appears in the Configuration table.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_variableprocessnew.html

## Checklist variable
**Where:** **Variables** > **New**, **Type** = **Checklist**.
Steps: name; optional **Initialization** (not for business rules); choose **Template** (base checklist template, its items are added); add extra items via the add icon for **Checklist items** (dialog **Add checklist items**, **Done**); order with up/down; **Add and close**; save.
**Gotchas:** Base template items cannot be removed or reordered; only items added directly to the variable can. Import/export of the process map also carries the checklist items and categories of the template.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varchecklist.html

## Complex and dynamic complex variables
**Where:** **New variable**, **Type** = **Complex** or **Dynamic complex**.
Steps: **Column1** exists by default (rename allowed); add columns with the add icon for **Columns** (default name Column2, pick **Type**, **Add**); **Configure contents** opens the content page; set **No. of rows** (default 1) and **Apply**; per column choose Type and set each cell to a static value or a mapped process/server variable; **Add and close**; save.
- Static complex keeps cell mappings for the whole job. Dynamic complex mappings are only for initial creation; rows/columns follow returned result sets (web service, database query).
- Dynamic complex only: **Clear on archive** (default selected) removes rows when the job moves to finished jobs, keeping column structure.
**Gotchas:**
- Duplicate column name error "Column name already exists."
- Changing a column type discards that column's cell values.
- Reducing rows deletes rows but keeps columns.
- Clear on archive: not for business rules or custom services (no job history); cleared values are not restored if the job is restarted; tracked variable change history is also cleared; editable anytime in design but not in skins; set to false on upgrade/import from earlier versions; APIs return empty values for archived jobs.
- Static complex cannot be a server variable; design-time max 1000 cells for dynamic complex.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varcomplexandadyncomp.html

## Currency, decimal, double and float variables
**Where:** **New variable**, **Type** = Currency, Decimal, Double or Float.
**Value**: **Static**, or **Expression** (right-click rule editor; process/server variables and functions; **Validate**). Display properties: min -900719925474, max 900719925474, decimal precision 2. Optional **Initialization**.
**Gotchas:** Display properties on initialization variables carry into generated Create new job/activity form controls only for capture and non-MFP forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varcurrdecimalfloat.html

## Data backbone variable (Tungsten Communications Manager)
Maps to one TCM project's data backbone on a chosen TCM server to get or set data used to create documents.
**Where:** **New variable**, **Type** = **Data backbone**; select a pre-configured TCM instance, then a project on the **TCM project** list; optional **Initialization**.
- Set single fields individually or populate the whole structure with a service call (e.g. database), or pass a field to a business rule and write the result to another field.
- Field reference syntax: `<VariableName>.Address.Country.Name`.
**Gotchas:** Only single fields can be used directly; repeating/nested data needs custom code. In TCM you can add but not delete backbone fields; refresh the project in TCM integration to see new fields. Multiple variables may point to the same or different projects.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_vardatabackbone.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_vartypes.html

## Data object variable
Holds a global or local data model (whole object, or a part such as a nested object). Used to pass REST request/response objects, in other integrations, form actions and process activities.
**Where:** **New variable**, **Type** = **Data object**; **Value** = a data model (global or local) or a field of one; optional **Initialization**. Prerequisite: the data model must exist.
- Fields are drilled into with their data types shown and referenced in dot notation: `VariableName.CompanyID`, `VariableName.Address.Country.Name`.
- Fields can be used anywhere a single-value variable can: .NET activity inputs, set in an Expression node, manual activity inputs/outputs.
- Can be used as a string at runtime; generated Create new job / activity forms show it in a multi-line text field.
- A list field behaves like a complex / dynamic complex variable: map it as input to a .NET method (fields in the array become mappable; the collection is passed) or as an output (map list fields to returned values).
**Gotchas:** If a JSON is a list, you cannot return it into the data object itself; map to the list field inside the created JSON. Data objects cannot be overridden in skins. Label text is not available for Data object.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_vardataobject.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_vartypes.html

## Document variable
One document instance (typically a known document type) in a process or business rule.
**Where:** **New variable**, **Type** = **Document**; **Value** = a document type; optional **Initialization**.
- At runtime holds the document instance ID (the value is an XML reference to the document type).
- With a document type set, all field groups (including the **System** field group and inherited groups) and their fields are available; custom fields expose their System properties too, with data types shown.
- With **Value** left empty, only the System field group and System fields are available.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_vardocument.html

## Folder variable
A folder instance holding multiple documents, usually of different types.
**Where:** **New variable**, **Type** = **Folder**; **Value** = a folder type; optional **Initialization**.
- Runtime value is the folder instance ID. Usable as initialization, activity input or output; folder fields usable directly as activity parameters; data types visible when drilling in.
**Gotchas:** In a scan-enabled process map, a folder variable can be an initialization variable only when its value is the root folder; in a normal map it can be the root folder or a sub-folder.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varfolder.html

## Date and nullable date variables
**Where:** **New variable**, **Type** = **Date** or **Nullable date**.
- **Static** value: calendar picker, or fx with the @Today macro (`@Today`, `@Today+5`, `@Today-7`).
- **Expression** value: rule editor with process/server variables, functions or error codes; date literals must be in quotes, e.g. "13/04/2022".
- Display properties: **Label text**, **Show time**, **Min date** / **Max date**.
- @Today in an initialization variable resolves to the date with time at 12 AM; the user can change it.
**Gotchas:** Display properties reach generated Create new job/Activity forms only for capture and non-MFP forms. The **Control type** property does not apply to business rules or custom services (no forms).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_vardateandnulldate.html

## JSON expression variable
Extracts a typed value from a JSON string using JSON path.
**Where:** **New variable**, **Type** = **JSON expression**.

| Field | Notes |
|---|---|
| **Expression text** | JSON path, e.g. $.person.name or $['person']['age']. The dollar sign is the root; dot or bracket notation. |
| **Source JSON** | A process or string variable (or data object variable) holding the JSON. |
| **Return data type** | Bool (default), Byte, Currency, Date, Decimal, Double, Float, Long, Short, String. |
| **Initialization** | Optional. |

Example: with a source string variable holding a person object with name John and age 25, the two paths above return John and 25.
**Gotchas:** The source JSON variable can be an activity output. A source JSON variable cannot be deleted while a JSON expression variable uses it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varjson.html

## String and nullable string variables
**Where:** **New variable**, **Type** = **String** (default) or **Nullable string**; **Value** = **Static** or **Expression**; optional **Initialization**.
Display properties: **Control type** (**Single line** default, **Multi line**, **Drop down** from a lookup or static data with **Default**, **Email**), **Max number of characters**, **Mandatory**.
**Clear on archive** (default selected): clears the value when the job moves to finished jobs to reduce database size; String becomes empty string, Nullable string becomes Null.
**Gotchas:** Clear on archive is not available for business rules or custom services; values are not restored if an archived job is restarted; tracked change history is cleared too; not editable in skins; set to false on upgrade/import from earlier versions; APIs return empty values for archived jobs. Display properties affect generated forms for capture and non-MFP forms only; Control type does not apply to business rules or custom services.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varstringandnullstring.html

## System variables
Read-only process variables populated at job creation.
**Where:** **New variable**, **Type** = **System**, **Value** = the system variable (e.g. `AWF_USABLE_RESOURCE`).

| Variable | Holds |
|---|---|
| `AWF_JOBID` | Current job ID |
| `AWF_RES_JOB_CREATOR` | User ID of job creator |
| `AWF_RES_JOB_CREATOR_SUP` | User ID of creator's supervisor |
| `AWF_RES_PREVIOUS_ACT` | User ID of previous activity's resource |
| `AWF_USABLE_RESOURCE` | Current usable resource |
| `JOB_SCORE` | Job score |
| `SKIN_ID` | ID of the skin process map invoked when a job is created on a template |
| `SPP_BUDGET` | Budget defined at design time |
| `SPP_CASE_ID` | Case job ID; the job ID if the map has no case |
| `SPP_CASE_REFERENCE` | Case reference |
| `SPP_EPC` | Embedded process count |
| `SPP_ID` | Parent job ID in a parent job, subjob ID in a subjob |
| `SPP_JOB_CREATOR_EMAIL` / `SPP_JOB_CREATOR_SUP_EMAIL` | Email of creator / creator's supervisor |
| `SPP_JOB_STATE` / `SPP_JOB_STATE_PERCENTAGE` | Current job state / its percentage complete |
| `SPP_PREV_RES_EMAIL` / `SPP_PREV_RES_SUP_EMAIL` | Email of previous activity's resource / its supervisor |
| `SPP_PROCESS_ID` / `SPP_PROCESS_NAME` | Process GUID / name |
| `SPP_RES_JOB_OWNER` | User ID of job owner |

**Gotchas:** For `AWF_RES_JOB_CREATOR_SUP`, `SPP_JOB_CREATOR_SUP_EMAIL` and `SPP_PREV_RES_SUP_EMAIL`, if the supervisor is a group the group ID/email is returned. The variables-overview page names the creator variable `SPP_RES_JOB_Creator`, but the table lists `AWF_RES_JOB_CREATOR`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varsystem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_vartypes.html

## Long, short and byte variables
**Where:** **New variable**, **Type** = **Byte**, **Long** or **Short**; **Value** = **Static** or **Expression** (rule editor, **Validate**); optional **Initialization**.
Default ranges on this page: Byte 0 to 255; Long -2147483648 to 2147483647; Short -32768 to 32767.
**Gotchas:** The general Create process variables page gives Long minimum -2147483647 (one off). Display properties reach generated forms only for capture and non-MFP forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varlongshortbyte.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_variableprocessnew.html

## XML variable
Holds all of an XML document (or a path to one); use an XML expression to pick a part via XPath. Server-level XML variables can be shared across maps; process-level ones are local to their map.
**Where:** **New variable**, **Type** = **XML**; optional **Initialization**; **Value** = typed XML data, or **Browse** to store a path to an XML document (example `c:\Program Files_(x86)\TotalAgility\Schemas\addnote_in.xml`).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varxml.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_vartypes.html

## XML expression variable
Evaluates an XPath expression over a source XML and returns a typed value.
**Where:** **New variable**, **Type** = **XML expression**.

| Field | Notes |
|---|---|
| **XPath expression** | XPath (e.g. //Customer) or a path to an XML document. |
| **Source XML** | The XML variable to evaluate. |
| **Return data type** | Bool (default), Byte, Currency, Date, Decimal, Double, Float, Long, Short, String, Text, XML. |
| Schema location | **None** (default), **Location variable** (process/server variable), **Location** (static path). |
| **Namespace bindings** | e.g. "xmlns:a=http://example.org/CustomerExample", avoids element name conflicts. |
| **Initialization** | Optional. |

Runtime behaviour: an XML variable input that stores a path shows the document content; one that stores a string shows the XML; an XML expression input is evaluated. Output/initialization XML variables or expressions show the actual XML and updating it updates the document. Validation is as for a simple variable of the return type (return type Short behaves as a Short).
**Gotchas:** In a synchronous map, if the source is a server variable, updating the XML expression does not update the server source variable. When editing server XML expression variables, process and case variables are not listed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varxmlexpresstype.html

## Using document and folder variables in activities and nodes
Document/folder variables, their fields and System properties of fields can be used anywhere a variable can. Initialize the variable before use or the job is suspended.

| Where used | Rules |
|---|---|
| Ordinary manual activity | Variable or fields as inputs/outputs; custom fields as inputs/outputs, System fields inputs only. Generic Take Activity page: input field values read-only, output fields editable; the variable itself shows nothing on the form. No instance identified for input fields gives an error on take. |
| Business rule activity | Variable and fields (system/custom) to rule inputs/outputs; System properties of custom fields to inputs only. Rule outputs cannot map to system fields or properties. |
| Decision node | System/custom fields in the condition text. |
| Email activity | Fields in **From**, **To**, **CC List**, **BCC List**, **Subject**, **Attachment**, **Importance**, **Format**, **Body**; attach documents from the repository. |
| Dynamics CRM / Content Manager / RPA / Exchange node | Fields and custom field properties; variable to string parameters (instance ID passed). System fields cannot map to return parameters. |
| Create subjob node | Variable to document/folder-typed initialization and output parameters; fields/properties to matching types. No output to system fields. Also works for subjobs in fragments and fragments as subjobs from a case. |
| SharePoint uploader / SharePoint add item | Document variable only in the source document file path parameter (adds a file type option such as PDF); fields and properties in any parameter; variable to string (instance ID). System fields cannot map to return values. Missing document of the chosen type suspends the job. |
| Expression activity | Variable or custom fields as target; System fields and system properties cannot be the target. |
| .NET activity | Fields in method parameters; for document/folder-typed parameters map the full variable, or a string variable/static text with an instance ID. System fields not to return parameters. |
| Loop activity | `Folder.Documents` or `Folder.Folders` (both arrays) into the complex variable field; fields into Start Index, Updated Index or Row Found; documents/folders in column mappings. Loop over documents in a folder, accessing each via a document/folder variable. |

**Gotchas:** Job is suspended (error in event log or job note) when no instance is identified, when fields no longer exist in the type definition, or when the document/folder type no longer exists. Custom fields mapped to return parameters update the instance.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_vardocandfolderuse.html

## Manage process variables
**Where:** modeling bar **Variables**.
- Modify: select the variable, dialog **Edit variable**, change, **Update**. Only name and value can change; ID and type cannot.
- Delete: context menu **Delete**, confirm.
- Associations: view the process and activity that use the variable (see View associations for a variable, outside this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_varprocessmanage.html

## Chapter 3: Variables - process variables, initialization variables
- Variables store and carry data between activities and decide paths. Created at server or process level.
- Process variables are local (private) to their map; process and case variables are simple (one value)
  or complex (array).
- Example table in the guide: CUSTNAME String, CUSTADDRESS String, AMOUNT Double, Approved Boolean.
- Initialization variable: a process variable whose value must be provided when the job is created (e.g.
  loan amount). Their order is configurable in TotalAgility Advanced Studio.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Variable types
Simple types: Bool, Byte, Currency, Decimal, Double, Float, Long, Short, Text. Other types:
| Type | Use | Key facts |
|---|---|---|
| Checklist | Quality checking and sampling | One variable holds several checklist items |
| Static complex | Array of variables of possibly different types | Keeps cell mappings to process variables for the whole job; process only, cannot be a server variable |
| Dynamic complex | Array whose size and values can change during the job | Keeps mappings only until updated; stored against the job; design-time max 1000 cells (e.g. 1000 X 1, 500 X 2, 5 X 200), no runtime limit; can be a server variable but then no Process Initialization option; members dynamic or static (static = user can enter but not modify) |
| Data object | Holds a global or local data model for processes and forms | Several variables can point at same or different models; can store REST request/response |
| Data backbone | Maps to one project on a Tungsten Communications Manager server | Backbone is XML of field sets with nested/repeating data; in TCM you can add fields but not delete them; refresh the project in TCM integration to see new fields |
| Date / Nullable date | Dates in process or business rule | Macro `@Today`, with offset e.g. `@Today-7`; for initialization variables time is set to midnight at runtime (editable) |
| Document | One document instance, usually of a known type | Usable as initialization or activity input/output; document fields usable directly as activity parameters; runtime instance ID stored in the variable |
| Folder | Several documents, usually different types | Same usage rules as Document; runtime folder instance ID stored |
| JSON expression | Retrieve values from a JSON string by JSON path | Source can be a data object variable; dot (`$.name`) or bracket notation; `$` = root |
| String / Nullable string | Text | Form display properties choose the runtime control on create new job or activity forms |
| System | Read-only job info | e.g. `SPP_RES_JOB_Creator` (creator user ID), `AWF_JOBID` (job ID); gathered at job creation |
| XML | All or part of an XML document | Part selected by an XPath expression (e.g. `"//number"`); server-level shareable across maps, process-level local |
| XML expression | Same description as XML variable in the guide | Same server/process scoping |
**Gotchas:** The guide's "Dynamic complex" sub-heading under Complex variable is empty; the description
appears later as "Dynamic complex variable". XML and XML expression entries are word-for-word identical.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
