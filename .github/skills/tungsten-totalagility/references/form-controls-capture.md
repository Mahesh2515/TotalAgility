# Form controls: Capture

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Capture Composite control: toolbar command configuration
- Capture Composite control: drill-down properties
- Capture controls (generated)
- Mobile capture control
- Mobile capture barcode control
- Generative AI chat control: overview and General properties
- Generative AI chat control: search using Generative AI
- Generative AI chat control: search using an AI knowledge base
- Capture field controls: common properties
- Capture Text field control
- Capture Check box control
- Capture Combo box control
- Capture Table control
- Mini-viewer control
- Web Capture Service install
- Ch. 4 Model the user interface: Capture controls and Mini-viewer

## Capture Composite control: toolbar command configuration
Per-form switch to hide individual runtime toolbar buttons of a Capture Composite control (Scan, Document review, Validation, Verification forms). A disabled command hides its button AND kills its keyboard shortcut; hidden commands are also removed from the shortcut help window (opened by pressing CTRL).
**Where:** **User interface** > **Forms** > open the Capture form > form control Properties panel > **Configuration** tab.
Steps (same for each of the three groups **Main toolbar commands**, **Image viewer toolbar commands**, **Additional image viewer toolbar commands for undocked image viewer**): select the button row, select the header icon (not named in the source), the name appears in **Name**, clear **Enabled**, **OK**; finish with **Close**. Default: every button in all three groups enabled.

Main toolbar commands (shortcuts copied as written in the docs, e.g. "CTRL, F"; the docs do not explain the comma notation):

| Button | Shortcut | Notes |
|---|---|---|
| **Move to first document** / **Move to last document** | CTRL, F / CTRL, SHIFT+F | |
| **Move to first folder** / **Move to last folder** | CTRL, J / CTRL, SHIFT+J | |
| **Move to first page** / **Move to last page** | CTRL, A / CTRL, SHIFT+A | |
| **Move to previous document** / **Move to next document** | CTRL, SHIFT+P / CTRL, P | |
| **Move to previous folder** / **Move to next folder** | CTRL, SHIFT+K / CTRL, K | |
| **Move to previous page** / **Move to next page** | CTRL, SHIFT+B / CTRL, B | |
| **Move to previous rejected document/page** / **Move to next rejected document/page** | CTRL, ALT+SHIFT+P / CTRL, ALT+P | |
| **Reject document** / **Reject page** | CTRL, R / CTRL, SHIFT+R | |
| **Replace page** | CTRL, SHIFT+N | |
| **Force validate field** | CTRL, V | |
| **Next invalid field** | CTRL, N | |
| **Delete page** / **Delete document** | DELETE | Delete document asks for confirmation |
| **View or change scan settings** | CTRL, SHIFT+E | scanner, document separation and folder separation settings |
| **Help** | CTRL, H | |
| **Get source file** | CTRL, SHIFT+O | PDF source downloads with applied permanent redactions |
| **Split document** / **Merge documents** | CTRL, D / CTRL, SHIFT+M | |
| **Swap front and back sides** | CTRL, CTRL+S | |
| **Download** | CTRL, ALT+S | Downloads TIFF images of current document/page; works for documents without source file; if several image types exist the user chooses. File named after source file when **Save document source file with** uses the source file name, else the document ID; partial TIFF page selection saves as `<Source File name>(modified).<extension>` |
| **Print** | CTRL, ALT+I | page, document or folder |
| **Apply permanent redactions** | none | Irreversible burn-in; needs the "Mask and redact images" permission; linked to **Draw permanent redaction** (enabling/disabling one toggles the other) |

Image viewer toolbar commands:

