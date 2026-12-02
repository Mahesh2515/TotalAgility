# DocAI Studio: Extraction

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Fields menu: enable extraction and the Extraction page
- Field name rules
- Suggested fields (key-value pairs)
- Copilot Auto Extract fields (overview)
- Copilot Auto Extract: writing descriptions and inferred fields
- Copilot Auto Extract: manual fields and proposed fields
- Lasso fields and bar codes
- Table fields: detected tables, AI table fields and predefined table fields
- Manage, view and improve extraction fields
- Fuzzy lookups (sources and lookups)
- Edit AI table field properties and bulk delete fields
- Test field extraction
- Extraction accuracy: concept and enabling
- Extraction accuracy: marking test documents, calculating, reading results

## Fields menu: enable extraction and the Extraction page
**Where:** **Fields** > toggle **Define fields and teach the system to extract data from your document types** to Yes (default No). Required for both user-defined and predefined types.
Extraction page: left = documents and fields pane (one collapsible section per type; first expanded); right = document viewer (first document shown). Panes resizable.
Per-type toolbar on the left:

| Setting | Notes |
|---|---|
| **List of configured fields** | All fields for the type |
| **Show fields** | On by default; scroll between samples |
| **Pause extraction** / **Resume extraction** | Adding a field re-extracts all fields; pause while adding many; recommended with Copilot Auto Extract to save AI tokens; disabled for predefined types |
| **Add AI table field** | Only when table detection is enabled |
| **Enable table detection** / **Disable table detection** | Disabled for predefined types |
| **Add Copilot Auto Extract fields** | Disabled for predefined types and test documents |
| **Configure Fuzzy Lookups** | Disabled for predefined types |
| **Field validation rules** | Disabled for all tables in predefined types |
Tabs per type: **Fields**, **Tables**, **Auto Detected Tables** (predefined table fields appear under Tables).
Viewer toolbar: **Previous Page**, **Next Page**, **Best Fit**, **Fit to width**, **Zoom in**, **Zoom out**, **Hide suggested fields** / **Show suggested fields** (default shown; key yellow, value blue; disabled for predefined types and test documents), **Full screen**, **Exit full screen**. Scroll to zoom; Shift to pan. Selected field highlighted green.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_FieldExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureFieldExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_DocumentToolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_DocumentViewerToolbar.html

