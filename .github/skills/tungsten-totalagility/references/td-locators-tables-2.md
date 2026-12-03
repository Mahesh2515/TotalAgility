# Transformation Designer: locators, Tables (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Table field details
- Advanced Table Locator
- Table training window (Advanced Table Locator)
- AI Table Locator
- Table Locator: overview and automatic vs manual
- Table Locator: automatic extraction algorithms
- Table Locator: configuration (Settings and Advanced tabs)
- Table Locator: manual mode (master item, cells, registration)
- Table Locator: testing and expert mode

## Table field details
**Where:** Project Tree > class > select table field > Details window
| Setting | Default / notes |
|---|---|
| **Locator** | none; changing it later may affect existing settings; **Go to locator details** link |
| **Table model** | none; **Table Models** opens **Project Settings - Tables**; **Configure Table Model** edits it. One row per model column |
| **Column:** | Header caption from the table model |
| **Formatting:** | no formatting. Applied after extraction and when a validation user confirms a cell. Column sums need an Amount Formatter (double value) |
| **Confirm:** | Cleared. Forces Enter-confirmation per row in Validation |
| **Always Valid:** | Cleared. No manual confirmation ever needed |
| **Reread:** | no rereading. Needs a valid cell location. Script event `<FieldName>_AfterCellReread` |
| **Minimum confidence to accept reread result** | 70, global for all reread columns |
| **Recognition Profiles** | Opens **Project Settings - Recognition** tab |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ManageFields/t_ConfigureTableFieldDetails.html

## Advanced Table Locator
Uses table detection results from a separate recognition engine; extracts nothing on its own, so enable table detection and train first. Design-time training only (no online learning). Table type: apply a table model, then **Create and Assign Fields** creates the table field.
- One Advanced Table Locator per table label; several tables on one document need several locators.
- Add 20 to 30 training documents per table model.
- Table detection does not support right-to-left languages.

**Where:** Advanced Table Locator **Properties**
| Setting | Values / default |
|---|---|
| **Table Model** | Existing model, or **Table Models** to open **Project Settings - Tables** |
| **Filter tables** (several detected tables with the same model) | **The first table:** (default), **The last table:**, **The best table:** (highest confidence), **Concatenate all tables with confidence above:** (70%; joins all qualifying tables into one) |

Training steps:
1. In the Test Set select documents > **Train for Table Extraction** (adds them to the Table Extraction Set).
2. In the Table Extraction Set, documents still needing table training are marked **Exclude from Training**; trained ones **Include for Training**. Double-click one to open **Table Training**.
3. Pick the table (page navigation) > **Assign Table Label** (**Select a table model as table label**; `<None>` removes); click each column > **Assign Column Label** (**Assign column label for**). **File** > **Close** saves.
4. **Save All Documents** in the Documents window.
5. **Process** tab > **Train** group > **Extraction & Table Extraction** or its **Table Extraction** sub-option.
6. **Test** in the locator properties; **Close** saves.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/c_AdvancedTableLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/c_MultipleTablesWithSameTableLabels.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/t_ConfigureATL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_TrainableLocatorMethodTypes.html

## Table training window (Advanced Table Locator)
The Advanced Table Locator requires training tables in the **Table Training** window. It lists every document in the **Table Extraction Set** for the selected class.
**Where:** Not stated on this page (the td-5 Advanced Table Locator configure page opens it by double-clicking a document in the Table Extraction Set); it has a menu and a toolbar at the top.
- Each document header has an include/exclude icon (**Include for Training** / **Exclude from Training**). Excluded documents still show assigned and predicted labels, but they are not used for training (information only).
- Left pane per document: **Table #**, **Page #** (a multi-page table shows a range such as 3-7), **Table Training Status** (icons), **Assigned Label** (`<None>` if unassigned), **Predicted Label** (with confidence in parentheses; aim: predicted matches assigned with high confidence).
- Per selected table, column list: **Column #**, **Assigned Label**, **Column Training Status**, **Predicted Label**.
- Status meanings (icons lost): classified successfully; failed classification due to a label training conflict (similar tables labelled with different table models); not labelled but can be classified; no training information; training information no longer valid (retrain with **Train and Classify Tables**).
- Right pane: selected table highlighted blue, others green; labels shown above the table. Double-click a table to apply a label; click a column to apply a column label. Selecting a multi-page table jumps to its start.

| Toolbar / menu item | Does |
|---|---|
| **Previous Document** / **Next Document**, **Previous Page** / **Next Page** | Navigation |
| **Expand/Collapse** | Expand or collapse all documents (state also ticked in View menu) |
| **Show/Hide Labels** | Toggle table labels in the viewer |
| **Train and Classify Tables** | Trains tables for the selected class, then classifies tables on the document |
| **Assign Table Label** / **Assign Column Label** | Open the assign label windows |
| **Table Label Settings** | Opens the Table Label Settings window |
| **Zoom In**, **Zoom Out**, **Best Fit**, **Contents** | View and help |

