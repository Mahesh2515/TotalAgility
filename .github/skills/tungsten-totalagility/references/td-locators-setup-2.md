# Transformation Designer: locators, Setup (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Locator knowledge bases: Knowledge Base tab, protection, activation codes
- Testing locators and test execution modes
- Field groups
- Simple field details
- Bulk edit fields
- Field confidences
- Extraction Results window
- Address Evaluator
- Address Locator
- Advanced Evaluator
- Chapter 2: Transformation - extraction options (locators)
- Chapter 2: Transformation - Natural language processing locators
- Chapter 2: Transformation - Tungsten Search and Matching Server

## Locator knowledge bases: Knowledge Base tab, protection, activation codes
Knowledge bases save training sets and mask sensitive customer content. Supported by **Trainable Group Locator**, **Amount Group Locator**, **Invoice Group Locator**, **Order Group Locator**, **Table Locator**.
**Where:** locator **Properties** > **Knowledge Base** tab

| Setting | Notes |
|---|---|
| **Knowledge Base List** | **Import**, **Create**, **Delete**, **Upgrade All** (only shown when knowledge bases need the updated, faster encryption; upgrades all trainable group locator knowledge bases in the project at once) |
| Create: **Selected training folders**, **Path**, **Create with password protection**, **Knowledge Base Algorithm** (Specific), **Knowledge Base Information** (**Name:**, **Description:**, **Owner:**) | Password protection is required before activation codes can be used |
| **Activation Code** | **Display:**, **Insert:**, and a third button (labelled **Delete:** in the table, **Generate** in the procedure; see Gaps) that opens **Create Knowledge Base Activation Code** |
| **Details** | Details of the selected knowledge base |

Activation code workflow:
- Password protection must be chosen at creation; an existing knowledge base can only be protected by recreating it from the training set.
- Customer sends the serial number of their hardware key or software licence; the owner generates a code in Transformation Designer or Knowledge Base Administration (**Knowledge Base Name**, **Knowledge Base Password**, **License Serial Number**, **Create Activation Code**; result shown in **Knowledge Base License**). Customer enters it via **Insert** (**License Serial Number**, **Activation Code**, **OK**). The serial number must match the one used to generate.
- **Display** opens **Knowledge Base Activation** with **Insert** and **Remove** (removes a serial number).
- Once unlocked for a hardware key, usable in any number of projects. Protected knowledge bases work without restriction for development and testing in Transformation Designer or Knowledge Base Administration; production needs the activation code and the correct Tungsten Automation licence.
- Protected knowledge bases let others use the patterns without accessing the documents or data.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LocatorandEvaluatorMethods/c_KnowledgeBases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_ConfigureKnowledgeBaseTab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LocatorandEvaluatorMethods/t_ProtectingKnowledgeBases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LocatorandEvaluatorMethods/t_CreatingaKnowledgeBaseActivationCode.html

## Testing locators and test execution modes
Test a locator inside its properties window before mapping fields, on a temporary document set or a proper test set.
- Select a document in the Documents window, open locator properties, **Test**: results appear on the **Test Results** tab in **Detected Alternatives**; double-clicking the document shows highlights in the Document Viewer. F11 / F12 move between documents.
- Every locator and evaluator method listed in this lane has a **Test Results** tab.
- Locators with input locators get a split **Test** button (arrow next to it on the **Test** tab):

| Mode | Runs |
|---|---|
| **Run Only <LocatorName>** | Current locator only |
| **Run All Dependent Locators and Evaluators used as Input for <LocatorName>** | Input locators recursively, then current; default whenever properties open or the test document changes |
| **Run All Previous Locators and Evaluators** | Current and all locators defined before it |

After a run in one of the latter two modes, the button reverts to **Run Only <LocatorName>**.
Multi-mode button on: **Advanced Evaluator**, **Advanced Zone Locator**, **Database Evaluator**, **Format Locator**, **Invoice Header Locator**, **Line Item Matching Locator**, **OCR Voting Evaluator**, **Relation Evaluator**, **Standard Evaluator**, **Table Locator**, **Trainable Evaluator**, **Vendor Locator**.
**Gotchas:** **Script Locator** cannot know its script's input locators, so run them yourself before testing it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/c_TestLocators.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/c_DependentTests.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageLocators/t_ChangingtheTestExecutionMode.html

