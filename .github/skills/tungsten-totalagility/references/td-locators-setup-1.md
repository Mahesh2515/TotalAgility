# Transformation Designer: locators, Setup (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Set up extraction and the extraction sequence
- Extraction methods and locator extraction types
- Locator method types (catalogue)
- Evaluator method types
- Trainable locator method types
- Inheritance of classes, locators, field groups and fields
- Copy or override an inherited locator
- Edit, interrupt and restore inherited fields
- Locator alternatives and confidence
- Locator order
- Manage locators (add, rename, delete, export, import)
- Assign locators to fields, automatic field creation, navigation
- Locator regions

## Set up extraction and the extraction sequence
Extraction = locate data with locators, then assign locator results to fields. Unclassified documents are never extracted. One field can be fed by several locators and one locator can fill several fields, so locator order matters.
- Project-level fields are extracted at the start of classification and can drive classification (for example bar code, or a Classification Locator result for language-dependent classification). Class fields are inherited by subclasses.
- Custom locators can be added through a script plug-in.
- Some locators are licensed separately for production: if a project uses one without the licence, Transformation Server does not start, and content based on a project with unlicensed features is rejected.
- Steps: in Project Tree view the class items; add/modify locators and fields; test with documents in a document set; optionally create an Extraction benchmark; close the project.
Sequence for a classified document: (1) all locators of its class run and write results to the XDoc (for a child class with interrupted inheritance the overridden or copied locator runs instead; no check is made whether a field uses the locator, since deeper classes or scripts may); (2) fields are populated from assigned locators and XDoc results, applying confidence and formatting settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_SettingUpExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_ExtractionSequence.html

## Extraction methods and locator extraction types
- Locators read the document and return alternatives sorted by relevance; evaluators work only on other locators' results; trainable locators are a separate family ("five trainable locator methods" per this page, though the trainable list elsewhere names seven, see Gaps).
- A locator can be restricted to regions or pages; the best alternative is copied to the field; a locator can feed several fields. A locator whose results feed another must appear earlier in the locator list (move it in Project Tree).
- All locators have test modes; results are highlighted in the Document Viewer and listed by confidence. Testing needs an open document set.

| Extraction type | Returns | Examples |
|---|---|---|
| **Single:** | One value mapped to one simple field | Format Locator, Relation Evaluator, Summary Locator |
| **Group:** | Several subfields mapped to separate simple fields (fixed or configurable) | Order Group Locator, Advanced Zone Locator, Trainable Evaluator |
| **Table:** | A table mapped to a table field | Table Locator, Line Item Matching Locator, Themes Locator |

Some locators change extraction type by configuration.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_ExtractionMethods.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_LocatorExtractionTypes.html

## Locator method types (catalogue)
Standard locator methods with their extraction type (from the Locator method types page).

