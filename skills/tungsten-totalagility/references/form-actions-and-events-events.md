# Form actions and events: Events

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Form events and actions: overview
- Web capture control events
- Form events: overview
- Form events: Loaded, Before render, After render
- Control events: basic controls (desktop)
- Event: Text changed
- Event: Clicked / Tap
- Event: Row selected / Row deselected
- Event: Selection changed
- Event: Check changed, Radio button selection changed, Date changed, Tab loaded
- Control events: advanced controls
- Event: Upload complete
- Event: Generative AI chat events (Response returned, Reset chat, Prompt entered)
- Event: Refresh (Job list, Work queue, Workload)
- Event: Completed (TCM), On change (Resource tree), Barcode captured
- Event: Image captured, Image processed, Image uploaded (Mobile capture)
- Events and actions on Phone and Tablet forms
- Event: List control touch events
- Auto-generated actions in Capture forms
- Capture Client control events: overview
- Capture event: Lasso drawn
- Capture events: activity completion (Capture cancel activity, Capture complete activity, Capture complete and take next activity)
- Capture events: page and document structure (Delete pages, Move page, Rotate page, Split document, After split document, Merge document, Merge documents, Move document, Delete document, Delete documents, Swap front and back sides)
- Capture events: rejection (Reject documents, Unreject documents, Reject pages, Unreject pages)
- Capture events: folders (Create folder, Delete folder, Move folder, Select folder, Restore folder problem)
- Capture events: navigation and state (Select document, Leave document, Save field changes, Change document type)
- Capture events: Document review (Confirm document type, Override document problem)
- Capture events: Scan (Scan complete, Process tab form load, Create new job, Upload complete)
- Capture field events
- Ch. 4 Model the user interface: Form events (form, basic and advanced controls)
- Ch. 4 Model the user interface: Events and actions supported by the Capture Client controls
- Ch. 4 Model the user interface: Events and actions supported by the tablet and phone forms

## Form events and actions: overview
A form and each control have a fixed list of events; you attach (consume) actions to an event so the form reacts to the user (for example load states for a selected country, save an order on Submit).
- Several actions can run on one event (form load, button click, table row selection); they run in sequence.
- If an action fails, a message appears and no further actions on that event run (for example a failed login does not redirect to the Work queue page).
- Keep any one event to at most 10-20 actions to limit maintenance cost.
- Action names cannot be changed after creation, so pick clear display names.
- **SaveChanges** action: generated automatically for Capture forms; persists field changes so later actions can use them. You cannot create it; you can only assign it to Capture events.
- The actions list can be sorted by **Name** or **Type** and filtered by type; the **Type** filter lists only types present on the form. Default filter: **All** for standard forms, **Non-capture** for Capture forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventandaction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formactions.html

## Web capture control events
| Event | Fires when |
|---|---|
| **Document save complete** | scanned/uploaded document saved |
| **Ingestion started** | scan/upload starts; disables the File upload control (folder locked) |
| **Ingestion completed** | pages ingested; saves changes and re-enables File upload |
| **Document changed** | structure changed, page deleted or moved |
| **Page index changed** | selected page index changes |
| **Control undocked** / **Control docked** | viewer detached / re-attached |
All actions are supported on these events.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionwebcapture.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsadvanced.html

## Form events: overview
Events exist for the form and controls; each event lists which actions it accepts. Detailed tables: form and basic controls, advanced controls, Capture auto-generated actions, phone/tablet, Capture Client controls. If a form fails to load, the error names the reason, such as the event that failed on load.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formevents.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html

## Form events: Loaded, Before render, After render
Form-level events (desktop, Phone and Tablet forms); accept all actions.
- Fire in the order Loaded, Before render, After render.
- With form caching on, AfterRender and BeforeRender are not executed when the form loads from cache; with caching off they run every load.
- Capture activity forms: the ThinClient control needs onLoad actions to complete before it can fully render, so Before/After render may fire before the form is in the needed state. See "Form loading events" in the Best Practices Guide.
- JavaScript actions cannot access form elements from the form Onload event.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionjavascript.html

