# Transformation Designer: locators, Tables (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Document Viewer and its modes (default, zone, table)
- Tables: Table Locator vs Advanced Table Locator
- Column pool: global and user-defined columns
- Table models
- Table header packs
- Table detection: concept and levels
- Enable table detection for a class
- Table Extraction Set and table training documents
- Detect tables for documents
- Edit a table training document (Table Training window)
- Train and retrain a project for table detection
- Fields: project-level vs class-level, simple vs table

## Document Viewer and its modes (default, zone, table)
| Mode | When |
|---|---|
| Document Viewer | Default; double-click a document. View and test only; no locator or project changes. |
| Document Viewer (zone mode) | Only while configuring a zone for an Advanced Zone Locator; adds zone tools. |
| Document Viewer (table mode) | Only while Table Locator properties are open; reverts to default when they close. |
- Opens floated by default in every mode; an already-open viewer switches mode automatically when Table Locator or zone locator properties open.
Default-mode toolbar: **Show Text** (recognition text, only with recognition results), **Show Original Image**, **Show Black and White Image**, **Previous Document** / **Next Document**, **Previous Page** / **Next Page**, **Zoom In** / **Zoom Out**, **Best Fit**, **Fit to Width**, **Rotate Left** / **Rotate Right**, **Save**, **Select paragraphs**, **Classify Current Document**, **Extract Current Document**, **Classify & Extract Current Document**, **Help**.
- **Save** stores manual edits to OCR text; only for training documents in the Classification Set.
- **Select paragraphs** toggles paragraph highlighting; shortcut **Save as training text for selected class** adds paragraphs to the extraction training set of the selected class.
Table-mode toolbar is reduced: **Show Text**, **Show Image**, page and document navigation, **Zoom In** / **Zoom Out**, **Best Fit**, **Fit to Width**, **Help** (no rotate, Save, Select paragraphs, classify/extract or black-and-white buttons listed), plus **Show Selected Document** (Test Documents / Design Document: Design Document shows the document where the master cell is drawn, to check the design on other documents) and **Show projected columns** (highlights projected columns found with the current Table Locator settings). 
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/c_DocumentViewerModes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/r_DocumentViewer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/r_TableViewer.html

## Tables: Table Locator vs Advanced Table Locator
Table properties are defined on the Project Settings **Tables** tab (column pool, table models, table header packs) and used by a table locator.
| Locator | Best for | Online learning |
|---|---|---|
| Table Locator | Invoices with one line-item table, possibly spanning pages; any later tables are ignored | Available |
| Advanced Table Locator | Documents with several tables; a separate recognition engine assigns a table type to every table, trained with design-time documents; use one locator per table to extract | Not available; all training at design time |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/c_ManageTables.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/c_TableLocatorOptions.html

## Column pool: global and user-defined columns
The column pool lists table columns (by caption and ID) that can be added to table models.
**Where:** **Project Settings** > **Tables** tab > **Column Pool** group. Toolbar: **Add New Column**, **Delete Selected Column**, **Edit Name**. Add: enter the name in the **Default** field. Rename: double-click, edit **Default**, OK. Then OK and save the project.

Fifteen global columns are created with each project (English names by default; other language names can be added; highlighted yellow; renamable but not deletable):
| Column | Meaning |
|---|---|
| **Position** | Supplier's line item number |
| **Quantity** | Quantity invoiced |
| **Description** | Item text |
| **Unit Price** | May be discounted |
| **Total Price** | May be discounted |
| **Unit Measure** | Package size of a unit (1, 10 or 1000 items), not kg/inch/litre |
| **Article Code** | Buyer's article code |
| **Supplier Article Code** | Supplier's article code |
| **Order Number** | Purchase order number |
| **Purchase Order Item Number** | Matching PO line ID |
| **Delivery Note Number** | Delivery note number |
| **Tax** | Percentage rate |
| **Tax Amount** | Monetary amount |
| **Discount** | Percentage rate |
| **Discount Amount** | Monetary reduction of total price, not unit price |

User-defined columns: unlimited; IDs start at 20001 and increment; a deleted ID is never reused unless it was the last one.
**Gotchas:** Automatic table detection on invoices works only with the global columns; it cannot calculate user-defined columns.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/c_TheColumnPool.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/c_GlobalColumns.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/c_User-DefinedColumns.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/t_ManageUserDefinedColumns.html