| Button | Shortcut | Notes |
|---|---|---|
| **Add sticky note** | none | drag to move, double-click to edit, delete via context menu |
| **Display Annotations** | CTRL, E | |
| **Rotate displayed page 180** / **Rotate displayed page left** / **Rotate displayed page right** | CTRL, M / CTRL, G / CTRL, SHIFT+G | |
| **Revert view rotation** / **Rotate view 180** / **Rotate view left** / **Rotate view right** | CTRL, SHIFT+ arrow keys (down/up/left/right) | temporary view rotation |
| **Show source image** | CTRL, ALT + 0 | source image = 0 |
| **Show rendition image 1** ... **Show rendition image 5** | CTRL, ALT + 1..5 | renditions `Page Rendition _1` .. `_5` |
| **Zoom in** / **Zoom out** | CTRL, + / CTRL, - | |
| **Zoom best fit** / **Zoom fit width** / **Zoom fit height** | CTRL, 1 / CTRL, 2 / CTRL, 3 | |
| Lasso zoom (double-click to lock) | CTRL, L / CTRL, ALT+L | |
| **Draw permanent redaction** | none | black or white zones burned into image; needs "Mask and redact images" permission |
| **Pan image** | SHIFT+Left mouse click | disables OCR lasso while active |
| **Lasso snipping tool** | none | Lasso a region of a page for reuse; button untoggles after selection; Esc before release keeps it toggled. Available on Scan create new job, Scan Activity, Document review and Validation forms. Needs a configured "Lasso Drawn" event using the `PageSnippet` or `PageSnippetRectangle` properties/SDK methods |

Undocked image viewer only: page navigation (first/previous/next/last page), **Reject page**, **Delete page**, document navigation (first/previous/next/last document), same shortcuts as above.
**Gotchas:** cannot be disabled: **Complete activity**, **Complete activity and take next**, **Cancel activity**, **Create job**, **Scan**, **Scan all**. The table says **Next invalid field** goes to "the next invalid page" (doc wording inconsistency).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlcompositeconfig.html

## Capture Composite control: drill-down properties
Properties of a generated Capture form control (ScanActivity, Document review, Validation, Verification) that can be mapped to parameters of form actions such as a **.NET method** or **Display rule** action.
Internal-use only (do not rely on): `SessionId` (batch ID, not the user session ID), `FolderType`, `Folder`, `DocumentType`, `Document`, `AssociatedDocTypes`, `Permissions`, `Vrsprofiles`, `DocumentSeparation`, `FolderSeparation`, `RejectionReasons`.

Available for use (all Capture forms):

