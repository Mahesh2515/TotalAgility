# Form actions and events: DB query

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- DB query action
- DB query: get records
- DB query: add records
- DB query: update records
- DB query: delete records
- DB query: stored procedures
- DB query: database views
- DB query: inserting multiple records (outcome matrix)

## DB query action
Reads or writes database records from a form or control; supports multi-row insert, LIKE-style search, stored procedures and views.
**Where:** **Type** = **DB query** (default `DBQuery1`) > **Configure** > **DBQuery** dialog. Query types: get, add, update, delete, stored procedure, views (each below).
Common settings in the DBQuery dialog:
| Setting | Notes |
|---|---|
| Database connection **Local** (default) | global variable or typed connection string |
| Database connection **External** | secret name of a connection secret in configured external storage |
| **Schema** | schemas the DB user can access; none selected = user's default (typically dbo on SQL Server). New: schema selection |
| **Tables** | table to act on; columns listed under **Available columns** |
| **Record** | **Get** (default), **Add**, **Update**, **Delete** |
| **Test** | **Preview query** dialog (get) |
Sample values for design time: numeric -1, dates 01/01/1900, Byte 0, String blank, Boolean False.
**Gotchas:**
- Data Access Service supports only SQL Server and Oracle; SQL Server 'Always Encrypted' columns (2016+) are not supported.
- Connection string is case sensitive. If **Allow all** under **System** > **System settings** > **System** > **Whitelist** is off, only whitelisted connection strings work.
- ODBC and OLEDB do not support the XML data type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiondbquery.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbquerygetrecords.html

## DB query: get records
- **Record** = Get. Move columns to **Selected columns**; map each to a control, form/global variable or field (**Output value to**); per-column sort None/ascending/descending.
- **Return row count to**: control/variable/field for the row count.
- Search criteria: Column, Operator (e.g. Equal To, Begins with, ends with), Criteria, Logic (AND/OR); add several.
- All output parameters must be mapped.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbquerygetrecords.html

## DB query: add records
- **Record** = Add. Map each selected column's **Value** (control, form/global variable, field, or static). **Return rows affected to**.
- Multiple inserts: on the Table control **General** tab enable **Multi-select** and **Add and modify**; then **Perform multiple inserts** with **Insert all rows** (default) or **Insert selected rows**. Row multi-selection only exists for DB query actions on forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbqueryaddrecords.html

## DB query: update records
- **Record** = Update. Map column values; **Return rows affected to**; **Perform multiple updates** (default cleared).
- Conditions: Column, **Operator** equals (default), **Criteria** (control/variable/field, or **Null** for empty), **Logic**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbqueryupdatedbecords.html

## DB query: delete records
- **Record** = Delete. Search criteria as for update (Null allowed). **Return rows affected to**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbquerydeldbrecords.html

## DB query: stored procedures
- Set **Type** list to **Stored procedures** (default **Tables**); pick a procedure (example `awsp_GetJobsDurationOverrun`).
- Map every parameter (mandatory), dynamic or static.
- **Return result set to**: **Single control** (default) or **Multiple controls** (add result set columns named exactly as the DB columns, each mapped to a variable, control or field).
- At runtime the result fills the table columns.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbquerystoredproc.html

## DB query: database views
- Set **Type** to **Views** (default **Tables**); pick from **Views**; then configure exactly as a get-records query.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbquerydbviews.html

## DB query: inserting multiple records (outcome matrix)
Behaviour of an Add-records DB query depending on **Perform multiple inserts**, **Insert selected rows** and the user's table row selection.
| Perform multiple inserts | Insert selected rows | Rows selected in form table | Result |
|---|---|---|---|
| on | n/a, only non-table controls mapped | - | one row |
| on | off | none | all rows |
| on | off | one | all rows (selection ignored) |
| on | off | several | all rows |
| on | on | none | nothing inserted |
| on | on | one | one row |
| on | on | several | the selected rows |
| off | - | none | nothing inserted |
| off | - | one | one row |
| off | - | several | one row; one listing says only the last selected row |
| on | off / on | one / several, action on the table's **Selected row** event | multiple rows |
**Gotchas:** The page lists "off + several rows" twice with slightly different wording (last selected row vs one row); either way, only one row.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbqueryinsertmultiplerec.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbqueryaddrecords.html