## Field name rules
Every field needs a unique, mandatory name (suggested fields prefill it). A display name is used in production; a technical name is derived: lowercase converted to uppercase, allowed non-letters and spaces converted to underscores. Display names that collapse to the same technical name are rejected (e.g. "Account-Number" and "Account Number").
Restrictions: cannot start with a number; must not contain a less-than sign followed later by a greater-than sign (HTML/XML/XSLT tag check); a letter must follow the at sign; no number after a mathematical operator (+-/*=).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_FieldNames.html

## Suggested fields (key-value pairs)
A separate pre-trained AI engine finds key-value pairs (key yellow, value blue; extracted value green). Not available for predefined types or test documents.
**Where:** **Fields** > select a document > optionally **Pause extraction** > click a pair > **Add suggested field**.

| Setting | Notes |
|---|---|
| **Selected text** | Read-only recognition text (useful for formatter, length and character rules) |
| **New or existing** | **New field** (default; forced for first field) or **Existing field** (adds another sample of an existing field to improve it) |
| **Name** | Prefilled from the key |
| **Keywords** | Prefilled; semicolon-separated label variants |
**Save** trains the type automatically; if the circle is orange add the field on more documents; finish with **Resume extraction**.
**Gotchas:** keyword matching is case-insensitive; empty keywords are dropped; the characters `./\"!?':-_` are stripped from results to improve matching. Solutions created before TotalAgility 8.0.0 get no suggested-field data for existing documents: re-upload them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_SuggestedFieldExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_KeyValuePairExtraction.html

## Copilot Auto Extract fields (overview)
LLM extraction from natural-language descriptions, no scripts or training. Two modes: manual bulk descriptions (best for few fields; can extract inferred data not printed on the page) and Copilot proposed fields (a training document is sent and a rated list of fields with names, data types, location and descriptions comes back; best for many fields).
**Gotchas:** max 100 pages sent to the Copilot engine; field names max 50 characters; descriptions max 300 characters; best for Western languages (Chinese and right-to-left not guaranteed); disabled for predefined types and test documents; combinable with other methods; hide suggested fields if their highlighting confuses (add suggested fields first).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_CopilotAutoExtractFields.html

## Copilot Auto Extract: writing descriptions and inferred fields
The description is what the LLM uses to locate data, read literally.
Do: simple words and sentences (no questions or instructions); be specific; include expected value lists; state the output format and what to return when nothing is found (e.g. "If no value is found, return Unknown"); stay on data related to the document.
Stated limitations: cannot do mathematics; cannot count (e.g. "in the first 30 words"); does not know the current date (date comparisons fail); does not know pixel positions (no "upper right", "directly above"); cannot read external resources such as a URL; when a description matches two items only the first is returned (be more specific or create two fields).
Good: SSN "Social Security Number of the person submitting the form"; Due Date "...in the format of YYYY/MM/DD". Bad: approval decisions (needs internal process knowledge), largest amount or age (maths or current date), ambiguous "previous balance" on multi-account statements, questions or commands as descriptions.
Inferred or derived fields: values not printed but deducible from the text (utility type, document language, country or ISO code from an address, currency symbol or code, time zone). Highlights rarely point at a useful location; success drops as more inference is needed; only the first of several values is returned. Format instructions can go in the description (decimal places, currency symbol, code format).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_GuidelinesForDescriptions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_InferredOrDerivedFields.html

## Copilot Auto Extract: manual fields and proposed fields
Prerequisites: a user-defined document type, training and test documents uploaded, field extraction enabled.
**Where:** **Fields** > select a document > **Pause extraction** (each AI call costs money) > optional **Hide suggested fields** > **Add Copilot Auto Extract fields**.
Manual: **Add field** adds a row:

| Setting | Notes / default |
|---|---|
| (check box) | Selected = extracted in production; clear to exclude |
| **Name** | Field name rules apply |
| **Description** | What to extract |
| **Type** | **Text** (default), **Date**, **Number** |
| **In table** | Default No; location hint only, does not restrict where the value is found |
Proposed: drop-down next to **Propose Copilot fields** > **Select page range** = **Current page** or **Custom range** (default 1 to 10; documents over 10 pages send only the first ten) > **Apply**. Returned list has **Name**, **Description**, **Type**, **In table**; select the ones to keep.
Finish with **Save**: fields go on the **Fields** tab, values are highlighted, training circle shows confidence (orange = add the field on more documents). Highlights may be off for inferred values. Remove rows with **Delete**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CopilotAutoExtractFieldExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CopilotAutoExtractSuggestedFields.html

## Lasso fields and bar codes
Use lasso when suggested fields fail (no label) or Copilot results vary. Not possible on predefined types.
**Where:** **Fields** > document > optional **Pause extraction** > **Hide suggested fields** > drag a lasso (Esc cancels) > **Add field** window: **Selected text** (read-only), **New or existing** (**New field** / **Existing field**), **Name** > **Save**.
Bar codes: hover a bar code; if highlighted yellow select **Add bar code field**. Prefilled and locked: **Selected text**, **New or existing** = **New field**, **Is bar code** selected, **Bar code type** recognized. Enter **Name**, optionally formatting/validation in advanced settings, **Save**.
**Gotchas:** for bar codes: not trainable; must appear in recognition results; only by lasso (not suggested or Copilot); one field per bar code type per document type (e.g. one Code 39 and one QR Code); not on test documents or predefined types.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_LassoFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_LassoFieldsManuallyForExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_LassoBarCodes.html

## Table fields: detected tables, AI table fields and predefined table fields
Table detection runs after recognition on its OCR output (Tungsten table detection by default; Azure detection when **Tungsten with Layout** and **Use for table detection** are set).

| Kind | Applies to | Field created? | Formatting/validation | In workflow |
|---|---|---|---|---|
| Detected tables | User-defined | No; export only (JSON usable downstream); shown on **Auto Detected Tables** | No | Not reviewable unless converted |
| AI table fields | User-defined; need table detection and a description of table and columns | Yes, on **Tables** tab | Yes, table and columns | Users fully interact |
| Table fields | Predefined only | Yes | No | Users fully interact |

Enable detection: **Fields** > user-defined type > **Enable Table Detection** (per document type, not solution-wide; icon shows pressed, tooltip becomes **Disable table detection**). Off by default; once on, all detected tables are in production extraction results.
Add AI table field: **Add AI table field** > **Table name** (mandatory, unique), **Description**; Advanced: **Lines after each table** (default 2), **Lines before each table** (default 2), **Number of Pages to consider** (default 10; 0 = all pages). Columns via **Add an AI table column**: **Column name** (mandatory), **Description** > **Add**; edit, delete, reorder with **Move AI table column up** / **Move AI table column down**. **Save** runs detection; a link shows detected row count.
Convert detected table: **Auto Detected Tables** tab > table > **Add as AI table field** (name and columns prefilled, description and advanced settings default) > **Save**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_TableFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AddAnAITableField.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureTableExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AddDetectedTableAsAITableField.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_createsolution.html

## Manage, view and improve extraction fields
Field row menu (user-defined types): **Properties** (opens **Configured fields**), **Move Up**, **Move Down**, **Delete** (permanent).
Field type icons (each field's type is shown by its icon):
| Extraction type | Icon |
|---|---|
| **Trained fields** (lasso) | add selection |
| **Suggested fields** | add selection (same icon name as trained fields) |
| **Copilot fields** | icon not named in the help |
| **Bar code fields** | icon not named in the help |
| **Database fields** (added and populated via a database lookup) | database |
| **Table fields** | icon not named in the help |
Confidence circle: green ≥75%, orange <75%, grey = no result. Adding a field retrains all fields on the document. Selecting a field highlights it green (Copilot fields may not highlight); selecting a table fills the **Tables** tab, with two buttons to move between tables (icons not named in the help; disabled when the document type has only one table).
Improve using existing fields: when adding a lasso or suggested field, set **New or existing** = **Existing field** and pick the field from **Name** to add another sample on a different document (useful when layouts or keywords differ). Only lasso and suggested fields can be referenced, not Copilot or table fields. To add a new keyword, add the sample first then edit the field.
Predefined types: fields fixed (no add/remove); most properties and formatting/validation editable except for table fields. Field details are in the DocAI Accelerators help.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ManageExtractionFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ViewExtractionFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AddAdditionalFieldsBasedonExistingFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_FieldExtractionForPreconfiguredDocumentTypes.html

## Fuzzy lookups (sources and lookups)
Populate fields from the best-matching record of a CSV/text source, found by fuzzy search over the document's recognized text. Fields from a lookup are not extracted from the page.
**Where:** (source) ribbon **Settings** > **Processing** > **Fuzzy Lookup Sources** > **Add Fuzzy Lookup Source** (tabs **Settings** and **Columns**, preview of first 20 records).

| Setting | Default / notes |
|---|---|
| **Name** | |
| **Source CSV/Text** | **File** (*.csv or *.txt via **Browse**; manual update only) or **URL** (**Configure URL**: **URL**, **Anonymous Auth** default selected else **User name**/**Password**; must be reachable by the TotalAgility server; **Live Update** for automatic refresh) |
| **Convert text to lowercase** | Selected |
| **Use first row as column headings** | Selected |
| **Field delimiter** | ; (semicolon); **Tab** option default cleared |
| **Word separation** | space, hyphen, comma; **Tab** cleared, **Space** selected |
| **Ignore characters** | . " ' ! ; **Space** option cleared |
Columns tab: edit **Display name**; clear **Search** for columns never printed on documents. **Add**.
**Where:** (lookup) **Fields** > user-defined type > **Configure fuzzy lookups** > **Add fuzzy lookup**: **Name**, **Lookup Source**, **Field Mapping** (none selected by default; edit **Document Field** names), **Validation form** > **Allow lookup** (default cleared) adds a search button: **Button text**, **Display location** (**Above field** default, **Top of form**, **Bottom of form**), **Initial search text**, **Limit search results** (10), **Show confidence** (selected), **Dialog width** (75%), **Dialog height** (450px), **Results columns** (all shown; **Show** column). **Done**, **Save**. Mapped fields appear with a lookup icon (Database fields), syntax `<Fuzzy Lookup>:<Field Name>`.
**Gotchas:** a character can serve only one of the roles field delimiter, word separation character or ignored character; an in-use source cannot be switched to a file/URL with different structure or column order; deleting an in-use source removes the lookup and its fields everywhere; with **Live Update**, a structure or column-order change in the web file causes a runtime error and everything must be reconfigured.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_FuzzyLookups.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AddAFuzzyLookupSource.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CreateAFuzzyLookup.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EditFieldProperties.html

