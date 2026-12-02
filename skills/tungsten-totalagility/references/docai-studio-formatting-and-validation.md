# DocAI Studio: Formatting and validation

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Field properties: basics, formatter, constraints, validation tab
- Field formatting and validation: model and execution order
- Inline formatters (simple and conditional)
- Inline validators (single-field and multi-field)

## Field properties: basics, formatter, constraints, validation tab
Edit per document type in bulk in **Configured fields** (open via **List of configured fields** or a field's **Properties**). Applies to user-defined and predefined types; AI tables have their own page.
Formatting options: a reusable global formatter (from **Settings** > **Field formatters** or imported from Advanced Studio) or an inline formatter (simple or conditional, this field only). Validation options: global validator (from **Settings** > **Field validators** or imported), field validation rules (document type), inline validator (single- or multi-field, this field only).

| Setting | Notes / default |
|---|---|
| **Name** | All types |
| **Type** | **Text** (default), **Date**, **Number**; drives constraints |
| **Keywords** | Suggested fields |
| **Description**, **Is this value located within a table?** (No) | Copilot fields |
| **Is bar code**, **Bar code type** | Bar code fields; **Select All** if type unknown |
| **Fuzzy lookup field** | Database fields, read-only |
| Formatter | Default none; or **Edit inline formatting rule**; not for bar codes |
| **Is mandatory** | Cleared |
| Text constraints | **Minimum character length**, **Maximum character length**, **Define allowed characters**, **Define restricted characters** (literal lists, no separator); all cleared |
| Date constraints | **Reference date** (default Today), **Period before reference date**, **Period after reference date** (days) |
| Number | No constraints |
**Validation** tab: **Require manual field confirmation** (cleared), **Always valid** (cleared; valid even when empty), **Validators** table: **Add** > **Add field validators** window, **Local** tab (rules from field validation rules) and **Global** tab > **Done** > **Save**.
**Gotchas:** formatting and validation run during extraction on training documents and testing on test documents; the formatted value is shown and the original appears in the tooltip with any validation message. Only global and inline validators can be added in properties. Local (field validation rule) validators cannot be edited here; deleting one from a field deletes the whole rule. Validators are not supported for bar code fields. If formatting misbehaves, test the formatter with the extracted value.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_FieldProperties.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EditFieldProperties.html

## Field formatting and validation: model and execution order
Applies to user-defined and predefined types, configured in field properties.
- Formatters always run before validators; if a formatter fails, validation is skipped for that field.
- One formatter per field: either a global formatter (created in DocAI Studio **Settings** > **Field formatters** or imported from Advanced Studio; date, amount, percentage or predefined business rules; available to all solutions) or an inline formatter (field only, all license tiers).
- One or more validators per field: global validators (DocAI Studio-created ones are limited to date and regular expression; Advanced Studio ones can be imported), field validation rules (predefined business rules, per document type), inline validators (all tiers).
- Formatting and validation are disabled for all tables in predefined types.
**Gotchas:** many predefined types already format dates for their locale (international YYYY-MM-DD, USA MM-DD-YYYY). Your formatter receives the already formatted value, so e.g. to reformat StatementDate on a USA - BankStatements document your date formatter must list MM-DD-YYYY in its "Ambiguous date formats" setting, otherwise it errors. Original vs formatted value is visible in field details.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_FieldValidation.html

## Inline formatters (simple and conditional)
Field-level, non-reusable formatting rules stored with the extraction group, built in DocAI Studio without Advanced Studio. For Standard tier they are the only way to make custom formatting. They run on training-document extraction, manual entry during scan, automatic extraction, and validation when confirming field updates. Syntax reference given by the docs: Microsoft .NET "formatting types" documentation.
**Where:** **Fields** > field menu > **Properties** > Formatter section > **Edit inline formatting rule**.
Simple: **Formatting** = **Simple** (default); **Format expression** (mandatory; may reference other fields, document properties and functions; build via right-click menu or operator buttons; rule editor documented in Advanced Studio help); **Failure** (mandatory): **Error message** or **Error code** (codes from **Settings** > **Error codes** or Advanced Studio). **Validate** (invalid formatters cannot be saved), **Test** > **Test inline formatter** > **Value** > **Run Test**, then **Save** in field properties. Remove with **Close inline formatting rule panel**.
Example: `ToTitleCase(Name(Field))` turns FELICITY JONES into Felicity Jones.
Conditional: **Formatting** = **Conditional** > **Conditional rules** > **Add** > **Conditional formatting** window: **Name** (unique, mandatory), **Condition** (mandatory), **Format** (mandatory), **Failure**. Rules evaluate top-down; first match wins; no match leaves the value unformatted and valid, so end with a `TRUE` catch-all. Example rules: condition `CountryCode(Field) = "US"` with format `FormatDate(Date(Field), "MM/DD/YYYY")`, then UK/FR/DE to DD/MM/YYYY, then `TRUE` to YYYY-MM-DD.
**Gotchas:** one formatter per field (one simple formatter, or several conditional rules); not for bar codes; disabled for predefined-type tables. Fields referenced by an inline formatter cannot be deleted until the reference is removed; renaming updates references automatically.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_InlineFormatters.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CreateSimpleInlineFormatter.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CreateConditionalInlineFormatter.html

## Inline validators (single-field and multi-field)
Non-reusable validation rules stored with the extraction group. For Standard tier, the only way to go beyond regular-expression and date validation. Same execution points as inline formatters; run after formatters; run in list order, each only if earlier ones passed.
Single-field: **Fields** > field **Properties** > **Validation** tab > **Add field validator** > edit icon > **Inline validator**: **Name** (unique per field), **Condition** (may reference fields, field properties, document properties, built-in functions; AND/OR), **Failure** (**Error message** / **Error code**). **Validate** (syntax and type errors block save), optional **Test** (**Value**, **Run Test**), **Save**; listed with type Inline. Input is always the field it is created on; only that field is marked invalid.
Example: `Length(CustomerID(Field)) = 12 AND IsNumericString(CustomerID(Field))`
Multi-field: **Field validation rules** > **Add a field validation rule** > edit icon: **Name** (unique per document type), **Inputs** (at least two, no table fields; applied automatically to all inputs), **Condition**, **Failure**; all inputs are marked invalid on failure.
Examples: `IsAfter(DueDate(Field), InvoiceDate(Field))`, `Equals(ShippingCountry(Field), SupplierCountry(Field))`
**Gotchas:** not for bar code fields; table fields cannot be MF inputs; disabled for predefined-type tables; referenced fields cannot be deleted until the reference is removed (renames update automatically).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_InlineValidators.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CreateSingleFieldInlineValidator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CreateMultiFieldInlineValidator.html
