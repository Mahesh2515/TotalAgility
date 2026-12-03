# Form building: Form properties

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Form properties: General tab
- Responsive form
- Use viewport (phone and tablet)
- Form properties: Initialization and events tab
- Form Error on load redirect
- Form properties: Settings tab (incl. form-level JavaScript)
- Redirect confirmation
- Session validation
- Form properties: Access tab
- Form properties: Copilot tab (common settings)
- Copilot insights: Dashboard
- Copilot insights: Generative AI
- Copilot insights: AI Knowledge Base
- Touch-enhanced form: Header/Footer toolbars
- Touch-enhanced form: Action menus
- Ch. 4 Model the user interface: Form initialization

## Form properties: General tab
Form property tabs: **General**, **Initialization and events**, **Settings**, **Access**, **Copilot**.

| Property | Meaning / default |
|---|---|
| **Name** | must be valid (not "Open"/"Close") |
| **Title** | shown on the form |
| **Category** | default the user's working category |
| **Width mode** | default from system settings; **Fixed** (Width default 1300) or **Percentage** (default 100%; same 98% and fixed-label rules as the New form dialog) |
| **Design height** | canvas height; Design width/height only in Percentage mode |
| **Responsive form** | see own topic |
| **Alignment** | left, center or right in the window |
| **Use viewport** | see own topic |
| **Scrolling** | **Form** (default; whole form scrolls) or **Column** (only the overflowing column scrolls; if two or more columns overflow the whole form scrolls) |
| **Header form** | site default or custom (Other) |
| **Horizontal menu** | site default or custom existing navigation (must already exist); phone and tablet forms can only use a vertical menu; not on touch forms |
| **Vertical menu** | as above; custom menu adds **Collapsible** (default Collapsible) and **Collapsed** (default Expanded) for desktop and non-touch phone/tablet; runtime side pane with Hamburger icon top right; collapsed menus still show item icons if any |

**Gotchas:** Header and navigation menu properties do not apply to Document and Folder forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropgeneral.html

## Responsive form
Form property that adapts layout to the device.
**Where:** form properties > **General** tab > **Responsive form**.
Wider-than-tall window: form shown as designed. Taller-than-wide: columns stack vertically, cells in a row stack vertically, menus show arrows to reach items that do not fit.
**Gotchas:** after resizing between wide and tall, refresh the window to redraw.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropgeneral.html

## Use viewport (phone and tablet)
Controls how a form is displayed on a phone or tablet device.
**Where:** form properties > **General** tab > **Use viewport**. All properties blank by default.

| Property | Meaning |
|---|---|
| **Width** | `device-width` or pixels |
| **Height** | `device-height` or pixels |
| **Initial scale** | initial zoom; 1.0 = no zoom |
| **Max scale** | 1.0 = user cannot zoom in |
| **Min scale** | 1.0 = user cannot zoom out |
| **User scalable** | allow user zoom |

**Gotchas:** mutually exclusive with Expand to Fit. Zoom does not work on a touch-enabled form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropgeneral.html

## Form properties: Initialization and events tab
**Initialization variables:** **Add** > pick form controls, form variables and/or global variables that must be populated when the form first runs > **Done**.
**Form events:** **Loaded**, **Before render**, **After render**. Per event: **Add** an existing action (filterable list, **Add all**, **Remove all**) or **Create new action** (**Type**, **Name**, optional **Description**, **Add**), then **Save**. Actions can be opened and edited from inside the event; reorder with the order icon (not named in the source); Ctrl+click moves several actions in a contiguous block (e.g. between Begin and Else conditions).
**Action menus:** defined on touch-enhanced Phone or Tablet forms to show a list of options (see touch form topics).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropevents.html

## Form Error on load redirect
Where the user is sent when a form fails to load at runtime.
**Where:** form properties > **Initialization and events** tab > **Error on load**.
Options: **Origin** (back to the page that launched the form) or **Form** (a chosen form). The user sees an error message; **OK** redirects, loading in the same window. With **Redirect confirmation** selected on the Settings tab there is no leave-page confirmation.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropevents.html

## Form properties: Settings tab (incl. form-level JavaScript)