## Control events: basic controls (desktop)
| Control | Event | Actions |
|---|---|---|
| Column, Row, Cell, Hyperlink, Image, Horizontal rule | none | none |
| Label | Selection changed | none |
| Text box | Text changed | all |
| Button | Clicked | all |
| Table | Row selected, Row deselected | all |
| Drop-down list | Selection changed | all |
| Check box | Check changed | all |
| Radio button list | Radio button selection changed | all |
| Calendar | Date changed | all |
| Tab | Tab loaded | all |
| Chart | Clicked | all |
| List | Touch list select row | all |
| Tile | Clicked | all |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html

## Event: Text changed
Raised by Text box (desktop, phone, tablet) when its text changes; all actions allowed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html

## Event: Clicked / Tap
Button, Chart and Tile raise Clicked on desktop; on Phone/Tablet forms Button and Chart raise Tap. All actions allowed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html

## Event: Row selected / Row deselected
Table rows (desktop, phone, tablet); Job list has Row selected too. A DB query on a table's **Selected row** event with Perform multiple inserts inserts multiple rows.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsadvanced.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_dbqueryinsertmultiplerec.html

## Event: Selection changed
Drop-down list (all actions) and Label (no actions). Not supported on a touch form's dropdown when the form is redirected to the same window or current view.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/t_actionredirect.html

## Event: Check changed, Radio button selection changed, Date changed, Tab loaded
Check box, Radio button list, Calendar and Tab events respectively; all actions allowed on desktop, phone and tablet.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html

## Control events: advanced controls
| Control | Events | Actions |
|---|---|---|
| Activity action button, Case health, Checklist, Create new associated job, Custom action button, Document set, Embedded page, Job action button, Language selector, Process viewer, Summary, Toolbar | none | none |
| File upload | Upload complete | all |
| Generative AI chat | Response returned; Reset chat; Prompt entered | all |
| Job list | Row selected, Refresh | all |
| TCM | Completed | all |
| Mobile capture | Image captured, Image processed, Image uploaded | all (plus ShowRejectAndAcceptButtons / ShowDoneButton) |
| Mobile capture barcode | Barcode captured | all |
| Resource tree | On change | all |
| Thumbnail viewer | none | Display rule |
| Web capture | seven events (see Web capture control events) | all |
| Work queue, Workload | Refresh | all |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsadvanced.html

## Event: Upload complete
File upload control, desktop/phone/tablet; all actions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsadvanced.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html

## Event: Generative AI chat events (Response returned, Reset chat, Prompt entered)
Response returned fires when a response comes back; Reset chat when the Reset chat button is selected (example: Delete row action); Prompt entered when the user enters a prompt.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsadvanced.html

## Event: Refresh (Job list, Work queue, Workload)
Raised by the query list controls on refresh; all actions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsadvanced.html

## Event: Completed (TCM), On change (Resource tree), Barcode captured
TCM control Completed; Resource tree On change; Mobile capture barcode / Mobile bar code capture Barcode captured. All actions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsadvanced.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html

## Event: Image captured, Image processed, Image uploaded (Mobile capture)
Mobile capture control events; all actions. The desktop table also lists ShowRejectAndAcceptButtons and ShowDoneButton next to these events (meaning not explained).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsadvanced.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html

## Events and actions on Phone and Tablet forms
| Control | Events |
|---|---|
| Phone/Tablet form | Loaded, Before render, After render |
| TextBox | Text changed |
| Button, Chart | Tap |
| Table | Row selected, Row deselected |
| Drop-down list | Selection changed |
| Check box | Check changed |
| Tab | Tab loaded |
| Calendar | Date changed |
| Radio button | Radio button selection changed |
| List | Touch list select row, Menu button1 click, Menu button2 click, Swipe button1 click, Swipe button2 click, Item touch start, Item touch move, Item touch end |
| Embedded page | none (but "All" actions listed) |
| File upload | Upload complete |
| Mobile capture | Image captured, Image processed, Image uploaded |
| Mobile bar code capture | Barcode captured |
Label, Image, Hyperlink, Horizontal rule, Cells: no events. All listed events accept all actions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html

## Event: List control touch events
Phone/Tablet List control: Touch list select row (also on desktop List), Menu button1 click, Menu button2 click, Swipe button1 click, Swipe button2 click, Item touch start, Item touch move, Item touch end. All actions.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventstabandphone.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventsbasic.html

