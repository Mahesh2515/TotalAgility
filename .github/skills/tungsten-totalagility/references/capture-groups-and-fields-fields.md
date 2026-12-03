# Capture groups and fields: Fields

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Field groups (document type)
- System field group for documents (system properties)
- Fields (concept)
- Add fields to a field group; field types; field system properties; deleting fields
- Document field: General, Verification and Analytics properties
- Document field: formatter settings (predefined and inline formatting rules)
- Document field: verification settings
- Document field: Validation tab (validators and inline rules)
- Table fields and columns
- Field formatters (overview, add, maintain)
- Date formatter
- Amount formatter
- Percentage formatter
- Business rule formatter
- Field validators (global, reusable)
- Field zoom settings
- Ch. 8 Capture: Field formatters, Field validators, Field zoom settings

## Field groups (document type)
A field group is a collection of fields. Every document type has a pre-installed System field group (visible only when consuming document type fields in Advanced Studio, not when maintaining the document type).
**Where:** select a document type > **Field group** on the Design bar; default `Field Group 1`.
| Setting | Notes |
|---|---|
| **Name** | |
| **Resource access** | Groups/individuals that can access the field group at runtime |
| **Mask hidden field's image location** | Masks words for fields in the group |
**Gotchas:** masking loses effectiveness when users can change the document type. Deleting a field group deletes its fields.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_egfieldgrp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egfieldgrpnew.html

## System field group for documents (system properties)
Predefined document properties usable in processes (e.g. decisions, activity inputs).
| Property | Type | Meaning |
|---|---|---|
| Bar codes | Data object | Map to a Data object variable with "Document bar code" value |
| Classification confident | Bool | Route low-confidence documents |
| Classification results | Complex | All classification results |
| Created at / Last accessed at / Locked at | Date | |
| Error description | String | Runtime document validation error |
| Extension names | Array | Extensions on the object |
| Fields | Complex | Field data |
| File name | String | Email attachment file name |
| Has rejections | Bool | Any rejected documents/pages |
| Image processing all pages detected blank | Bool | |
| Image processing blank pages removed count | Short | |
| Instance ID | String | Runtime document ID |
| Is locked / Is read only / Is reclassified | Bool | |
| Locked by | String | |
| Mime type | String | MIME type of the document |
| Name | String | |
| No of pages | Long | |
| Online learning comments / options | String / Short | |
| Original ID / Original type ID / Original type ID before redirection | String | redirection set in Transformation Designer |
| Pages | Complex | |
| Parent ID | String | Parent folder ID |
| Patch codes | Complex | |
| Rejected / Rejected by failure | Bool | by failure = exception in Transformation Server |
| Rejection reason | String | |
| Review forced valid (Boolean) / Review forced valid reason (String) / Review valid (Bool) | | set during document review |
| Separation proceeded, Validate all performed | | Unused |
| Source file ID / Source file type | String | |
| Type / Type ID | String | |
| Type version | Double | Extraction group version |
| Valid / Verified | Bool | |
| Variant ID / Variant name / Variant version | String / String / Double | Applied document variant |
Collection properties: `Document.ClassificationResults` (Confidence Double, Document Type Id String, Result Type Integer), `Document.fields` (Field Id, Field Name, Table Column Index, Table Row Index, Field Value Object), `Document.Pages` (Page Id), `Document.Barcodes` (JSON-like `DocBarcodes` array of PageId, PageIndex, Barcodes), `Document.Patchcodes`.
**Gotchas:** No of pages is described as "pages in the runtime folder" on a document property (doc wording).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egfieldgrpsystem.html

## Fields (concept)
A field group contains fields; a child document type inherits field groups with their fields and properties. Assign formatters to field data types to report consistent values, especially dates.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_egfields.html