| Property | Returns |
|---|---|
| `DisplayedDocumentId` / `DisplayedPageId` | ID of document / page shown in the image viewer |
| `ActivityVariantName` | activity variant used by the control, if any |
| `NewSplitDocumentId` | ID of the new document created by a split |
| `EnableDocumentFields` / `EnableFolderFields` | true/false whether document/folder fields are enabled |
| `ContextHeader` | value to inject as HTTP header `CaptureContextDataHeader` when a custom DLL calls `CaptureDocumentService` via web service reference, so the call runs in the right context (docs show a C# `OperationContextScope` example calling `DeletePages`) |
| `CurrentFolderId` | selected folder ID; for a selected document, its parent folder |

Scan Activity form and Scan create new job form only:

| Property | Meaning |
|---|---|
| `ImageAddress` | applied to the scanner driver before scanning; refreshed after scan to the "next" address; undefined before first scan |
| `ImageAddressTemplate` | read-only; current image address template; empty if not enabled |
| `ScanningHostName` | read-only; host name passed to the `onScanReady` event by Web Capture Service |
| `ImprinterFormat` | 0 or empty (default) = single line from `ImprinterString`; 1 = multiple lines (TWAIN only; VRS treats as 0); 2 = TWAIN `{String}{Index}{Suffix}`, VRS `{String}{Index}` |
| `ImprinterString` | whole value or prefix |
| `ImprinterIndex` | auto-incrementing index; seed before scan, read last value after |
| `ImprinterIndexStep` | increment; scanner-dependent |
| `ImprinterIndexDigits` | max digits |
| `ImprinterSuffix` | appended suffix |
| `ImprinterRotation` | degrees clockwise; TWAIN 0-359 (most scanners 0/90/180/270); VRS Elite 0, 90, 180, 270 |
| `ImprinterVerticalOffset` / `ImprinterUnits` | offset; units 0=inches, 1=centimeters, 2=picas, 3=points, 4=twips, 5=pixels, 6=millimeters |
| `ImprinterFontStyle` | TWAIN bit field: 1 Normal, 2 Bold, 4 Italics, 8 Large size, 16 Small size (e.g. 10 = bold+large); not supported by VRS Elite (set font in driver, save to VRS profile) |
| `ScannerName` | scanner used |
| `PageSnippet` | Base64 image of the lasso snippet |
| `PageSnippetRectangle` | selection area as JSON; enables creating a new page from a snippet; also on Validation and Document review forms |
| `SelectedFieldName` | field selected in the Fields Panel, or empty; combine with "Lasso Drawn" event and the `UpdateDocumentFieldPosition` SDK method to update the field's mini-viewer |

**Gotchas:** `FolderType` is listed twice in the internal table with two meanings. Imprinter properties let you seed an endorser/imprinter before scanning and read it back after.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_capturecontroldrilldownprop.html

## Capture controls (generated)
Generating a form for a Capture activity (Scan, Validation, Verification, Document review) automatically adds the matching control: `ScanActivityControl`, `DocumentReviewControl`, `ValidationControl`, `VerificationControl`. A Scan create new job form gets the `ScanControl`. See the Capture Composite control topics for properties, drill-down properties and field-based controls.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_capturecontrols.html

## Mobile capture control
Captures an image on a phone to add to an existing document, create a new document in a new folder, or create a new document in an existing folder/subfolder. Resulting documents can feed Document review or Validation activities.
**Where:** toolbox of a phone or tablet form that is NOT touch-enhanced.
Properties tabs: General, Design, Events, Associations.

| Setting | Meaning / default |
|---|---|
| **Name** | unique name |
| **Security token** | secures form information |
| **Session ID** | global variable, form variable or form control |
| **Folder type** | type for a new folder; default folder type if empty |
| **Folder ID** | folder for the new document (global/form variable, form field or static). Mapped to something empty: a new folder and new document are created and both IDs written back. Ignored if Document ID is mapped or static |
| **Document type** | type for a new document; default if empty |
| **Document ID** | document to add the image to; mapped but empty: a new document is created and the ID written back |
| **Accept** / **Reject** / **Done** | button controls auto-added and mapped when the control is dropped on a phone form; Done appears only after Accept and confirms acceptance |
| **Scan/VRS profile** | supplies Paper Size (incl. custom edges), Orientation, Resolution, Color, Deskew, Auto crop, Delete blank page, Tiff compression, Compression quality, Advanced EVRS settings to the phone app via generated JavaScript; no profile = no image processing |
| **Page detection** | enable page detection at runtime |
| **Axis threshold** | 1-100% (default 75%) |
| **Stability threshold** | 0-100 (default 95%) |
| **Stability indicator enabled** | show stability indicator |
| **Levelness threshold enabled** | Declination pitch / Declination roll (0-360, default 0), Threshold pitch / Threshold roll (0-360, default 3 degrees) |
| **Width** / **Height** | frame size |
| **Outer frame color** / **Border thickness** / **Border color** | frame overlay styling |

**Gotchas:** only works on a phone device together with the Mobile SDK; in a normal browser it does not work.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlmobilecapture.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlmobilecaptureprop.html

## Mobile capture barcode control
Reads a bar code from the camera viewfinder, fills the control's bar code value property and raises an event (only when a bar code is found); use the value e.g. in a CompleteActivity call.
**Where:** phone or tablet form, not touch-enhanced. Tabs: General (**Type**, **Name**), Design, Configuration, Events, Associations.

| Setting | Meaning |
|---|---|
| **Barcode type** | **Add** opens a picker; **Add all** for all. Supported: Aztec, Codabar, Code 128, Code 25, Code 39, Code 93, Data Matrix, EAN, PDF 417, QR, UPC |
| **Guiding line enabled** | shows a centring line; enables **Guiding line orientation** = **Landscape** (default) or **Portrait** |

**Gotchas:** one instance per form; requires the Mobile SDK on a phone, does not work in a standard browser.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlmobilecapturebarcode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlmobilecapturebarcodeprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlmobilecapturebarcodeconfig.html

## Generative AI chat control: overview and General properties
Chat panel on a form that sends prompts to a Generative AI provider or searches an AI knowledge base, optionally including case data (data used for analysis without being shown). Desktop forms only.
Prerequisite: configure providers under Integration (Generative AI and/or AI knowledge base). If no Generative AI provider exists, a warning appears when the control is added.
Tabs: General, Design, Configuration, Events, Associations.

| General property | Meaning |
|---|---|
| **Type** | control type |
| **Name** | unique name |
| **Tooltip** | hover text |
| **Security token** | secures form info |
| **Visible** | default selected |
| **Session ID** | global variable, form variable or form control identifying the logged-on user |

Configuration has two modes via **Search type**: **Generative AI** or **AI Knowledge Base** (next two topics).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlgenAIchat.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_controlgenAIchatprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlgenaiconfig.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_searchusinggenai.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_searchusingaikb.html

## Generative AI chat control: search using Generative AI

| Setting | Meaning / default |
|---|---|
| **Header label** | default `Generative AI Chat` |
| **Search type** | **Generative AI** |
| **Provider** | providers from **Integration** > **Generative AI** (OpenAI, AI Agent, Custom LLM, Azure OpenAI; default **Tungsten**), or inline value / form control / form variable / global variable. AI Agent shows extra input and output variable lists (static or form control, form variable, global variable, Copilot Insights) |
| **Model** | depends on provider type (see below) |
| **Source** | **None** (default; prompt text/variables only), **Image**, **Text**, **Inline image** |
| **Persist conversation** | keep context; default clear; raises token use, oldest history dropped when over limit |
| **Use response profile** / **Response profile** | e.g. inline "Summarize the response in 20 words or less." or variable/control |
| **Use seed** / **Seed** | Boolean form variable or control; seed default 0, max 32,767; improves but does not guarantee consistency |
| **Include case data** | **Case identifier** (Case ref or Case ID via variable or inline); items default **Key Case Details**, **History (full)**, **Variables**, **Notes**; not available with Custom LLM |
| **Override default message** | **Welcome message** (static, dynamic or mixed; replaces default "Hello <username>, how can I help you today?") and **Input help text** |
| **Response format** | **HTML** (default) or **None** (plain text); set to None on upgrade; not available for Custom LLM or AI Agent |
| **Use MCP servers** | pick configured MCP servers; all their tools become available; **Override tools** restricts to selected tools without changing server config (design time only); **Search tools** filter |
| **Show tool progress** | shows executing MCP tool name; needs Use MCP servers |
| **Audit conversation** | default clear; audit log records anonymised prompt-response pairs, provider and actual model, each MCP tool executed; runtime shows "This conversation is being audited" |

Model property by provider type: Tungsten = **Model** list set to **Default** (uses **System** > **System settings** > **System** > **Tungsten AI** > **Model**), a specific model, or inline/String variable/server variable; OpenAI Compatible = **Override model** text (empty = integration model); Azure OpenAI = not available (model is in the URL); Custom LLM or AI Agent = not available. Inline provider forces inline model. The model overrides the provider's vision model when an image is sent, else the standard model. Invalid/removed model fails only at runtime, never validated at design/publish. On upgrade/import, Tungsten-provider components get Model = Default.

Source options: **Image** = Document list (Web capture control, form variable or global String variable) + Mime type GIF, JPEG, PNG (mime type not supported for form variables; provider must support images); with AI Agent/Custom LLM, Document Content variable gets base64 content, Document variable gets the document instance ID. **Text** = OCR text in logical reading order (better for semi-structured docs/fixed forms); with AI Agent/Custom LLM the Input Prompt variable gets content appended and Document variable the instance ID; runtime file types TIFF, JPEG, PNG, PDF; uses the standard model. **Inline image** = runtime attachment icon for user upload.

Runtime: responses stream; cancel button; clear-conversation icon top right. In a **Same page** action the control exposes **Prompt** (user's text) and **Conversation** (full history if persisted, else last response; formatted per Response format). MCP tools needing permission show a **Tool Permission Required** prompt (grant or deny).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_searchusinggenai.html

## Generative AI chat control: search using an AI knowledge base
**Gotchas:** Enterprise tier only (lock icon on Standard and Advanced tiers).

| Setting | Meaning / default |
|---|---|
| **Header label** | default `Generative AI Chat` |
| **Search type** | **AI Knowledge Base** |
| **AI Knowledge Base** | configured KB provider (default Tungsten); loads its indexes |
| **Index** | index of that provider |
| **Override max number of matches** / **Max number of matches** | default 5; overrides integration value (takes precedence) |
| **Filter Fields** | Name (system fields Job ID, Case ID, Case Ref, plus fields marked filterable in the integration), Operator (Equals, Not equals, Greater than, Greater than or equal, Less than, Less than or equal, All excluding, Any; last two only for "String collection" index fields), Value (variable/control or inline); data object fields not supported |
| **Filter operator** | And / Or |
| **Content fields** | retrievable fields passed to the LLM; chunk text always included; field must be searchable in the integration to appear |
| **Override query type** / **Query type** | only if "Enable query type override" set in the integration; Simple, Semantic, Vector, Vector simple hybrid, Vector semantic hybrid; control level wins at runtime |
| **Semantic configuration** | default semantic configuration; only for Semantic or Vector semantic hybrid |
| **Vectorized fields** | only vectorized + searchable + retrievable fields; only when override enabled and a vector query type is set |
| **Persist conversation**, **Use response profile**, **Response profile**, **Use seed**, **Seed**, **Include case data**, **Override default message**, **Response format**, **Use MCP servers**, **Show tool progress**, **Audit conversation** | as in the Generative AI mode |
| **Events** | actions for the Document clicked event (read the clicked document ID, e.g. Same page action to show it in a Web capture control) |

Runtime: open via the **Chat with Copilot** icon; references shown as [1]; TotalAgility documents are hyperlinks that fire Document clicked and highlight the cited section (also inside a Web capture control); non-TotalAgility references are plain text and fire no event. No sources added = whole knowledge base searched. User needs search access set in the integration. Retrievable fields go to the LLM, vector fields are used for search.
**Gotchas:** after import/upgrade from an earlier version the retrievable and vector field lists are empty. Audit message reads "Interaction with AI is being audited" here vs "This conversation is being audited" in Generative AI mode.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_searchusingaikb.html

## Capture field controls: common properties
Controls generated from extraction-group fields on Capture forms (Scan, Validation, Verification, Document review): Capture Text field, Capture Check box, Capture Combo box, Capture Table. Date and Number fields render as the Text field. Configure them in the form Design view; they can be moved but not deleted.
Common properties, with availability per form type:

| Property | Meaning | Scan | Document review | Validation | Verification |
|---|---|---|---|---|---|
| **Type** | type of the field | yes | yes | yes | yes |
| **Name** | unique name | yes | yes | yes | yes |
| **Tooltip** | hover text at runtime | yes | yes | yes | yes |
| **Read only** | displays the read-only check box at runtime | yes | no | yes | no |
| **Security token** | makes the form secure | yes | yes | yes | yes |
| **Text** | meaningful text, e.g. "Customer name" | yes | yes | yes | yes |
| **Field name** | runtime display name; read-only for all field types except Choice | yes | yes | yes | yes |

Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_capturecontrolsforadoctype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformdocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformfolder.html

## Capture Text field control
| Property | Meaning / default | Scan | Document review | Validation | Verification |
|---|---|---|---|---|---|
| **Max length** | 0 (default) = unlimited; extra characters truncated; independent of Type/Format | yes | yes | yes | yes |
| **Multiline** | default clear; enables **Height** and **Preserve line breaks** | yes | yes | yes | yes |
| **Height** | only when Multiline is selected | yes | yes | yes | no |
| **Preserve line breaks** | keeps line breaks when lassoing; only when Multiline is selected | yes | yes | yes | no |
| **Auto complete** | default clear | yes | yes | yes | no |
| **Ignore case** | default clear (field is case-sensitive) | yes | yes | yes | yes |
| **Mini-viewer** | default clear; shows the field's image region (see Mini-viewer topic) | yes | yes | yes | yes |

Also used for Date and Number fields.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_capturecontrolsforadoctype.html

## Capture Check box control
| Property | Meaning / default | Scan | Document review | Validation | Verification |
|---|---|---|---|---|---|
| **Checked** | default selected | yes | yes | yes | yes |
| **Mini-viewer** | default clear | no | yes | yes | no |

Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_capturecontrolsforadoctype.html

## Capture Combo box control
| Property | Meaning / default | Scan | Document review | Validation | Verification |
|---|---|---|---|---|---|
| **Behavior** | **Free content** (type any value) or **Restricted content** (pick from list) | yes | yes | yes | yes |
| **Document type auto complete match type** | **Contains match** (default) or **Starts with** | yes | yes | yes | yes |
| **Mini-viewer** | shows the field's image region | no | yes | yes | yes |

Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_capturecontrolsforadoctype.html

## Capture Table control
| Property | Meaning / default | Scan | Document review | Validation | Verification |
|---|---|---|---|---|---|
| **Enabled** | default selected | yes | yes | yes | no |
| **Display name** | | yes | yes | yes | no |
| **Show toolbar** | default selected | yes | yes | yes | no |
| **Autofit columns** | default selected; columns grow/shrink proportionally to table width | yes | yes | yes | no |
| **Persistent OCR highlight** | default clear; toolbar toggle at runtime, runtime state wins | yes | yes | yes | no |
| **Align row zones** | default clear; aligns OCR zone endpoints to leftmost/rightmost rows; runtime toggle wins | yes | no | yes | no |

Column properties by field type: Text = **Width**, **Read-only**, **Visible** (default selected), **Multiline**, **Preserve line breaks**; Boolean = Width, Read-only, Visible, **Behavior**, **Display mode** (**Text** or **Value and text**), **Dynamic data source** (overrides static or lookup values from the extraction group; action types **.NET method**, **Web service**, **DB query**); Choice = Width, Read-only, Visible, Multiline, Preserve line breaks; Date/Number = Width, Read-only, Visible. (Docs put Behavior/Display mode/Dynamic data source under Boolean and Multiline under Choice, which looks swapped.)
**Gotchas:** not shown on Folder and Document verification forms; no mini-viewer. Hidden or read-only table cells can block completing a Validation activity: a newly added row marks every cell invalid, including hidden/read-only ones. Fix by setting those fields to 'Always valid' or by validation rules on the 'Add table row' event that set the valid flag true. With form width mode "Percentage", table and column width can switch between Fixed and Percentage.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_capturecontrolsforadoctype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlcaptureminiviewer.html

## Mini-viewer control
Small image viewer next to a Capture field on a Document form, showing the image region of that field.
**Where:** open the Document form > select the capture field > Properties > **General** tab > **Mini-Viewer** group.

| Property | Default |
|---|---|
| **Show** | shows the mini-viewer next to the field |
| **Width** | 150px |
| **Height** | 40px |
| **Position** | Left, Right, Above, Below |

**Detach Mini-Viewer** link turns it into a separate Mini-viewer control placed under the field, with its own **Name**, **Security token**, Design tab **Width mode** (**Fixed** or **Percentage**), Height and Margins.
**Gotchas:** not available for the Capture Table control. Detach option exists on upgraded forms without changing layout. The Mini-viewer control is also targetable in a **Display rule** action.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_controlcaptureminiviewer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_capturecontrolsforadoctype.html

## Web Capture Service install
Local service needed for web scanning (required for Scan create new job forms).
Steps: opening a scan-enabled form the first time prompts installation > **Run** > optionally **Save As** to keep the msi (for Enterprise central deployment) > refresh the page. The View and change settings icon then appears on the form; a System Tray icon shows the service is running.
**Gotchas:** browser install needs administrative rights. Install once; web scanning then works in all supported browsers.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_buildformscancnj.html

## Ch. 4 Model the user interface: Capture controls and Mini-viewer
Capture controls available: Text field, Check box, Combo box, Table. Open a capture form in design view to configure them.
**Mini-viewer**: shown for a capture field on a Document form to view the portion of the image related to the field; adds an additional control to the selected capture field.
**Gotchas:** the Mini-viewer is not available for a capture Table control.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
