# Capture client: Workspace and viewer (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Keyboard shortcuts and configurable keys (shared)
- Status bar (shared)
- Customizable workspace: undocked Image Viewer and moveable panels (shared)
- Getting help: Tungsten Automation Knowledge Portal (shared)
- Getting help: Knowledge Portal (shared)
- Common capture toolbar commands (shared; Verification copy)
- Panels and tabs, Image Viewer, renditions, sticky notes, thumbnail viewer (shared; Verification copies)
- Keyboard shortcuts and status bar (shared; Verification copies)
- Customizable workspace and configurable keys (shared; Verification copies)
- Web Capture control (form control)

## Keyboard shortcuts and configurable keys (shared)
Notation: X+Y press together; X, Y press and release X, then Y. Pressing and releasing CTRL enters keyboard shortcut mode and pops up help listing all defined shortcuts; CTRL again cancels.
Traditional: SHIFT+TAB / TAB previous / next field or table cell; ENTER validates the field; CTRL+Z, CTRL+Y, CTRL+X, CTRL+C, CTRL+V undo, redo, cut, copy, paste (field editing only).
Keyboard shortcut mode (Scan activity page; differences from the toolbar table are flagged in Gaps):
| Command | Shortcut |
|---|---|
| **Add Sticky Note** | CTRL, SHIFT+N |
| **Hide/Show Current Error Panel** / **Hide/Show Navigator Panel** / **Hide/Show Multi-Document Thumbnail Viewer** / **Hide/Show Image Viewer Panel** | DOWN / LEFT / UP / RIGHT ARROW (these arrows navigate document containers inside the Multi-Document Thumbnail Viewer) |
| **Go to Document Type** / **Go to Fields Panel** / **Go to Image** / **Go to Navigator Panel** / **Go to Thumbnails** | CTRL, 7 / 6 / 8 / 9 / 0 |
| **Next Tab** / **Previous Tab** | CTRL, CTRL+K / CTRL, CTRL+J |
| **Move Document to the Beginning** / **Move Document to the End** / **Move Document to the Up** / **Move Document to the Down** | ALT+SHIFT+HOME / END / UP ARROW / DOWN ARROW |
| **Move Page to the Beginning** / **Move Page to the End** / **Move Page to the Left** / **Move Page to the Right** | ALT+SHIFT+HOME / END / LEFT ARROW / RIGHT ARROW |
| **Next Document** / **Previous Document** | CTRL+SHIFT+PAGE DOWN / CTRL+SHIFT+PAGE UP |
| **Next Page** / **Previous Page** | CTRL+SHIFT+END / CTRL+SHIFT+HOME |
| **Merge Documents** / **Split Document** | CTRL+SHIFT+M / CTRL+D |
| **Rotate View Left** / **Rotate View Right** / **Revert View** / **Rotate View 180°** | SHIFT+LEFT / RIGHT / DOWN / UP ARROW (initial installation only) |
| **Scan All Documents/Import Files** / **Scan One Document** / **View or Change Scan Settings** | CTRL, O / CTRL, S / CTRL, SHIFT+E |
| **Lasso Zoom** / **Lasso Zoom Lock** | CTRL, L / CTRL, Alt+L |
Other entries match the toolbar table (Complete, folders, first/last document and page, Force Valid, Next Invalid Field, Reject, rotate, zoom, fit, Help, Display/Hide Sticky Notes CTRL, E).
Per activity: the Scan create new job shortcut page is identical to the Scan activity page. The Document Review and Validation shortcut pages have no **Add Sticky Note** and no scan or scan-settings keys; Document Review also has no **Force Valid** or **Next Invalid Field** (see the activity-specific topics for what they add). The Scan activity shortcut page lists no **Cancel Activity** key (its toolbar gives CTRL, X).
Sticky note keys: save CTRL, ENTER; close ESC; open ENTER; delete DELETE; toggle all CTRL, E; next / previous note TAB / SHIFT+TAB.
Configurable keys: the shortcuts in help are defaults; a system administrator can redefine shortcut combinations for all capture related commands, system-wide; new combinations may show in the popup help. Single-key sequences (CTRL then L) and multiple-key sequences (CTRL released, then SHIFT+J) exist. Where the administrator redefines keys is not stated in these pages.
**Gotchas:** Do not use keys reserved by Windows (in particular ALT+SPACE and ALT+ESC); avoid SHIFT + numeric keypad combinations, whose values change with Num Lock.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanactivitykeyboardshortcuts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/All_Shared/c_configurablehotkeys.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientkeyboardshortcuts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/All_Shared/c_configurablehotkeys.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_docreviewkeyboardshortcuts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/All_Shared/c_configurablehotkeys.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_valactivitykeyboardshortcuts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/All_Shared/c_configurablehotkeys.html

