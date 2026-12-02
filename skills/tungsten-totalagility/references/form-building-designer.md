# Form building: Designer

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- User interface area overview
- Form designer layout and modeling bar
- Action toolbar (zoom, undo/redo, control hierarchy)
- Design tab properties (all controls)
- Label tab of a control
- Wiring actions to control events
- Move, cut, copy and paste controls
- Set common properties on multiple controls
- Input types (preconfigured textboxes)
- Layout overview
- Column (layout element)
- Row (layout element)
- Cell (layout element)
- Headings (preconfigured labels)
- Chapter 4: Manually create forms, Toolbox, Layout, General controls (start)
- Ch. 4 Model the user interface: Input types and Headings

## User interface area overview
The UI area of Advanced Studio covers forms (manual or built from processes, with desktop, phone and tablet versions and touch enhancement) plus site-level design items: form templates, navigations, global variables, themes, style sheets, images, form variants, sites, custom pages and security tokens.
**Where:** Advanced Studio, **User interface**.
- Forms can be copied, modified, deleted, unlocked, regenerated, previewed; versions can be viewed, reverted to, and deleted.
- Design guidance ("Suitability of using forms", "design guidelines") is deferred to the Best Practices Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_userinterface.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_form.html

## Form designer layout and modeling bar
The form designer has five areas: **Modeling bar**, **Action toolbar**, **Toolbox**, **Canvas**, **Properties panel** (shows form or control properties depending on selection).
**Where:** open a form in Advanced Studio.

Modeling bar items:
| Item | What it does |
|---|---|
| **File** > **Info** | **Last modified by**, **Last modified date**, **Status** (New, Saved, Released), **Version** (saved = minor e.g. 0.1, released = major e.g. 1.0), **Tags**, **Associations** (where the form is used / which forms it uses) |
| **File** > **Export** | export options for the form |
| **File** > **Version history** | status, modifier, date, comments per version; open a version if permitted |
| **File** > **Accessibility check** | runs accessibility validation, produces an issues report to fix before production |
| **Save** / **Save with comments** | save (minor version) |
| **Release** / **Release with comments** | release (major version, e.g. Get Customer Details v1.0) |
| **Close** | close without saving |
| **Close and unlock** | released items are locked by default; this unlocks automatically on close |
| **Remove phone form** / **Remove tablet form** | delete that form version |
| **Design** | model the form |
| **Actions** | add form actions |
| **Form variables** | add form variables |
| **Data models** | add data models |
| **Debug** | debug the form |
| **Desktop** (form type switcher) | switch between **Desktop**, **Tablet**, **Phone** |

**Gotchas:** switching to a form type that does not exist yet creates a blank version of it (for example a blank Phone form). The page text says that saving or releasing creates the major version; elsewhere saved = minor, released = major.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formui.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formmodelbar.html

## Action toolbar (zoom, undo/redo, control hierarchy)
**Where:** form designer, Action toolbar.
- Zoom in / zoom out; default 100%.
- Undo / redo: maximum of 30 updates (typing, design changes). Covers form property changes, control property changes, canvas changes (add/delete controls, add actions). The list is cleared when you change anything outside the **Design** tab.
- **Control hierarchy** panel: tree of cells, rows, columns and controls. Find box highlights an element in tree and canvas; Up/Down keys navigate; delete from tree deletes from canvas; drag to move (multiple at once allowed); expand/collapse parent-child (all expanded by default).
**Gotchas:** an element can move only to another cell, and a cell only to another row. Moving a container (e.g. tab control) moves its contents. If a column holds only one container element, that element cannot be moved to another column.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formactionbar.html

