# Capture groups and fields: Document types

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Document types: add, inherit, maintain
- Document type: General tab
- Document type: Validation tab (document validation rules)
- Document type: Field validation tab and rule execution order
- Post validation handling (custom validation process map)
- Document type: PDF generation tab
- Document type: Forms tab
- Validation methods (overview)
- Validation method: Business rule
- Validation method: Date
- Validation method: Inline rule (single-field and multi-field)
- Validation method: Regular expression
- Validation method: Standard

## Document types: add, inherit, maintain
A document type classifies documents. `RootDocumentType` can hold many document types, each can hold child document types. A document type can carry an image used for overlay; the image travels with process export/import.
**Where:** open extraction group, select `RootDocumentType` (or a document type) > **Document type** on the Design bar (or the add icon next to the node). Default name `Document Type 1`; double-click to rename.
Inheritance:
- A child inherits all field groups and fields from its parents, including inline validation and inline formatting rules, and inline multi-field validation rules defined on the parent. Inherited inline rules execute in scan, extraction and validation activities; all rule properties are inherited.
- A child cannot inherit a field group from multiple parents. Changing the parent replaces inherited field groups/fields; the change is refused (with a message) if it would produce two fields or field groups with the same name in the hierarchy.
- Existing jobs keep running against the previous version; a new job on a process using inherited fields whose inheritance changed is suspended because those fields are removed.
**Gotchas:** name cannot contain `\\, ?, /, :, *, <, >, |`. Only a released document type can be used in a process. Renaming, deleting or moving a document type can break classification/extraction: make such changes in Transformation Designer. `RootDocumentType` cannot be renamed or deleted. A document in use as an initialization variable cannot be deleted (its pages can). Deleting a document type deletes its child document types.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_egdoct.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocprop.html

## Document type: General tab
| Setting | Default | Notes |
|---|---|---|
| **Name** | | e.g. Invoices |
| **ID** | | Document type ID |
| **Name template** | | Dynamic display name built from **Fields** list and **Properties** list (`DocumentType`) plus static text; inherited fields included |
| **Description** | | Optional |
| **Available for manual classification** | Selected | When the extraction group is linked to a classification group, only these types are offered for manual classification |
| **Table field export delimiter** | Semicolon `;` | Max two printable standard ASCII characters; no space, tab, new line, carriage return, escape. Three-value field with text export connector exports as `a;b;c` |
| **Override template image** | Clear | Child document types only; overrides parent image |
| **Template image** | Parent's image for children | Image selectable at runtime for overlay (Page renditions) |
**Gotchas:** name template does not support variables of type Table, Choice or Boolean. The Fields list is empty unless fields exist on the current or root document type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocpropgeneral.html

## Document type: Validation tab (document validation rules)
Document-level rules: page count check and/or business rule.
| Setting | Default |
|---|---|
| **Check the number of pages** | default Not stated; condition **At least** / **At most** / **Exactly** (default **Exactly**) |
| **No of pages (N)** | 1 |
| **Failure message** | "Every document of this type must have N pages" |
| Business rule (**New business rule validator** dialog: **Name**, **Business rule** list, input mapping, **Add**) | |
Business rule outputs to map: `IsValid` (Boolean), `ErrorMessage` (String). Inputs: document fields, System fields or static values; a table can be passed via a dynamic complex variable input.
**Gotchas:** document validation rules run only in the Document review activity, NOT in a Validation activity. A `CaptureDocumentService` SDK call made from the rule in a Classification or Extraction activity sees document data before the activity's updates. When a rule runs on the Transformation Server during validation, integration nodes such as Email and SharePoint do not work.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocpropvalidation.html

## Document type: Field validation tab and rule execution order
Field validation rules use a validation method (see Validation methods). Add via **Validation rules** > **New validation rule** dialog: **Name**, **Type** = **Business rule** / **Date** / **Inline rule** / **Regular expression** (default) / **Standard**.
Execution order (each step must pass): formatters on the field > single-field rules > multi-field rules the field is in. Multi-field rules live at document level, run in list order (reorderable) and are inherited by child document types. A failed business rule marks every field associated with the rule invalid.
**Gotchas:** system property `Sum` can be mapped as business rule input for Number table columns (sum of column; empty cells count 0). Same `CaptureDocumentService` caveat as document validation. Configure **Post validation handling** so settings such as "Always valid" are ignored for the field.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocpropfieldv.html