| Locator | What it does | Type |
|---|---|---|
| **Address Locator** | Finds addresses on machine-printed US documents (one line or 2 to 7 line blocks, all pages); subfields such as name, street, city | Group |
| **Advanced Table Locator** | Uses table results from a separate recognition engine; extracts nothing alone, so configure table detection and train first | Table |
| **Advanced Zone Locator** | Data at a consistent position across a class (forms) | Group |
| **AI Table Locator** | Same recognition provider as the Auto Extract Locator; pick a table model and give a description to find tables and columns | Table |
| **Amount Group Locator** | Fields that make up an invoice total; works with Invoice and Order Group Locators; validations based on fields actually present | Group |
| **Auto Extract Locator** | Large language model plus natural-language instructions; no extra configuration, scripts or training | Group |
| **Bar Code Locator** | Common bar code types, even rotated or inverted | Single |
| **Check Locator** | Check fields: amount, date, payee, account and check numbers | Group |
| **Classification Locator** | Uses the classification scheme of a secondary external TotalAgility project; results as alternatives; enables multi-view and multi-topic classification | Single |
| **Database Locator** | Matches the document to fuzzy database records returned as alternatives | Group |
| **Format Locator** | Regular and simple expressions, Levenshtein and trigrams, with dictionaries and keywords; no zones | Single |
| **Invoice Group Locator** | Invoice header fields | Group |
| **Invoice Header Locator** | Layout-independent invoice header data (number, order date, total, tax); takes results from four other locators | Group |
| **Key-Value Pairs Locator** | Pre-trained AI engine finds key/value pairs; configure pairs as subfields with extra keywords | Group |
| **Line Item Matching Locator** | Matches invoice line items with ERP purchase order data (back-extraction) | Table |
| **Named Entity Locator** | Deprecated. NLP named entities; several seconds per page slower | Single, Table |
| **Order Group Locator** | `OrderNumber` and `OrderDate` | Group |
| **Predefined Document Type Locator** | Pick a document type from the Tungsten DocAI Accelerators with preconfigured subfields; just map subfields | Group |
| **Script Locator** | Script event fills locator alternatives (simple or group field), can reuse preceding locators; alternatives sorted by confidence after the event | Group, Table |
| **Sentiment Locator** | Deprecated. NLP document sentiment | Single |
| **Summary Locator** | Deprecated. NLP document summary | Single, Table |
| **Table Locator** | Tables matching one table model per locator | Table |
| **Text Content Locator** | Unstructured text made of sentences (contracts, correspondence); improves with more training | Group |
| **Themes Locator** | Deprecated. NLP theme/topic for script analysis | Table |
| **Trainable Group Locator** | General trainable locator, 1 to 30 additional subfields | Group |
| **Vendor Locator** | Combines **Database Locator** and other locator results (vendor ID, name, address, VAT ID, bank details, PO numbers) to identify the vendor | Group |

**Gotchas:** NLP-based locators (Named Entity, Sentiment, Summary, Themes) are all deprecated and will be removed. Every locator has a test mode.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_LocatorandEvaluatorMethodTypes.html

## Evaluator method types
Evaluators work on other locators' results and return the most appropriate alternative.

| Evaluator | What it does | Type |
|---|---|---|
| **Address Evaluator** | Compares several locators' results with database records and returns matching records | Group |
| **Advanced Evaluator** | Votes across up to three input locators per subfield, with evaluation steps and confidence thresholds; invoice/PO header data or custom subfields | Group |
| **Database Evaluator** | Finds the database record matching other locators' results (the Database Locator uses recognition data instead) | Group |
| **OCR Voting Evaluator** | Compares Advanced Zone Locator results and picks the best | Group |
| **Relation Evaluator** | Picks alternatives of one locator by position relative to another locator's best alternative | Single |
| **Standard Evaluator** | Compares several locators and selects results by preset criteria | Single, Table |
| **Trainable Evaluator** | Trains on alternatives of input locators, learns from false alternatives; good generic results with a small training set | Group |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_EvaluatorMethodTypes.html

## Trainable locator method types
Trained from sample documents or predefined Knowledge Bases; each has its own properties window.

| Method | Note |
|---|---|
| **Advanced Table Locator** | Design-time training only; no online learning; finds a table with a specific table label among several |
| **Amount Group Locator** | Net amount, total, tax rate, tax amount; many fields optional |
| **Invoice Group Locator** | Invoice number, invoice date, customer ID, VAT ID |
| **Order Group Locator** | Order number, order date |
| **Table Locator** | Training must be enabled manually |
| **Text Content Locator** | Cannot be trained by online learning; collects training documents but must be trained manually (can be slow) |
| **Trainable Evaluator** | Trains the best alternatives from other locators |
| **Trainable Group Locator** | Trainable fields for any relevant field data |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_TrainableLocatorMethodTypes.html

## Inheritance of classes, locators, field groups and fields
A child class inherits its parent's fields, field groups and locators; unchanged, its extraction equals the parent's. Inherited items show in grey italics with a greyed icon. Items added to the parent later propagate to existing children. Disallowed edits show an error explaining the restriction.