**Gotchas:** status icons are images only in this text; see Gaps.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/c_TableTraining.html

## AI Table Locator
Uses the same recognition provider as the Auto Extract Locator. You pick a table model and write descriptions of the table and its columns. Extraction type "table" (maps to a table field). The table field cannot be mapped until a table model is assigned; after model and descriptions, use **Create and Assign Fields**.
**Where:** AI Table Locator **Properties**. Prerequisites: locator method added; a document set with suitable test documents.

| Tab / setting | Default | Notes |
|---|---|---|
| **Table Details**: **Table Model** | - | Existing table model; **Table Models** opens Project Settings - Tables tab |
| **Table Details**: **Table Description** | - | Overall description; a button opens a larger **Description** window |
| **Table Details**: **Table Columns** | - | Filled from the model; describe each column |
| **Settings**: **Lines before each table** | 2 | Lines expected before the table |
| **Settings**: **Lines after each table** | 2 | Lines expected after |
| **Settings**: **Number of pages** | 10 | Pages expected in a document containing the table |

Test via **Test Results**; **Close** saves.
**Gotchas:** provider configuration is not described on these pages beyond "same as Auto Extract Locator".
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AITableLocator/c_AITableLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AITableLocator/t_ConfigureAnAITableLocator.html

## Table Locator: overview and automatic vs manual
Finds tabular data; one Table Locator matches one table model (defined in project settings); every document table is mapped to that model. Extraction type "table": configure a table model first, then **Create and Assign Fields** creates the table field.
- **Automatic** mode works for tables that have at least quantity, unit price and total price columns. It requires a Format Locator that finds monetary amounts on the whole document; a Line Item Matching Locator can also be the input, and its results are taken over.
- **Manual** mode: select one line item in a sample document and the values for it.

| Feature | Automatic | Manual |
|---|---|---|
| Unknown table structures | Yes | No |
| Tables that are neither invoices nor orders | No | Yes |
| Multi-row line items, data of one item in different rows, overlapping columns, multi-row cells, optional rows, optional cells, comments, intermediate headers | Yes | Yes |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/c_TableLocator.html

## Table Locator: automatic extraction algorithms
Five algorithms. Run order (per expert mode page): 1 Amount-based, 2 Position-based, 3 Header-based, 4 Lines-based, 5 Layout-based.
| Algorithm | How it works | Conditions / tips |
|---|---|---|
| Position-based | Finds a left column with regularly increasing position numbers (0010, 0020...), then consistent unit price / total / quantity; rest becomes description and article code. | Table at least 10% of page width, not on the right half of the document; gap between header and first position no wider than 300 pixels. |
| Amount-based | Uses a format locator's amounts and quantities; finds consistent Unit Price * Quantity = TotalPrice; tests unit factors 1, 100, 1000. | Pages after the first reuse column geometry from rows found on page 1 as templates. |
| Header-based | Uses Table Header Packs; cells placed by trained header positions; rows may span lines. | Train all column headers, even those not in the table model; expert mode shows header texts missing from the pack. |
| Line-based | Uses graphical lines to split into columns, rows, cells; headers assign columns. | Train headers in the table header pack. |
| Layout-based | Assumes stable line item layout (left-aligned text, right-aligned numbers at fixed positions), page by page, builds a template. | Works best with stable layout and many line items; poorly with one or few. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/c_AutomaticTableExtraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/t_UsingExpertModeforTestingTables.html

## Table Locator: configuration (Settings and Advanced tabs)
**Where:** Properties, **Settings** tab; manual mode also **Master Item** and **Cells** tabs; then **Advanced** tab; automatic mode also the Knowledge Base tab (covered in another lane).

**Settings** tab
| Setting | Default | Notes |
|---|---|---|
| **Table model** | none | **Table Models** opens Project Settings **Tables** tab. |
| **Detection mode** | Automatic | Automatic or Manual; enables different settings. |
| **Enable training** | Cleared | Automatic only; makes it a trainable locator; needs a training set from samples or Validation documents. |
| **Locator that finds amounts** | empty | Automatic only. Must return all amount alternatives (best: Format Locator for all amounts; or a script locator). Not a locator or subfield that returns a single value (for example not a group locator subfield). |
| **Line Item Matching Locator** | none | Automatic only; must be configured and positioned above the Table Locator in the Project Tree. |
| **Select a sample image** | none | Manual only; image for the master item. |
| **Table header packs** | Cleared | Manual: same role as start of table (ignore rows above), header pack result takes precedence. Automatic: very important, finds the top and segments columns; start-of-table dictionary used only if the pack fails. |
| **Find the start of the table** | | **Use a dictionary** (Cleared; refresh button) or **Use a locator** (Cleared). A Classification Locator cannot be used. Header pack is always evaluated first; dictionary/locator only if it finds nothing. Docs: you should always use a header pack plus a dictionary or locator, if available. |
| **Find the end of the table** | | **Use a dictionary** or **Use a locator** (both Cleared); no Classification Locator. |
| **Dictionaries** | | Opens Project Settings **Dictionaries** tab. |