## Post validation handling (custom validation process map)
Plug a process map into standard validation (whichever component runs it: Capture Client, Transformation Server or Core Worker) to apply custom logic via the SDK.
**Where:** **Capture** > **Extraction groups** > document type > **Field validation** tab > **Post validation handling** (default Clear: the map is not executed even if set) > **Process map** list.
Handler requirements: synchronous process map with inputs Document ID (String) and list of field names (dynamic complex variable with exactly four columns):
| Column | Type | Table field | Non-table field |
|---|---|---|---|
| FieldId | string | table field ID | field ID |
| Name | string | column name | field name |
| TableRow | short | cell index; -1 for full table | -1 |
| TableColumn | short | (as TableRow) | |
Behaviour: a non-conforming map is rejected at assignment. Outputs are ignored. Runs always after standard validation. For full document validation all field names are passed. Capture forms reflect field changes automatically.
Runtime: a status (Valid, Forced Valid, Invalid, Confirmed) or error message set by the handler overrides the standard rule result; a field set valid is treated as passed until its value changes; multi-field rule results update accordingly; changed fields get `ExtractionConfident` = true. Expected API: `SetDocumentFieldStatus` (propagates status up the hierarchy). All CaptureDocumentServices APIs are batch aware.
**Gotchas:** calling SDK APIs that modify capture data from standard validation is unsupported ("at your own risk"). Post validation is NOT executed when validation is triggered via `ValidateAllDocumentFields`, `ValidateDocumentField`, `ValidateDocumentFields` (validation on document type + field data, no document object).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_egfieldspostval.html

## Document type: PDF generation tab
Document-type PDF settings used when a PDF Generation activity has no specific settings; configure here if the activity's source is a document field value. Properties: **Title**, **Subject**, **Author**, **Keywords** (each mapped to a document type field; may stay empty).
| Setting | Default |
|---|---|
| **Skip first page** | Clear |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocproppdf.html

## Document type: Forms tab
Associate **Validation**, **Verification**, **Scan** and **Document review** forms per document type; one form can serve multiple document types. Fields fill automatically when you generate or update a form with this document type (Build a document form).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocpropform.html

## Validation methods (overview)
Methods usable in validation rules of document and folder types: **Business rule**, **Date**, **Inline rule**, **Regular expression**, **Standard**. The best-practices guide has sections "Validation" and "Capture table input in a business rule".
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_validationmethods.html

## Validation method: Business rule
For complex logic. Document/folder variables are initialization parameters; a document-variable input can be mapped to the instance ID system property. Rule outputs required: Boolean (valid?) and String (runtime failure message).
Settings: **Type** = **Business rule**; **Rule makes uncertain extraction results valid** (Clear); **Business rule** list; map each input **Value** to document/system fields, dynamic or static.
Table example: rule Col 1 (No of items) * Col 2 (Price) = Col 3 (Subtotal) validates each row; a bad row marks that row's Col 3 invalid.
**Gotchas:** child documents/folders do not inherit (business-rule) validation rules. A field used in a business rule cannot be deleted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_validmethodbr.html

## Validation method: Date
Compares extracted dates against a reference date and period; optional formatter normalises the date first.
| Setting | Default |
|---|---|
| **Formatter** | e.g. **Default Date Formatter** (reformats before check and provides the DateValue property) |
| **Reference date** | **Today** (default) or **Fixed date** |
| **Check for period before reference date** | Clear; 0 Days when selected |
| **Check for period after reference date** | Clear; 0 Days when selected |
| **Allow empty fields** | Clear (empty = invalid) |
| **Rule makes uncertain extraction results valid** | Clear |
Test with **Test input text** + **Validate**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_validmethoddate.html

## Validation method: Inline rule (single-field and multi-field)
Validation logic defined in place, without a separate business rule validator.
- Single field: on the field's **Validation** tab; bound to that field.
- Multi-field: document type **Field validation** tab > **Validation rules** > **Type** = **Inline rule**.
| Property | Notes |
|---|---|
| **Name** | Mandatory, unique per document type |
| **Inputs** | At least two document fields; table fields not allowed |
| **Condition** | Expression evaluating true/false; may reference fields, field properties, document properties, supported built-in functions; sets `IsValid` of all inputs |
| **Failure** | **Error message** and/or **Error code** (from the error codes page) |
| **Validate** | Static syntax/type check required before save |
| **Test** | Test with sample values |
Execution: rules run in list order; a rule runs only if all preceding rules passed. Order: Formatters > Single-field > Multi-field. Inline rules run automatically during Scan (manual entry), Extraction and Validation (confirming). A failing multi-field rule marks all inputs invalid.
**Gotchas:** the built-in function list and expression grammar are Not stated in the docs on this page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_validmethodir.html

## Validation method: Regular expression
Default method. Pattern check; non-matching data is invalid.
Format settings (add icon): **Format** (predefined or custom), **Description**, **Error message** (default "Field item does not match any of the given expressions."), **Ignore case** (Clear), **Ignore blanks** (Clear), **Ignore characters**; then **Add**. Options: **Allow empty fields** (Clear), **Rule makes uncertain extraction results valid** (Clear). Test with **Test input text** + **Validate**.
**Gotchas:** regular expression dialect is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_validmethodregularexp.html

## Validation method: Standard
Length and character-set checks.
| Option | Default |
|---|---|
| **Rule makes uncertain extraction results valid** | Clear |
| **Check for minimum length** | Clear; 1 when selected |
| **Check for maximum length** | Clear; 10 when selected |
| **Restrict allowed character set** | Clear |
| **Define unallowed characters** | Clear |
| **Allow empty field if other options are chosen** | Clear; only available when a length/character option is selected |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_validmethodstandard.html