| Item | Inheritance rules |
|---|---|
| Locator | Name cannot change. Parent setting changes propagate while the link is intact. Modify only by override (**Locator Method** list) or **Copy Method**; either interrupts the link for that child. Cannot be moved, renamed or deleted even after copy or override (the copy and override pages word this as "this field"). |
| Field group | Read-only in the child: cannot be deleted, edited or given extra fields. Add new fields in a new field group in the child. |
| Simple field | Cannot be renamed, moved or deleted. Only formatting edits: **Field formatting method**, **Always CAPITAL letters**, **Recognition profile** with **Minimum confidence to accept reread result**. Fields added to the parent propagate, but later changes to parent fields do NOT propagate to child fields. |
| Table field | Cannot change table model or column mappings. Per column: **Formatting**, **Confirm**, **Always Valid**, **Reread** with **Minimum confidence to accept reread result**. No bulk edit. |

Extraction type rules when overriding or copying a locator:
- **Single:** minimal restrictions.
- **Group:** must keep the parent's subfields; extra subfields allowed, order irrelevant.
- **Table:** must use the same table model.
- Some methods change type with configuration: **Named Entity Locator** (table or single), **Script Locator** (group or simple), **Standard Evaluator** (simple or table).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_Inheritance.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_LocatorInheritanceType.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/c_LocatorInheritance.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFieldGroups/c_FieldGroupInheritance.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_FieldInheritance.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_EditInheritedField.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_CopyALocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_OverwritinganInheritedLocator.html

## Copy or override an inherited locator
**Where:** Project Tree > child class > select the inherited locator > Details pane
| | **Copy Method** | Override via **Locator Method** list |
|---|---|---|
| Result | Full replica of the parent locator and its settings | New default locator with no settings, even if you pick the same method |
| Use when | Keep the method, change settings | Switch to another method of the same extraction type |
| Tree display | Grey italic name, icon changes to the method icon | Same |

- Inherited fields in that class populated by the same-named locator automatically use the local copy/override (because the locator runs in step 1 of the extraction sequence and fields fill in step 2).
- Incompatible method (different extraction type): invalid-locator icon and warning in the Details pane; errors must be fixed before continuing.
- Trainable locators: an inherited trainable locator extracts but is NOT trainable; its **Properties** button is greyed out. Select **Copy Method** (enables **Properties**), open **Properties**, **Close**, repeat per inherited trainable locator, then **Save Project**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_CopyALocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_OverwritinganInheritedLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/t_TrainableLocatorInheritance.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_FieldsandLocatorsWithInterruptedInheritance.html

## Edit, interrupt and restore inherited fields
- Edit formatting: select the inherited field in Project Tree, change the allowed formatting settings in the Details window; changes save as made.
- Bulk edit: in the parent class right-click a simple field > **Select Inherited Fields**; the Details window shows that field and all inherited copies (including interrupted ones) in an editable grid; edit formatting or pick a new populating method (which interrupts inheritance). Saved automatically. Not available for table fields.
- Interrupt: choose another locator in **Field populated by**; the local locator or alternative method must already exist. More settings become available; still cannot move, rename or delete. Table fields: the new locator must use the same table model.
- Restore: set **Field populated by** to `<inherited>`. Values changed while interrupted stay visible but are disabled and ignored; parent settings apply.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_EditInheritedField.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_MultipleSelectionToEditInheritedFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_BreakFieldInheritanceRelationship.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_RestoreInheritanceRelationshipForField.html

## Locator alternatives and confidence
Each locator returns alternatives with a confidence from 0% to 100%; the best is copied to the field. Single-value locators (for example Format Locator) map directly to a field; group locators (Order Group Locator, Database Locator record set) map fields to subfields, and each subfield has its own confidence that can differ from the alternative's. Example: format MM/DD/YY matches "12/07/04" at 100% and "11/08/2004" lower (for example 92%) since only part matches.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LocatorandEvaluatorMethods/c_LocatorAlternatives.html