**Advanced** tab
| Setting | Default | Notes |
|---|---|---|
| **Search for interleaved order numbers** | Cleared | For collective invoices grouped by order or delivery note numbers. Then choose **Order numbers** (default) or **Delivery note numbers**, a **Locator** (empty; locators using table models excluded) and **Threshold** (80). Found numbers are copied into the appropriate table column. |
| **Embedded Columns** | | Rows of **Column** (search column), **Locator** (a Format Locator listed before the Table Locator), **Threshold**, **Destination Column**: a regex match in the search column is copied to the destination (example: delivery number inside Description), rest of the cell is kept. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/t_ConfigTL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/c_OrderNumbers.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/c_EmbeddedColumns.html

## Table Locator: manual mode (master item, cells, registration)
Use the line item with the most rows as master item; flag rows missing in other items as optional.
**Master Item** tab
| Setting | Default | Notes |
|---|---|---|
| **Optional lines** | empty | Lines flagged optional in **Lines** (shown lighter green). |
| **Many comments per item** | Cleared | For large gaps from comments between items. |
| **Text anchor** | Cleared | Then **Input locator** (empty; table-model locators excluded; refresh to save the anchor position on the reference document). |
| **Automatic** (registration) | Cleared | Then **Minimum registration confidence** 50%, **Maximum horizontal offset** 40.0 mm, **Maximum vertical offset** 25.0 mm. |
Steps: Documents window in List View, open a sample, draw a box around a complete table row sized to fit all rows; it appears in the Lines viewer; flag optional lines; Test; save.
Automatic registration: helps with shifted or skewed documents in manual mode; the concept page calls it the default mode (but the Master Item table lists **Automatic** as Default: Cleared, see Gaps); tune **Minimum registration confidence** and the offsets if results are poor; combine with table header packs for varying layouts and multi-line headers.

**Cells** tab (Model Column Mapping, Cell Settings)
| Setting | Default | Notes |
|---|---|---|
| **Model column** | empty | Reassigns the selected cell. |
| **Optional** | Cleared | Cell may be missing. |
| **Allow big gaps** | Cleared | Otherwise words in the cell cannot be more than 100 pixels apart. |
| **Startline** | empty | If -1, increase the cell height. |
| **Cell type** | empty | Detected when drawn; set "Not relevant" to accept any character (example: quantity 1 read as a pipe would otherwise discard the line item). |
| **Min. number of lines** | 1 | |
| **Max. number of lines** | 1 | Replaces the older approach of fixed line count plus script (still works). |
Draw a box per cell in the Cells area; a check mark shows the column is defined. **Draw Anchor** adds anchor rectangles: they make the template more precise when the model has few columns but items have more cells; anchors are not data and cannot be mapped. Cells can sit anywhere in the item, even vertically, and span rows. The blue-rectangle template is passed line by line over the document.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/t_DefiningaMasterItem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/t_DefiningModelColumnMappings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/c_AutomaticRegistrationinManualTableMode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/c_OptionalRowsandCommentsinManualTableMode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/c_DefineTableCellsinManualTableMode.html

## Table Locator: testing and expert mode
Testing mirrors the Line Item Matching Locator: **Test Results** tab, Document Viewer (table mode), **Detected Alternatives** area, highlight modes **All Cells**, **All Rows** (default), **All Columns**, **Contrasted highlighting**, test execution modes **Run Only <LocatorName>**, **Run All Dependent Locators and Evaluators used as Input for <LocatorName>**, **Run All Previous Locators and Evaluators**, and **Next Document**. Status bar shows automatic or manual mode and, for a trainable table locator, which knowledge base or training document was used. Prerequisites: document set with documents from all classes, input locators tested, locator configured.
Expert mode: after testing, with **Test Results** open, press Ctrl + F12. Shows algorithm list, timings and a details pane; viewer colors: horizontal lines red, vertical brown, header green, interpolated blue. Buttons test one algorithm: **AB** amount-based, **PB** position-based, **HB** header-based, **LB** lines-based, **YB** layout-based.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/t_TestingTableResults.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/t_UsingExpertModeforTestingTables.html