| Setting | Meaning / default |
|---|---|
| **Control width** | set width of all controls at once (**Update**); applies to Label, Text box, Button, Check box, Table, Drop-down list, Calendar, Tab, Hyperlink; fixed-width controls ignore form percentage |
| **Associated label width** | label width for existing and new controls (default 100) |
| **Color** | default **Theme** or **Inline** color scheme |
| **Use image** | background image via **Load image from store** (name must match the database) or **Image path** (name or URL; on-premise files in `<Installation location>\Tungsten\TotalAgility\Agility.Server.Web\Forms\Images`); **Resize to fit** (default original size) |
| **Use browser tab order** | browser order (column, row, cell left-right top-bottom...); control tab order becomes read-only and all tab indexes reset to 0 |
| **Expand last row to fit** | controls in the row fill remaining window height; not on Document/Folder forms; vertical-layout cells only; several expanding controls in one cell share height equally; overflow can break vertical scrolling |
| **Enable column splitting** | users resize columns at runtime |
| **Show column splitter** | show splitter between columns; when clear, columns can still be resized; not available in Fixed width mode |
| **Redirect confirmation** | see own topic |
| **Refresh interval** | auto-refresh interval |
| **Show asterisk** | red asterisk on mandatory fields (default on for new forms; turned off on upgrade); needed for asterisks on controls made mandatory by an action |
| **Session validation** | see own topic |
| **Primary form** | Desktop, Phone or Tablet opened first in the designer and used as fallback (e.g. no phone form: phone gets the primary tablet form); not for Document/Folder forms |
| **JavaScript** | **Configure** opens the JavaScript dialog; **JavaScript functions** field holds one or more functions callable from a **JavaScript** action |

**Gotchas:** invalid script in **JavaScript functions** makes the form fail to load at runtime. Example in docs: `function sample() { alert("Hi"); }`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropsettings.html

## Redirect confirmation
Prompt shown when a user navigates away from a form: **Stay on page** or **Leave page** (go to the target).
**Where:** form properties > **Settings** tab > **Redirect confirmation**.
Activity forms: when selected and the user leaves, the activity is cancelled, returned to the work queue, and previously saved changes are lost. When clear, a redirect does not cancel the activity automatically (unless Cancel, Save or Complete was used), but browser Back or closing the window does cancel it. With it selected, an Error on load redirect happens without confirmation.
**Gotchas:** not supported on iOS platforms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropsettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropevents.html

## Session validation
Requires every server-side form action to pass a valid session ID, so only logged-on TotalAgility users can use the form.
**Where:** form properties > **Settings** tab > **Session validation** (default clear: no valid session required).
Invalid session message: "Invalid Session ID - Your session is invalid because it may have timed out. Log on again."
**Gotchas:** default clear means server-side actions on an unsecured form run without a session; select it for forms that must not be used anonymously.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropsettings.html

## Form properties: Access tab
**Form Access:** **Use security tokens** enables tokens. **Security**: default anyone, including external users, can open the form; **Allow everyone except** or **Deny everyone except** with **Resources** (**Add**, pick, **Done**).
**Maintenance Access** (who may maintain the design): add Name (individual/group) and Type:

| Type | Rights |
|---|---|
| **Full control** | create, modify, delete, change permissions; Everyone has it by default |
| **Read write** | modify and delete, not permissions |
| **Read** | view only |

**Gotchas:** importing a form or upgrading resets maintenance access to Everyone with Full control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropaccess.html

## Form properties: Copilot tab (common settings)
Adds a runtime **Chat with Copilot** icon (bottom right; resizable, movable window) that answers questions about the form's data. **Insights type**: **None** (default), **Dashboard**, **Generative AI**, **AI Knowledge Base** (one topic each below).
Settings shared by all three types:

| Setting | Meaning / default |
|---|---|
| **Header label** | chat header text |
| **Persist conversation** | default clear; over the token limit older history AND the overflowing message/context are cleared; context never carries between two different forms |
| **Use response profile** / **Response profile** | inline, String form/global variable or form control |
| **Use seed** | default 0, max 32,767; inline or numeric variable |
| **Override default message** | **Welcome message** (static, dynamic or mixed), **Input help text** |
| **Response format** | **HTML** (default) / **None**; None after upgrade; not for Custom LLM or AI Agent |
| **Audit conversation** | default clear; logs anonymised prompt-response pairs, provider and actual model, MCP tools executed; each prompt creates an audit entry |
| **Display** | width mode **Percentage** (default; Width % plus **Min width**, default 450 px) or **Fixed** (Width default 450 px; applied on upgrade/import); **Height** default 450 px |
| **Events** | **Response returned**, **Reset chat** (e.g. a Delete row action), **Prompt entered** |

Multiview: Copilot enabled on the parent keeps the chat open and context intact across child forms; with Generative AI insights every child shows the parent's Copilot configuration; without Copilot on the parent each child shows its own and context is lost between children. Multiple Web capture controls are not supported in a multiview form.
**Gotchas:** **Model** resolution follows the provider type exactly as in the Generative AI chat control (Tungsten = Model list with Default from System settings; OpenAI Compatible = **Override model**; Azure OpenAI, Custom LLM, AI Agent = none); invalid model fails only at runtime; Tungsten provider resets to Default on import/upgrade. Audit banner differs: "Interaction with AI is being audited" (Dashboard, KB) vs "This conversation is being audited" (Generative AI).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formCopilot.html