## Locator order
New locators go to the bottom of the class's locator list; a locator only sees results of locators above it. Locators that may depend on others: **Classification Locator**, **Format Locator**, **Invoice Header Locator**, **Line Item Matching Locator**, **OCR Voting Evaluator**, **Relation Evaluator**, **Script Locator**, **Standard Evaluator**, **Table Locator**, **Vendor Locator**. Example: a Classification Locator using a Bar Code Locator fails if the Bar Code Locator is below it.
**Where:** Project Tree > class > select locator > **Design** tab > **Edit** group > **Move Up** / **Move Down**
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LocatorandEvaluatorMethods/c_LocatorOrder.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_RearrangingLocatorOrderinaClass.html

## Manage locators (add, rename, delete, export, import)
Selecting **Locators** in the Project Tree shows an overview where settings common to all locators of the class can be edited at once.
**Where:** Project Tree > class > **Design** tab > **Create** group / **Edit** group

| Action | How | Notes |
|---|---|---|
| Add | **Add Locator**, rename, choose **Locator Method** | Naming convention: method abbreviation + description, e.g. `FL_CustNo`, `AZL_Receipt`, `FL_StartDate`; names unique per class |
| View details | Select locator | **Definition Class:** (top-level class if inherited), **Locator Method:**, **Properties:**, **Copy Method:**, assigned-field links, **Create and Assign Fields** |
| Open properties | **Properties** beside the method list, or right-click > **Locator Properties** | |
| Rename / Delete | **Rename** / **Delete** (confirm **OK**) | |
| Export | **Export** > save `.loc` file | Export input locators too (e.g. for Standard Evaluator) and import them first, or input settings are lost. Advanced Zone Locator samples are not exported. |
| Import | Select an existing locator, **Import**, confirm **Yes** | Overwrites the selected locator |
| Import as new | Select class, **Import as New** | Appends at end of list; configure dependencies such as dictionary or database |

**Gotchas:** you cannot import an Advanced Zone Locator that uses a deprecated recognition engine. Save the project afterwards.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/c_ManageLocators.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_OpeningLocatorProperties.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_WorkWithLocators.html

## Assign locators to fields, automatic field creation, navigation
- Assign: select the field, choose a value in **Locator**; the locator fills the field at runtime. Multi-item locators (e.g. Database Locator: one subfield per database column) map each subfield to a field.
- **Create and Assign Fields**: single-type methods: button available immediately (only option). Group types: per-subfield links or the button for all (skips already assigned fields); a group method that needs configuration first shows a message that there must be at least one subfield. Table types with a table model: one table field with all model columns.
- Removing a field mapping or deleting mapped fields re-enables the button/subfield link on the locator.
- Auto-created fields are always named in English, even from subfields named in another language; rename afterwards.
- Details panes of locator and field link to each other for navigation in the Project Tree.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_AssigningaLocatortoaField.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/c_AutomaticFieldCreationandAssignment.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/c_NavigateBetweenFieldsandLocators.html

## Locator regions
Restrict a locator to page parts or certain pages to speed processing.
**Where:** locator properties > **Regions** tab (Add / Delete buttons)

| Setting | Values | Default |
|---|---|---|
| **Enable locator for** | **All pages**, **First page**, **Middle pages**, **Last page** (one or more) | **All pages** |
| **Access** | **Outside the regions**, **Inside the regions** | **Outside the regions** |
| Region **Page** column | Specific page(s) or **All** (region duplicated on every page) | Not stated |

- Best practice: restrict regions with the region **Page** value, not with **Enable locator for**. The two must not conflict (for example locator on first page, region on last page).
- **Enable locator for** also limits full text recognition by Transformation Server, but that restriction is ignored if any other locator of the class uses **All pages**.
- **Invoice Header Locator**, **Line Item Matching Locator** and **Table Locator** always need full text recognition on all pages.
- Position and size the region by dragging the grey box (green outline and handles) in the Document Viewer with a suitable test document open; table values can also be edited. Then **Test**, **Close**, save.
- Locators supporting regions: **Bar Code Locator**, **Classification Locator**, **Database Locator**, **Format Locator**, **Named Entity Locator**, **Script Locator**, **Sentiment Locator**, **Themes Locator**, **Trainable Group Locator**, **Amount Group Locator**, **Invoice Group Locator**, **Order Group Locator**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/t_ConfigureRegions.html