## Edit AI table field properties and bulk delete fields
**Where:** **Fields** > **List of configured fields** or the AI table field's **Properties**. Each column is listed separately.
Table level: **Table name**, **Description**, Advanced: **Lines after each table** (2), **Lines before each table** (2), **Number of Pages to consider** (10; 0 = all).
Per column: **Column name**, **Description**, **Formatter** (default **No formatter**; built-ins **Default Amount Formatter**, **Default Date Formatter** which is auto-selected when type is Date), **Require manual field confirmation** (cleared), **Always valid** (cleared), **Validators** (global or inline via **Add field validators**, **Global** tab, **Done**, **Save**).
Validation errors show an error icon on the column header and a red cell with a tooltip message.
Bulk delete: same window, tick field check boxes (header box selects all) > **Delete** (disabled when nothing selected).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EditAITableFieldProperties.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_DeleteFieldsInBulk.html

## Test field extraction
Uses the same test documents as classification; results include formatting and validation, i.e. what operators will see.
**Where:** **Fields** > document type > test document > **Test extraction**. Results on **Fields**, **Tables** (AI tables) and **Auto Detected Tables** tabs.
Circle: grey = no value; green = high confidence; orange = low confidence. Tooltip shows original value and validation messages; viewer tooltip also shows the formatted value.
Fixes: add differing labels as keywords on the training field; add the field on documents with other layouts or make such a document a training document and retrain; check type, formatter, length and character limits; loosen over-strict validators (invalid fields need a validation operator in production).
**Gotchas:** circle colour does not reflect validation: a green circle can still be invalid.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_TestFieldExtraction.html