## Field groups
Group simple and table fields in the Project Tree. Field groups are replicated to Advanced Studio, so you do not recreate them or their fields there.
**Where:** Project Tree > class > **Design** tab > **Create** group > **Add Field Group**; **Edit** group > **Rename**, **Delete**, **Move Up** / **Move Down**
- Every field must be in a field group; one with a default name is created automatically if none exists.
- Names must be unique across the class and its child classes (groups are inherited).
- Deleting a field group deletes its fields; move fields out first to keep them.
- Inherited field groups cannot be reordered; fields move one at a time with **Move Up** / **Move Down**; inherited fields cannot be moved and fields cannot go into an inherited group.
- Upgrade: projects from earlier versions are converted automatically. On import into Transformation Designer each class gets `<ClassName>_FieldGroup` holding its non-inherited fields; on first open, groups match the Advanced Studio structure. Grouping training fields in the Edit Document window is no longer possible (Project Tree groups are used). After the upgrade the project is no longer compatible with earlier versions (see Gaps for the odd version wording).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFieldGroups/c_ManageFieldGroups.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFieldGroups/c_UpgradesandFieldGroups.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFieldGroups/t_WorkWithFieldGroups.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFieldGroups/t_RearrangetheFieldGroupOrderinaClass.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFieldGroups/t_MoveFieldsBetweenFieldGroups.html

## Simple field details
**Where:** Project Tree > class > select simple field > Details window

| Group | Setting | Default / notes |
|---|---|---|
| **General group** | **Field populated by** | none. A locator of the class or `<fixed value>` (enables **Fixed field value**). **Go to locator details** opens the locator; for inherited fields shows the parent locator |
| | **Field formatting method** | Existing formatter; **Formatters** button creates one |
| | **Always CAPITAL letters** | Selected |
| **Training group** | **Show in training dialog** | Selected for fields mapped to group locator subfields; disabled by default for non-group locators |
| | **Monitor for automatic learning** | Cleared. Only for trainable locator fields with online learning and **Automatic training after Validation** on |
| **Thresholds for Validation group** | **Minimum confidence for locator** | 10% |
| | **Minimum confidence for valid** | 80% |
| | **Minimum distance to second best alternative** | 10% |
| **Reread Options group** | **Recognition profile** | No reread by default; **Recognition Profiles** button creates one |
| | **Minimum confidence to accept reread result** | 70% |

- Monitor for automatic learning: a document is flagged only when the user changes the field's coordinates (auto-complete or lasso); typing a new value without coordinates does not qualify. The setting is not inherited by child classes.
- Reread places a zone over the located field and re-recognises with the chosen profile; needs a valid field location. A Tungsten Clarity zone profile cannot be used for reread. Script event `<FieldName>_AfterFieldReread` controls which value is kept.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_ConfigureSimpleFieldDetails.html

## Bulk edit fields
Edit several fields at once in a grid.
- Ctrl-click (Ctrl + Shift for a range) fields in the Project Tree, or select the **Fields** node and **Show Fields in Multi-Selection**, or double-click the **Fields** node.
- Grid: fixed **Field** column (field and class), one column per field-detail setting. Select one or several fields in the **Field** column; the top editable row applies changes to all selected; cells also editable by double-click.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_BulkEditingMultipleSelectedFields.html

## Field confidences
Alternatives below **Minimum confidence for locator** are ignored; the best remaining one fills the field. The field is invalid if its confidence is below the valid threshold or the gap to the second-best is below the minimum distance. Example with defaults: best 81%, second 75% is not confident; second must be below 71%. If best and second-best are equal, the minimum distance is ignored so the document is not invalid when the correct value is returned.
- Boundary conflict: the simple field details page says valid needs confidence higher than **Minimum confidence for valid** and a distance greater than or equal to **Minimum distance to second best alternative**, so a second-best of exactly 71% would pass there, while this page says it must be less than 71%.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_FieldConfidences.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_ConfigureSimpleFieldDetails.html

