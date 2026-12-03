# Capture client: Validation verification

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Activity Settings window: auto-complete behaviour (Document Review, Validation, Verification)
- Document Review activity: what differs (activity-specific)
- Validation activity: what differs (activity-specific, part 1)
- InPlace Editor panel and mini-viewer (Validation activity)
- Validating documents (Validation activity)
- Online learning and specific online learning (Validation activity)
- Verification activity: what it is and what differs (activity-specific)
- Activity Settings window (Validation, Verification, Document Review)
- Verifying documents (Verification activity)

## Activity Settings window: auto-complete behaviour (Document Review, Validation, Verification)
The **Settings** toolbar button opens the Activity Settings window. The options apply in Validation, Verification or Document Review activity when the operator performs batch edit operations; once the last batch edit makes folders, documents and activity fields all valid and verified (and, in Document Review, the folder structure valid), the activity can be completed.
| Option | Behaviour |
|---|---|
| **Keep the activity Open (requires me to complete the activity)** | Operator keeps working and completes manually. |
| **Prompt me before automatically completing the activity** | Prompt when the activity reaches a completable state; accept completes, reject continues; prompts again next time it becomes valid. |
| **Automatically complete the activity without prompting me** | No prompt; returns to the work queue or loads the next activity, depending on related configuration options. |
Settings are saved per user. Which "related configuration options" decide queue vs next activity is not stated.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/All_Shared/c_activitysettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/All_Shared/c_activitysettings.html

## Document Review activity: what differs (activity-specific)
Used to make sure documents are properly identified and structured, for example to assign, change or confirm a document type for the selected document. Same web screen, panel persistence and folder-collapse behaviour as the other capture activities.
- Toolbar has no scan, import, Next Invalid Field, Force Valid or Undock buttons. Adds (icon name in the help in brackets, plain text): **Change Document Type** (document_change_class; CTRL, T), **Confirm Change Document Type** (document_confirm_class; CTRL, SHIFT+T), **Previous Problem** (problem_previous; CTRL, SHIFT+Q), **Next Problem** (problem_next; CTRL, Q), **Override Problem** (problem_override; CTRL, W: puts the document into a valid state), **Restore Problem** (problem_restore; CTRL, SHIFT+W: restores the problem state), **Settings** (icon not named in the help; opens Activity Settings; toolbar lists CTRL, SHIFT+T), **Delete document** (document_delete), **Delete page** (page_delete). Icon names of the shared buttons are in the toolbar topic. **Add Sticky Note**: notes added here are displayed in Web capture control.
- Shortcut page adds **About** (CTRL, I), **Cancel Activity** (CTRL, X), **Change Document Type** (CTRL, T), **Confirm Document type** (CTRL, SHIFT+T), Next/Previous Problem, **Override Problem**, **Restore Problem** (CTRL, SHIFT+W); no scan, Force Valid or Next Invalid Field keys. Sticky note keys: CTRL, ENTER saves (same as OK); ESC closes without saving; Backspace does not delete a note.
- Navigator panel shows document type confidence in parentheses after the page count ("Reclassified" after a change); same keyboard navigation, drag-and-drop rules, context menu, image drop and upload-status indicators as described for Scan create new job. Document Type panel selects the type.
- Current Error panel shows errors for the selected document or folder (not field); none when the item is valid.
- Status bar: no Pages Scanned or Auto Deleted counters.
- Multi-Document Thumbnail viewer moves into the Image viewer region in this activity (see thumbnail topic).
- Image Viewer: ALT+click scroll to table row is not supported here.
**Gotchas:** On the toolbar page **Settings** and **Confirm Change Document Type** both list CTRL, SHIFT+T. The Restore Problem shortcut is printed `CTRL. SHIFT+W` on the toolbar page and CTRL, SHIFT+W on the shortcut page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_overviewofdocumentreview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_documentreviewscreen.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_toolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_navigatorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_valactivitytpropertiespanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_currenterrorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_docreviewkeyboardshortcuts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_statusbar.html

