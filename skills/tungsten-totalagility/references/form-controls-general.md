# Form controls: General

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- General controls list
- Mini-viewer
- Label control
- Textbox control
- Multi-line text control
- Button control
- Checkbox control
- Dropdown list control
- Dropdown list data (Configuration tab)
- Calendar control
- Radio button list control
- Tab control
- Hyperlink control
- Image control
- Chart control
- Chart control examples
- Tile control
- Tile control example: dynamic filter
- Horizontal rule control
- List control (phone/tablet)
- Error properties set by actions (IsValid, ErrorMessage)
- Change a control's label at runtime
- Masked text field
- Ch. 4 Model the user interface: General controls (continued from part 1)

## General controls list
| Control | Purpose / limits stated |
|---|---|
| **Label** | descriptive text |
| **Textbox** | text entry, or display of a formula result / current date |
| **Multi-line text** | text beyond one line; Desktop, Phone, Tablet (touch and non-touch); supported on all forms except the Device create new job form |
| **Button** | run actions on select; predefined set of events |
| **Checkbox** | one of several independent choices |
| **Table** | rows and columns of data |
| **Dropdown list** | predefined options: static, from a DB-bound table, from a lookup, or redirected from another form |
| **Calendar** | valid date entry |
| **Radio button list** | mutually exclusive options |
| **Tab** | group related info; multiple Tab controls per form, multiple tabs each |
| **Hyperlink** | link to an intranet or Internet URL |
| **Image** | icons and images on forms and buttons |
| **Chart** | count of items grouped by fields plus total, from a query; Touch and Non-touch forms |
| **Tile** | compact total from a query on a dashboard |
| **List** | items with swipe options; touch-enhanced Phone or Tablet forms only, not Desktop |
| **Horizontal rule** | line separating sections |
| **Capture controls** | Text field, Check box, Combo box, Table (configured in capture form design view) |
| **Mini-viewer** | on a Document form, shows the image portion for a capture field; not available for a capture Table control |

Tab control events: use the **Tab loaded** event to load data per tab; it fires only the first time a tab is selected. Events on the first tab fire on form load (first tab loads with the form). Saving one tab control saves all its tab details.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html

## Mini-viewer
On a Document form, shows the image portion for a capture field; adds an extra element to the field.
**Where:** capture field properties > **Mini-viewer** tab; settable for many fields at once: **Show mini-viewer**, width, height, position.
**Gotchas:** document forms only, not the scan form; not available for a capture Table control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formpropcommon.html

## Label control
Static descriptive text.
**Where:** Toolbox > General controls > **Label**. Property tabs: **General**, **Design**, **Associations**.
| Property | Notes |
|---|---|
| **Type**, **Name**, **Tooltip** | name unique |
| **Security token** | secures the control |
| **Text** | runtime text (default `label1`-style) |
| **Visible** | runtime visibility |
| **Label type** | **Standard** (default) or **Heading**; heading size 1-6 = 20px, 16px, 14px, 12px, 10px, 8px; default 1 |
| **Show time** | show time part if the label shows a date |
**Gotchas:** label text is re-initialized every time a document is selected, so a value set by a runtime action resets when you leave and return to the document. No Events tab listed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proplabel.html

## Textbox control
Single-line (or optionally multiline) input or display field.
**Where:** Toolbox > **Textbox**. Tabs: **General**, **Label**, **Design**, **Events**, **Associations**.
| Property | Notes / default |
|---|---|
| **State** | Optional, Mandatory, Hidden (default Optional) |
| **Enabled**, **Read only**, **Security token**, **Text**, **Tooltip** | |
| **Hint text** | shown only when no value, no default value and no focus; empty on forms imported from earlier versions |
| **Error message** | shown when a mandatory field is empty |
| **Max length** | default 0 = unlimited; independent of Type and Format |
| **Multiline** | lets you set height; when clear height defaults to 22; on a capture text field preserves line breaks during OCR lassoing |
| **Field type** | String (default), Numeric, Decimal, Currency, Date, Boolean, Password, Email, URL |
| **Format** | field mask as a regular expression (predefined or custom) |
| **Regular expression** | validation pattern; predefined: Internet E-mail Address, Internet URL, Percentage, Time, UK Date, UK Date Time, UK Postcode, US Date Time |
| **Value when empty** | value passed to actions (.NET, Web service, DB query) when empty; only for String, Numeric, Decimal, Currency, Date. String: Null or String; Date: Null or Date; Numeric/Decimal/Currency: Null or a number (default 0) |
| **Show time** | only when field type is Date |

