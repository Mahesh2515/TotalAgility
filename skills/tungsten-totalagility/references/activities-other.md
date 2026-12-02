# Activities: Other

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Other activity group
- Sleep activity
- Job owner activity
- Job variable activity
- XML activity
- Resource info activity
- Supporting info activity
- Document creation activity
- Creating Word template placeholders and hyperlink merge fields
- Ready for review activity
- Complex variable activity
- Data list activity
- Design activity
- Add document to document set activity
- Chapter 3: Other activities - Sleep, Job owner, Job variable, XML, Resource info, Supporting info
- Chapter 3: Other activities - Document creation, Ready for review, Complex variable, Data list, Design, Add document to document set

## Other activity group
Automatic activities under Type > Other: XML, Resource info, Job owner, Job variable, Sleep, Supporting info, RESTful service, Document creation, Ready for review, Complex variable, Data list, Design, Add document to document set.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpother.html

## Sleep activity
Delays a job for a set time (e.g. in an event map, wait 60 seconds before retrying a failed email send).
**Where:** **Type** list > **Other** > **Sleep**; set **Minutes** and **Seconds**.
**Gotchas:** Maximum 59 minutes; docs recommend not exceeding 10 seconds (performance). Docs recommend not using it in synchronous processes or business rules (a performance recommendation, not a stated restriction); acceptable in asynchronous processes. For inter-process communication use process events instead.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitysleep.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitysleep.html

## Job owner activity
Sets the current owner of the running job (owner sees and tracks the job regardless of who performs tasks, e.g. a team leader). One resource at a time, individual or group, static or dynamic; supervisors can also change the owner at runtime.
**Where:** **Type** list > **Other** > **Job owner**
| Setting | Notes |
|---|---|
| **Resource type** | **Static** (default): group, individual or process role on **Selected resource**. **Dynamic**: process or server variable. |
**Gotchas:** Not supported in synchronous maps.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityjobowner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityjobowner.html

## Job variable activity
Reads variable values from another running job into variables of the current job; common in reusable exception maps (e.g. a Job Overrun exception map reading who is processing a claim). Replaces calling the getjobvariablevalues API with a complex variable.
**Where:** **Type** list > **Other** > **Job variable**
| Setting | Notes |
|---|---|
| **Process** | Process whose variables to read; lists them under **Job variables** |
| **Job ID** | Process/server variable holding the job ID |
| **Mapping** | Target variable per job variable; at least one mapping required |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityjobvariable.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityjobvariable.html

## XML activity
Builds or modifies an XML document without third-party components: add/modify/delete nodes or attributes, add XML strings, use namespace bindings, validate against an XSD.
**Where:** **Type** list > **Other** > **XML**
| Setting | Notes |
|---|---|
| **Action type** | **Create** (add node/attribute/XML), **Update**, **Delete** |
| **XML expression** | Variable or static. XPath is the only **Expression type**. |
| **Source XML** | XML-type variable or path to the XML document |
| **Namespace bindings** | Namespace binding text |
| **Use document schema** | Optional; XML variable or schema data in **Location**. Default: no schema |
| **Value** | **Node**, **Attribute**, **XML**; plus a name |
| **Value source** | Variable or static. Node/attribute: any variable type. XML value: String or XML variables only. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityxml.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityxml.html

## Resource info activity
Gets resource attributes (name, email, supervisor ID, etc.) without using the SDK .NET method.
**Where:** **Type** list > **Other** > **Resource info**
| **Identifier type** | Resource identifier variable |
|---|---|
| **Internal ID** | Variable with resource ID |
| **Email address** | Variable with email |
| **Username** | Variable with username; for role info also a **Process ID** variable with the role's process ID |
Map each resource attribute to a variable on its **Value** list (process, server, or case variables in a case map).
**Gotchas:** If the supervisor is a group, the supervisor group ID is returned. The full attribute list is not given in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityresourceinfo.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityresourceinfo.html

## Supporting info activity
Writes contextual text to a job's Supporting info field (e.g. customer, insurance type, claim amount). Several nodes can update it as the job progresses.
**Where:** **Type** list > **Other** > **Supporting info**
| Setting | Notes |
|---|---|
| **Job ID** | Variable for the job to update |
| **Info** | Static text, right-click variables, or both |
**Gotchas:** Truncated at runtime beyond 500 characters. API equivalents: update via `JobService.UpdateJobCustomerData`; shown to users by any TakeActivity API and on the work queue via the `GetWorkQueue` API.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitysupportinginfo.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitysupportinginfo.html

