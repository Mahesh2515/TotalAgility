# Activities: Data access

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Data access activity (DAS): overview
- Data access: Get records from a table
- Data access: Add, Update, Delete records
- Data access: Views and Stored procedures
- Insert multiple records (form DB query action)

## Data access activity (DAS): overview
No-code access to a database: tables, views, stored procedures; get, add, update, delete records; map process data into queries.
**Where:** **Type** > **Common** > **Data access** > **Configure** > **Data access configuration - <Activity name>** dialog.
Database connection: **Local** (default; process/server String variable holding the connection string, e.g. ID DBConnectionString, Value DSN=TotalAgility) or **External** (secret name of a connection secret in configured external storage).
**Schema** list: schemas the DB user can access; none selected = user's default schema (typically dbo). Schema selection is a newer capability (previously always the default schema).
**Gotchas:** Only the Transparent Data Encryption (TDE) encryption option in SQL Server is supported. ODBC and OLEDB do not support the xml data type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydas.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydas.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dbqueryget.html

## Data access: Get records from a table
1. **Configure** > connection > **Schema** > **Tables** (Get is default).
2. **Available columns**: pick columns.
3. **Return**:
| Option | Mapping |
|---|---|
| **Multiple rows** | **Return result set to** a dynamic complex variable; **Return row count to** a Long variable |
| **Single row** (default) | Returns a single row (mapping details not stated) |
| **Use aggregate** | **Min value** -> **Output min value to**; **Max value** -> **Output max value to**; **Count rows** -> **Return row count to** |
4. Optional **Sort order** Ascending/Descending per column; reorder columns.
5. **Search criteria**: Column, Operator (e.g. Equal To, Begins with, ends with), Criteria, Logic (e.g. OR) > **Add** per criterion.
6. OK. All output parameters must be mapped.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dbqueryget.html

## Data access: Add, Update, Delete records
Same dialog, connection (**Local**/**External**) and **Schema** as Get.
- Add: **Tables** > **Record** = **Add** > pick **Available columns** > static or dynamic values > **Return rows affected to** variable > OK. **Perform multiple inserts** with **Insert all rows** / **Insert selected rows** needs a form Table control with **Multi-select** and **Add and modify** selected; multi-row selection exists only for DB query actions on forms.
- Update: **Type** = **Tables** (default) > table > **Record** = **Update** > columns > **Return rows affected to** > **Search criteria** (Column, Operator, Criteria, Logic, **Add**) > OK. **Perform multiple updates** only for DB query actions on a form.
- Delete: table > **Record** = **Delete** > **Search criteria** > OK.
**Gotchas:** The pages give no warning about an empty search criteria on Update/Delete; behaviour without criteria is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dbqueryadd.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dbqueryupdate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dbquerydelete.html

## Data access: Views and Stored procedures
- Views: **Type** = **Views** > **Views** list > columns > **Return** (**Multiple rows** / **Single row** default / **Use aggregate**, same mappings as tables) > query as for tables > OK.
- Stored procedures: **Type** = **Stored procedures** > pick procedure (example `awsp_GetJobsDurationOverrun`) > map every parameter (all mandatory, dynamic or static) > **Return result set to** variable > OK.
**Gotchas:** All output parameters must be mapped. ODBC and OLEDB do not support xml data type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dbqueryviews.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dbquerysp.html

## Insert multiple records (form DB query action)
**Perform multiple inserts** inserts all or selected rows of a form table. Not available in process maps (Data access activity); it is a form DB query action feature.
| Perform multiple inserts | Insert Selected Rows | Rows selected in form table | Result |
|---|---|---|---|
| on | n/a, only form controls (no table) | - | single row inserted |
| on | off | none / one / many | all rows inserted (even if one selected) |
| on | on | none | nothing inserted |
| on | on | one / many | the selected rows inserted |
| off | - | none | nothing inserted |
| off | - | one | one row |
| off | - | many | only the last selected row (another row of the table says "one row") |
| on | off or on | one/many, action on OnSelectRow | multiple rows inserted |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dbqueryinsertrecords.html