Field type extras: String enables **Mask** (display only, does not change stored value). Decimal and Currency enable **Allow decimals** and **Decimal precision** (0.234 with precision 2 shows .23); Currency adds **Currency code** (empty by default; formats per browser locale, includes symbol); currency decimals follow regional settings. Date takes min/max; format follows regional settings and cannot be altered.
**Gotchas:**
- Maximum date is mandatory for touch forms; if blank, current date is used as maximum and a reminder appears on release.
- Password: you cannot use Field type if Format is set; the Microsoft Virtual keyboard is disabled on Windows in password mode.
- Phone browsers show the touch keypad.
- Two predefined regexes on the page (UK Date Time, US Date Time) appear truncated in the docs; do not copy them as-is.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proptextbox.html

## Multi-line text control
Text field for multi-line input (e.g. addresses). Same property set as Textbox.
**Where:** Toolbox > **Multi-line text**. Tabs: **General**, **Label**, **Design**, **Events**, **Associations**.
Differences from Textbox:
- **Multiline**: height defaults to 66.
- **Mask** is listed as its own property.
- **Value when empty**: Null or String only (default empty).
**Gotchas:** not supported on the Device create new job form. Same Date maximum-date rule for touch forms and same truncated regex examples as Textbox.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propmultilinetext.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html

## Button control
Runs actions when selected.
**Where:** Toolbox > **Button**. Tabs: **General**, **Design**, **Events**, **Associations**.
| Property | Default / notes |
|---|---|
| **Enabled** | Selected |
| **Visible** | Selected |
| **Security token**, **Text**, **Tooltip** | |
| **Load image from store** | Selected: pick from **Image path**; clear: type an image name. On-premise custom images live in `<Installation location>\Tungsten\TotalAgility\Agility.Server.Web\Forms\Images` |
| **Resize to fit** | Clear |
| **Causes validation** | Selected; if validation fails the button event does not fire |
| **Show validation summary** | only when Causes validation is selected; non-touch forms only; lists invalid fields as links that focus the field (expands collapsed panels, switches tabs) |
| **Confirmation message** | static text or dynamic from Form control, Form variable, Global variable |
| **Submit button** | Clear; Enter key runs this button's actions |
**Gotchas:** only one Submit button per form (error "Only one Submit button can be set on a form."). Submit button is pre-selected on the Complete button of Activity / Multiview activity forms, the Submit button of the Create new job form and the Log in button of the Logon form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propbutton.html

## Checkbox control
**Where:** Toolbox > **Checkbox**. Tabs: **General**, **Label**, **Design**, **Events**, **Associations**.
| Property | Default |
|---|---|
| **Enabled** | Selected |
| **Visible** | Selected |
| **Checked** | Selected (as documented) |
| **Security token**, **Text**, **Tooltip**, **Error message** | |
**Gotchas:** in script, prefer `Ext.getCmp()` over DOM lookups (see Toolbox topic).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propcheckbox.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelements.html

## Dropdown list control
Single-choice list from static items, a lookup, or an array filled by an action.
**Where:** Toolbox > **Dropdown list**. Tabs: **General**, **Label**, **Design**, **Configuration**, **Events**, **Associations**.
| Property | Default / notes |
|---|---|
| **State** | Optional, Mandatory, Hidden (default Optional) |
| **Enabled**, **Read only**, **Security token**, **Hint text**, **Error message**, **Tooltip** | |
| **Select on focus** | focus item on click, Tab or Arrow keys |
| **Option display mode** | Text, or **Text and value** (two columns; **Text width %** 75, **Value width %** 25); with Text and value, **Selection display mode** controls what shows after selection |
| **Search filtering** | **Starts with match** (default) or **Contains match** |
**Gotchas:**
- A static default item and a Same page action that sets the selection both display per the display mode; when the control is used in an action, the value is used regardless of display mode.
- Users can type search text at runtime; the matching row moves to the top.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdropdownlist.html

## Dropdown list data (Configuration tab)
**Where:** Dropdown list properties > **Configuration** > **Type**.
- **Static**: **Prompt** (e.g. "Please select", shown by default), add Name/Value items, tick **Default** for one item, reorder (default = definition order).
- **Lookups**: choose a lookup from the **Lookup** list.
- Array mapping: map an array filled by a .NET action, Web service action or Same page action; first array column = display text, second = value.
**Gotchas:** data model variables are not supported for this mapping.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_propdropdown.html