## Design tab properties (all controls)
| Property | Default / notes |
|---|---|
| **Tab index** | tab order; 0 = browser order; not available on Case health and Process viewer |
| **Width mode** | Fixed (px) or Percentage (default); percentage only if the form is in percentage mode; **Min width** (default 0) when Percentage |
| **Use viewport height** | percentage height to avoid page scroll (e.g. camera controls); not on Case health, Dropdown list, Language selector, Resource selector; on percentage forms also not on Label, single-line Text box, Multi-line text, Checkbox, Calendar, Hyperlink, Resource tree, Radio button list, capture text/check/combo |
| **Height** | not on Label, single-line Text box, Multi-line text, Dropdown list, Check box, Calendar, Hyperlink, Resource tree, Language selector, Radio button list, capture text/check/combo |
| **Margins** | left/right/top/bottom 0, 2, 2, 2; Column/Row/Cell 0,0,0,0; applied inside the control |
| **Style** | **Theme** (default), **Inline** (fonts Arial ... Verdana, size, alignment; overrides theme; Toolbar only background color), **Class** (must exist in the theme's style sheet; applies to File upload, Language selector, Resource tree and general controls except Tile) |
| **Add Shadow** | Tile and Chart; Clear |
| **Animate** | Tile and Chart; slide in from right; in Management console applies to Chart only |
| **Auto** | width mode for Button, Label, Headings (and action buttons); hides Width, Min width 0px, resizes to text; used on generated Create new job and Activity forms |
| **Type** (Button) | **Default**, **Default (on dark)**, **Primary**, **Success**, **Alert**; theme CSS classes override |
| Table styles | **Default row**, **Header design**, **Alternate row**, **Selected row**, **Frame**, **Background color**: Theme, Inline or Class |
| **Alternate row color** | List, Work queue, Workload; needs a theme style class |
| **Border** | Embedded page: **With border**, **Without border** (default), **Rounded corner without border** |
| **Expand to fit** | Chart, Work queue, Workload, List, Capture controls; Selected; needs form **Expand last row to fit**, vertical row layout, and the control's row last in its column |

Default percentage widths on Desktop: 70% for Label, Text box, Checkbox, Dropdown list, Calendar, Radio button list, Hyperlink, File upload, Job/Activity action button, Language selector, Summary, Resource tree; 20% Button; 50% Image; 100% others including capture controls. Fixed Label default 150px.
Percentage support: Row, Cell, Label, Text box, Calendar, Button, Dropdown list, Radio button list, Check box, Table, Image, Web capture, Hyperlink.
**Gotchas:**
- Fixed width applies to each part (label 100px + box 150px = 250px). Fixed controls on a percentage form get cut off on small screens.
- A 100% capture text field loses room for validation icons; set right margin > 20px.
- Upgraded forms: percentage forms default controls to percentage (changeable); fixed forms keep fixed and cannot change.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Label tab of a control
Text box, dropdown list, radio button list and others carry an attached label.
**Where:** control properties > **Label** tab.
| Property | Default |
|---|---|
| **Show label** | Selected (clear to hide at runtime) |
| **Text** | always set it for accessibility even if hidden |
| **Width** | 100 |
| **Position** | Left (or top) |
| **Style** | Theme, Inline, Class |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementstablabel.html

## Wiring actions to control events
**Where:** control properties > **Events** tab > event link > Event dialog.
- Existing action: **Add** > pick in **Add form action** (filterable) > **Done**. Remove with the icon or **Remove all**. You can open and edit an action directly from the event.
- New action: **Create new action** > **New action** dialog: **Type**, **Name**, optional **Description**, configure, **Save**. Actions can also be created on the modeling bar **Actions** tab.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlpropevents.html

## Move, cut, copy and paste controls
- Move one control by dragging. Multiple controls: put them in a cell and drag the cell (four-headed arrow).
- Copy CTRL+C / cut CTRL+X (CTRL+click for multi-select), paste CTRL+V; works within a form, between/onto tabs, and across forms; multiple controls paste as one group.
- Phone <-> tablet copy works between touch-enabled forms only.
**Gotchas:** cannot paste unsupported controls (e.g. touch control onto non-touch form, touch-enabled to non-touch). Pasting a Button or Embedded page onto another form may remap **Confirmation message** / **Embedded page** to a same-named control or variable on the target.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementscopypaste.html

## Set common properties on multiple controls
Select several fields and set shared properties once.
| Tab | Common properties |
|---|---|
| **Design** | Width mode, Width, margins, style |
| **Label** | Show label, width, position, style |
| **Mini-viewer** | Show mini-viewer, width, height, position (document forms only, not scan form) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formpropcommon.html

## Input types (preconfigured textboxes)
**Where:** **Design** tab > Toolbox > **Input types**. Desktop, Phone, Tablet (touch and non-touch); all forms except the Device create new job form.
| Input type | Preset |
|---|---|
| **Password** | Field type Password, label "Password" |
| **Email** | Field type Email, label "Email" |
| **URL** | Field type URL, label "URL" |
| **Numeric** | Field type Numeric |
| **Decimal** | Decimal, allows decimals, precision 2 |
| **Currency** | Currency, precision 2 |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementsinputypes.html

## Layout overview
A new form has one column and one cell. Columns, rows and cells arrange content; add them from **Design** tab > Toolbox > **Layout**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementslayout.html

## Column (layout element)
Divides the form vertically into equal parts (one added column = two halves, two = thirds).
**Where:** Toolbox > **Layout** > **Column**; change width in the properties panel; delete with the icon on top of the column.
**Gotchas:** width mode (fixed or percentage) follows the form-level setting; maximum fixed width 3000px. Default margins 0,0,0,0. A column holding only one container element cannot have it moved to another column (control hierarchy rule).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementslayout.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formactionbar.html

## Row (layout element)
Divides the form horizontally into panels.
**Where:** Toolbox > **Layout** > **Row**; delete with the icon on top of the row.
**Gotchas:** default margins 0,0,0,0. Expand to fit on Chart, Work queue, Workload, List and capture controls needs a vertical row that is the last row in its column.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementslayout.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_propdesign.html

## Cell (layout element)
Section container; add to the form (select outside a column) or into a column.
**Where:** Toolbox > **Layout** > **Cell**. Tabs: General, Design, Associations.
General:
| Property | Notes |
|---|---|
| **Name** | defaults to the cell ID; used in mapping |
| **Title** | shown at runtime when collapsible |
| **Security token** | restricts cell contents; reusable on many cells; exported/imported with the form |
| **Orientation** | Vertical or Horizontal |
| **Visible** | hiding the cell hides all its controls |
| **Collapsible** | requires a Header style (Theme, Inline or Class) |
| **Collapsed** | collapsed by default; not on Phone and Tablet forms |
Design:
| Property | Default / notes |
|---|---|
| **Width mode** | Percentage (default; only on percentage forms) or Fixed; switchable either way |
| **Width**, **Min height** | |
| **Padding** | 0,0,0,0 |
| **Alignment** | Left, Center, Right |
| **Margins** | 0,0,0,0 |
| **Style** | Theme; Inline (Border, Border color, Background, **Use background image** with Image path or **Load image from store**, **Resize to fit**); Class (must exist in the theme style sheet) |
**Gotchas:** cannot delete a cell if it or any contained control is in use. Many horizontally oriented controls with alignment can get cut off. Copy/paste copies contents. To hide only some controls, put them in a separate cell. Moving multiple controls is done by dragging their cell.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementslayout.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementscopypaste.html

## Headings (preconfigured labels)
**Where:** **Design** tab > Toolbox > **Headings**: **Heading H1** to **Heading H6** = Label with Label type Heading and Heading size 1-6. Same form availability as Input types (not on Device create new job form).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formelementsheadings.html

## Chapter 4: Manually create forms, Toolbox, Layout, General controls (start)
- Design advice: insert a table framework (rows, columns, cells) before controls; always give fields a
  label (used in validation messages) even if hidden.
- Desktop, Phone or Tablet versions (phone/tablet touch-enabled); switching to a missing type creates a
  blank version; forms can be generated with Generative AI; hierarchical outline of cells and controls.
- Some controls do not populate the input element's name, so DOM-based methods may fail; use Ext APIs
  such as `Ext.getCmp()` (e.g. `Ext.getCmp('checkbox1')`).
- A form control name takes precedence over a form variable with the same name in actions and at runtime.
- Layout: adding one Column splits the form into two equal parts, two into three; Row = horizontal panel;
  Cell = section.
- General controls (part 1 ends here): Label (descriptive text); Textbox (input, or display e.g. a
  formula result or current date).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 4 Model the user interface: Input types and Headings
Preconfigured quick controls in the forms toolbox. Both are available for Desktop and Phone or Tablet (touch-enhanced and non-touch) forms and supported on all forms except the Device create new job form.

| Input type | What it is |
|---|---|
| Password | Textbox, **Field type** Password, label text defaults to Password |
| Email | Textbox, **Field type** Email, label defaults to Email |
| URL | Textbox, **Field type** URL, label defaults to URL |
| Numeric | Textbox, field type Numeric |
| Decimal | Textbox, **Field type** Decimal, allows decimals, **Decimal precision** 2 |
| Currency | Textbox, **Field type** Currency, **Decimal precision** 2 |

Headings H1 to H6 are Label controls with **Label type** set to Heading and **Heading size** set to 1 to 6.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