## Extraction accuracy: concept and enabling
Measures extraction on new documents against test documents marked as always-correct reference files; per solution or per document type.
**Where:** ribbon **Settings** > **Processing** > **Extraction** group > **Enable extraction accuracy calculation** = Yes; optionally choose a **Generative AI provider** for extraction in this solution. Then mark test documents and calculate on the **Fields** menu.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_ExtractionAccuracy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EnableExtractionAccuracy.html

## Extraction accuracy: marking test documents, calculating, reading results
Compares extracted values (after formatting and validation) with expected values you supply. Works for user-defined and predefined types.
**Prerequisites:** extraction accuracy enabled; every training document returns confident results for all fields; several test documents per type.
Mark documents: **Fields** > document type (collapse others) > test document > **Test extraction** > tick **Use for extraction accuracy** > for each field **Copy to Expected** (also copies to the clipboard) > correct any **Expected** value that is wrong.
Calculate: **Fields** > **View extraction accuracy** (Extraction header) > **Extraction Accuracy Details** > **Calculate solution accuracy**, or pick a document type tab and **Calculate document type accuracy** > confirm the time estimate with **Continue** (**Cancel** stops).
Results window: solution and document-type indicators (accuracy %, document count, last calculation time), a tab per document type, and per-field columns:

| Column | Meaning |
|---|---|
| **FIELD NAME** | Field |
| **ACCURACY** | CV + CI |
| **CV%** | Correct and valid (target 100%) |
| **CI%** | Correct but invalid (e.g. validation failed); needs manual validation in production |
| **IV%** | Incorrect but valid: false positive, not shown to users in production; fix before go-live |
| **II%** | Incorrect and invalid; manual validation in production |
Overall accuracy = percentage of fields correctly extracted regardless of validation state. Solution-level accuracy and its last-calculated time also appear on the DocAI solutions list.
**Gotchas:**
- Skipping **Copy to Expected** makes the calculation flag the field as an error even when extraction is confident.
- Include documents with green, orange and grey results; only perfect documents give a misleading perfect score. Exclude stretched, skewed or artifact-laden images.
- Improve with more training documents or by adding existing-field samples where location or label differs, then recalculate.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_UseForExtractionAccuracy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_ExtractionAccuracyResults.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CalculateSolutionAccuracy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CalculateDocumentTypeAccuracy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_Solutions.html