## Extraction Results window
Shows per-field results for documents you extracted manually.
**Where:** Documents window, **List View**, select document set and subset, select documents, right-click > **Extract**; then **View** tab > **Windows** group > **Extraction Results** (hidden by default; shares space with Classification Results; can float or dock)

| Column | Content |
|---|---|
| **Field** | Field name with valid/invalid indicator |
| **Content** | Extracted value; double-click a table field row to open **View Table for Field** (table master and cell values) |
| **Confidence** | Field confidence |
| **History** | Information button opening the property change history; only when **Save field property change history** is enabled on **Project Settings - General** |
| **Comment** | Extra information |

The document's classification result is shown above the table.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OptimizingExtraction/t_ViewingExtractionResults.html

## Address Evaluator
Compares results of Format Locators (zip code and city mandatory; street and state/region optional) with a delimited address database and returns matching records; like the Database Evaluator but also validates field positions (for example zip code beneath city). Group type: map subfields via links or **Create and Assign Fields**.
**Prerequisites:** address database file, Format Locators returning valid results, the evaluator added, a test document set. Input locators must be above the evaluator.
**Where:** Address Evaluator **Properties**

| Tab | Setting | Default / notes |
|---|---|---|
| **General** | **Import File** | Delimited file such as CSV or text |
| | **Ignore case** | Selected (lower-cases search and lookup strings) |
| | **First line contains caption** | Selected |
| | **Field delimiter** | `;` |
| | **String Substitution** | **Search Text** to **Replacement Text** applied to document and database; Add, Delete, Modify |
| | **Database Preview** | Sample rows |
| **Mapping** | **Mapping Database Fields To Locator Results** | **Database Field:**, **Locator Field:** (any locator subfield above the evaluator), **Field Type:** (Zip Code and City required) |
| | **Minimal Confidence group**: **Other Text**, **Numeric Field** | 50 each |
Then **Test**, **Close**, save, assign fields.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AddressEvaluator/c_AddressEvaluator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AddressEvaluator/t_ConfiguringanAddressEvaluator.html

## Address Locator
Finds address blocks (one line or 2 to 7 lines) on machine-printed US documents on all pages; alternatives sorted by confidence (lower if part is illegible), with fixed subfields such as name, street, city that cannot be added, removed or renamed. Locator settings can change without affecting field assignments.
**Where:** Address Locator **Properties** > **General** tab
| Setting | Default |
|---|---|
| **Max. alternatives** | 20 |
| **Min. confidence** | 50 (only matches above it are returned) |
**Gotchas:** with several addresses on a document, narrowing is the solution builder's job (regions or a simple script). To use a region: **Regions** tab, optionally clear **All pages** and pick the page, set **Access** to **Inside the regions**, lasso the address with a generous border on a representative document (more regions allowed), **Test**, **Close**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AddressLocator/c_AddressLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AddressLocator/t_ConfigureAnAL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AddressLocator/t_ReduceAddressAlternativeswithRegions.html

## Advanced Evaluator
Votes across up to three input locators per subfield (typical invoice/PO header and amount fields or custom subfields) without scripting, for example Postage from a Format Locator, an Amount Group Locator and a Database Locator. Group type; create subfields before mapping fields.
**Where:** Advanced Evaluator **Properties** > **Subfields** tab, **Evaluation Settings** tab

Subfields:
- Move predefined subfields from **Available Subfields** to **Evaluator Subfields** (arrow buttons). Predefined subfields cannot be modified, renamed or deleted.
- Custom subfields: add button, name it (follow naming conventions, for example no period), rename/delete, reorder with up/down.
- Each evaluator subfield appears as a vertical tab on **Evaluation Settings**.

Per subfield:
| Setting | Default / notes |
|---|---|
| **Formatter** | none. Alternatives are compared in formatted form (different date formats otherwise never match). Output alternatives are formatted; input locator alternatives are not changed |
| **Input Locator 1 / Input Locator 2 / Input Locator 3** | none. Only locators above the evaluator in the class are listed |
| **Use this evaluation step for processing** | Selected (check box per numbered step) |
| Evaluation value per input locator | Use (alternatives at or above threshold; only when a single input locator is selected), Ignore (default), Equals (compare with the other selected locators) |
| **Training** | For trainable inputs: G (generic), S (specific), § (rule-based) buttons, all selected by default |
| **Input Locator Minimum Confidence** | 60 (only with Use) |
| **Output confidence set to** | Cleared; value 60 |