## Document creation activity
Creates a Word document or an HTML page from a Microsoft Word template (.dotx only) by filling merge-field placeholders; supports multiline values (carriage returns) and tables populated row-per-item from dynamic complex variables. HTML output into a variable can be used elsewhere, e.g. as an Email node body.
**Where:** **Type** list > **Other** > **Document creation**
| Setting | Notes |
|---|---|
| **Load document template from store** | Selected: pick **Document template name** from the store. Clear: template path from a variable (local path, UNC path or URL) or static (e.g. `C:\Templates\Mytemplate`). |
| **Format** | **Document** or **HTML** |
| Document: **Document save location** | Document variable (saved to repository, instance ID populated, usable by capture activities) or static path (static not supported in on-premise multi-tenant or Azure) |
| Document: **Name** | String variable or XML Expression of any return type |
| Document: **Overwrite existing document** | Otherwise a same-name document suspends the job |
| HTML: **Output** | String variable or XML expression; receives the HTML |
| Placeholders | Static or dynamic values; document set properties can map to document fields |
**Gotchas:** Placeholder variable types: String, Date and Dynamic Complex only. If a runtime template location differs from the design-time one, the job is suspended. For tables, place the placeholder in the target row/column; text after the table shifts.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydoccreation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydoccreation.html

## Creating Word template placeholders and hyperlink merge fields
Placeholder: in Word, **INSERT** tab > **Quick parts** > **Field**; **Field names** = **MergeField**; enter **Field name** (e.g. Date) giving `<<Date>>`; save as a Word template.
Hyperlink merge field: **INSERT** > **Hyperlink**; fill **Text to display** and **Address**; Alt+F9 to show field code; delete the quoted link so only `{ HYPERLINK }` remains; insert the merge field after HYPERLINK, giving `{ HYPERLINK {MERGEFIELD TotalAgilityUrl \* MERFEFORMAT}}`; Alt+F9; save as template.
**Gotchas:** The merge field value must include the protocol (`http://www.microsoft.com/`, not `www.microsoft.com`). The doc's field code shows `MERFEFORMAT` (likely a typo for MERGEFORMAT).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydoccreationplaceholder.html

## Ready for review activity
Sets checklist variables to the Ready for review state: at runtime the checklist shows the current values read-only in one column and an editable second column (e.g. Resource A completes the checklist in "Write", node sets Ready for review, Resource B reviews in "Review"). Supported in process, case and case fragment; not in a business rule.
**Where:** **Type** list > **Other** > **Ready for review**
| Setting | Notes |
|---|---|
| **Job ID** | Dynamic process variable of String or SYSTEM type; wrong Job ID suspends the job |
| **Selected variables** | **Add** > pick **Checklist variables** > **Done** |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityreadyforreview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityreadyforeview.html

## Complex variable activity
Manipulates a dynamic complex variable (add row, delete row, update cells, get rows). Only dynamic complex variables are supported. Also works on complex array (list) fields of a data object variable.
**Where:** **Type** list > **Other** > **Complex variable**
| **Action** | Method | Behaviour |
|---|---|---|
| **Add row** | Map each column (inline or variable) | Row appended at end. Unmapped columns default: numeric 0, boolean false, string empty, date = current date and time. |
| **Delete row** | **Index** (**Row index**) or **Custom search** (**Search criteria** name/value pairs) | Deletes the indexed row or all matches; error if the row does not exist |
| **Update cell values** | Index + **Update columns**, or Custom search + **Update columns** | Error if row does not exist |
| **Get row(s)** | Index: **Return data** column-to-variable mapping + **Row count** (Long or Short). Custom search: **Popup return variables** (dynamic complex variable), mapped columns, **Row count** | Error if row does not exist |
Data object repeating data: list fields appear prefixed with the list name, plus a special column representing the whole list item (e.g. `motTestReports`) that can be mapped to another data object instead of mapping fields one by one.
**Gotchas:** Unlike Data list, a missing row raises an error here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycmplxvar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmplxvar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmplxvaruse.html

