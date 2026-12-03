# Transformation Designer: locators, Catalogue l to z

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Line Item Matching Locator: configuration
- Line Item Matching Locator: testing
- Named Entity Locator (deprecated)
- OCR Voting Evaluator
- Predefined Document Type Locator (DocAI Accelerators)
- Relation Evaluator
- Sentiment Locator (deprecated)
- Standard Evaluator (overview)
- Standard Evaluator: configuration
- Summary Locator (deprecated)
- Text Content Locator
- Themes Locator (deprecated)
- Trainable Evaluator
- Trainable Evaluator: training
- Vendor Locator: overview and output fields
- Vendor Locator: configuration (General, Purchase Order, Banking Details tabs)
- Trainable Group Locator
- Amount Group Locator
- Invoice Group Locator
- Order Group Locator
- Extraction change history (debugging)

## Line Item Matching Locator: configuration
Matches invoice line items to purchase order records in a database. The engine can improve results by unassisted training with no setup beyond standard settings.
**Where:** locator **Properties** (the page's step 1 says "Open the Table Locator Properties", apparently a copy error), tabs **Settings**, **Database**, **Online Learning**, **Disambiguation**.

**Settings** tab
| Setting | Default | Notes |
|---|---|---|
| **Table model** | none | Defines the output columns. All global columns you want to match must be in the table model; a warning shows if it contains none of them. Results are assigned to known global columns through the content pattern in database mapping. |
| **Amount formatter** | Default amount formatter | Formats amount columns. |
| **Percentage formatter** | none | Formats percentage values. |
| **Countries** (Tax Rates for Supported Countries group) | | Select countries and tax rates; **Countries** button adds/configures. |
| **Purchase order number locator** | None | Mandatory to use this method. Only locators listed above this locator in the class are offered. |
| **Minimum confidence** (PO) | 70 | Restricts what the PO number locator finds. |
| **Formatter** (PO) | None | Format PO number results to match database format (for example strip blanks). |
| **Vendor ID locator** | None | Restricts the database search and compensates for PO number extraction errors. Only locators above this one. |
| **Minimum confidence** (vendor) | 70 | Projects from an earlier version that already use the Vendor ID locator get 0, so every returned vendor ID is valid. |
| **Execute purchase order discovery** | Selected | Adds other PO records of the same vendor from the database. Clear to use only PO numbers from the input locators. |
| **Maximum purchase orders used** | 20 | Caps total PO numbers (input plus discovered). |
| **Over unit price difference** | 1% | Tolerance for a higher document unit price. Best results: not above 3%. |
| **Under unit price difference** | 1% | Tolerance for a lower document unit price. Best results: not above 3%. |

**Database** tab
- **Purchase order database**: select or add via **Databases**; for a database search only an existing relational database can be used (Default: none).
- **Define purchase order database columns**: map Purchase Order Number, Quantity, Unit Price, Total Price, Description, Purchase Order Item Number, Vendor ID, Article Code and Supplier Article Code to database columns; the docs call this mapping essential for performance. To compare a database value with the printed value (for example Description vs PODescription), add an extra custom column to the table model.
- **Map table model columns to purchase order database**: map the remaining table model columns to database columns not necessarily printed on the invoice (example: BudgetCode).

**Online Learning** tab
| Setting | Default |
|---|---|
| **Automatically generate training data** (runs online learning during processing) | Cleared |
| **Number of documents required to repeat incremental learning** | 100 |
| **Number of documents required to repeat permanent learning** (higher = more accuracy and memory; saved documents then deleted from collection path) | 1000 |
| **Maximum number of training documents to be gathered** | 10000 |
| **Use training data** | Cleared |
The three numeric settings are available only when **Automatically generate training data** is selected.

**Disambiguation** tab: columns **Meaning** and **Use For Disambiguation**; selected PO fields reduce false PO matches; order with Up/Down (top = highest preference).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LineItemMatchingLocator/t_ConfigLimLoc.html

## Line Item Matching Locator: testing
Uses input from other locators and has an advanced testing mode: the **Test** button offers test execution modes.
- Prerequisites: a document set with documents from all classes; input locators working and tested; locator configured.
- Steps: open Documents window, pick document set, open locator properties, double-click a document to open the Document Viewer (table mode), select **Test Results** tab, pick a mode: **Run Only <LocatorName>**, **Run All Dependent Locators and Evaluators used as Input for <LocatorName>**, **Run All Previous Locators and Evaluators**. Use **Next Document** for more; save the project.
- Vertical toolbar highlight modes (table mode viewer): **All Cells**, **All Rows** (default), **All Columns**, **Contrasted highlighting**. A status bar at the bottom shows additional information.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LineItemMatchingLocator/t_TestingLimLocResults.html

## Named Entity Locator (deprecated)
Deprecated, to be removed in a future version. Assigns named entities (people, places, organizations, roles, times, amounts and so on) from unstructured natural language text to fields, using the Natural Language Processing engine (several seconds per page slower than regular recognition).
- Each occurrence is a mention; the engine returns the highest-confidence mention and highlights it, but the returned text can be normalised (example: "U.S." returns "United States of America", "Amazon" returns "Amazon.com").
- One locator per entity type. A custom script is needed to interpret the entities.
- Extraction type: **Simple field** mode = "single" (entity name only; default); **Table field** mode = "table" (name, confidence, type, sentiment; select a table model before mapping). **Create and Assign Fields** creates the field.
- Prerequisite: NLP engine for the required languages installed (see Installation Guide) and natural language processing enabled for the class.

**General** tab
| Setting | Values / default |
|---|---|
| **Extraction Mode** | **Simple field** (default) or **Table field**; Table field adds **Table Model**, **Text column**, **Confidence column**, **Entity Type column**, **Sentiment column**. No database table is needed. |
| **Entity Type** (Filter Entities By group) | Pick from list, or type the name of your custom entity folder. |
| **Confidence Threshold** | 70 |
| **Sentiment** | **All** (default), **Positive**, **Neutral**, **Negative**, **Custom** (slider); **Invert result range** returns only sentiments outside the range. |

Table recipe (Entity extraction using a table): choose **Table field** (the **Table model** field turns red as mandatory), **Table Models** opens Project Settings **Tables** tab; add four columns to the Column Pool (suggested names EntityName, EntityConfidence, EntityType, Sentiment), create a table model (suggested "Entities"), select it, map each column, optionally filter, run Extraction on a test document, then **Test**. Map the table field to a Validation form field or handle it by script.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/NamedEntityLocator/c_NamedEntityLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/NamedEntityLocator/t_ConfigureNamedEntityLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/NamedEntityLocator/t_AddaTableforEntityExtraction.html

## OCR Voting Evaluator
Compares character-level results of Advanced Zone Locators (for example two engines, or one engine with different settings) and keeps the best result per field. Voting is not possible for other locator types. One evaluator per project is enough; it can vote on several field pairs with different confidences.
- Extraction type "group": create subfields, then map each or use **Create and Assign Fields**. Has an advanced testing mode (dependent tests).
- Prerequisite: two Advanced Zone Locators listed before the evaluator in the project hierarchy.

**General** tab
| Setting | Default | Notes |
|---|---|---|
| **Assign Locators for Voting** | | Table: locator 1, locator 2, result field name; Add/Delete buttons. |
| **Locator 1** | 50 | Minimum confidence for the first (parent) locator's results. |
| **Locator 2** | 50 | Minimum confidence for the second (child) locator's results. |
| **Evaluation Type** | Aggressive | Aggressive (fewer rejects; a locator may win above threshold even if segments differ), Medium, Safety (always rejects when segments are not identical). |

Test results: **Recognition Test Results** (Field Name, Result String per voting pair); **Detail Results** for the selected field: **Voting Result**, **Input Locator 1**, **Input Locator 2** (hover a character for confidence; extra rows show alternative characters above threshold).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OCRVotingEvaluator/c_OCRVotingEvaluator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OCRVotingEvaluator/t_ConfigureOCRVotingEvaulator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OCRVotingEvaluator/c_OCRVotingEvaluatorandTestResults.html

## Predefined Document Type Locator (DocAI Accelerators)
Select a document type from the Tungsten DocAI Accelerators; subfields and their extraction come preconfigured, so you only assign subfields to your fields.
- Retry: up to three reconnect attempts on intermittent server communication issues, and up to three reruns if extraction fails with empty values.
- Single documents only: no document separation in production (a multi-page bank statement works; several statements merged into one document do not). Only the first 50 pages are sent to the server.
- Extraction type "group". No subfields until a document type is chosen; subfields are then created automatically and cannot be renamed.
- Licensing: DocAI Accelerators need no license in production, except one document type that needs an additional license (which one: see DocAI Accelerators Help; not stated here).

| Setting | Default | Notes |
|---|---|---|
| **Document types** | | Icon colors: green available, red not available, orange license issue (most often a license with no volume). |
| **Available subfields** | All fields selected | Columns **Active**, **Subfield Name**. Clear **Active** to deactivate unneeded subfields. Table subfields need a table model and column mapping. |
| **Number of pages** | 20 | Pages sent to DocAI Accelerators; maximum 50. |

Map table columns: select **Active** on the table field, select its ellipsis icon to open **Column Mapping**, choose a **Table model** (or create one via **Table Models**), choose a **Table Model Column** for each **Table Field Column**, **OK**.
Testing: Test Results shows a **Subfields** tab (Subfield Name, Confidence, extracted Text) plus one tab per table subfield (for example Table ' Accounts'); select a subfield or cell to highlight it on the image.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/PredefinedDocumentTypeLocator/c_PredefinedDocumentTypeLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/PredefinedDocumentTypeLocator/c_PDTLLicensing.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/PredefinedDocumentTypeLocator/t_ConfigurePDTL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/PredefinedDocumentTypeLocator/t_DeactivateDocumentTypeSubfields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/PredefinedDocumentTypeLocator/t_MapTableColumns.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/PredefinedDocumentTypeLocator/c_PDTLTesting.html

## Relation Evaluator
Picks the best alternatives of one locator by their position relative to the best alternative of another (anchor) locator. Example: the number just below the invoice date. Extraction type "single"; configure the relation locators, then **Create and Assign Fields**. Both locators must be listed before the evaluator in the project hierarchy. The docs suggest adding a document set with several test documents before configuring.

**Settings** tab, Locators group (reads like a sentence)
| Setting | Default | Notes |
|---|---|---|
| **Find all alternatives of locator** | | The anchor locator (usually a unique word found with a Format Locator). |
| **which are** | right of | Relative position. |
| **and in the same line as** | Cleared | Only when "right of" or "left of" is selected. |
| **the alternatives of locator** | | The locator compared with the anchor. |

Settings group
| Setting | Default | Notes |
|---|---|---|
| **Maximum number of returned alternatives** | 1 | Docs recommend at least 2 so the field sees conflicts between equally confident alternatives. |
| Confidence ordering | **Keep original confidence** | Or **Correlate confidence with distance** (original ignored, 100% when adjacent, lower further away) or **Combine original confidence with distance**. |
| **Return only alternatives closer than X mm** | 2 mm | |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/RelationEvaluator/c_RelationEvaluator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/RelationEvaluator/t_SpecifyingLocatorsfortheRelationEvaluator.html

## Sentiment Locator (deprecated)
Deprecated, to be removed in a future version. Uses the NLP engine to give the overall sentiment of a document (several seconds per page slower than regular recognition). Mapped to a simple field (extraction type "single"); result between -1.00 and 1.00. Ranges as printed: Positive 0.12 to 1.00, Neutral 0.025 to 0.11, Negative 0.026 to -1.00 (see Gaps). No configurable settings; restrict the area with regions (example: exclude the top third of page 1 with address and salutation).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/SentimentLocator/c_SentimentLocator.html

## Standard Evaluator (overview)
Compares results of several locators and selects results by preset criteria. Field type **Simple field** (default) = extraction type "single"; table field = "table". Then select subfields individually or use **Create and Assign Fields**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/StandardEvaluator/c_StandardEvaluator.html

## Standard Evaluator: configuration
Any locator or evaluator can be an input, but a Table Locator or Line Item Matching Locator that returns a table can only be evaluated against another Table Locator or Line Item Matching Locator. Inputs must be listed before the evaluator in the project hierarchy.
**Where:** Properties, **Settings** tab.
| Setting | Default | Notes |
|---|---|---|
| **Field type** | Simple field | Or **Table field** (then **Table model**, with **Table Models** to edit). |
| **Evaluation type** | **Best of** | **Best of**: most confident alternatives across all locators; for tables, the table with more line item rows; ties broken by the parent locator's position in **Selected Locators**, then position within the parent. **First of**: alternatives from a single locator above the threshold; for tables, the first table with any rows; order of input locators matters (put the reliable locator higher, for example an Advanced Zone Locator above a Format Locator). |
| **Locators** | | **Available Locators** and **Selected Locators** lists with assign, unassign, move up, move down buttons. |
| **Maximum number of alternatives** | 2 | Simple field only. Best practice: at least two. |
| **Ignore empty alternatives** | Cleared | Simple field only. |
| **Minimum confidence** | 80 | Simple field with **First of** only. |
| **Minimum number of rows** | 1 | Table field with **First of** only. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/StandardEvaluator/t_AddingaLocatortoaStandardEvaluator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/StandardEvaluator/c_StandardEvaluator.html

## Summary Locator (deprecated)
Deprecated, to be removed in a future version. Uses the NLP engine to produce a document summary (several seconds per page slower than regular recognition); for example store summaries alongside archived documents for searching. Extraction type "single"; map to a simple field with **Create and Assign Fields** (can be done before configuring).
**General** tab: **Maximum number of sentences from the original text** (Default: 3); **Summarization Method**: **Default Method** (default) or **Alternative Method** (returns more data, may take longer). Next step suggested by the docs: for example use a Script Locator to archive the document with a description in a database.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/SummaryLocator/c_SummaryLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/SummaryLocator/t_ConfigureSummaryLocator.html

## Text Content Locator
Trainable locator for documents with no consistent layout (contracts, correspondence, essays). The page says it works best for semi-structured documents and is designed for unstructured text made of sentences; unstructured documents give moderate success that improves with more training documents. On machine-printed forms, Advanced Zone or Format Locators are more successful. Configured by training: add documents to the Extraction Set, lasso content, train. Content may span multiple lines, but the Edit Document window cannot lasso multi-line content.
- Extraction type "group"; one subfield is created automatically; add more; fields via subfield links or **Create and Assign Fields** (on the Details page, or **Click here to create new assigned field** per subfield).
| Tab / setting | Default | Notes |
|---|---|---|
| **Define Subfields** (General) | | Name is the only information available at training; use descriptive names (CompanyName not Name); docs recommend not keeping default names. Double-click to rename. |
| **Collect online documents for training** (Advanced) | Selected | Clear it when you have about 500 training documents. Documents collected at runtime are not included in online learning; train manually to use them. Training selects random documents up to the maximum and can take around 30 minutes for 500 documents. |
| **Maximum number of training documents** (Advanced) | 500 | For best results do not exceed 500 (more adds training time with little gain). |
Training steps: select the locator in Project Tree; Documents window List View; open document set; select a document and **Add to Training Set of Selected Class (Extraction)**; in Edit Document select each field and lasso its content; **Add To Training Set** (next document loads); then **Process** ribbon tab, **Train** group, **Extraction**; right-click test documents and **Process**; check the Extraction Results window (invalid fields blue question mark, valid green check). Start with 3 to 5 training documents per class. Prerequisite: subfields mapped to class fields.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TextContentLocator/c_TextContentLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TextContentLocator/t_ConfiguringaTextContentLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TextContentLocator/t_TrainingtheTextContentLocator.html

## Themes Locator (deprecated)
Deprecated, to be removed in a future version. Uses the NLP engine to extract the themes or topics of a document for script analysis (several seconds per page slower). Extraction type "table": select a table model and map all columns before mapping the field.
**General** tab: **Table model** (no database table needed), **Text column**, **Confidence column**, **Theme Type column** (1 = single-word meta theme, a word repeated across extracted themes; 0 = common theme), **Sentiment column**; Filter Themes By: **Confidence Threshold** (Default: 70), **Sentiment** (**All** default, **Positive**, **Neutral**, **Negative**, **Custom** slider, **Invert result range**).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ThemeLocator/c_ThemeLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ThemeLocator/t_ConfigureThemeLocator.html

## Trainable Evaluator
Recommended for quick, good generic extraction with a small training set. Picks, per subfield, the best alternative from an input locator using training data; also learns from false alternatives. For specific extraction or fully automatic online learning (deploy with zero training documents), the docs point to the trainable group locators instead.
- Inputs: simple locators only (not a Table Locator or group locator), listed above the evaluator. Keep input locators simple: they run during training and extraction. Inputs should not restrict alternatives to only correct values; the same input locator may serve several subfields. Subfield order does not affect output.
- Extraction type "group"; no subfields are created automatically.
- Prerequisites: document set with documents from all classes; input locators tested. Add representative training documents per subfield.
**General** tab, Subfields table (Add, Delete, Up, Down):
| Column | Notes |
|---|---|
| **Name** | Double-click to edit. |
| **Input Locator** | Existing locators/evaluators above this one. |
| **Micro Layout** | Where keywords are expected relative to the candidate: **Table based** (default; N and W, for tables), **Left top oriented** (N, NW, W; captions or before colons), **Symmetric** (all directions; running text), **Line oriented** (W and E; same line). Changing it on an already trained subfield requires retraining. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TrainableEvaluator/c_TrainableEvaluator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TrainableEvaluator/t_ConfigTE.html

## Trainable Evaluator: training
Teaches the project to pick the best alternative from input locators that are not trainable themselves (example: Format Locator for a customer number). For best results add five or more ideal training documents per piece of information; one document can cover several subfields.
Steps: select the class in Project Tree; Documents window List View; open a document set; select a suitable document and **Train for Extraction**; in Edit Document select each field and lasso its content; **Add To Training Set** (the next document loads automatically; close Edit Document to stop); **Process** ribbon tab, **Train** group, **Extraction**; select test documents and **Process**; check the Extraction Results window (invalid fields blue question mark, valid green check mark); add more documents if needed. Prerequisite: a configured Trainable Evaluator.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TrainableEvaluator/t_TrainingtheTrainableEvaluator.html

## Vendor Locator: overview and output fields
Identifies the vendor on an invoice from a Database Locator (vendor database) plus other locators, applying rules on unique identifiers (VAT ID, company code, banking details) rather than only a database search. A purchase order database improves detection; an address exclusion database reduces candidates.
- Suggested inputs: Script Locator for company code, Format Locator for Tax ID/VAT ID, Invoice Group Locator for vendor ID, Format Locator for banking details.
- Extraction type "group"; no subfields are created automatically, create them, then link or **Create and Assign Fields**.
- Output: the Database Locator's fields plus 12 status fields (0 = check failed, 1 = passed) for scripting: `VendorAddressMatched` (street, ZIP, city), `VendorNameMatched`, `VendorVATIDMatched`, `VendorVATIDFound`, `VendorBankAccountMatched_1` to `_4` and `VendorBankAccountFound_1` to `_4`.
- Flow: copy alternatives from the Database Locator, remove addresses via the Address Exclusion Database, then step-by-step checks raise or lower confidence; steps are independent and can be skipped. If the Database Locator cannot find the vendor, a PO number lookup against the Purchase Order database (Purchase Order tab) can identify it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/VendorLocator/c_VendorLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/VendorLocator/c_VendorLocatorFields.html

## Vendor Locator: configuration (General, Purchase Order, Banking Details tabs)
**General** tab
| Group / setting | Default | Notes |
|---|---|---|
| **Database locator** (Required Settings) | none | Without it the Vendor Locator is disabled. Then assign database columns to the predefined fields. |
| Address Exclusion **Database** | none | Addresses to reject; matched on Vendor ID, so the exclusion database needs complete Vendor ID records. Assign columns. |
| Company Code Detection: **Input locator** / **Formatter** | none / none | Formatter is typically a script formatter. |
| Company code min. confidence / reward / penalty | 70 / 10 / none | |
| Tax ID/VAT ID Detection: **Input locator**, **Formatter** | none / not stated | |
| Tax ID/VAT ID min. confidence / reward / penalty | 70 / 10 / 10 | |
| Vendor ID Detection (Invoice Group Locator): **Input locator** | | |
| Vendor ID reward / penalty | 10 / 10 | |
Exact labels follow the pattern **Minimum confidence required to use input locator results**, **Add this confidence reward if the company code matches**, **Subtract this confidence penalty if the company code does not match** (and the same with Tax ID/VAT ID, vendor ID, purchase order).

**Purchase Order** tab (used when the Database Locator could not find the correct vendor; needs an up-to-date PO database and a valid PO number on the document; creates a new alternative with only company code and vendor ID filled if no alternative for that vendor ID exists; confidence = the PO alternative's input confidence)
| Setting | Default |
|---|---|
| **Purchase order database** (plus column assignment) | none |
| **Input locator** / **Formatter** | none / none |
| Minimum confidence / reward / penalty | 70 / 10 / 10 |

**Banking Details** tab: up to four sets (account number, IBAN, SWIFT/BIC). Per set: **Input locator** (best practice a standard locator such as a Format Locator; only locators above the Vendor Locator), **Formatter**, **Database column**, minimum confidence (70), **Add this confidence reward if the banking details match** (15). Example regexes for an input Format Locator, from the page (SWIFT/BIC for Germany, Switzerland, France, Great Britain; IBAN Germany; IBAN Great Britain):
```
[a-z|A-Z]{4}(DE|CH|FR|GB).{2}.{3}
(DE)\d{2}\d{8}\d{10}
(GB)\d{2}[a-z|A-Z]{4}\d{6}\d{8}
```
US, Australia, New Zealand banks have not adopted IBAN.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/VendorLocator/t_ConfigureVLGeneralSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/VendorLocator/t_ConfigureVLPurchaseOrders.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/VendorLocator/t_DefiningtheBankingDetailsInput.html

## Trainable Group Locator
All-purpose trainable group locator for 1 to 30 subfields not covered by the invoice-specific group locators (examples: delivery note number and date; discount target date, days, percentage, total; contract, account or insurance numbers with qualifying words nearby). Extracts subfields only from the same page; no page breaks between subfields. Unrelated fields should go into separate instances.
- Extraction type "group"; one subfield created automatically; add more.
- **General** tab: **Manage Subfields and the corresponding Formatters and Validation Methods** table (Add, Delete, Up, Down); **Min. confidence** (Default: 40). **Advanced** tab: see shared group locator topic.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TrainableGroupLocator/c_TrainableGroupLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TrainableGroupLocator/t_ConfigTGL.html

## Amount Group Locator
Works with the Invoice and Order Group Locators; holds the fields that make up an invoice total. Not all need to be present; validations use only the fields found. Checks NetAmount + TaxAmount = Total against the total found. Fixed subfields created automatically; cannot add, remove or rename. Extraction type "group".
Subfields: **SubTotal** (sum of line items; equals Total when no taxes, postage, packaging or credit), **NetAmount0** (no tax rate), **NetAmount1/TaxAmount1/TaxRate1** to **NetAmount4/TaxAmount4/TaxRate4** (per applied tax rate), **Postage**, **Packaging**, **Discount**, **Total**, **Invoice Type** (invoice, credit note or unknown; keyword based, not trainable though listed in Edit Document), **Currency** (not trainable; use a Trainable Group Locator to train it).
VAT-based location: for VAT countries uses NetAmount * TaxRate = TaxAmount and NetAmount + TaxAmount = Total; not performed when the selected country uses the Sales and Use Taxes setting.

| Tab | Setting | Default / notes |
|---|---|---|
| General | **Amount formatter** | Default amount formatter |
| General | **Percentage formatter** | Use amount formatter |
| General | **Min. confidence** | 40 |
| General | **Activate VAT-based amount location** | Selected; default countries Germany, United States, France, Spain, United Kingdom; **Countries** opens Project Settings Country Settings tab |
| Document Type | **Enable** | Cleared; enables **Keywords**: **Invoice** (Invoice), **Credit** (Credit), **Unknown** (~), **Min. confidence** (50) |
| Validation | **Please select a method for the amount validation** | No Validation Method. With your own Multi-field Script Validation or Invoice Validation you may need to assign a validation method subfield to each locator subfield manually. |
| Validation | **Field Mapping** | Validation method per field (No Validation Method); create methods on Project Settings Validation tab |
| Advanced | shared group settings plus **Currencies** | Map a **Currency abbreviation** that can be mistaken to the **Result** to output |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AmountGroupLocator/c_AmountGroupLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AmountGroupLocator/c_VAT-basedLocations.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AmountGroupLocator/t_ConfigAGL.html

## Invoice Group Locator
Invoice header fields. Fixed subfields: InvoiceNumber, InvoiceDate, CustomerID, VatID, VendorName, VendorID (cannot add, remove or rename). Extracts InvoiceNumber, InvoiceDate, CustomerID and VATID; does not extract VendorName and VendorID (stored with layout information for specific learning; no values for generic learning).
- Gotcha: conflicting vendor names in the Extraction Set (for example "Tulip" and "tulip") are all returned, semicolon delimited ("Tulip; tulip"). Review the Extraction Set routinely to remove conflicts.
- **General** tab: **Select an existing date formatter** (Default date formatter), **Min. confidence** (40), Validation Methods **Invoice Number**, **Invoice Date**, **Customer ID**, **VAT ID** (each none). **Advanced**: shared group settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/InvoiceGroupLocator/c_InvoiceGroupLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/InvoiceGroupLocator/t_ConfigIGL.html

## Order Group Locator
Returns OrderNumber and OrderDate (fixed subfields; cannot add, remove or rename). **General** tab: **Select an existing date formatter** (Default date formatter), **Min. confidence** (40), Validation Methods **Order number** and **Order date** (none). **Advanced**: shared group settings. (The configure page text says "Amount Group Locator" throughout; copy error.)
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OrderGroupLocator/c_OrderGroupLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OrderGroupLocator/t_ConfigOGL.html

## Extraction change history (debugging)
Records every change to field properties during extraction, visible in Extraction Results (Property Change History window) and the XDoc Browser. Off by default.
**Where:** Project Settings **General** tab, **Save field property change history**.
- May increase processing time; recommended only when you are interested in the field results.
- Columns per change: **Class** (may change through script inheritance), **Scope** (script event or processing step; "Server-side formatting & validation" appears as one entry), **Source** ("Processing" or "Script"), **Property Text**, **Property Confidence**, **Property Valid**, **Property Preserve** (True: field not cleared on reclassification if the new class's locator does not change it; only formatting may apply), **Property ExtractionConfident**, **Property ErrorDescription**.
- Docs suggest running an extraction benchmark before and after changes and comparing them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_ExtractionDebugging.html