Evaluation step logic:
- Steps run in order; the first step that returns at least one alternative ends evaluation for that subfield; results sorted by confidence.
- With several locators set to Equals, only alternatives found by every selected locator count. Output confidence is the highest input confidence at the same position, reduced proportionally if not all locators agree on position (2 of 3 gives 2/3; 1 of 2 gives half). Alternatives without position data are used only when none have position data.
- If input results differ for a subfield, they are ignored (for example Advanced Zone Locator vs Format Locator disagreeing on Order Number leaves the field empty).
- Trainable input algorithm and training type are set on the trainable locator's **Advanced** tab.

**Gotchas:**
- Renaming an input locator subfield deletes the evaluator's settings for that input and step.
- Several trainable inputs: the mapped field is trained for all of them though shown once in Edit Document. A trainable input makes the mapped field trainable and visible in Edit Document; clear **Show in training dialog** to hide it.
- Testing: split **Test** button (same three execution modes as other dependent locators). **Test Results** shows best alternative and output confidence per subfield (empty if none); expand for alternatives and how each was reached; best highlighted green, others blue. With a **Script Locator** input that depends on others, test with **Run All Previous Locators and Evaluators**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedEvaluator/c_AdvancedEvaluator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedEvaluator/t_AddingaPredefinedSubfieldtotheEvaluatorSubfieldsList.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedEvaluator/t_CreatingaCustomSubfieldforEvaluation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedEvaluator/c_SubfieldsforEvaluation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedEvaluator/c_EvaluationSteps.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedEvaluator/t_DefiningInputLocatorsforaSubfield.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedEvaluator/c_AdvancedEvaluatorsandTestResults.html

## Chapter 2: Transformation - extraction options (locators)
| Section | Locator / technique | Notes |
|---|---|---|
| Extraction from unstructured documents | Learn-by-example locator | For documents without consistent layout (contracts, letters, drawings); works best on natural language text |
| Extraction from invoices | Several locators, some learn-by-example | Header data, line items, amounts; line item matching against a purchase order database, or line items without a PO reference |
| Extraction from forms | Form locators with zones | Background (pre-printed zones and labels) removed automatically for OCR/ICR; zones auto-registered for shift, stretch, skew |
| Extraction from tables | Advanced Table Locator | Separate recognition engine plus machine learning finds multiple tables; three levels of automatic table identification depending on configuration and training; table data available downstream via export |
| Extraction – check processing | Parascript technology with the FormXtra engine | Data from checks |
| Extraction from key-value pairs | Key-Value Pairs Locator | Zero configuration and no training; users give keywords as hints per value |
| Extraction from DocAI Accelerators | Predefined Document Type Locator | Talks to the cloud-based DocAI Accelerators; predefined document types with all subfields, no extraction setup |
| Auto Extract | Auto Extract Locator | Uses a Large Language Model, driven by field names or a simple worded description; no config, scripts or training; several subfields per locator |
| Database extraction | Fuzzy database lookup | Identify senders (vendor of an invoice, customer of a letter) |
| Extraction - other | Additional locators | Includes highly customised scripting |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 2: Transformation - Natural language processing locators
The NLP engine is installed separately and supports several languages. A script can post-process
results alone or together with a locator.
| Locator | Output | Notes |
|---|---|---|
| Named Entity Locator | Entities into fields: a simple field gets the entity name only; a table field also gets entity confidence, type and sentiment | You must customise a script to interpret results. Custom entities: your own entity file, several languages |
| Sentiment Locator | Overall mood/sentiment of the document | Script needed to interpret results |
| Summary Locator | Summary of the document | Example: store summary alongside archived documents for search |
| Themes Locator | Theme or topic | Available for custom analysis via script |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 2: Transformation - Tungsten Search and Matching Server
Standalone 64-bit server, multi-CPU fuzzy search in a database. Use it to extract data from documents or
to look up data an operator entered.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