## Add fields to a field group; field types; field system properties; deleting fields
**Where:** open extraction group, select field group > **Field** on the Design bar (default name `FIELD1`), or pick a type from the **Field** list on the Design bar. Field types: Text, Boolean, Choice, Table, Date, Number.
System properties of a document field (visible only when consuming the field in a process/activity):
| Property | Type | Meaning |
|---|---|---|
| Confidence | Double | Field confidence |
| Date value | Date | Date fields |
| Double value | Double | Number fields |
| Error description | String | Field validation error |
| Extraction confident | Bool | False (with IsValid False) when the field's Required manual field confirmation property is on; ignored when validating a Scan create new job form or a Scan-activity form |
| Field alternatives | Complex | Alternative values |
| Forced valid | Bool | Manually set valid |
| Height / Left / Top / Width | Double | Field zone on the image |
| Page Index | Double | Page the field was extracted from |
| Preserve | Bool | Keep field data during extraction or reclassification to a type with the same field name |
| String tag / Tag | String / Double | Free data |
| Suppress training / Training needed | Bool | |
| Use for statistics | Bool | |
| Valid / Verified | Bool | |
| Valid value | String | Formatted and validated value |
| Value | String | Text value |
Deleting a field: deleting and regenerating the form removes the field and its capture actions. If a normal form action uses it, deletion clears the mappings (reconfigure them). If business rules, inline rules or other validation/formatting rules use it, you must remove the reference or rule first.
**Gotchas:** naming/sequence best practices are in the Best Practices Guide (Extraction and Classification Group design > Fields).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocfieldsnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egfieldsprop.html

## Document field: General, Verification and Analytics properties
**Where:** select field > properties panel **General** / **Validation** tabs.
| Setting | Default | Notes |
|---|---|---|
| **Name** | | Field ID. Renaming then regenerating the form keeps the old name on the form; rename + type change + regenerate creates a new field and capture actions; normal form actions using it lose mappings |
| **Display name** | | Shown on generated forms |
| **Description** | | Optional |
| **Type** | | Text, Boolean, Choice, Table, Date, Number |
| **Data source** | **Static** | **Static** or **Lookups** |
| **Restrict to choice list values** | | Choice only; validates against choices |
| **Default value** | | Devices can use macros (Macros for devices) |
| **Allow empty field** | | Empty value is not marked invalid by formatting; not available for Choice |
| **Static choice values** | | Choice only |
| **Formatter** | | Predefined formatter or inline formatting rule |
| **Include in analytics** | Selected | Sends value, confidence, change ratio, validity to Tungsten Analytics for TotalAgility |
| **Include history of field changes** | Clear | Needs Include in analytics |
| **Mask field values** | | Analytics shows asterisks; actual values never written to the analytics DB; needs Include in analytics |
Choice: generates a combo box; inherited choices cannot be deleted (default can change, choices can be added). Table: columns of Text, Boolean, Date, Number, Choice; predefined columns such as Position, Quantity, Description, UnitPrice; no verification settings.
On extraction with empty fields: text box, date and dropdown appear empty, check box appears selected; empty values are not validated against choices.
**Gotchas:** if field1 has a formatter depending on field2's input, field1's formatted value may not be passed to field2's formatter.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egfieldspropgeneral.html

## Document field: formatter settings (predefined and inline formatting rules)
**Where:** field **Formatter** field: pick a predefined formatter (Date, Percentage, Amount, Business rule), or the add icon for an inline rule.
Inline formatting options:
- **Simple** (default): **Format expression** (toolbar gives operators; right-click the rule editor to insert fields or functions); **Failure** = **Error message** / **Error code** (from the error codes page).
- **Conditional**: multiple rules, each with **Name**, **Condition**, **Format**, **Failure**; **Add** for more. Evaluated in display order; first match applies and the rest are skipped; if none match, the value is unchanged and the field is set valid.
**Validate** checks syntax at design time; **Test** runs sample data. Delete icon removes the inline rule.
**Gotchas:** expression grammar and function list are Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egfieldspropformatter.html

## Document field: verification settings
Fields (not tables) can require verification before release to a back-office system.
| Setting | Default |
|---|---|
| **Display field for verification** | Clear |
| **Verification mode** | **Confirm** (default), **Blind double keying**, **Read-only** |
| **User may change field value** (Confirm mode) | user can edit by default |
| **Show field values if no match** (Blind double keying) | Clear |
Confirm: operator accepts data with a key press. Blind double keying: field shown empty, operator rekeys from the image; compared to the value from the last module before verification; mismatch shows a message. Read-only: not editable.
**Gotchas:** Table type does not support verification. Blind double keying is meant only for advanced users.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocfieldverifysettings.html