## Calendar control
Date (optionally time) picker.
**Where:** Toolbox > **Calendar**. Tabs: **General**, **Label**, **Design**, **Events**, **Associations**.
| Property | Default / notes |
|---|---|
| **State** | Optional, Mandatory, Hidden (default Optional) |
| **Enabled** | Selected |
| **Read only** | Clear |
| **Hint text**, **Error message**, **Security token**, **Tooltip** | |
| **Min date** / **Max date** | allowed date range; form cannot be submitted outside it |
| **Allow nulls** | allow a null date |
| **Value when empty** | default date passed to .NET Method, Web Service or DB Query actions when empty (default empty) |
| **Ignore server timezone conversion** | selected: the entered date is sent to the server without time zone conversion in server-side form actions (and dates returned are not shifted); clear: client-to-server time zone conversion applies |
| **Show time** | show time part |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propcalendar.html

## Radio button list control
Mutually exclusive options.
**Where:** Toolbox > **Radio button list**. Tabs: **General**, **Label**, **Design**, **Configuration**, **Events**, **Associations**.
General: **State** (Hidden, Optional, Mandatory; default Optional), **Enabled** (Selected), **Security token**, **Error message**, **Field type** (type of the value, e.g. String).
Configuration tab:
- **Direction**: Vertical or Horizontal.
- **Default value when empty**: submitted if nothing is selected; must match the field type (Boolean: True/False; Date: a date).
- Items: **Text** (e.g. Male) and **Value** (e.g. M), **Add**; two items exist by default; first item is the default; change with **Reset defaults** and tick another; reorder with icons.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propradiobutton.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_propradiobutton.html

## Tab control
Groups content into tabs; each tab behaves like a form with its own controls, actions and events.
**Where:** Toolbox > **Tab**. Tabs: **General**, **Design**, **Tabs**, **Associations**.
Control properties: **Security token**, **Visible** (Selected), **Tab orientation** (top or bottom).
Per-tab properties: **Text**, **Security token**, **Visible** (Selected), **Enabled**. Add tabs with the icon next to **New Tab** (one tab by default).
Per-tab events: tab **Properties panel** > **Events** > pick event > **Add** or **Create new action** > **Save**.
**Gotchas:** **Tab loaded** fires only on first selection of a tab; first-tab events fire on form load (see General controls list).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proptab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_proptab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html

## Hyperlink control
Link that runs a redirect.
**Where:** Toolbox > **Hyperlink**. Tabs: **General**, **Design**, **Associations**.
Properties: **Enabled**, **Security token**, **Text**, **Tooltip**, **Visible** (Selected), **Redirect action** (holds location and target).
**Gotchas:** no Events tab; behaviour comes from the Redirect action only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_prophyperlink.html

## Image control
One image or a stack of images on a form.
**Where:** Toolbox > **Image**. Tabs: **General**, **Design**, **Configuration**, **Associations**.
General: **Enabled**, **Security token**, **Visible** (Selected), **Resize to fit** (Selected; when clear, designer height/width apply, single image only).
Configuration:
- Single image: keep **Multiple images** clear; type a name/URL in **Image**, or **Load image from store** and pick; **Alternate text** for screen readers.
- Multiple images: select **Multiple images**, add each (custom or store), **Preview image**, alternate text, **Add**. Order added = stack order (1, 2, ...); transparent images can be layered. Change order at runtime with the **Change stack order** action.
Supported types: BMP, GIF, ICO, JPG, PNG.
**Gotchas:** on-premise custom images must be placed in `<Installation location>\Tungsten\TotalAgility\Agility.Server.Web\Forms\Images`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propimage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_propimage.html

## Chart control
Chart of query result counts grouped by a field; Touch and Non-touch forms.
**Where:** Toolbox > **Chart**. Tabs: **General**, **Design**, **Configuration**, **Events**, **Associations**.
General: **Security token**, **Visible**, **Session ID** (global/form variable or form control).
Configuration:
| Property | Default / notes |
|---|---|
| **Title** | |
| **Query** | Workqueue query, Job query, System query |
| **Group by** | fields depend on query; for Line charts only datetime fields: Workqueue = Activity due date, Pending time; Job = Job completion time, Job creation time, Job due date; System = Activity due date, Pending time, Completed date (completed work only) |
| **Time series** | only with datetime Group by: **Hour**, **Day of Month**, **Day of Year**, **Day of Week** (default), **Week of Year**, **Month**, **Quarter**, **Year** |
| **Number of segments** | max slices/bars/columns |
| **Refresh interval** | 0 = no auto refresh |
| **Chart type** | Bar, Pie (default), Column, Line |
| **Padding** | 0 all sides |
| **Inner padding** | 5% (Pie only) |
| **Legend position** | Top, Bottom, Left, Right (Pie only) |
| **Show legend** | Selected (Pie only) |
| **Show pie with donut** | Selected (Pie only) |
| **Show label** / **Label length** | Bar and Column only; length default 20 |