## Validation activity: what differs (activity-specific, part 1)
A browser application used from a workflow to validate field contents captured with the Scan Create New Job form or the Scan activity: reject documents, force all fields in a document valid, add sticky notes. A document can be designated for training, which may help separation and recognition of similar documents in future jobs (online learning; the procedure pages are in lane capclient-2).
- Toolbar: no scan, import or **Undock From Main Window** entries (undocking is still described from the Image Viewer panel header in the shared workspace page). Adds **Mark for Specific Training** (icon ol_specific; CTRL, SHIFT+L: marks a document for learning to improve extraction results or confidence of trainable locators), **Settings** (icon not named in the help; CTRL, SHIFT+S: opens Activity Settings), **Complete and Take Next Activity** (icon next_activity; printed `CNTRL, Y`). Icon names of the shared buttons are in the toolbar topic. **Force Valid** here has no note about hidden tabs.
- Table toolbar page: same four row commands as the shared table topic (**Delete Row**, **Add Row**, **Insert Row at Current Position**, **Interpolate Rows**); contents vary with form design.
- Shortcut page adds **About** (CTRL, I), **Cancel Activity** (CTRL, X), **Online Learning** (CTRL, SHIFT+L); lists **Complete Activity Complete and Take Next Activity** on one row as CTRL, C; Hide/Show panel arrows without the thumbnail-container note.
- Navigator panel: same keyboard navigation, drag-and-drop, context menu, image drop and upload-status rules as the Scan create new job form. Document Type panel selects the type.
- Current Error panel: errors for the selected document or folder; in a Validation activity form the **Use alerts for field errors** system setting floats field validation alerts at the bottom of the fields panel.
- Status bar: no Pages Scanned or Auto Deleted counters.
**Gotchas:** Toolbar page prints Lasso Zoom as `CTRL, L  CTRL, B` (CTRL, B is Next Page elsewhere) and Rotate view 180 degrees as `SHIFT+UP ARROW` without CTRL. Online Learning on the shortcut page and Mark for Specific Training on the toolbar share CTRL, SHIFT+L, so they appear to be the same command under two names (not stated).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_overviewofvalidation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_validaitonscreen.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_toolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_tabletoolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_navigatorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_valactivitytpropertiespanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_currenterrorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_valactivitykeyboardshortcuts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_statusbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/All_Shared/c_customizableworkspace.html

## InPlace Editor panel and mini-viewer (Validation activity)
**InPlace Editor**: an optional extension of the error panel showing, for the selected field, its label, a mini-viewer, an editable control of the field's type (textbox, dropdown, checkbox) and the error message; with no field selected it shows only an error message, if any.
**Where:** shown only when enabled in TotalAgility Advanced Studio (the exact setting name is not given on the page). Available only for a Capture Validation activity; covers all editable capture fields including document and folder fields.
- Enabled: panel title "InPlace Editor"; controls follow the selected editable field; once the operator clicks into it, typing and pressing ENTER keeps focus in the textbox, which always shows the next invalid field's content.
- Not enabled: panel title is "Current Error" with errors for the selected document or folder.
- When enabled, the **Use alerts for field errors** system setting is ignored; errors appear in the InPlace Editor panel.
**Mini-viewer**: as the operator tabs between fields, the mini-viewer of the highlighted field shows a zoomed view of that part of the image; size and zoom adjust automatically. Each field has its own mini-viewer; its position relative to the field is set by the person designing the document form. Show/hide applies to all fields. Not usable with folder fields.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_inplaceditorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_miniviewer.html

## Validating documents (Validation activity)
Validate extraction results so all information is valid; documents can also be marked for online learning. Administrators set up extraction fields and configure the validation layout in the Document tab; fields with warning icons contain errors and must be addressed.
Reasons a field is invalid:
| Reason | Operator action |
|---|---|
| Poor OCR results | Type the correct value. |
| Unconfident or incorrect result: the administrator may set a minimum confidence all fields must meet, or criteria such as data type or numeric range | Validate the result. |
| Value not found: the administrator may require certain fields to be extracted for the document class to be valid | Type the valid value. |
| Incorrect classification: extraction depends on the assigned class | Assign the correct class, then type valid values. |
Steps: navigate to a field; if correct press Enter, otherwise type the correct value and press Enter (check the Image Viewer). The warning icon clears and the cursor moves to the next unverified field.
- By default a document containing invalid fields cannot be completed; the administrator can override this so such documents can be marked complete (where is not stated).
- Cancelling validation saves the invalid fields and any changes.
- Confirmation fields can be configured editable or non-editable; an invalid read-only field can be forced valid or the document rejected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/t_validatingdocuments.html

