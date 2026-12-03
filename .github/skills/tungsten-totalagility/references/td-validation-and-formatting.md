# Transformation Designer: validation and formatting

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Formatters: overview and management
- Amount formatter
- Date formatter
- Percentage formatter
- Assign a formatter to a field
- Project validation
- Field formatting and fixed values
- Validation in Transformation Designer: setup and sequence
- Validation methods: types and management
- Standard validation method
- Date validation method
- Regular expression validation method
- Invoice validation method (Invoice Field Validation)

## Formatters: overview and management
Formatters force a field value into a pattern. Every new project has a Date Formatter `DefaultDateFormatter` and an Amount Formatter `DefaultAmountFormatter`; two more types exist (Percentage, Script). Best practice: create new formatters instead of editing the defaults.
**Where:** **Project Settings** > **Formatting** tab.
| Default formatter setting | Default |
|---|---|
| **For date formatting** | DefaultDateFormatter |
| **For amount formatting** | DefaultAmountFormatter |
Actions: **Add** (opens **New Field Formatter**: Name + Type; names follow the Name conventions page), **Rename**, **Properties**, **Delete**.
Locators and evaluators that use formatters: Advanced Evaluator, Amount Group Locator, Invoice Header Locator, Line Item Matching Locator, Order Group Locator, Trainable Group Locator, Vendor Locator. A formatter can also be set on an individual field or table column.
All formatter windows have a test box: enter **Sample input text**, select **Format**; the output or the reason it cannot be formatted is shown.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Formatting/c_ManageFormatters.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Formatting/t_ManageFormatters.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Formatting/t_AddAmountFormatter.html

## Amount formatter
Normalises monetary amounts and currency.
| Setting | Default | Meaning |
|---|---|---|
| **Allow negative amounts** | Selected | Negative values valid. |
| **Require decimal point** | Selected | Input expected to have a decimal point. |
| **Allow 3 decimal places** | Cleared | Treat three decimals as fractions, not whole numbers. |
| **Allow empty field** | Cleared | Empty is valid; otherwise empty is invalid. |
| **Decimal symbol** | system default (OS of local computer) | |
| **No of decimal places** | 2 | 0 to 4. |
| **Currency** | | Add/Delete currency phrases found next to amounts; if no space separates amount and phrase, OCR joins them. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Formatting/t_AddAmountFormatter.html

## Date formatter
Converts all found dates to one format.
| Setting | Default | Meaning |
|---|---|---|
| **Month dictionary** | No dictionary | Dictionary converting month names to numbers. |
| **How to handle ambiguous date formats** | First valid date in list | Or: Nearest valid date from today / in the past / in the future. |
| **Min. year** | 1900 | |
| **Max. year** | 2100 | |
| **Treat two digit dates greater than** | 40 | 00-40 become 20XX, 41-99 become 19XX. |
| **Allow empty field** | Cleared | |
| **Ambiguous Date Formats** | | Ordered list of input formats (for example MM/DD/YYYY, DD/MM/YYYY); put the most likely first. |
| **Format** | DD/MM/YYYY | Output format. |
| **Date delimiter** | "." (rendered as `(Default:.)`) | Separator in output. |
| **Sample** | read-only | Example output. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Formatting/t_AddDateFormatter.html

## Percentage formatter
Like the amount formatter but with percentage interpretation rules; returns errors and warnings when rules fail and auto-corrects minor recognition errors.
| Setting | Default |
|---|---|
| **Decimal symbol** | system default |
| **Number of symbols after decimal** | 2 (0 to 4) |
| **Allow empty field** | Cleared |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Formatting/t_AddPercentageFormatter.html