Runtime properties (via **Update control properties** or Same page actions): `QueryId`, `GroupByField`, `GroupByWorkTypeField`, `QueryType`, `TotalReturned`, `DynamicFilterField` (opens a Filter field tab), `DynamicFilterValue`, `DynamicQueryType` (job query 0, work queue query 1, system query 3), `ClickedSegmentTitle`, `ClickedSegmentCount`, `ClickedSegmentValue`.
Events: **Clicked** (hand cursor shown only when configured).
**Gotchas:** suspend reason is recorded only on suspended jobs. System query grouped by time pending gives counts per pending duration bucket.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propchart.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Chart control examples
1. Three charts (Bar on Live jobs grouped by Job process name; Pie on All Work Due Today grouped by Activity name; Column on Live jobs grouped by Activity process name), 10 segments, refresh 0. Settings as given in the source (blank = no value given):

| Properties | Chart 1 | Chart 2 | Chart 3 |
|---|---|---|---|
| Title | Chart1-Bar | Chart1-Pie | Chart1-Column |
| Query | Live jobs (Job query) | All Work Due Today (Work queue query) | Live jobs (Job query) |
| Group by | Job process name | Activity name | Activity process name |
| Number of segments | 10 | 10 | 10 |
| Refresh interval | 0 seconds | 0 seconds | 0 seconds |
| Chart type | Bar | Pie | Column |
| Padding | 10px, 0px, 150px, 10px | 10px, 10px, 10px, 10px | 10px, 0px, 150px, 10px |
| Inner padding | | 5% | |
| Legend position | | Right | |
| Show legend | | yes | |
| Show pie with donut | | yes | |
| Show label | yes | | yes |
| Label length | 20px | | 20px |

2. Segment details: chart (Work queue > All activities, grouped by Activity process name) plus a text box and three buttons with Same page actions reading `ClickedSegmentCount`, `ClickedSegmentTitle`, `ClickedSegmentValue` (value is the ID, e.g. a 32-hex process ID).
3. Activities due by hour: Workqueue query > All Activities, Group by Activity due date, Time series Hours, Pie; a Line chart shows time on X and count on Y.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_examplechartctrl.html

## Tile control
Compact dashboard number from a query or a .NET action; Desktop, Phone and Tablet forms.
**Where:** Toolbox > **Tile**. Tabs: **General**, **Design**, **Events**, **Associations**.
| Property | Default / notes |
|---|---|
| **Name** | Tile1 |
| **Visible** | Selected |
| **Session ID** | global/form variable or form control |
| **Data source** | Query (default; Work queue, Job, System query) or .Net action |
| **Aggregate** | Count (default), Min, Max, Average, Sum over **Aggregate field**: Time pending (HH:MM), Time spent (HH:MM), Documents, Pages, or numeric work type fields of a system query |
| **Title**, **Item description** | |
| **Image** / **Image width** | store image e.g. home.png; width 40% |
| **Default color** | Blue; text auto black/white by contrast ratio 4.5 |
| **Apply gradient** | shows **Fade to color** |
| **Conditional color** | rules "Count greater than" N -> color; default color if no rule applies |
| **Use custom font color** | shows **Custom font color** |
| **Refresh interval** | 0 seconds = no refresh |
Events: **Clicked** (hand cursor only when configured; e.g. Redirect to a form with a Job, Work queue or Workload control).
**Gotchas:**
- No query configured: tile shows without a number. Query set dynamically: applied when the action runs.
- .NET data source reruns on every refresh interval; a multi-lingual .NET action runs the variant for the current language.
- Set `DynamicQueryName`, `DynamicQueryID`, `DynamicFilterField`, `DynamicFilterValue`, `DynamicQueryType` only with the **Update control properties** action.
- Font size cannot be changed; font family comes from the theme.
- Upgraded/imported refresh intervals in minutes convert to seconds.
- Packaging a form with associations adds the tile's queries to the package.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controltile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Tile control example: dynamic filter
Tile with **Session ID** from a global variable and query All Activities (work queue). An **Update control properties** action on the tile's **Clicked** event sets `DynamicFilterField` = 5 (numeric code of a query search field, see Enumerations) and `DynamicFilterValue` = Activity1; clicking the tile filters the count (4 -> 2).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_exampletilectrl.html

