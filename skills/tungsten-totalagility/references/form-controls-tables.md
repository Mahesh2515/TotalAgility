# Form controls: Tables

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Capture controls (Text field, Check box, Combo box, Table)
- Table control
- Table columns (add and configure)
- Table column: Text box
- Table column: Drop-down
- Table column: Check box
- Table column: Calendar
- Table column: Hyperlink
- Table column: Image
- Table column: Action list

## Capture controls (Text field, Check box, Combo box, Table)
Field controls on capture forms, configured in the capture form design view and based on document type fields. Details are in other lanes; facts stated in these pages:
- Capture text field: **Multiline** preserves line breaks during OCR lassoing; at 100% width it loses room for validation icons, so set the right margin above 20 pixels.
- **Height** and, on percentage forms, **Use viewport height** are not available for Capture text field, Capture check box and Capture combo box.
- Default percentage width on Desktop: 100% (with all other controls); **Expand to fit** applies to capture controls.
- Capture Table: Mini-viewer not available; a table column drop-down updates the choice list for all rows but keeps existing values (invalidate with a business validation rule).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proptextbox.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_tablecoldropdown.html

## Table control
Grid of rows and columns; data mapped in via actions (DB query, .NET Method, Redirect).
**Where:** Toolbox > **Table**. Tabs: **General**, **Design**, **Columns**, **Events**, **Associations**.
| Property | Default / notes |
|---|---|
| **Title** | empty; translatable; empty after upgrade/import from earlier versions |
| **Enabled**, **Visible** | Selected |
| **Auto fit** | Selected; stretches or shrinks the last column to table width |
| **Multi-select** | adds a check box column for selecting multiple/all rows |
| **Add and modify** | Clear; shows Add button at bottom |
| **Modify** | Clear; no Modify button shown; if clear but Add and modify selected, users can still modify |
| **Delete** | Clear; Delete button at bottom; multiple rows deletable |

Width mode x Auto fit (four columns): Percentage+Auto fit with 10/20/20/30 makes last column 50%; any mode with columns exceeding the table width (50% x4 or 500px x4) gives a scroll bar; Fixed without Auto fit leaves space at the end; Fixed with Auto fit gives the remainder to the last column.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proptable.html

## Table columns (add and configure)
**Where:** Table **Properties** > **Columns** tab > add icon > **New column** dialog.
Defaults: two String / Text columns at 50 (percentage) width.
| Property | Default / notes |
|---|---|
| **Display name** | column header |
| **Name** | used in mapping |
| **Align text** | left |
| **Width (pixels)** | 50 (described as percentage value) |
| **Enabled**, **Visible** | Selected |
| **Data type** | String (default), Date, Int16, Int32, Boolean, Decimal |
| **Decimal precision** | Decimal only; default 2 |
| **Currency code** | Decimal only |
| **Type** | Text, Drop-down, Check Box, Calendar, Hyperlink, Image, Action List |
| **Value when empty** | Null or Number (default 0); only Int16, Int32, Decimal with Text type |
**Gotchas:** a column used in a form action cannot be deleted ("This table column cannot be deleted as it is in use in a form action").
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_proptable.html

## Table column: Text box
Data type String, Type **Text**. Options: **Show date without time**, **Wrap text**; decimal precision when Decimal. Dates as strings can also be shown with a Calendar column.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_tablecoltextbox.html

## Table column: Drop-down
Drop-down per row in a table; works on normal and capture forms; configured on the Table control because it applies to all rows.
Steps: Data type String, Type **Drop-down**, **Display mode** = **Text** or **Value and text** (then **Text width %** and **Value width %**), **Data source**:
- **Dynamic**: a .NET method, Web service or DB query action that returns only an array parameter; assign the Table to the return array and map `<TableName.TableColumn.Text>` and `<TableName.TableColumn.Value>`.
- **Lookup**: pick a predefined lookup.
- **Static**: add Name/Value items, mark one **Default**, reorder (default order = definition order).
**Gotchas:** on capture forms, changing the choice list updates all rows but existing values stay; use a business validation rule to invalidate them.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_tablecoldropdown.html

## Table column: Check box
Data type String, Type **Checkbox**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_tablecolcheckbox.html

## Table column: Calendar
Type **Calendar** for date columns.
**Gotchas:** the procedure says to set Data type to Boolean, which looks wrong for a date column (Date is an available data type); verify in product.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_tablecolcalendar.html

## Table column: Hyperlink
Link in a cell that redirects to another form or a control on the current form.
Steps: Data type String, Type **Hyperlink**, **Action** = a Redirect action. To show as image: **Show button**, then **Load image from store** + **Image path** (with **Preview image**) or clear it and enter a name like abc.png or a URL; optional **Alternative text**.
**Gotchas:** custom image names must match the database name; loaded relative to **Base image URL** in System > System settings > Forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_tablecolhyperlink.html

## Table column: Image
Data type String, Type **Image**; **Load image from store** + **Image path**, or a custom name/URL. Example: DB query on form load maps a status column to images.
**Gotchas:** custom name must match the database name; on-premise images in `<Installation location>\Tungsten\TotalAgility\Agility.Server.Web\Forms\Images`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_tablecolimage.html

## Table column: Action list
Action-button menu in a cell.
Steps: Data type String, Type **Action list**, **Text** (primary button), **Default style** / **Hover style** = **Theme** or **Class** (class must exist in the theme's style sheet, else default style), **Show image**, then **Menu items**: Text, image (store or custom), **Causes validation**, **Confirmation message** (variable, control or text), **Add** actions (or **Create new action**), order them, **Save**; then save the form.
**Gotchas:** menu text minimum width 120; menu widens to fit longer text.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_tablecolactionlist.html