## Table models
A table model is a named subset of the column pool (global or user-defined columns) that tells a table locator which columns to extract. A column can be reused in several table models (for example Quantity in an invoice table model and an order table model).
**Where:** **Project** tab > **Configuration** group > **Project Settings** > **Tables** tab > **Table Models** group.
| Toolbar | Does |
|---|---|
| **Add New Table Model** | Inserts a new model (name it, OK). |
| **Delete Selected Table Model** | Deletes the selected model (confirm Yes). |
| **Edit Table Model Properties** | Opens the model properties window: **Assign** / **Unassign** columns, reorder with **Move Up** / **Move Down**. |
- Rename: select the model name, type the new name, press Enter.
- Each column in a model may have a default value: select its cell in the **Default Value** column and type.
- Every column is visible during validation by default except "Match Remark"; clear **Visible** to hide a column in validation.
- Select **Close** to save the model, then OK and save the project.
**Gotchas:** The global and user-defined columns the model needs must exist before you build the model. Models are used by the Table Locator, Advanced Table Locator and table detection labels; a table model can also be created on demand from the Table Training window.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/c_TableModels.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/t_ManageTableModels.html

## Table header packs
A table header pack teaches a Table Locator (1) which lines of a table are header lines versus not, and (2) which keywords identify each column (for example "qty", "quant." for Quantity; "Menge", "Anz" in German).
**Where:** **Project Settings** > **Tables** tab > **Table Header Pack** group.
| Toolbar (Tables tab) | Does |
|---|---|
| **Add New Table Header Pack** | Creates a pack and opens **Edit Table Header Pack**. |
| **Delete Selected Table Header Pack** | Deletes the pack. |
| **Edit Table Header Pack** | Opens the training window. |
| **Import Table Header Pack** | Imports a pack (.llp file) from another project. |
| **Export Table Header Pack** | Saves the pack as a .llp file named after the pack. |

Edit Table Header Pack window:
- Tabs: **Status** (counts of trained header and non-header lines, quality), **Notes**, **Headers** (columns and their keywords), **What to do**, **How to do it**.
- Viewer pane: snippet viewer under **These lines were identified as headers** (draw a rectangle around a column heading, pick the column from the shortcut menu: the keyword is added to that column on Headers tab) and an image viewer (hover a line to see its recognition result; recognised header lines show green).
- Toolbar: **Previous Document**, **Next Document**, **Zoom In**, **Zoom Out**, **Best Fit**, **Edit training data for header lines** (opens **Edit Header Lines** with two text boxes, **Header Lines** and **Non-Header Lines**, one line per entry), **Help**.

Training steps that matter:
1. Ctrl + select a header row on the image (turns green).
2. Optionally Ctrl + right-click non-header rows that could be confused with headers.
3. Map each header keyword in the snippet to a table model column; extra keywords per column are separated with semicolons.
**Gotchas:** Quality shown on the Tables tab rises with more trained header lines and keywords; the docs recommend at least 100 different invoices. For multiple languages make one header pack per language: a Table Locator can use more than one pack, and language packs are reusable across locators. Predefined header packs are installed in the installation directory for import and modification.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/c_TableHeaderPacks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/t_ManageTableHeaderPacks.html

## Table detection: concept and levels
Table detection uses a separate recognition engine plus machine learning to find multiple tables on a document automatically. Three levels:
| Level | What it needs | Where results are available |
|---|---|---|
| 1. Table detection | Only **Enable Table Detection** on the class. Detects all tables. | XDoc only; script is the only way to use them. |
| 2. Table classification | Training documents with tables labelled with a table model. | Classification result in the XDoc after the Advanced Table Locator runs (also usable by script). |
| 3. Table and column classification | Columns of labelled tables also labelled with table model columns. | Advanced Table Locator extracts a table with specific columns. |
**Gotchas:**
- Not supported for right-to-left languages.
- Levels 2 and 3 rely on design-time training only: no online learning, and no training documents are collected in production. You must train before release, and retrain manually when requirements change.
- One training document may carry several table labels (same or different).
- To extract several tables per document type you need one Advanced Table Locator per table label.
- A script can use detected table objects at any point without any training documents (see the Transformation Designer Scripting Help).
- Example in the docs: an Operating Expense table on annual reports with varying table names (Operating Expenses, Operating Costs, Operating Budget) and column names (Current Year, This Year, 2022): label examples of each variant with the same table model and label the columns.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/c_ManageTableDetection.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/c_UseTableDetectionResults.html

## Enable table detection for a class
**Where:** Project Tree > select class > Details pane > **Table Detection** group.
| Setting | Default | Meaning |
|---|---|---|
| **Enable Table Detection** | Cleared | When on, tables are always detected for documents of this class, even with no training documents and no Advanced Table Locator; all detected table data is written to the XDoc during testing and at runtime. Cleared = no detection. |
Repeat per class.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/t_EnableTableDetection.html