## Data list activity
Manipulates repeating data (lists) inside a data object variable: add rows, delete rows, update field values, get rows. Map at object level or field level; field level lists all list columns plus nested object fields up to nine levels. Search with operators.
**Where:** **Type** list > **Other** > **Data list** > **Configure** opens **Data list configuration**; pick the **Data list** (Data object variable) and the **Action**.
| **Action** | Options |
|---|---|
| **Add row** | **Mapping**: **Field(s)** (default; map each field to a variable or inline value; String, Document or Data object variables) or **Object** (data object variable or inline JSON string for the list, label shows list name e.g. Pages) |
| **Delete rows** | **Index** (default; **Row index**, e.g. 2 = second row, or a variable) or **Custom search** (fields or object) |
| **Update field values** | **Index** (default) or **Custom search**; **Update fields** by **Field(s)** or **Object** |
| **Get rows** | **Index** (default; for nested lists also give parent list indices) or **Custom search**; **Return data** by **Field(s)** (**Source** child field to **Target** variable; with search also **Return variable** list variable) or **Object** (**Return to** list variable); **Row count** Long or Short; **Return first found** to get only the first match |
Custom search operators by field type:
| Field type | Operators (default Equals) |
|---|---|
| Bool, List, Object | **Equals** only |
| String | **Equals**, **Not equal to**, **In**, **Like**, **Not like** |
| Number, Date | **Equals**, **Greater than**, **Greater than equal to**, **Less than**, **Less than equal to**, **Not equal to** |
Document fields: a document variable can be passed/returned as instance ID or **Data as base64 string**; base64 MIME list: **Default** (no type, raw file data), PDF, BMP, GIF, PNG, TIFF, WMP, JBIG2, JPEG2000, DICOM, DOCX, MHTML, HTML, MSG, PCX, PPT, PPTX, RTF, TXT, XLS.
**Gotchas:** If the row does not exist, no action is performed (no error). You can mix fields in search criteria with an object in return data. With **Return first found** and field mapping, **Return to** is not available; with object mapping, **Return variable** is unavailable and **Return to** becomes the object name.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydatalist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydatalist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydatalist_addrow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydatalist_deleterows.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydatalist_updatevalues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydatalist_getrows.html

## Design activity
Placeholder activity for design changes requested by a TotalAgility Studio user: carries an implementation note and declared inputs/outputs for the developer to implement.
**Where:** **Type** list > **Other** > **Design**
| Setting | Notes |
|---|---|
| **Implementation note** | View the Studio user's note or write one |
| **Input variables** / **Output variables** | **Add**, select (or create) variables, **Done** |
**Gotchas:** In process documentation, developer mode includes all configured settings; analyst mode only basic information.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydesign.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydesigncofig.html

## Add document to document set activity
Adds a conditionally mandatory document (driven by document rules) to the process's document set at runtime; rules are then evaluated. Usable in process, case definition and case fragment.
**Where:** **Type** list > **Other** > **Add document to document set**
Prerequisite: turn on the document set from the process modeling bar (Default: off). A case fragment inherits it from the case definition.
| Setting | Notes |
|---|---|
| **Document type** | Only types already configured in the document set; its **Metadata fields** appear |
| **Location type** | **Capture document** (default, document variable), **External URL** (variable or inline), **No physical document** |
| **Name** | Optional variable or inline; defaults to the document set name |
| **Metadata fields** | Variable or inline per field |
**Gotchas:** Once this activity is configured you cannot turn the document set off.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityadddoctodocset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityadddoctodocset.html

## Chapter 3: Other activities - Sleep, Job owner, Job variable, XML, Resource info, Supporting info
List of "other" automatic activities: XML, Resource info, Job owner, Job variable, Sleep, Supporting info,
RESTful service, Document creation, Ready for review, Complex variable, Data list, Design, Add document to
document set.
| Activity | Facts |
|---|---|
| Sleep | Delays the job a set time (e.g. 60 seconds before retrying an email in an event map) |
| Job owner | Sets the job owner (individual or group, one at a time; static or dynamic). Owner can change at runtime, also by a supervisor. Not supported in synchronous maps |
| Job variable | Reads variables of a running job into the current job; typical in reusable exception maps; replaces calling the `getjobvariablevalues` API plus complex-variable plumbing |
| XML | Build/modify XML: add, modify, delete attributes, add XML strings, namespace bindings, validate against XSD |
| Resource info | Get name, email, supervisor ID etc. by resource ID, resource or role name, or email |
| Supporting info | Contextual info shown to users; several nodes allowed. APIs: `JobService.UpdateJobCustomerData` to update; any TakeActivity API to display; `GetWorkQueue` to show on work queue |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Other activities - Document creation, Ready for review, Complex variable, Data list, Design, Add document to document set
- **Document creation**: create Word documents or HTML pages from a template with placeholders (merge
  fields). Only Microsoft Word templates (.dotx) can be used. Carriage returns handled (multiline
  placeholders). Tables: place a placeholder in the row/column to start from; rows are added per line item;
  pass unknown row counts via dynamic complex variables. HTML output can be saved to a variable, e.g.
  mapped to an Email node body.
- **Ready for review**: sets a checklist state to ready for review; next activity shows original column
  read-only and a second editable column.
- **Complex variable activity**: add, delete, get rows, update cells; only dynamic complex variables.
- **Data list activity**: same operations on repeating data inside a data object.
- **Design**: view and implement design changes requested by a TotalAgility Studio user.
- **Add document to document set**: adds condition-dependent mandatory documents (document rules) to the
  document set at runtime.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
