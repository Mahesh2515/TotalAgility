# Form code

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Toolbox overview and control access from JavaScript
- Button text off-center fix (CSS)
- Code and script entry points in these pages
- Form-level JavaScript functions
- Where code can be supplied in this lane's pages

## Toolbox overview and control access from JavaScript
The toolbox holds layout elements (columns, rows, cells), general and advanced controls, capture controls, headings, input types, and form templates if configured.
**Gotchas:**
- For some controls the input element's name is not populated, so DOM-based methods can fail; use Ext APIs such as `Ext.getCmp()` (example in docs: `var myCheckBox = Ext.getCmp('checkbox1');`).
- If a form control and a form variable share a name, the form control wins in actions and at runtime.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelements.html

## Button text off-center fix (CSS)
Narrow buttons show off-center text; fix by CSS.
- Scenario 1 (all buttons): edit padding in class `.x-btn-default-small` in the theme style sheet, default on-premise path `C:\Program Files\Tungsten\TotalAgility\Agility.Server.Web\Forms\Plugins\Extjs\theme-kofax\classic\TotalAgility-all_1.css` (default padding 7px 10px 7px 10px). Changes all buttons.
- Scenario 2 (some buttons): add a class (example `.ButtonNoPadding` with zero left/right padding) to the theme's style sheet (example `C:\Program Files\Tungsten\TotalAgility\Agility.Server.Web\Forms\StyleSheets\TotalAgilityWorkspace.css`), import the style sheet, assign the class to the theme's button option, or set the button's style to class and give it the class directly.
**Gotchas:** editing server files is on-premise only by implication; cloud handling is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_stylesettingforbutton.html

## Code and script entry points in these pages
- JavaScript: access controls with Ext APIs such as `Ext.getCmp()` because some inputs have no DOM name.
- CSS: theme style sheets and classes (`.x-btn-default-small`, custom classes) via the **Class** style option on controls, cells, table rows, action menus, file upload label/button.
- HTML: **HTML text** of the HTML control (no JavaScript allowed).
- Regular expressions: Textbox / Multi-line text **Format** and **Regular expression**.
- Server config: `Web.config` `<appSettings>` key `MaxAIImageFileSizeKb` (on-premise).
- Form actions referenced as code-backed: .NET method, Web service, DB query actions populate tables, dropdowns, tiles.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formelements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_stylesettingforbutton.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlhtmlprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_proptextbox.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_fileuploadsizelimit.html

## Form-level JavaScript functions
Store JavaScript functions on the form and call them from a **JavaScript** action.
**Where:** form properties > **Settings** tab > **Configure** next to **JavaScript** > **JavaScript functions** field > **Save**.
One or more functions allowed, e.g. `function sample() { alert("Hi"); }` (docs example).
**Gotchas:** an invalid script makes the form fail to load at runtime. Which objects or APIs are available inside these functions is not stated in these pages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropsettings.html

## Where code can be supplied in this lane's pages
| Entry point | Language / format | Objects / notes |
|---|---|---|
| **JavaScript** action **Script** box | JavaScript | DOM; `Forms.SDK` get/update for controls, form and global variables; not from form Onload |
| **.NET method** action | .NET assembly (Local/Store DLL or ZIP; .NET Core shown with version) | class members mapped to controls/variables |
| Style sheets / themes / control **Class** | CSS | classes chosen in theme **CSS** tab or per control |
| Navigation **URL** to custom page | HTML and javascript custom files only | |
| Rule editors (Calculation rule, Begin condition, Display rule, Same page **fx**) | expressions with Math, Text, Date, Formatting functions | validated with **Validate** |
| RESTful service response **Expression** | xPath (XML) or JSONPath (JSON) | maps response parts to variables |
| DB query | connection string (case sensitive), table/view/stored procedure selection; no free SQL text described | SQL Server and Oracle only |
| Generative AI **Input** editor | Markdown / plain text with variables in double curly brackets | |
| Local data model | sample JSON | |
| Date form variable | `@Today` macro (`@Today+5`) | |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionjavascript.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiondotnetmethod.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_styleforms.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_navnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionsamepage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionrestfulservice.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiongenerativeAI.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formdmlocaljson.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_createanewformvariable.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiondbquery.html