## Horizontal rule control
Separator line. Tabs: **General** (**Type**, **Name**) and **Design** (**Color**: Theme, Inline, Class).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_prophorizontalrule.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## List control (phone/tablet)
Swipeable list; only on touch-enhanced Phone or Tablet forms.
**Where:** Toolbox > **List**. Tabs: **General**, **Design**, **Data store**, **Row**, **Swipe**.
- **Data store**: define fields (**Name**, **Type**) that hold list data, e.g. ActivityName (string), DueDate (date), NodeID (Int). Data store fields can then be used like a table in actions (e.g. map DB query output to them).
- **Row**: **Row height**; image **Path** (URL or variable), **Height**, **Width**, **Resize to fit**; three labels (**Label1**, **Label2**, **Label3** for title, subtitle, detail) each with **Text**, **Style** (Theme, Inline, Class), **Top margin**.
- **Swipe**: add swipe buttons (**Name**, then **Button properties**).
**Gotchas:**
- Data store item names cannot contain spaces or punctuation such as apostrophe, angle brackets, pipe, slashes, ?, @, ~, #, colon, semicolon, !, double quote, $, %, ^, &, *, parentheses, +, =, braces, square brackets, backtick, period, comma or hyphen.
- Swipe buttons lack Enabled, Tooltip, Visible, Resize to fit, Load image, Image path, Margins, Tab index and Height.
- **Alternate row color** (Design) applies only if a style class is set in the theme.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proplist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_proplistdata.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_proplistswipe.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_proplistrow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelementsgeneral.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Error properties set by actions (IsValid, ErrorMessage)
Textbox, Dropdown list, Calendar and Checkbox (touch and non-touch) expose `IsValid` (boolean, default True) and `ErrorMessage` (string, default empty) to form actions.
Typical use: a Business rule action outputs into these; if `IsValid` = false the field is highlighted and the message shows on hover.
**Gotchas:**
- The action-set error message overrides the message configured on the control.
- If the action runs from a button and fields may already be invalid, the button's **Causes validation** blocks the action; the docs advise clearing Causes validation in that case (the page's wording on this is self-contradictory).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_setcontrolerrorprop.html

## Change a control's label at runtime
Label text (string) is settable/readable from actions for Textbox, Table column (**Display name**), Dropdown list, Checkbox, Radio button list, Calendar. In an action (e.g. Same page) drill into the control and map a string variable to its **Label** property.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_changecontrollabel.html

## Masked text field
String text fields on forms can have an input mask.
| Char | Accepts |
|---|---|
| `0` | digit |
| `9` | digit or space |
| `#` | digit, space, + or - |
| `L` | letter |
| `?` | letter or space |
| `&` | any character |
| `C` | any character or space |
| `A` | letter or digit |
| `a` | letter, digit or space |
Escape a mask character with one backslash to use it as a literal; two backslashes give a literal backslash. Examples: 00/00/0000 for a date, (000) 000-0000 EXT 999 for a phone number with optional extension, LL 00 00 00 L for a UK National Insurance Number.
**Gotchas:** if required characters are missing the field is cleared when tabbing off; missing optional characters are returned as spaces and do not clear it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proptextboxmask.html

## Ch. 4 Model the user interface: General controls (continued from part 1)
Basic controls in the forms toolbox. Part 1 covers Label and Textbox; this part starts at Multi-line text.

| Control | Use / notes |
|---|---|
| Multi-line text | Text that may go beyond one line (for example an address). Desktop and Phone or Tablet (touch-enhanced and non-touch); supported on all forms except the Device create new job form. |
| Button | Lets users perform actions (submit, query a database, approve a loan); has a predefined set of events. |
| Checkbox | Select an option from several independent choices. |
| Table | Rows and columns. |
| Dropdown list | Constrains entry to predefined options. Options can be static (hardcoded), from a table bound through a data connection to a database table, from a lookup, or redirected from another form. |
| Calendar | Valid date entry. |
| Radio button list | Mutually exclusive options; user selects only one. |
| Tab | Groups related information; several Tab controls per form, several tabs per control. Saving an individual tab control saves all tab details. |
| Hyperlink | Link to a URL on any intranet or Internet web server. |
| Image | Icons and images on forms and buttons. |
| Chart | Visual representation of data returned from a query: count of items grouped by fields plus a total count. Available for Touch and Non-touch forms. |
| Tile | Shows the total returned from a query compactly on a dashboard. |
| List | List of items with swipe options on phone/tablet; several List controls can sit side by side in multiple columns. Only for a touch-enhanced Phone or Tablet form; not for Desktop. |
| Horizontal rule | Line to separate sections. |

**Tab loaded** event: use it to manage the data shown on a tab; it makes the tab show data entered in other controls for that tab and speeds form loading because events fire only when the user selects that tab.
**Gotchas:** the tab events fire only once, on first selection of the tab, not on later selections. Events on the first tab fire at form load because the first tab is shown with the form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