## Auto-generated actions in Capture forms
Generated Capture forms (Document, Folder, Scan create new job, Scan - new activity, Validation, Verification, Document review, Device create new job) come with predefined events and actions (for example a validation form's loaded event with take pending activity and load batch actions; validation control events Add page, Delete page, Move page). You can add more actions such as Redirect or .NET method.
- Regenerating a form resets its state (removed fields come back).
- Upgrade or import of older Capture forms adds the new actions and keeps the form state.
- Some built-in actions may move focus to another batch item (depending on validity and settings like Navigate to next error), so a following Same page action may read the newly selected document.
| May move focus | Actions |
|---|---|
| Yes | `ConfirmFieldAction`, `FieldForcedValidAction`, `VerifyField`, `DeletePagesAction`, `MovePagesAction`, `RotatePagesAction`, `ChangeDocumentTypeAction`, `ConfirmDocumentTypeAction`, `OverrideDocumentProblemAction`, `OverrideFolderProblemAction`, `DeleteDocumentAction`, `DeleteDocumentsAction`, `MergeDocumentAction`, `MergeDocumentsAction`, `SplitDocumentAction`, `DeleteFolderAction` |
| No | `CaptureTableInsertRowAction`, `CaptureTableDeleteRowAction`, `CaptureTableInterpolateAction`, `CaptureTableInsertPopulatedRowAction`, `CaptureTableAddPopulatedRowAction`, `RestoreDocumentProblemAction`, `RestoreFolderProblemAction`, `RejectDocumentsAction`, `UnrejectDocumentsAction`, `MoveDocumentAction`, `CreateFolderAction`, `MoveFolderAction`, `SwapFrontAndBackAction`, `RejectPagesAction`, `UnrejectPagesAction` |
Field actions apply to Document and Folder forms; table actions to Document forms.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscapture.html

## Capture Client control events: overview
Capture controls in Capture activities expose events matching toolbar buttons, context menus and hotkeys; most are pre-populated with actions that do the operation and can be customised in Advanced Studio. Access depends on the user's Capture permissions. "Except Verification" = all Capture controls except the Verification control.
| Event | Controls | Fired | Default effect |
|---|---|---|---|
| Delete pages | except Verification | delete page via toolbar/menu/hotkey | deletes pages |
| Move page | except Verification | drag-and-drop or hotkey | moves pages |
| Rotate page | except Verification | rotate action | rotates pages |
| Change document type | except Verification | type changed + ENTER | none |
| Select document / Select folder | all | selection changes | none |
| Delete document / Delete documents | except Verification | delete one / several | deletes |
| Reject documents / Unreject documents | all | reject/unreject | (un)rejects |
| Merge document | except Verification | **Merge to Previous document** | merges with previous |
| Merge documents | except Verification | **Merge selected documents** | merges |
| Scan complete | Scan control | not stated | not stated |
| Split document | except Verification | page context **Split document** | splits at page |
| After split document | except Verification | after split | none |
| Move document | except Verification | drag-and-drop/hotkey | moves |
| Create folder / Delete folder / Move folder | except Verification | folder menu / drag-and-drop | creates child / deletes / moves |
| Save field changes | except Verification | fields changed and user navigates away | saves |
| Capture cancel activity | all | **Cancel activity** | saves, cancels |
| Capture complete activity | all | **Complete activity** | saves, completes |
| Capture complete and take next activity | all | **Complete and Take next activity** | saves, completes, takes next |
| Swap front and back sides | except Verification | duplex page | swaps sides |
| Process tab form load | Scan | process with initialization variables selected | gets initialization variables |
| Reject pages / Unreject pages | all | reject/unreject | (un)rejects pages |
| Create new job | Scan control on Scan Create new job form | **Create new job** | creates job |
| Confirm document type | Document review | **Confirm document type** | confirms type |
| Override document problem | Document review | **Override problem** | makes document valid |
| Restore folder problem | Document review | **Restore problem** | restores |
| Upload complete | Scan activity and Scan Client | all uploads and mappings done | unlocks Create new job / Complete activity buttons |
| Lasso drawn | all | Lasso Snipping tool selection | snippet as base64 to form property `PageSnippet`; page identity and rectangle to `PageSnippetRectangle` |
| Leave document | all | navigating away from document | none |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Capture event: Lasso drawn
Use it to grab an image snippet the user lassoes: the snippet is saved as base64 in the `PageSnippet` form property and its page identity/rectangle in `PageSnippetRectangle`; available on all Capture controls.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Capture events: activity completion (Capture cancel activity, Capture complete activity, Capture complete and take next activity)
All three save pending changes first, then cancel, complete, or complete and take the next work queue activity. All Capture controls.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Capture events: page and document structure (Delete pages, Move page, Rotate page, Split document, After split document, Merge document, Merge documents, Move document, Delete document, Delete documents, Swap front and back sides)
Fired by toolbar, context menu, hotkey or drag-and-drop on all Capture controls except Verification; pre-populated with the built-in actions that perform the operation (After split document has none). Built-in actions such as `SplitDocumentAction`, `MergeDocumentAction`, `DeletePagesAction` may move focus.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscapture.html

## Capture events: rejection (Reject documents, Unreject documents, Reject pages, Unreject pages)
All Capture controls; reject or un-reject selected documents or pages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Capture events: folders (Create folder, Delete folder, Move folder, Select folder, Restore folder problem)
Folder context menu or drag-and-drop (Create/Delete/Move, except Verification); Select folder on any selection change; Restore folder problem in Document review.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Capture events: navigation and state (Select document, Leave document, Save field changes, Change document type)
Select document / Leave document fire on selection change / navigating away (no default action), useful hooks for custom actions. Save field changes saves modified fields when the user moves to another document or folder. Change document type fires after a type change + ENTER.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Capture events: Document review (Confirm document type, Override document problem)
Document review control only; confirm the selected document's type, or override its problem so it becomes valid.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Capture events: Scan (Scan complete, Process tab form load, Create new job, Upload complete)
Scan control events. Process tab form load gets initialization variables when a process with them is selected. Create new job is on the Scan Create new job form. Upload complete (Scan activity and Scan Client) unlocks the Create new job and Complete activity buttons when uploads and mappings finish. Scan complete: firing and action not stated.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Capture field events
| Field type | Event | Fired | Action |
|---|---|---|---|
| Choice | Selection changed | value changed and focus leaves | none |
| Choice, Text | Field confirmed | **Confirm Field** (ENTER) | confirms field |
| Boolean | On field confirmed | **Confirm Field** (ENTER) | confirms field |
| Choice, Text, Boolean | Field forced valid | **Force Field Valid** (CTRL+ENTER; toolbar for Boolean) | forces valid |
| Choice | Combo box drop-down | choice list expanded | none |
| Text | Text changed | value changed and focus leaves | none |
| Boolean | Check changed | value changed and focus leaves | none |
| Table | Table cell confirmed / Table cell forced valid / Table forced valid | ENTER / CTRL+ENTER | confirm or force valid |
| Table | Table row added | **Add Row** | new last row |
| Table | Table row inserted | **Insert Row** | row before selected cell/row, else at end |
| Table | Table row deleted | **Delete Row** | deletes selected rows |
| Table | Interpolate table | interpolate action | uses selected row as template to find rows |
| Table | Table cell combo box drop down | choice column list expanded | none |
| Table | Table populated row inserted | Add Row | inserts populated row |
| Table | Table populated rows inserted | Add Row | runs a .NET action to insert multiple rows |
| Table | Row selected / Row deselected | row or cell (de)selected | none |
**Gotchas:** Fuzzy search fires Field confirmed for only one mapped field (see Fuzzy search action).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/UserInterface/c_formeventscaptureclient.html

## Ch. 4 Model the user interface: Form events (form, basic and advanced controls)
Form and basic controls (desktop):

| Control | Events | Actions |
|---|---|---|
| Form | Loaded, Before render, After render | All |
| Column, Row, Cell, Hyperlink, Image, Horizontal rule | None | None |
| Label | Selection changed | None |
| Text box | Text changed | All |
| Button | Clicked | All |
| Table | Row selected, Row deselected | All |
| Drop-down list | Selection changed | All |
| Check box | Check changed | All |
| Radio button list | Radio button selection changed | All |
| Calendar | Date changed | All |
| Tab | Tab loaded | All |
| Chart / Tile | Clicked | All |
| List | Touch list select row | All |

The guide says to make sure these form events are fired in the order Loaded, Before render, After render. When form caching is on (form loaded from cache) the AfterRender and BeforeRender events are not executed; with caching off they run on every load. Capture activity forms render differently: the ThinClient control needs the onLoad actions complete before it renders fully, so the form may not be in the required state even after Before/After render fired (the guide points to "Form loading events" in the Best Practices Guide).

Advanced controls:

| Control | Events | Actions |
|---|---|---|
| Activity action button, Case health, Checklist, Create new associated job, Custom action button, Document set, Embedded page, Job action button, Language selector, Process viewer, Summary, Toolbar | None | None |
| File upload | Upload complete | All |
| Generative AI chat | Response returned, Reset chat, Prompt entered | All |
| Job list | Row selected, Refresh | All |
| TCM | Completed | All |
| Mobile capture | Image captured, Image processed, Image uploaded | ShowRejectAndAcceptButtons, ShowDoneButton, All |
| Mobile capture barcode | Barcode captured | All |
| Resource tree | On change | All |
| Thumbnail viewer | None | Display rule |
| Web capture | Document save complete, Ingestion started, Ingestion completed, Document changed, Page index changed, Control undocked, Control docked | All |
| Work queue / Workload | Refresh | All |

When a form fails to load, an error names the reason, such as the event that failed to trigger on load.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 4 Model the user interface: Events and actions supported by the Capture Client controls
Capture controls in Capture activities expose events matching toolbar buttons, context menus and hotkeys (for example OnDeletePages). Most are pre-populated with the actions that do the operation; access depends on assigned Capture permissions; customise them in Advanced Studio.

| Event | Controls | Default action |
|---|---|---|
| Delete pages, Move page, Rotate page | All except Verification | Delete / move / rotate selected pages |
| Change document type | All except Verification | None |
| Select document, Select folder, Leave document | All | None |
| Delete document(s), Merge document (to previous), Merge documents, Split document, Move document, Create folder, Delete folder, Move folder, Swap front and back sides | All except Verification | The named operation |
| After split document | All except Verification | None |
| Reject / Unreject documents, Reject / Unreject pages | All | The named operation |
| Scan complete | Scan control | (no action stated) |
| Save field changes | All except Verification | Saves changed fields when navigating to another document or folder |
| Capture cancel activity / Capture complete activity / Capture complete and take next activity | All | Save changes then cancel / complete / complete and take next from the work queue |
| Process tab form load | Scan | Gets initialization variables |
| Create new job | Scan control in a Scan Create new job form | Creates a new job |
| Confirm document type, Override document problem, Restore folder problem | Document review control | Confirm type / make document valid / restore folder problem |
| Upload complete | Scan activity and Scan Client | Unlocks Create a new job and Complete activity buttons once all uploads and mappings complete |
| Lasso drawn | All | Saves the snippet as base64 to the `PageSnippet` form property and its page identity and rectangle to `PageSnippetRectangle` |

Capture field events:

| Field type | Events (default action) |
|---|---|
| Choice Field | Selection changed (none), Field confirmed (ENTER; confirms), Field forced valid (CTRL+ENTER; forces valid), Combo box drop-down (none) |
| Text Field | Text changed (none), Field confirmed (ENTER), Field forced valid (CTRL+ENTER) |
| Boolean | Check changed (none), On field confirmed, Field forced valid |
| Table | Table cell confirmed, Table cell forced valid, Table forced valid, Table row added (adds last row), Table row inserted (before selected cell/row, else at end), Table row deleted, Interpolate table (uses selected row as template to find more rows), Table cell combo box drop down, Table populated row inserted, Table populated rows inserted (runs a .NET action to insert several rows), Row selected, Row deselected |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 4 Model the user interface: Events and actions supported by the tablet and phone forms
Basic controls: Phone form and Tablet form (Loaded, Before render, After render); TextBox (Text changed); Button (Tap); Table (Row selected, Row deselected); Drop-down list (Selection changed); Check box (Check changed); Tab (Tab loaded); Chart (Tap); Calendar (Date changed); Radio button (Radio button selection changed); List (Touch list select row, Menu button1 click, Menu button2 click, Swipe button1 click, Swipe button2 click, Item touch start, Item touch move, Item touch end). All with All actions. Label, Image, Hyperlink, Horizontal rule, Cells: none.
Advanced controls: Embedded page (no events, actions All), File upload (Upload complete), Mobile capture (Image captured, Image processed, Image uploaded), Mobile bar code capture (Barcode captured).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