## Status bar (shared)
Bottom of the window; shows some or all of: upload status, current folder / document / page of n, number of invalid or unverified documents, page or document rejection note, Pages Scanned, Auto Deleted, Pages in Activity. Contents vary by activity.
**Gotchas:** Auto Deleted does not count pages deleted by the TWAIN driver or VRS Elite (for example their blank page deletion).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_statusbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_statusbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_statusbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_statusbar.html

## Customizable workspace: undocked Image Viewer and moveable panels (shared)
- Undock the Image Viewer (for example to a second monitor) with **Undock From Main Window** in its panel header. All functions (highlighting, lassoing, rotation) remain; some toolbar buttons move with it. The undocked state persists across sessions until re-docked; closing the undocked window re-docks it. Main window and viewer stay in sync (lassoing updates the field); focus return to the main window is browser-dependent.
- **Customize Layout** swaps major panels (Navigator Panel, Fields Panel, Image Viewer, Thumbnails); headers are hidden except when a panel is collapsed; **Reset** restores defaults.
- The Multi-Document Thumbnail Viewer can span the bottom or dock under the Navigator Panel, Fields Panel or Image Viewer. It cannot dock to an undocked Image Viewer; undocking the Image Viewer returns an attached thumbnail viewer to its default location.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/All_Shared/c_customizableworkspace.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/All_Shared/c_customizableworkspace.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/All_Shared/c_customizableworkspace.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/All_Shared/c_customizableworkspace.html

## Getting help: Tungsten Automation Knowledge Portal (shared)
Each help set ends with a page pointing to the Knowledge Portal at https://knowledge.tungstenautomation.com/ (optimised for Chrome, Firefox, Edge): search, product documentation and release news, Community (Resources menu), Customer Portal and Partner Portal (eligible customers or partners, via the Support Portal Information page), support commitments and lifecycle policies (Support Details page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/All_Shared/c_gettinghelp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/All_Shared/c_gettinghelp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/All_Shared/c_gettinghelp.html

