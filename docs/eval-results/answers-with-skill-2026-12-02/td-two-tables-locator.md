# Two different tables per statement in Transformation Designer (2026.4)

## Answer

**No, the plain Table Locator is not the right choice for this.** One Table Locator matches one table model, and the docs say it suits documents with one line-item table: "any later tables are ignored". Your statements have two different tables, so use the **Advanced Table Locator**, with **one Advanced Table Locator per table**. That is **two locators**, each mapped to its own table field.

- **Training material:** the docs say to add **20 to 30 training documents per table model**. You have two models, so plan roughly 20 to 30 statements in which both tables are labelled. The same statements can serve both models. The docs do not say whether the 20 to 30 may overlap across models, so treat overlap as an assumption and check it with a benchmark.
- **Learning at run time:** **No.** The Advanced Table Locator has no online learning. All its training is done at design time, and the docs say to retrain manually and then release. Corrections made by operators in Validation do not improve it.

## Steps in Transformation Designer

1. **Project Settings > Tables tab.** Add the columns you need to the **Column Pool** (**Add New Column**). Fifteen global columns exist already, but they are invoice-oriented (Position, Quantity, Unit Price and so on). A policy summary and a claims history will need your own columns. Build two table models, for example `PolicySummary` and `ClaimsHistory`. Create the columns before the models; the model needs them to exist.
2. **Enable table detection for the class.** Select **Enable Table Detection** on the class. It is cleared by default. Table detection needs recognition with **Full document analysis**, which sends the whole document and is limited to 500 pages. If you want the Azure layout model, select **Use for table detection** in the recognition profile; it needs a provider that supports the layout model, or it errors. Right-to-left languages are not supported by table detection.
3. **Add the locators.** Add two Advanced Table Locators. For each one, set **Table Model** and set **Filter tables**:
   - **The first table:** is the default.
   - **The last table:**
   - **The best table:** picks the highest confidence.
   - **Concatenate all tables with confidence above:** is 70% by default, and joins all qualifying tables into one.
   - Use this setting for claims history that runs over several pages or is split into several detected tables, and test it.
4. **Create the fields.** Use **Create and Assign Fields** on each locator. This creates one table field per locator.
5. **Train.**
   - In the Test Set, select the documents and choose **Train for Table Extraction**. This adds them to the Table Extraction Set.
   - Double-click a document to open **Table Training**.
   - Select each table and choose **Assign Table Label**. Pick `PolicySummary` or `ClaimsHistory`.
   - Click each column and choose **Assign Column Label**.
   - Close to save, then **Save All Documents**.
   - On the **Process** tab, in the **Train** group, choose **Extraction & Table Extraction**.
   - Test in each locator's properties.
6. **Check the result.** Look at the predicted label against the assigned label and the confidence for each table. A conflict status means two similar tables were labelled with different models. Keep the two tables' columns and headings clearly different where you can.
7. **Retrain** when a table layout changes, a new table appears on documents of the class, or a new document type is added.

## Limits and things to check

- **Version:** the answer assumes TotalAgility 2026.4. You did not say which deployment type or licence tier you run. I found no restriction on the Advanced Table Locator for any deployment type in the cloud limits notes, but I did not find a statement that it is supported either. Confirm on your tenant.
- **Why not the Table Locator with two copies?** Even if you tried it, its automatic mode needs a table with at least quantity, unit price and total price columns, plus a Format Locator that finds amounts. Manual mode needs a master item drawn by hand. Neither fits two unrelated insurance tables. The docs describe it as aimed at invoices and orders.
- **Alternative to consider:** the **AI Table Locator** uses a table model plus a text description of the table and its columns. It needs no labelled training set, and uses the same recognition provider as the Auto Extract Locator. Its defaults are lines before 2, lines after 2, and number of pages 10. The docs do not describe how the provider is configured or licensed here. It is a reasonable first test against your sample statements, and you can compare it with the Advanced Table Locator in a benchmark. I have no documented accuracy figures for either.
- **If you still choose the Table Locator** (for example for one of the tables), online learning exists for it but is not automatic. It needs **Enable training** on the locator, a project created from the Extraction Group or Shared template, **Use Extraction Online Learning** under Project Settings > General > Online Learning > Advanced, and **Monitor for Automatic Learning** on the field. Even then, learning is not instant. A system task builds a dynamic knowledge base from the corrected documents at scheduled intervals, and the documents also go to **New Samples** for you to import and retrain. Operators' corrections in Validation (Thin Client) are the source. This is the opposite of what you get with the Advanced Table Locator.
- **Documentation conflicts:**
  - One page says only the Table Locator, Advanced Table Locator, Predefined Document Type Locator, Line Item Matching Locator and Standard Evaluator support table fields. The locator catalogue also gives a table type to the AI Table Locator and others.
  - The docs also disagree on how many trainable locator methods there are (five, seven or eight).
  - Neither conflict changes the recommendation, but check on your tenant that your locator can be mapped to a table field.
- **Not stated in the 2026.4 documentation:** how many training documents the AI Table Locator needs (none stated), and how the Validation client displays two separate table fields for one document. See the Validation and table pages for the operator view.

## Sources

- Table Locator vs Advanced Table Locator: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Tables/c_ManageTables.html
- Table detection options: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TableDetection/c_TableLocatorOptions.html
- Advanced Table Locator: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/c_AdvancedTableLocator.html
- Multiple tables with the same table labels: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/c_MultipleTablesWithSameTableLabels.html
- Configure an Advanced Table Locator: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/t_ConfigureATL.html
- Table training: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/c_TableTraining.html
- Trainable locator method types: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/c_TrainableLocatorMethodTypes.html
- Table Locator: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/c_TableLocator.html
- Configure a Table Locator: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TableLocator/t_ConfigTL.html
- AI Table Locator: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AITableLocator/c_AITableLocator.html
- Configure extraction online learning: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/t_EnablingExtractionOnlineLearning.html
- Extraction online learning: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ExtractionOnlineLearning.html