## Copilot insights: Dashboard
Chat that answers questions about the dashboard controls on the form (e.g. "How many activities are listed in Process_1?").
Prerequisites: at least one Chart, Tile, Table, Work queue, Job list or Workload control on the form, and NO Generative AI chat control.
Settings: common Copilot settings plus **Provider** (from **Integration** > **Generative AI**; default Tungsten; Custom LLM and AI Agent not supported; warning if none configured) and **Model**.
**Gotchas:** LLM counts and totals may be inaccurate. To get a chart, ask explicitly for an HTML chart (e.g. "Create an HTML chart for the active and finished jobs created this week.").
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formCopilot.html

## Copilot insights: Generative AI
Chat over attached images, text files and plain text, plus general questions.
Settings: common Copilot settings plus **Provider** (OpenAI, AI Agent, Custom LLM, Azure OpenAI; default Tungsten; inline or form control/form variable/global variable; AI Agent adds input/output variable mapping incl. Copilot insights), **Model**, **Source** (**None** default, **Image** with Document list of Web capture control/String variable and Mime type; **Text** OCR text, TIFF/JPEG/PNG/PDF, uses standard model; **Inline image** runtime attachment), **Include case data** (Case identifier Case ref or Case ID; defaults Key Case Details, History (full), Variables, Notes; not for Custom LLM), **Use MCP servers** (+ **Override tools**, design time only), **Show tool progress**.
**Gotchas:** Document ID populates without saving the document in the Web capture control. Select the EDoc rendering option in the Web capture control to upload other document types such as Word. Mime type not supported for form variables; not every model supports images.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formCopilot.html

## Copilot insights: AI Knowledge Base
Natural-language search across a knowledge base of captured documents and non-document data stored in Azure Search, answered with an LLM; response streamed, cancellable.
Settings: common Copilot settings plus **AI Knowledge Base** provider (default Tungsten), **Index** (at least one), **Override max number of matches** / **Max number of matches** (default 5), **Filter Fields** (Job ID, Case ID, Case Ref and filterable fields; operators incl. All excluding and Any for "String collection" fields; no data object fields), **Filter operator** And/Or, **Content fields** (retrievable fields passed to the LLM; chunk text always included), **Override query type** / **Query type** (Simple, Semantic, Vector, Vector simple hybrid, Vector semantic hybrid; needs "Enable query type override" in the integration), **Semantic configuration**, **Vectorized fields**, **Seed**, **Include case data**, MCP settings. Extra event **Document clicked** (e.g. Same page action to show the document in a Web capture control).
**Gotchas:** Enterprise tier only (lock icon on Standard and Advanced). Retrievable and vector field lists are empty after import/upgrade.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formCopilot.html

## Touch-enhanced form: Header/Footer toolbars
Phone and Tablet touch-enhanced forms have a **Header/Footer** tab.

| Group | Property | Default |
|---|---|---|
| **Header toolbar** | **Enabled**, **Height** (50), **Title**, **Style** (**Theme**, **Inline** font/size/color/alignment, **Class** name), **Toolbar buttons** | |
| **Footer toolbar** | **Enabled**, **Height** (50), **Style**, **Background** (toolbar button background color), **Toolbar buttons** | |

Toolbar buttons: add via the icon (not named in the source) next to **Toolbar buttons** > **Button properties** dialog (standard button properties, image buttons allowed) > **Save**.
Runtime: header docked top with title centred and buttons left/right per config; footer docked bottom and stays visible when content scrolls.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_touchformprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_touchformconfig.html

## Touch-enhanced form: Action menus
Pop-up option lists on touch-enhanced Phone/Tablet forms, e.g. on a data table row-selected event show Edit / Delete / Cancel.
**Where:** form properties > **Initialization and events** tab > **Action menus** icon (not named in the source) > New action menu dialog.

| Setting | Default |
|---|---|
| **Name** | |
| **Hide on tap** | clear (close when tapping outside) |
| **Menu item height** | 25 pixels, max 100 |
| Menu item **Name** | |
| Menu item **Style** | **Normal** gray, **Back**, **Forward**, **Round**, **Action** dark blue, **Decline** red, **Confirm** green |
| Menu item **Confirmation message** | form control, form/global variable or inline text; user can confirm or decline at runtime |
| Menu item **Actions** | **Add** form actions (**Add all**, **Remove all**), reorder |

Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_touchformaddactionmenus.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_formpropevents.html

## Ch. 4 Model the user interface: Form initialization
An initialization variable is a process variable whose value should be provided when the job is created; their order is configurable in the Designer. Create new job forms provide controls for the initialization variables and the corresponding Create new job event. When a job is created through a process map, variables can be consumed for the initialization variables.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