## Getting help: Knowledge Portal (shared)
Points to the Tungsten Automation Knowledge Portal (https://knowledge.tungstenautomation.com/; optimised for Chrome, Firefox, Edge) for search, documentation, release news, Community, Customer and Partner portals and support policies.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/All_Shared/c_gettinghelp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/All_Shared/c_gettinghelp.html

## Common capture toolbar commands (shared; Verification copy)
Commands on the Verification toolbar (content varies with form design); this page alone does not show which other activities have them (lane capclient-1: the Scan create new job form toolbar has no Cancel Activity or Complete Activity). Notation CTRL, X = press and release CTRL, then X.
Icon = the name the help gives each button icon on the Verification page (plain text, not a UI label).
| Command | Icon (name in the help) | Default shortcut | Notes |
|---|---|---|---|
| **Cancel Activity** / **Complete Activity** | red / assignment_turned_in | CTRL, X / CTRL, C | |
| **First Folder** / **Previous Folder** / **Next Folder** / **Last Folder** | folder_first / folder_previous / folder_next / folder_last | CTRL, J / CTRL, SHIFT+K / CTRL, K / CTRL, SHIFT+J | |
| **First Document** / **Previous Document** / **Next Document** / **Last Document** | folder_first / document_previous / document_next / document_last | CTRL, F / CTRL, SHIFT+P / CTRL, P / CTRL, SHIFT+F | First Document prints the same icon name as First Folder. |
| **Reject Document** / **Reject Page** | reject_document / icon not named in the help | CTRL, R / CTRL, SHIFT+R | See note on shifted icons below. |
| **Next Rejected Document/Page** / **Previous Rejected Document/Page** | next_rejection_document_pages / previous_rejection_document_pages | CTRL, ALT+P / CTRL, ALT+SHIFT+P | |
| **First Page** / **Previous Page** / **Next Page** / **Last Page** | page_first / page_previous / page_next / page_last | CTRL, A / CTRL, SHIFT+B / CTRL, B / CTRL, SHIFT+A | |
| **Add Sticky Note** / **Display Annotations** | reject_page / comment-plus-outline | none / CTRL, E | See note on shifted icons below. |
| **Draw Permanent Redaction** / **Apply Permanent Redactions** | icon not named in the help / save | none | Draw rectangles (drag or double-click the button) on pages of one document; Apply saves them on the server, refreshes viewer and thumbnails, and is irreversible. In scan forms only after all images are uploaded (Create Job or Complete Activity available). |
| **Zoom In** / **Zoom Out** / **Lasso Zoom** (lock CTRL, ALT+L) | zoom_in / zoom_out / lasso_zoom | CTRL, + / CTRL, - / CTRL, L | |
| **Pan Image** | icon not named in the help | SHIFT+Left mouse click | Disables OCR lasso when active. |
| **Best Fit** / **Fit Page to Width** / **Fit Page to Height** | icon not named in the help (all three) | CTRL, 1 / 2 / 3 | |
| **Rotate View Left** / **Rotate View Right** / **Rotate view 180 degrees** / **Revert View** | rotate_left_90 / rotate_right_90 / rotate_180 / icon not named in the help | CTRL, SHIFT+LEFT / RIGHT / UP / DOWN ARROW | Shortcut assigned only on initial installation, not on upgrades. |
| **Show Source Image** / **Show Rendition: <display name>** | photo ~ filter_5 (two icons in one cell) | CTRL, ALT+n (suggestion; unmapped by default) | n = 0 to 5; 0 is the source image ("S in the toolbar icon"). |
| **Download Selected** / **Print Selected** | icon not named in the help / print | CTRL, ALT+S / CTRL, ALT+I | TIFF download, or choose image type when several exist; print document, folder or page. |
| **Get Source File** | pop_out_document | CTRL, SHIFT+O | PDF source downloads with applied permanent redactions. |
| **Customize Layout** / **Help** / **Collapse/Expand the Right Side Panel** | icon not named in the help / help / icon not named in the help | none / CTRL, H / none | Panel headers hidden unless collapsed. |
**Gotchas:** On this page the icon names from Reject Page to Draw Permanent Redaction look shifted one row down compared with the capture toolbar pages of lane capclient-1 (there Reject Page is reject_page, Add Sticky Note comment-plus-outline, Draw Permanent Redaction permanent_redaction_inverted); the page itself does not say which is right.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_toolbar.html

## Panels and tabs, Image Viewer, renditions, sticky notes, thumbnail viewer (shared; Verification copies)
- **Document tab**: document fields, depending on document type and form design; unavailable when a folder is selected; may be hidden. **Folder tab**: folder fields; may be hidden. **Activity tab**: depends on workflow activities associated with the document type.
- Image Viewer: field in context; zoom, lasso zoom, fit modes; SHIFT+drag pans; mouse wheel behaviour follows the system setting **Scroll image viewer with mouse wheel**. View rotation is temporary (OCR hidden while rotated, lost on navigation, all operators may rotate views); permanent rotation is blocked while a view rotation is applied.
- Multiple page renditions: up to five images per page if the form is configured; off by default, enabled by a system administrator in Advanced Studio System settings. Annotations may shift on renditions and show only when dimensions match the source; zone highlighting and lassos work only on the source image; renditions follow source rotation. Annotations added in Web capture control show in the Image viewer with show/hide.
- Sticky notes: visible to every operator who can view the page; edits update time stamp and user name; one note selected at a time. Add with **Add Sticky Note** + click + text + **OK**; delete via right-click **Delete Sticky Note**; edit by double-click; **Display Annotations** hides all and disables operations on them.
- Multi-Document Thumbnail viewer: one row per document (name, page count); collapsible rows; whole panel collapsible only in its default bottom position; supports restructuring and multi-document merge, reject/unreject and delete.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_verificationdocumenttab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_verificationfoldertab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_verificationactivitytab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_imageviewer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/All_Shared/c_multiplepagerenditions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/t_addingstickynotestoadocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/All_Shared/c_multidocumentthumbnail.html

## Keyboard shortcuts and status bar (shared; Verification copies)
Traditional keys: SHIFT+TAB / TAB previous / next field or table cell; ENTER validates; CTRL+Z, CTRL+Y, CTRL+X, CTRL+C, CTRL+V when editing fields. Keyboard shortcut mode is entered by pressing and releasing CTRL (CTRL again cancels): Go to Document Type / Fields / Image / Navigator / Thumbnails are CTRL, 7 / 6 / 8 / 9 / 0; Next Tab / Previous Tab CTRL, CTRL+K / CTRL, CTRL+J; arrow keys hide or show the Current Error (DOWN), Navigator (LEFT), Multi-Document Thumbnail Viewer (UP) and Image Viewer (RIGHT) panels; Lasso Zoom Lock CTRL, Alt+L. Navigation keys on this page: Next Page CTRL+SHIFT+END, Previous Page CTRL+SHIFT+HOME (not the toolbar's CTRL, B / CTRL, SHIFT+B), Next / Previous Document reversed (see Verification topic), folder, first/last, reject, zoom, fit and Help keys as on the toolbar; Rotate View Left / Right / 180° and Revert View are SHIFT+LEFT / RIGHT / UP / DOWN ARROW (assigned on initial installation only). Sticky notes: CTRL, ENTER save; ESC close; ENTER open; DELETE delete; CTRL, E toggle all; TAB / SHIFT+TAB next / previous.
Status bar: upload status, current folder / document / page of n, number of invalid or unverified documents, rejection note, Pages in Activity; contents vary by activity.
**Gotchas:** Avoid keys reserved by Windows (in particular ALT+SPACE and ALT+ESC) and SHIFT + numeric keypad combinations (values change with Num Lock) when customising shortcuts.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_verificationactivitykeyboardshortcuts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/CEBPM_verificationactivity_help/c_statusbar.html

## Customizable workspace and configurable keys (shared; Verification copies)
- Undock the Image Viewer (for example to a second monitor) with **Undock From Main Window** in its panel header; functions are retained, some toolbar buttons move with it, the state persists between sessions, the windows stay synchronised (lassoing updates the field), focus return is browser-dependent, closing the undocked window re-docks it.
- **Customize Layout** swaps Navigator Panel, Fields Panel, Image Viewer and Thumbnails; **Reset** restores defaults. The Multi-Document Thumbnail Viewer can span the bottom or dock under the Navigator Panel, Fields Panel or Image Viewer, but not under an undocked Image Viewer (undocking returns it to its default place).
- Configurable keys: help shows defaults; a system administrator can redefine shortcut combinations for all capture related commands system-wide, and new combinations may show in the popup help that appears when CTRL is pressed and released. Single-key (CTRL then L) and multiple-key (CTRL released, then SHIFT+J) sequences exist. Where the administrator does this is not stated in these pages.
**Gotchas:** Avoid Windows-reserved keys (ALT+SPACE, ALT+ESC) and SHIFT + numeric keypad combinations.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/All_Shared/c_customizableworkspace.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/VerificationActivity/All_Shared/c_configurablehotkeys.html

## Web Capture control (form control)
A form control for scanning and viewing documents inside a form. Uses: create multi-page documents; create a new document in a new folder, or in an existing folder or subfolder; scan and view a document (view by document ID); specify the type of a new document or folder; add pages to an existing document (it cannot replace the document); view all pages; delete incorrectly scanned pages; draw areas to mask or redact; add sticky notes.
**Where:** toolbar buttons appear based on settings applied in TotalAgility Advanced Studio (exact setting names are not on this page).
Document sources: the Capture document repository, plus custom sources: local path on the Web server, Windows file share, HTTP GET URL. With the **Use eDoc rendering** option enabled, all documents from custom sources (images and eDocs such as PDF, DOC, XLS) render as images.
Icon = the name the help gives each button icon (plain text, not a UI label).
| Toolbar button | Icon (name in the help) | Behaviour |
|---|---|---|
| **File Import** | file_import | Import a file at runtime. |
| **Add Page(s) from File** / **Add Page(s) from Scanner** | add_page / add_from_scanner | Add pages from a local file / to existing scanned pages. |
| **Save** | save | Saves annotations; applies redactions and burns them into the image if the user has the permission. Must be selected after scanning or importing pages or after batch edits (moving, deleting pages) to save the document and folder. |
| **Select Scanner** / **Scan** | scan_settings / icon not named in the help | Choose a scanner; scan pages. |
| **Previous Page** / **Next Page** | page_previous / page_next | Page navigation. |
| **Delete Page** | page_delete | Confirms "Are you sure you want to delete page x of y", then deletes; page index updates. |
| **Move Page Up** / **Move Page Down** | move_page_up / move_page_down | Moves the current page; warning at first/last page; index updates. |
| **Zoom In** / **Zoom Out** / **Full Size** / **Best Fit** / **Fit To Width** | zoom_in / zoom_out / icon not named in the help / view_full_image / icon not named in the help | View controls. |
| **Draw Highlight** / **Draw Line** / **Draw Freehand** / **Draw Rectangle** / **Draw Text** | highlighter / draw_line / draw_freehand / draw_rectangle / field_group | Annotations. |
| **Add Sticky Note** | file_import (the same icon name as File Import) | Drag to move, double-click to edit, context menu to delete. |
| **Draw Mask** / **Draw Permanent Redaction** | add_mask / permanent_redaction_inverted | Mask an area; permanently alter the image to remove sensitive information. |
| **Hide Highlight Zone** | red | Hides the highlight zone while annotating documents opened from the Generative AI chat control. |
| **Undock** | icon not named in the help | Opens the viewer in a separate browser window (same inner size as the control); Undock is hidden there; closing it re-docks. |
| **Download** / **Print** / **Help** | icon not named in the help / print / help | TIFF download (or choose image type); print page, document or folder; help. |
- Auto-save: instead of pressing Save, assign the **WebCapture Save** action to a WebCapture control event such as **Document changed** or **Ingestion completed** in Form Designer.
**Gotchas:** No capture on mobile or tablet devices. The docs recommend not using the control to ingest files or high data volumes; use capture forms instead. For documents loaded from a custom source, Add Page(s) from File / Scanner, Save, Delete Page, Move Page Up / Down and all annotation buttons (annotations, sticky note, permanent redaction, mask) are disabled, and the equivalent form actions have no effect.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/WebCaptureControl/TotalAgility_webcapturecontrol_help/c_webcapturecontrol.html