## Table Extraction Set and table training documents
The Table Extraction Set holds a class's table training documents.
**Add documents:** open a Test Set (documents ideally already classified and recognised), select the class (you are prompted to enable table detection if it is off), right-click documents > **Add to Training Set of Selected Class (Table Extraction)**.
- New documents start excluded from training (Exclude from Training icon in the **Use** column); adding at least one table label includes them (Include for Training icon). You can include an unlabelled document manually but it can hurt training.
Training rules stated by the docs:
- Every table in an included document is used for training, even unlabelled ones; unlabelled tables become "unknown".
- Tables in excluded documents are never used and are treated as "unknown", even if labelled.
- Classification degrades if two different tables share one label, or two tables of the same kind get different labels.
- Best practice: label all relevant tables in an included document, or exclude the document.
- An included document without labels hurts training if its tables resemble labelled tables elsewhere.
- Each table label points to one table model; several labels in one document can use the same model with different settings.
**Gotchas:** Noisy or distorted images give poor results; use ideal yet typical documents, not mock-ups.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/t_AddDocumentToTableExtractionSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/c_EditTableTrainingDocuments.html

## Detect tables for documents
Prerequisites: table detection enabled for the class; documents need recognition results (you are prompted to recognise if not).
1. Open a document set, select documents, right-click > **Detect Tables**.
2. If recognition results are missing or table data already exists, a prompt warns that recognition is needed and existing table data is lost; Yes proceeds.
3. Optionally view detected tables with **Open in XDoc Browser** on the shortcut menu.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/t_DetectTablesforDocuments.html

## Edit a table training document (Table Training window)
**Where:** select class > Table Extraction Set > Documents toolbar > **Table Training**.
1. Expand documents/pages; the selected table is green, others blue.
2. Select the green table or **Assign Table Label** > choose a table model > OK (or **Table Models** to create one on demand).
3. Optionally select a column or **Assign Column Label**; the list is limited to the applied table model's columns (**Table Model** to edit the model and add a column).
4. Repeat for every included document of the class.
5. **Table Label Settings**:
| Setting | Default | Meaning |
|---|---|---|
| **Table Label** | | Label name of the selected table. |
| **Row Header** | | Select if the table has a header row with column labels at the top. |
| **Threshold** | | Slider: confidence required for a confident table extraction. Disabled while auto optimize is on. |
| **Auto optimize threshold** | Selected | Optimises the threshold for all listed labels automatically. |
6. **Train and Classify Tables** trains only the selected class and its training documents. Low confidence for a table or column label means add more training documents showing it.
7. Toggle inclusion per document in the **Use** column.
**Gotchas:** Project-wide training via the **Process** tab trains only classes with recent changes; a class just trained in the Table Training window is not retrained unless its training documents changed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/t_EditTableTrainingDocument.html

## Train and retrain a project for table detection
No online learning: if you do not train before release, no table training data is used in production.
1. Documents window > **Save All Documents**.
2. **Process** tab > **Train** group > **Extraction & Table Extraction** (also trains trainable locators and untrained classes) or **Table Extraction**.
3. **Project** tab > **File** group > **Save**, then **Release Project**.
Retrain when: an existing table changes and stops extracting; a new table appears on documents of an existing class; a new document type with tables is to be processed. Steps: add training documents, label tables and columns, add or edit the Advanced Table Locator or script, test, train.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/t_TrainAProjectForTableDetection.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/c_WhenToRetrainProjectForTableDetection.html

## Fields: project-level vs class-level, simple vs table
- Project-level fields (on the Project Class) are extracted at the start of classification, before class extraction; they can feed classification (bar code, Classification Locator) and are populated by a default value or a locator.
- Gotcha: if a child class overrides an inherited project-level field to use a local locator, that field is NOT populated in testing or production, because project-level fields are extracted before classification and child class extraction.
- Class-level fields are processed after classification, during extraction, by default value or locator. Subclasses inherit them; inherited fields cannot be deleted, but subclasses can assign another locator or change confidences.
- Selecting the class's **Fields** node shows a summary of fields and their locators.
- Simple field: one value. Table field: cells filled through a table model plus locator. Only **Table Locator**, **Advanced Table Locator**, **Predefined Document Type Locator**, **Line Item Matching Locator** and **Standard Evaluator** support table fields (per the field pages; conflicts with the locator catalogue, see Gaps).
- Work with fields: select the field group, **Design** tab > **Create** group > **Add Field** or **Add Table**; **Rename** / **Delete** in the **Edit** group; reorder in a field group with **Move Up** / **Move Down** (not inside inherited groups). Assign a locator in the field's **Locator** setting (needs at least one locator and one field).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_ManageFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_ProjectLevelFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_ClassLevelFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_SimpleFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/c_TableFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_WorkWithFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_RearrangingtheFieldOrderinaClass.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_AssigningaLocator.html