## Online learning and specific online learning (Validation activity)
Online learning improves extraction: after correcting a poorly extracted document, the operator marks it for online learning so later documents avoid similar errors.
- It improves the ability of trainable locators to use a dynamic knowledge base during production; trained content is added to that dynamic knowledge base, which is stored in the data repository. After the solution integrator reviews the training data, it is published to a static knowledge base, a binary file stored with the other project files.
- When a document is selected, a training algorithm searches the document's meta-data for information meaningful to the trainable locators.
- Mark a document when it is not classified correctly, or when it is not already marked for specific online learning, extraction is poor, and it is a typical example of its class.
- Automatic marking: if a document group has both online learning and automatic online learning enabled, fields with the **Monitor for Automatic Online Learning** property can mark the document automatically. This happens when the operator picks a recognition result for a monitored field different from the one extraction chose. Typing new text means recognition failed completely, so it is not enabled for that field. If the Online Learning button is visible, the operator can cancel or unmark the document after a monitored field enabled it.
Specific online learning steps: select **Mark for Online Learning**, then finish validating and save the document.
**Gotchas:** The button name differs across pages: Mark for Online Learning (this procedure), Mark for Specific Training (Validation toolbar, CTRL, SHIFT+L, lane capclient-1) and Online Learning (shortcut page, CTRL, SHIFT+L, lane capclient-1).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_onlinelearning.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/t_markingadocumentforspecificonlinelearning.html

## Verification activity: what it is and what differs (activity-specific)
A browser application used from a workflow to verify field contents captured with the Scan Create New Job form or the Scan activity; the operator can reject documents or pages and add sticky notes. Same web screen, panel persistence and folder-collapse behaviour (**Expand folders by default** option) as other capture activities.
Toolbar differences from the other activities (Icon = the name the help gives the button icon, plain text):
| Command | Icon (name in the help) | Default shortcut | Notes |
|---|---|---|---|
| **Set Field to Not Verified** | icon not named in the help | CTRL, SHIFT+V | Flags the current verified field as not verified. |
| **Next Not Verified Field** | next_invalid_field | CTRL, SHIFT+N | May be disabled if the form hides the Document and Folder tabs. |
| **Settings** | icon not named in the help | CTRL, SHIFT+S | Opens Activity Settings. |
| **Complete and Take Next activity** | next_activity | printed `CNTRL, Y` | Completes and takes the next activity. |
- No scan, import, permanent rotate, merge, split, delete, swap, Lasso Snipping Tool, Force Valid or Next Invalid Field entries on the toolbar. Image rotation is not supported in a Verification activity (Image Viewer page); view rotation buttons remain.
- Shortcut page adds **About** (CTRL, I), **Cancel Activity** (CTRL, X), **Next Not Verified Field**, **Set Field to Not Verified**; lists **Complete Activity Complete and Take Next Activity** on one CTRL, C row; no merge, split, move or permanent-rotate keys.
- Navigator panel: keyboard navigation as in other activities (TAB, SHIFT+TAB, UP/DOWN move focus; Space or left/right expand a folder; ENTER selects; left/right page through a focused document). The Verification copy has no drag-and-drop, context menu or upload-status sections.
- Current Error panel: errors for the selected field; none for a verified field; **Use alerts for field errors** applies.
- ALT+click scroll from OCR highlight to table row is not supported in Verification.
**Gotchas:** The Verification shortcut page lists Next Document as CTRL+SHIFT+PAGE UP and Previous Document as CTRL+SHIFT+PAGE DOWN, the reverse of every other activity's shortcut page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_overviewofverification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_verificationcreen.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_toolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_navigatorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_currenterrorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_verificationactivitykeyboardshortcuts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_imageviewer.html

## Activity Settings window (Validation, Verification, Document Review)
The **Settings** button opens it. Applies when performing batch edit operations; once folders, documents and activity fields are all valid and verified (plus a valid folder structure in Document Review), the activity can be completed.
| Option | Behaviour |
|---|---|
| **Keep the activity Open (requires me to complete the activity)** | Complete manually. |
| **Prompt me before automatically completing the activity** | Prompt when completable; reject to keep working; prompts again when next valid. |
| **Automatically complete the activity without prompting me** | Returns to the work queue or loads the next activity, depending on related configuration options. |
Saved per user.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/All_Shared/c_activitysettings.html

## Verifying documents (Verification activity)
Verify data processed by earlier activities so critical data is accurate. Administrators configure which fields need verification; fields with warning icons have verification errors.
- Some fields are pre-populated but not editable; if wrong, the only option is to reject the document. Confirmation fields can be configured editable or non-editable.
- A document with unverified fields cannot be completed: confirm a field (ENTER accepts the data) or type the correct data. Depending on configuration the field may be blank or pre-filled; if blank, the typed value is compared with the recognised data and a mismatch prompts re-entry.
- The activity can be completed when all folder fields in all folders are verified and all document fields are verified in every document that is not rejected (unverified fields in rejected documents do not block completion).
- Cancelling saves unverified fields and changes; once all fields are verified, changes are saved automatically.
Steps: navigate to a field; press ENTER if correct, otherwise type the correct value and press ENTER (check the Image Viewer). The warning icon clears and the cursor moves to the next unverified field.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/t_verifyingdocuments.html
