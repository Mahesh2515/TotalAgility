# Documentation contradictions and gaps: advanced studio forms

Tungsten TotalAgility 2026.4. The "Gaps and oddities" notes of the audit lanes, word for word: places where the official pages disagree, are silent or look odd.

## Advanced Studio: User interface part 1/4

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- Table column Calendar procedure says to set Data type to Boolean for a date column (t_tablecolcalendar.md); likely a doc error.
- Textbox and Multi-line text predefined regexes for UK Date Time and US Date Time are truncated in the source; UK Postcode ends with a stray `')`.
- Dropdown **Contains match** example lists "maxObjVal" in results, which is not in the input list ("maxobj").
- Checkbox **Checked** documented as default Selected; unusual, verify.
- Modeling bar page says saving or releasing creates the major version, contradicting saved = minor.
- Upload size page names `MaxAIImageFileSizeKb` (default 20MB) while File upload page says max supported 2GB; unclear whether the key governs File upload.
- Set error properties page: guidance on Causes validation is self-contradictory ("can only execute if there are no valid fields").
- Process viewer: "A View ID need not be specified when set to job" conflicts with the overview that a Job ID must be supplied.
- Capture Composite: **Prevent creating an empty job** is listed twice with different wording (the second row is marked no on all four form types); **Show document confidence** and **Process display text** are also marked no on all four; **Rejection reasons** is marked yes on Document review although its text names only Scan, Validation and Verification.
- Workload Search page repeats the Allow query selection block twice.
- Cloud equivalents for on-premise file paths (Images folder, style sheets, Web.config) are Not stated in the docs.
- Events per control are mostly not enumerated; only Tab loaded, Clicked (Chart, Tile), Refresh, RowSelected, DocumentChanged, IngestionCompleted, Page index changed are named.
- Input types and Headings are kept as grouped topics because each is a preset of the Textbox or Label control, not a separate control.
- No text addressed to an AI was found in these pages.

## Advanced Studio: User interface part 2/4

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- c_capturecontrolsforadoctype.md: Behavior, Display mode and Dynamic data source are listed under the Boolean column type and Multiline under Choice; this looks swapped. Combo box "Behavior" text refers to "the Table".
- t_controlcompositeconfig.md: **Next invalid field** described as going to the "next invalid page". Lasso zoom row lists two shortcuts with no separator.
- c_capturecontroldrilldownprop.md: `FolderType` appears twice in the internal-use list with different descriptions.
- t_formgenAInew.md names `gpt-4-vision-preview` as the only supported image model; this looks stale against the provider/model settings elsewhere. Which AI provider the form-generation Copilot uses is not stated in the docs.
- c_addtlinfocnjform.md lists ErrorMessage twice; form variable spelled `ClassifcationGroupId` (sic).
- Mobile capture barcode: the bar code value property name and the event name are not stated in the docs. Mobile capture control Events tab contents are not stated.
- Audit banner wording differs between pages ("This conversation is being audited" vs "Interaction with AI is being audited").
- Generative AI chat control Source "Image" row contains a stray "- control" bullet.
- No text addressing an AI agent was found in these pages.
- t_formpropevents.md lists form events Loaded, Before render and After render but does not say when Before render and After render fire relative to Loaded.
- c_addtlinfocnjform.md: the Supported / Not supported table was flattened in conversion; every column assignment in the Device create new job table is inferred from layout, and the split of the text box / dropdown property list cannot be recovered.
- Several UI icons (edit, add, reorder) are rendered as missing glyphs in the source, so their names are not stated.

## Advanced Studio: User interface part 3/4

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- Capture Client action: overview table says scan forms only, the action page says Capture forms only.
- Insert-multiple-records matrix lists "no Perform multiple inserts + several rows" twice with different outcomes (last selected row vs one row).
- Enumerations page titles the property DynamicFieldType; the action pages use DynamicFilterField.
- Form version "Revert" steps talk about process and process map; likely copied text.
- Scan complete event (Capture Client) has no firing condition or action stated.
- Mobile capture event list mixes event names with "ShowRejectAndAcceptButtons" and "ShowDoneButton" without explanation.
- Embedded page on phone/tablet: "None" events but "All" actions.
- Multilingual list says "Set language" (action is Set language from Job) and calls actions "controls".
- DB query pages do not describe writing free-form SQL; only table/view/stored-procedure pickers. Not stated in the docs whether raw SQL is possible from a form.
- Custom service action: how custom services are defined is not covered in these pages.
- Same page action page contradicts itself on tables: one note says the Table control and its columns cannot be mapped (only column properties), a later note says columns and column properties can be mapped.
- No prompt-injection text found.

## Advanced Studio: User interface part 4/4

Source set: 2026.4/AdvancedStudio help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/)

- c_theme.md describes the precedence order only loosely ("control-specific styles, font/background overrides, and style sheet used in a theme"); whether the first item wins is implied, not stated outright.
- t_themenew.md Desktop/Touch style lists (Aria, Neptune, Triton...) differ from the site Theme list in t_sitenew.md (Mobile - Irn Blu, etc.): the first are base styles, the second are theme items, but the docs do not say so.
- The Apply a form variant action is referenced but not in this lane; which condition selects a variant at runtime is not stated here.
- Custom pages: how a custom page is opened from a form or navigation, and what JavaScript objects it can use, are not stated in these pages.
- t_custompagenew.md asks for "a Description for the images" (copy-paste slip).
- t_imagemanage.md "Preview an image" section is labelled "More info" instead of "Procedure".
- No text addressing an AI agent was found.