## Document field: Validation tab (validators and inline rules)
**Where:** select field > **Validation** tab.
| Setting | Default | Notes |
|---|---|---|
| **Override parent rules** | Clear | Inherited fields only |
| **Require manual field confirmation** | Clear (inherits parent value) | For fields needing exact accuracy |
| **Always valid** | Clear (inherits parent value) | |
| **Validators** (**Add field validators** dialog) | | **Local** / **Global** tabs, **Add all**, **Selected items**, **Remove all**, **Done**; or create an inline rule |
Inline single-field rule: **Name** (unique per field), **Condition** (true/false sets `IsValid`; may use other fields, field properties, document properties, built-in functions, AND/OR), **Failure** (**Error message** / **Error code**), **Validate**, **Test**. Reorder rules with the arrows; runtime follows that order.
**Gotchas:** a hidden or read-only table cell can block completing a Validation activity, because a newly added row marks all its cells invalid. Fix: make the hidden field "Always valid", or add validation rules for the "Add table row" event that set the cells valid.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egfieldspropvalidation.html

## Table fields and columns
**Where:** field **General** > **Type** = **Table**; select the field > **Column** on the Design bar.
Custom column (**Predefined column** cleared, default): **Name** (default Column1), **Display name** (runtime column header), **Description**, **Type** (default Text; Text, Boolean, Choice, Date, Number), **Default value** (not for Choice), **Data source** (**Static** / **Lookups**), **Static choice values** (**Name**, **Value**, **Add**, **Default** check box), **Restrict to choice list values** (Clear).
Predefined column: **Column** list (default **Position**; e.g. Quantity), **Name**, **Display name**, **Description**, **Default value** (default 0).
Other: **Allow empty field** (Clear), **Formatter**, **Mask image in verification** (masks page image for fields hidden in Verification with OCR coordinates), **Include in analytics** (Selected), **Include history of field changes**, **Mask field values** (Clear; needs Include in analytics), column **Validation** tab.
**Gotchas:** the page describes Mask field values as "display the field on the form", which conflicts with its analytics masking meaning (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egfieldstablefieldadd.html

## Field formatters (overview, add, maintain)
Formatters force extracted field content into a consistent format (e.g. "1,500.00" to 1500). Types: Amount, Date, Percentage (single-field), Business rule (single- or multi-field, dependent formatting). Inline formatting rules are field-specific and not reusable. Defaults shipped: `DefaultDateFormatter` and `DefaultAmountFormatter` (listed in the UI as **Default Amount Formatter** and **Default Date Formatter**). A field (including table columns, document or folder) has only one formatter.
**Where:** **Capture** > **Field formatters** > **New** > **New field formatter**: **Category** (working category default), **Type** = **Date** (default) / **Amount** / **Percentage** / **Business rule**.
Maintain: open > **Edit field formatter**; **Copy** (name CopyOf_ plus the name); **Delete**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_fieldformat.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldformatteradd.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldformatmaintain.html

## Date formatter
| Setting | Default |
|---|---|
| Date detection **Type** | **First valid date in list** (others: **Nearest valid date from today**, **Nearest valid date in past**, **Nearest valid date in future**) |
| **Year range** | Min 1900, Max 2100 |
| **Treat two digit dates greater than** | 40 (00-40 -> 20XX, 41-99 -> 19XX) |
| **Allow empty field** | Clear |
| **Month dictionary** | Lines `MonthName;MonthNumber`, one per line, case-insensitive; non-matching lines ignored; full names tolerate up to two OCR errors, three-letter abbreviations one; put likely entries first |
| **Ambiguous date formats** | Move formats (e.g. MM/DD/YYYY, DD/MM/YYYY) from Available to Selected; order = evaluation order |
| Output **Format** | DD/MM/YYYY; two-digit year formats also available |
| **Date delimiter** | `.` |
| **Sample** | Read-only preview |
Test: **Sample input text** + **Test** shows **Formatted text**.
**Gotchas:** the doc's test example (delimiter "_" giving 11-06-2015) is inconsistent (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldformatterdate.html

## Amount formatter
Reads characters as digits (I=1, S=5, Z=2, O=0).
| Setting | Default |
|---|---|
| **Allow negative amounts** | Selected |
| **Require decimal points** | Selected |
| **Allow 3 decimal places (1.000 ->1.000.00)** | Clear |
| **Allow empty field** | Clear |
| **Currency** | Currency phrases (add icon, name, **Add**) |
| **Decimal symbol** | `<system default>` (local OS) |
| **No. of decimal places** | 2 (range 0-4) |
| **Thousands separator** | Clear |
| **Separator symbol** | `<System.Default>`, comma, full stop |
Test example: 3 decimals + EUR + 28678 gives "28678.000 Eur".
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldformatteramt.html

## Percentage formatter
| Setting | Default |
|---|---|
| **Decimal symbol** | `<system default>` |
| **No. of decimal places** | 2 (0-4) |
| **Allow empty field** | Clear |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldformatterpercentage.html

## Business rule formatter
Formatting by a business rule, with optional extra inputs for dependent formatting.
**Where:** **Type** = **Business rule** > **Business rule** list, or **Create new business rule** link (**Name**, **Return data type**, **OK**: creates a rule with correct parameters and a synchronous node).
Required parameters:
| Direction | Parameter | Type |
|---|---|---|
| Input | `FieldText` | String (existing text) |
| Input | any extra | any |
| Output (in this order) | `IsValid` | Boolean |
| Output | `ErrorMessage` | String |
| Output | `FormattedText` | String |
| Output | `FormattedValue` | Boolean/Numeric/Date (matches field type) |
**Allow empty field**: clear = all inputs must have values. Test via **STR** field, result in **Target text**.
**Gotchas:** dependent formatter caveat: field1's formatted value may not reach field2's formatter.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldformatterbr.html

## Field validators (global, reusable)
Define validators once and reuse on document type and folder type fields (they appear on the field **Validation** tab's Global list).
**Where:** **Capture** > **Field validators** > **New** > **New field validator**: **Name** (unique), **Category** (working category default), **Type** = **Date** / **Regular expression** (default) / **Standard** (no Business rule or Inline rule), **Rule makes uncertain extraction results valid** (Clear).
Maintain: **Edit field validator**; **Copy** (CopyOf_ plus the name); **Delete**.
**Gotchas:** a validator assigned to any folder type or extraction group field cannot be deleted until unassigned everywhere.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_fieldvalidator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldvalidator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldvalidmaintain.html

## Field zoom settings
Auto-zoom area per document field in capture viewing. With a zone: zoom level or zoom to the field zone. Without a zone: page to go to and area (e.g. top 20%).
**Where:** **Capture** > **Field zoom settings** > **New** > **Add field zoom settings**: **Document type**; fields grouped **Field with coordinates** / **Field without coordinates**.
| Group | Settings |
|---|---|
| With coordinates | **Enable** (header = all), **Zoom level** (100) or **Zoom to fit** |
| Without coordinates | **Enabled**, **Zoom level** (doc says default 1, then 100), **Select page** = **Page** / **Last** / **Current**, **Zoom level** or **Zoom to fit** |
**Gotchas:** how to set the area percentage (top 20% etc.) is described in the concept but no setting for it appears in the procedure: Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_fieldzoomsettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_fieldzoomsetting.html

## Ch. 8 Capture: Field formatters, Field validators, Field zoom settings
- Field formatters force extracted field contents into a consistent format (Amount formatter turns 1,500.00 into 1500). Amount, Date and Percentage are single-field formatters; Business rule can be single- or multiple-field. Defaults: `DefaultDateFormatter` (date order and output format) and `DefaultAmountFormatter` (default currency and decimal symbol). Assignable to document or folder type fields including table columns; one formatter per field (Date, Amount, Percentage, Business rule, or an inline formatting rule). Inline formatting rules are field-specific and non-reusable (simple and conditional). Best practice: "Formatting" in the Best Practices Guide.
- Field validators: defined globally, reused at field level of document and folder types.
- Field zoom settings per document field: with zones, auto-zoom relative to zone size or a set zoom level; without zones, choose the page (1st, last, 3rd...) and area (top 20%, bottom-left 15%...).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