## Assign a formatter to a field
Prerequisites: a formatter and fields exist. Procedure as written: Project Tree > class (view class contents) > field > choose a **Locator** for the field (populated with that locator's result in production) > adjust other field settings (saved automatically) > test with a document set > save project.
**Gotchas:** The page never names the formatter setting itself; it describes selecting a locator. See Gaps.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Formatting/t_AssigningaFormattertoaField.html

## Project validation
**Validate Project** (File menu) checks for inconsistencies and missing configuration; problems appear in the **Warnings** window: **Upgrade Warnings** (must be fixed manually, for example an obsolete table locator) and **Misc. Warnings** (malfunctions or missing definitions, for example a locator's dictionary is missing). Also checks use of licensed features; production use depends on the purchased licence.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_ProjectValidation.html

## Field formatting and fixed values
- Formatters normalise and validate extracted values: one per simple field, one per table column (applied to every detected row).
- Formatters also set `Double Value` (Amount and Percentage formatters) and `Date Value` (Date Formatter); the Script Formatter can set both. When the field's `DoubleFormatted` property is True, scripts can use `DoubleValue` / `DateValue` for calculations without reparsing text.
- Fixed value: set in field properties; replaces any locator mapping (mapping shows `<Default="Test Value">`), disables confidence and distance thresholds. Selecting a locator afterwards discards the fixed value.
- An XValue can be the fixed value: type `$(XValue key name)`; if the key exists its value is written, otherwise the field stays empty. Available XValues are in the Scripting Help.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_FieldFormatting.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_FixedValue.html

## Validation in Transformation Designer: setup and sequence
Validation is configured mostly outside Transformation Designer. Inside it you configure validation methods for the Order Group, Invoice Group and Amount Group Locators.
Steps: select a class in Project Tree; select each field and in the **Details** pane set validation thresholds for valid fields and **Require manual field confirmation** as needed; open Project Settings **Validation** tab; add methods; save.
Sequence in Transformation Server, per field after extraction:
1. Field formatters run; a failure marks the field invalid with an error message beside it.
2. If formatting succeeds, single field validation rules run one at a time until one fails.
3. If those succeed, multi-field rules for the document run, but only those where an associated field changed or needs validation (formatters run on associated fields if needed). A failing multi-field rule marks every associated field invalid.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/t_SettingupValidation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/c_ValidationSequence.html

## Validation methods: types and management
| Group locator | Available methods |
|---|---|
| Order Group Locator, Invoice Group Locator | **Standard Validation** (default), **Date Validation**, **Regular Expression Validation**, **Single Field Script Validation** |
| Amount Group Locator | **Multi Field Script Validation**, **Invoice Field Validation** |
**Where:** **Project** tab, **Configuration** group, **Project Settings**, **Validation** tab. Add (**New Validation Method** window: **Name**, **Type**), **Rename**, **Properties** (modify and test, **OK**), **Delete** (confirm **Yes**). Each single-field method is tested on its own (enter text in **Sample input text**, then **Validate**); Invoice and Multi-field methods are tested through the **Test Value** column.
Gotcha: in a sequence of methods, a method is not fired if the previous one failed, so an empty field can be invalid even with **Allow empty field** selected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/c_ValidationMethods.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/t_WorkWithValidationMethods.html

## Standard validation method
Restricts number and type of characters (for example a 16-digit card number; no digits in a name but allow a hyphen). For a distinct pattern, best practice is a Regular Expression validation instead.
| Setting | Default |
|---|---|
| **Check for minimum length** | Cleared; value 1 |
| **Check for maximum length** | Cleared; value 10 |
| **Restrict allowed character set** | Cleared; empty |
| **Define unallowed characters** | Cleared; empty |
| **Allow empty field** | Cleared; only available when another option is selected |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/t_AddStandardValidationMethod.html

## Date validation method
Compares extracted dates with a reference date and period; can reformat with a date formatter (example business rules: no invoices older than six months or newer than today).
| Setting | Default | Notes |
|---|---|---|
| **Date Formatter** | No date formatter | Reformats before the check and provides the field's `DateValue` property. |
| **Reference Date** | not stated | **Today** (processing date) or **Fixed Date** (list has multiple values only when several date methods use it). |
| **Check for period before reference date** | 30 | Days. |
| **Check for period after reference date** | 0 | 0 means dates must be on or before processing date. |
| **Allow empty field** | Selected | |
| **Sample input text** | | Test with **Validate**. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/t_AddDateValidationMethod.html

## Regular expression validation method
Pattern-based check; non-matching data is invalid and goes to a Validation user. A dictionary can be used inside a composite expression to avoid complex syntax.
| Setting | Default | Notes |
|---|---|---|
| **Format** | | One or more regex formats, or predefined formats. |
| **High performance** | Cleared | Only when a dictionary is used as a format; speeds up large dictionaries; dictionary's own settings then override this window's. |
| **Description** | empty | Per format. |
| **Error Description** | Field item does not match any of the given expressions | |
| **Ignore characters** | Cleared | |
| **Ignore case** | Cleared | |
| **Ignore blanks** | Cleared | |
| **Formats list** | | Table of formats. |
| **Allow empty field** | Cleared | |
Regex syntax rules: Not stated in these pages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/t_AddRegularExpressionValidationMethod.html

## Invoice validation method (Invoice Field Validation)
Defines how invoice amounts are calculated and taxes validated. The left pane lists predefined **Invoice Fields**; assign extraction fields only to these; leave a field empty if the document has no value.
**General** tab: **Supported Countries** (several allowed, but VAT and non-VAT countries cannot be mixed, for example not Germany with United States); **Amount Validation** (read-only formulas). Test via the **Test Value** column and **Validate**.
**Advanced**
| Setting | Default |
|---|---|
| **Allow field reconstruction for redundant fields** | Selected |
| **Fill empty fields with 0.00** | Selected |
| **Consider Total-only invoices as valid** | Selected |
| **Amounts can be rounded to the nearest multiple of** | 0.01 (range 0.01 to 1.00; maximum allowed rounding error) |
| **Allow tax calculation on reduced net amounts (UK or Belgium only)** | Cleared |
| **Tax Validation** | read-only |
- Rounding mode: a special rounding algorithm applies to all calculations (examples: Switzerland to 0.05, Sweden to 0.50) so rounded values do not cause validation errors.
- Field reconstruction (from redundant information):

| Field | Replaces incorrect value | Equation |
|---|---|---|
| SubTotal | No | = Total (if no tax amounts); = NetAmount0 + NetAmount1 + NetAmount2 + NetAmount3 + NetAmount4 - Postage - Packaging + Discount |
| NetAmount0 | No | = Total (if no tax amounts) |
| NetAmount1 | No | = Subtotal + Postage + Packaging - Discount (tax blocks 2-4 not present) |
| TaxRate 1-4 | Yes | = TaxAmount / NetAmount |
- Discount rates (UK or Belgium, setting selected): (NetAmount1 - Discount) * TaxRate1 = TaxAmount1, where Discount = NetAmount1 * DiscountRate; documents usually show only the discount or rate, not the reduced net amount.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/t_AddInvoiceValidationMethod.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/c_InvoiceFieldValidationandRoundingMode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/c_InvoiceFieldValidationandFieldReconstruction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/600_Validation/ValidationMethods/c_InvoiceFieldValidationandDiscountRates.html
