# Form building: Templates navigation themes

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Translation (multilingual solutions)
- Display rule: collapse or expand a cell
- Form templates: create
- Form templates: manage
- Form templates: use on a form
- Navigations (site menus)
- Create a navigation
- Maintain navigations
- Global variables
- Themes: concept and precedence
- Create a theme (General tab)
- Theme CSS tab (per-control CSS classes)
- Maintain a theme
- Style sheets
- Images
- Form variants
- Sites
- Custom pages
- Security tokens
- Ch. 4 Model the user interface: Auto-generated actions in Capture forms and composite controls
- Ch. 4 Model the user interface: Sites, Themes, Navigations
- Ch. 4 Model the user interface: Global variables, Security tokens, Customer assets, Form variants
- Ch. 9 Translation

## Translation (multilingual solutions)
Translate solution artifacts into up to 215 languages, by hand, by import, or with Generative AI.
Translatable: categories, error codes, forms (control text, radio buttons, check boxes, column headings, navigation text, entities, table headers, table titles), global variables, navigation, page renditions, processes, skins (overridden items), SLA, table titles, work types.
**Where:** **Translation** › **Translate** list (default **Form**) › pick item › **Translate** › **Add languages** (**Add all** / **Remove all**) › **Done** › type translations or **Translate using Copilot** › **Save** (generates resource files).
- Process translation covers process name and description, node names and descriptions, milestones, states, roles (only those that are configured).
- Runtime language comes from the browser setting or a Language selector control (offers the site's languages); missing translations fall back to the base language.
- Job language API (Job Service): `UpdateJobLanguage` (job id + language code) and `GetJobLanguage` (job id). The form action "Set language from job" (pass the job ID) sets the form language on load; the translation must exist.
**Gotchas:**
- If **Enable multilingual processes** (System > System settings > General) is off, process translations exist but runtime shows only the base language.
- After upgrading a form, save and release it manually to make Work queue and Job list column headings translatable.
- **Translate using Copilot** needs the AI provider integration configured under **Integration** (Integrate Generative AI with TotalAgility); base-language text is sent to that provider.
- Export/import of languages exists; details are on pages outside this lane.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Translation/c_translation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Translation/t_translateelements.html

## Display rule: collapse or expand a cell
1. **User interface** > **Forms** > **New**; design the form.
2. Select the cell; on the **General** tab tick **Collapsible**.
3. In a Display rule's **True outcome** pick the **Cell** in **Name** and **Collapse** in **Display**; save and release.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actiondispcollapsecell.html

## Form templates: create
Reusable form sections (controls, layout, actions) usable on many forms.
**Where:** **User interface** > **Form templates** > **New** (**New form template**).
| Setting | Default |
|---|---|
| **Name**, **Category** | category = working category |
| **Touch enhanced** | cleared (non-touch template) |
| **Width mode** **Fixed** | 1300px |
| **Width mode** **Percentage** | 100% |
Design width/height follow tablet settings if touch enhanced, else desktop. General properties: Name, Category, Version, Width mode, Width; Settings: Control width, Associated label width.
**Gotchas:** One column only; Column, Mobile capture and Mobile bar code capture controls not available.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formtemplates.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formtemplates.html

## Form templates: manage
**Where:** **User interface** > **Form templates** (list scoped to working category).
- Modify, **Copy** ("Copy 1 of <name>"), **Delete**, **Lock** / **Unlock**, tag (see Tag an item).
- **Versions** dialog (version, modifier, date) > **Revert** then **Save** (template must be closed).
**Gotchas:** Editing a template does not change forms already using it; once added, controls are independent.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formtempmaintain.html

## Form templates: use on a form
**Where:** open form > **Toolbox** > **Form templates** > pick template > **Specify postfix text** dialog (**Postfix** default = template name) appended to all form variables, controls and action names; remaining duplicates must be renamed.
| | Template with one cell | Template with several cells |
|---|---|---|
| Placement | controls into the current cell | warning, rows added below current cell |
| Form variables | all added | all added |
| Onload actions | added as a composite action | added as a composite action |
| Orientation | target cell's | template's |
| Fixed vs percentage mismatch | added with fixed width | warning, cells added with fixed width |
Works on phone and tablet forms (touch and non-touch). Added controls have no link to the template.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formtemplateuse.html

## Navigations (site menus)
Global, multilevel menus (horizontal and/or vertical bars) that move users between forms; applied to a site, so every form in the site gets it. Changes propagate to all forms using it. Per-form general properties decide whether horizontal/vertical navigation shows (e.g. hide on login forms, pop-ups). Menu look comes from the theme's menu style.
**Gotchas:** Vertical bar only on the left. See "Solution building > Building forms > Design guidelines" in the Best Practices Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_navigation.html

## Create a navigation
**Where:** **User interface** > **Navigations** > **New** (**New navigation menu**); defaults: root **Menu1**, **MainMenu1**, **Sub-Menu1**. Save, then set horizontal/vertical navigation in form properties.
Root menu: **Name**, **Category** (default user's working category; Management Console subcategory under TotalAgility Forms category); icons for JobDetailsMenu / CaseDetailsMenu.
| Horizontal display style | Default |
|---|---|
| **Height** (**Auto** or **Custom**) | 30 |
| **Spacing between items** | 32 |
| **Padding above/below items** | 10 |
| Vertical display style | Default |
|---|---|
| **Width** (**Auto** = longest text, or **Custom**) | 150 |
| **Spacing between items** | 0 |
| **Padding before items** | 0 |
Menu items: **Menu item name**, **Shortcut** (key or key combination), image (**Load image from store** + **Image name**, **Preview image**; or custom name/URL).
| Redirect **Type** | Target |
|---|---|
| **Form** | internal form + initialization variables (global variables or static) |
| **URL** | external URL, or a custom page name (only HTML and javascript custom files) |
| **Insight** | Insight view/chart; only if Insight installed; not in Azure |
| **Window** | Options |
|---|---|
| **New window** | - |
| **Popup window** | Modal (default) / Modeless, width 800, height 500; data return only for a single pop-up |
| **Same window** | **Entire page** or **Content only** (no header/navigation; **Refresh content**) |
- **Separator**: set item **Type** to **Separator**.
- **Access permissions** tab: **Allow everyone except** or **Deny everyone except** + **Resources** (individuals/groups).
- Root menu cannot be removed; items can be reordered.
**Gotchas:** Custom images on-premise must be in `<Installation location>\Tungsten\TotalAgility\Agility.Server.Web\Forms\Images`; on Azure use a predefined image name or URL.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_navnew.html

## Maintain navigations
**Where:** **User interface** > **Navigations** (filter by **Category**, **Search**). Select to open **Edit navigation menu**; **Copy** gives "CopyOf_<navigationname>1"; **Delete** with confirmation.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_navopen.html

## Global variables
Variables shared across forms (e.g. DSN=TotalAgility used by DB queries everywhere, managed in one place). Values are per logged-on user session. Optional localization.
Out-of-the-box (Workspace package): Case reference, Job identifier, Process identifier, Process version, Resource ID, name and Session ID of the logged-on user.
**Where:** **User interface** > **Global variables** > **New**.
| Property | Notes |
|---|---|
| **Name**, **Category**, **Description** | |
| **Value** | default value, changeable at runtime |
| **Secure** | encrypted at runtime in form actions, decrypted on the server in later actions |
| **Localizable** | included in the .resx translation file |
**Gotchas:** for Secure variables, update only through server-side actions (client-side such as Same page corrupts it); in Work queue, Job list, Web capture usable only in the Session ID property; not in custom forms; not assignable as a document variant to a control.
Modify: select and save. Delete: context menu **Delete**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_varglobal.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_varglobalnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_varglobalmaintain.html

## Themes: concept and precedence
A theme is the set of design elements and color schemes for forms. Associate it with a site and it applies to all existing and new forms in that site; changing the predefined style changes every form using the theme.
Form-level control settings override site-level settings "in the following order": control-specific styles, font/background overrides, style sheet used in a theme (order as listed in the docs; the direction of precedence is not stated outright).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_theme.html

## Create a theme (General tab)
**Where:** **User interface** > **Themes** > **New**.

| Property | Meaning / default |
|---|---|
| **Name** | e.g. MyTheme |
| **Category** | |
| **Description** | optional |
| **Desktop style** | default **TotalAgilityWorkspace**; options Aria, Classic, Crisp, Crisp Touch, Gray, Neptune, Neptune Touch, TotalAgilityWorkspace, Triton |
| **Touch style** | default **TotalAgilityWorkspace**; options iOS, Material, Neptune, TotalAgilityWorkspace, Triton |
| **Override font/background** | set **Background** (page color) and **Font** style, overriding defaults |
| **Stylesheet** | pick an uploaded style sheet or type its name (must be exact to work at runtime) |
| **Display desktop right to left** | default clear; right-to-left rendering of forms and Workspace in sites using the theme; not supported on tablet or mobile |

**Gotchas:** the TotalAgility Workspace theme imported from the Workspace package defaults Touch and Desktop styles to TotalAgility Workspace and the style sheet to `TotalAgilityWorkspace.css`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_themenew.html

## Theme CSS tab (per-control CSS classes)
**Where:** theme > **CSS** tab > filter with the **Control** list > pick a style in the **CSS class** list for each control > **Save**.

| Control type | Styles covered |
|---|---|
| **Basic** | Calendar, Check box, Dropdown, Horizontal rule, Hyperlink, Radio button list, Text box |
| **Button** | Calendar, File upload, Image, Picker, Primary button, Success button, Alert button, Default (on dark) button, Standard, Table, Toolbar |
| **Capture** | Confirmed fields, Not confirmed fields, Error messages, Selected node, Multi-select node, Status bar |
| **TCM** | General (TCM control border color), Group header |
| **Cell** | collapsible Cell header, Cell general |
| **Footer** / **Header** | footer / header |
| **Label** | Basic label, Heading 1 to Heading 6 |
| **List** | Alternate row, Row, Selected row |
| **Menu** | Horizontal default, Horizontal hover style, Vertical default, Vertical hover style |
| **Tab** | Content style, Default tab, Header/footer style, Hover style, Selected tab |
| **Table** | Alternate row, Background color, Default row, Frame, Header, Selected row |

CSS hook from the docs: a Basic style on a calendar styles only the dropdown, not the date popup. To recolour the calendar button, remove the `display: inline-block` line from the CSS file and add a rule on `.x-datepicker .x-btn` (e.g. `background: black !important; color: red !important;`); it applies to all calendars.
**Gotchas:** after upgrading without importing the Workspace package, Vertical default/hover styles behave like the Horizontal ones; importing the Workspace package gives the vertical menu style with all CSS applied. Horizontal and vertical navigation styles apply on desktop, mobile and tablet for non-touch forms only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_themenew.html

## Maintain a theme
**Where:** **User interface** > **Themes**. Select a theme to open **Edit theme**, change, **Save**. Delete via context menu **Delete** (with confirmation).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_thememaintain.html

## Style sheets
CSS files uploaded to the database for use in themes (branding).
**Where:** **User interface** > **Style sheets** (lists sheets in your working category).
Upload: **New** > **Category** (default working category) > **Browse** for **Style sheets** > optional **Overwrite existing files** > optional **Description** (max 255 characters) > **Save** > **Finish**.
Manage: open a sheet to change only category and description, or replace it by uploading a file with the SAME file name; context menu **Download** or **Delete**.
**Gotchas:** upgrade, on-premise: sheets from the `Agility.Server.Web\Forms\StyleSheets` directory are added to the database automatically. Upgrade, Azure: the sheets TotalAgility provides are added automatically.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_stylesheets.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_stylesheetsnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_stylesheetmanage.html

## Images
Image store for forms and themes. Supported: JPG, JPEG, GIF, PNG, SVG.
**Where:** **User interface** > **Images**.
Upload (several at once): **New** > **Category** > **Browse** for **Images** > optional **Overwrite existing files** > optional **Description** (max 255 characters) > **Save** > **Finish**.
Manage: open to change category/description or replace the file (refreshed per the refresh interval in system settings); context menu **Download**, **Preview**, **Delete**.
**Gotchas:** images associated with a form travel with form export (added to the form zip) and import (added to the database); image names must be unique. On-premise upgrade does NOT add older images to the database (the form's Load from store option is clear); Azure upgrade adds the provided images (Load from store selected). URL-referenced images are never in the store after upgrade. TIFF images must be downloaded to view.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_images.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_imagenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_imagemanage.html

## Form variants
One generic form presented differently per variant: hide or disable controls and columns, or change label text at runtime. Applied at runtime with the Apply a form variant action (described elsewhere).
**Where:** **User interface** > **Form variants** > **New**, or form context menu **Create variant**.

| Setting | Meaning / default |
|---|---|
| **Name** | |
| **Description** | optional |
| **Form** | base form |
| **Version** | shows the form version |
| **Desktop** / **Phone** / **Tablet** tab | form factor (Desktop by default) |
| **Name** (row) | a Form control or Form cell |
| **State** | **None** (default), **Hidden**, **Disabled**, **Mandatory**, **Optional**, **ReadOnly**; options vary by control (a cell only Hidden or None) |
| **Label text** | runtime label, default empty |

Lifecycle: created locked; every save creates a new major version. Releasing the base form adds new controls to its variants (state None, empty label) and removes deleted controls (creating a new variant version). Variants export with the form or package; on import a variant is imported only if its version is higher than the existing one; after an upgrade the variants remain available for their forms; deleting a form deletes its variants.
Maintain: list grouped by form (filter by **Category** or **Search**); expand the form; open to edit; context menu **Copy** (creates "Copy 1 of" the name), **Unlock** (confirm **OK**), **Delete** (confirm **Yes**).
**Gotchas:** not supported on Scan create new job, Validation, Verification, Document review, Scan, Document, Folder and Device create new job forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formvariants.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formvariantnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formvariantmaintain.html

## Sites
A site sets default styling (theme), header and navigation per device type, so the same form looks different in different sites; form-level header or navigation choices win over the site's.
**Where:** **User interface** > **Sites** > **New** (edit by selecting a site; context menu **Delete**).

| Property | Meaning / default |
|---|---|
| **Name** | unique, e.g. COMPANY_SITE |
| **Category** | default working category |
| **Languages** | **Add** / **Add all** / **Done**; default the computer's base language |
| **Desktop settings** | **Theme** (out of the box: Mobile - Irn Blu, Mobile - Oceana, Mobile - Rusty Moon, TotalAgility Workspace, or your own), **Header form**, **Horizontal navigation**, **Vertical navigation** (+ **Collapsible** default Collapsible, **Collapsed** default Expanded; desktop and non-touch phone/tablet only), **Default form** (first form shown) |
| **Tablet settings** / **Phone settings** | same settings for those form factors |

URLs (plain text, placeholders in brackets): a form in a site http://[servername]:port/TotalAgility/Forms/[mysite]/[FormName].form ; the site's default form http://[servername]:port/TotalAgility/Forms/[mysite]/ (redirects to the Default form).
**Gotchas:** the site displays in the browser language, so set the browser language; a form lacking the site language falls back to the base language.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_site.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_sitenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_sitemaintain.html

## Custom pages
Upload your own HTML pages for use in a solution. Supported types: HTML, HTM and JavaScript; JavaScript files used by a page must be in the store or referenced by a fully qualified URL.
**Where:** **User interface** > **Custom pages**.
Upload: **New** > **Category** > **Browse** for **Custom pages** > optional **Overwrite existing files** > optional **Description** (max 255 characters) > **Save** > **Finish**.
Manage: open to change category/description or replace with a file of the SAME name; context menu **Download**, **Delete**.
**Gotchas:** runtime pages are downloaded from the database and cached; updates appear only after the cache refreshes. Set "Custom page refresh duration" in System settings (default 120 minutes; larger in production).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_custompages.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_custompagenew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_custompagemanage.html

## Security tokens
Tokens attached to form controls (e.g. a section with salary details) hide them from users whose security roles lack the token; administrators link tokens and users to security roles in Workspace. Best Practices Guide: "Form security".
**Where:** **User interface** > **Security tokens** > **New**: **Name** (no spaces), **Category** (default working category), optional **Description**, **Save**. Edit changes category and description only; context menu **Delete**.
Associate with a control: open the form > form properties **Access** tab > **Use security tokens** > select the control > its **General** tab > **Security token** list > **Save**. Then assign token permissions in security roles (Workspace Help).
**Gotchas:** after creating and associating tokens, the next step is assigning token access permissions within security roles, which is done in TotalAgility Workspace (see Workspace Help), not Advanced Studio.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_securitytoken.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_securitytokennew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_securitytokenassociate.html

## Ch. 4 Model the user interface: Auto-generated actions in Capture forms and composite controls
Generating Capture forms (Document, Folder, Scan create new job, Scan - new activity, Validation, Verification, Document review, Device create new job) attaches predefined events and actions; for example a validation form has a Validation form loaded event with take pending activity and validation control load batch actions, and the validation control has events such as Add page, Delete page, Move page. You can add other actions (Redirect, .NET method) to a Capture form or composite control.
**Gotchas:**
- Regenerating a form changes its state: removed fields are re-added and need manual effort to undo.
- On upgrade, all Capture forms get the new actions and otherwise stay as they were; importing an older Capture form without the actions also adds them.
- Built-in Capture actions may move focus to another item in the batch (depending on valid state and settings like Navigate to next error). Example: in an event with ConfirmFieldAction then a SamePage action, SamePage may read from the newly selected document rather than the current one.

May move focus = Yes: `ConfirmFieldAction`, `FieldForcedValidAction`, `VerifyField`, `DeletePagesAction`, `MovePagesAction`, `RotatePagesAction`, `ChangeDocumentTypeAction`, `ConfirmDocumentTypeAction`, `OverrideDocumentProblemAction`, `OverrideFolderProblemAction`, `DeleteDocumentAction`, `DeleteDocumentsAction`, `MergeDocumentAction`, `MergeDocumentsAction`, `SplitDocumentAction`, `DeleteFolderAction`.
May move focus = No: table actions `CaptureTableInsertRowAction`, `CaptureTableDeleteRowAction`, `CaptureTableInterpolateAction`, `CaptureTableInsertPopulatedRowAction`, `CaptureTableAddPopulatedRowAction`; and `RestoreDocumentProblemAction`, `RestoreFolderProblemAction`, `RejectDocumentsAction`, `UnrejectDocumentsAction`, `MoveDocumentAction`, `CreateFolderAction`, `MoveFolderAction`, `SwapFrontAndBackAction`, `RejectPagesAction`, `UnrejectPagesAction`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 4 Model the user interface: Sites, Themes, Navigations
**Sites** define default styling and navigation; the same form can be used in several sites with different look and feel (theme, header, menus). A site can specify its supported language and has separate settings for Desktop, Tablet and Phone forms; the device decides which settings apply unless the form selects a specific header form or navigation.
**Themes**: design elements and colour schemes. A theme associated with a site applies to all existing and new forms in the site. Control-level settings at form level override site-level settings, in the order: control-specific styles, font/background overrides, style sheet used in a theme.
**Navigations**: multilevel, customisable vertical and horizontal navigation bars; allow or deny access to menu items. Defined at global level; applied to a site, available to all its forms; changes to items apply across all forms using it. Per form you can choose whether to include horizontal/vertical menus (for example not on login forms and pop-ups). Menu style comes from the theme.
**Gotchas:** a vertical navigation bar can only be positioned at the left side of forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 4 Model the user interface: Global variables, Security tokens, Customer assets, Form variants
**Global variables**: usable across forms, value managed in one place (example: a global variable with value DSN=TotalAgility for database access); optional localization. Out-of-the-box global variables shipped with the Workspace package: Case reference, Job identifier, Process identifier, Process version, Resource ID, name and Session ID of the currently logged-on user. Global variables are tied to the logged-on user's session and differ per user.
**Security tokens**: associated with security roles and resources to restrict access to areas of an application and hide unauthorised information (example: salary section only for Finance). In Workspace, administrators create security roles and associate tokens and users with them. See "Form security" in the Best Practices Guide.
**Customer assets**: upload images, style sheets, document templates, custom pages and .NET assemblies into TotalAgility, so you no longer need to keep files on disk and access them by a public URL; assets are stored in TotalAgility and usable in form and process design.
**Form variants**: variants of one generic form that hide or disable controls and columns or change label text at runtime.
**Gotchas:** form variants are not supported for Scan create new job, Validation, Verification, Document review, Scan, Document, Folder and Device create new job forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 9 Translation
Multilingual solutions: provide or import translations for solution artefacts, or translate them with Generative AI. Follows i18n and l10n standards.
- Translatable process elements: activity name, SLA description, work types, page renditions, categories. Form items visible to users: control text, radio buttons, text fields, check boxes, column headings, navigation text, entities, table headers and titles.
- Up to 215 languages can be selected.
- Runtime language comes from the browser settings or the Language selector control (whose choices are the site's supported languages); missing translations fall back to the base language.
- Job language APIs in the Job Service: `UpdateJobLanguage` (job identifier + language code), `GetJobLanguage` (job identifier). Add a "Set language from job" action with the job ID to render a form in the job's language; the translation must exist.
**Gotchas:**
- If **Enable multilingual processes** (**System** > **System settings** > **General**) is not enabled, you can translate a process but it appears only in the base language at runtime.
- On Windows, the Microsoft Virtual keyboard is not enabled for a text box in password mode.
- After upgrading a form from an earlier version, manually save and release it to make Work queue and Job list column headings translatable.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
