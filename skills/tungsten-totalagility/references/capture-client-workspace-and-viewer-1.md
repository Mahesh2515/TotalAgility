# Capture client: Workspace and viewer (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Capture activity toolbar: Scan activity command set (shared baseline)
- Navigator panel, Document, Folder and Activity tabs, Current Error panel (shared)
- Image Viewer and view rotation (shared)
- Multiple page renditions (shared)
- Sticky notes (shared)
- Multi-Document Thumbnail viewer (shared)

## Capture activity toolbar: Scan activity command set (shared baseline)
The toolbar content varies with the form design. Shortcut notation CTRL, X means press and release CTRL, then press X (keyboard shortcut mode); X+Y means press together. The Icon column gives the name the help gives each button icon (plain text, not a UI label), as printed on the Scan activity page. Where another activity's page prints a different icon name, the differences are listed below the table.

| Command (tooltip) | Icon (name in the help) | Default shortcut | What it does / notes |
|---|---|---|---|
| **View or Change Scan Settings** | scan_settings | CTRL, SHIFT+E | Opens scanner, document separation and folder separation settings. |
| **Scan One Document** | icon not named in the help | CTRL, S | Scans one sheet (both sides if duplex) into one document. |
| **Scan All Documents** | icon not named in the help | CTRL, O | Scans all sheets in the scanner into one or more documents per the document separation settings. |
| **Name of current scanner** / **Name of selected profile** | images with alternative text "Current scanner" / "Profile" | none | Shows the connected scanner; selects a scanner profile. |
| **Cancel Activity** | red | CTRL, X | Cancels the current activity. |
| **Complete Activity** | assignment_turned_in | CTRL, C | Completes the current activity. |
| **Complete and Take Next Activity** | next_activity | CTRL, Y | Only if the form supports it. |
| **First Folder** / **Previous Folder** / **Next Folder** / **Last Folder** | folder_first / folder_previous / folder_next / folder_last | CTRL, J / CTRL, SHIFT+K / CTRL, K / CTRL, SHIFT+J | Folder navigation. |
| **First Document** / **Previous Document** / **Next Document** / **Last Document** | page_first / page_previous / page_next / page_last | CTRL, F / CTRL, SHIFT+P / CTRL, P / CTRL, SHIFT+F | Document navigation. |
| **Reject Document** | reject_document | CTRL, R | Rejects the current document. |
| **Next Rejected Document/Page** / **Previous Rejected Document/Page** | next_rejection_document_pages / previous_rejection_document_pages | CTRL, Alt+P / CTRL, ALT+SHIFT+P | Jumps between rejected items. |
| **Delete Document** / **Delete Page** | document_delete / page_delete | DELETE | Deletes the current document or page. |
| **First Page** / **Previous Page** / **Next Page** / **Last Page** | page_first / page_previous / page_next / page_last | CTRL, A / CTRL, SHIFT+B / CTRL, B / CTRL, SHIFT+A | Page of a multi-page image file or file inserted in a document. |
| **Reject Page** | reject_page | CTRL, SHIFT+R | Rejects the current page. |
| **Add Sticky Note** | comment-plus-outline | none (toolbar table) | Attaches a note. |
| **Display Annotations** | icon not named in the help | CTRL, E | Toggles sticky notes and annotations. |
| **Draw Permanent Redaction** | permanent_redaction_inverted | none | Draw a rectangle (drag, or double-click the button) to burn a redaction into the image; multiple redactions on all pages of one document. In scan forms (Scan create new job and Scan Activity) only once all images are uploaded and tied to pages, that is when **Create Job** or **Complete Activity** becomes available. |
| **Apply Permanent Redactions** | save | none | Saves the current document's redactions on the server; viewer and thumbnails refresh. Irreversible. |
| **Zoom In** / **Zoom Out** | zoom_in / zoom_out | CTRL, + / CTRL, - | Repeat to change magnification. |
| **Pan Image** | icon not named in the help | SHIFT+Left mouse click | Drag to pan; disables OCR lasso when active. |
| **Lasso Zoom** | lasso_zoom | CTRL, L (lock: CTRL, ALT+L) | Zoom to lassoed area; locked mode shows a border round the icon. |
| **Best Fit** / **Fit Page to Width** / **Fit Page to Height** | icon not named in the help (all three) | CTRL, 1 / CTRL, 2 / CTRL, 3 | Fit modes. |
| **Rotate View Left** / **Rotate View Right** / **Rotate view 180 degrees** / **Revert View** | Scan activity page: icon not named in the help / rotate_left_90 / rotate_right_90 / rotate_180 (other pages: see below) | CTRL, SHIFT+LEFT / RIGHT / UP / DOWN ARROW | Temporary view rotation. Shortcut assigned only on initial installation, not on upgrades. |
| **Rotate Left** / **Rotate Right** / **Rotate 180 degrees** | rotate_page_left / rotate_page_right / rotate_page_180 | CTRL, G / CTRL, SHIFT+G / CTRL, M | Permanent page rotation. |
| **Lasso Snipping Tool** | image with alternative text "SnippingTool" | none | Lasso part of a page for reuse in form and document processing; the button untoggles after a completed selection; Esc before releasing the mouse keeps it toggled. |
| **Next Invalid Field** / **Force Valid** | next_invalid_field / icon not named in the help | CTRL, N / CTRL, V | May be disabled if the form hides the Document and Folder tabs. |
| **Show Source Image** / **Show Rendition: <display name>** | photo ~ filter_5 (two icons in one cell) | CTRL, ALT+n (suggestion only) | Unmapped by default; an administrator must configure it. n = 0 to 5; 0 is the source image ("S in the toolbar icon"). |
| **Download Selected** | icon not named in the help | CTRL, ALT+S | Downloads TIFF images of the current document or page (also for documents without a source file); with several image types (source file, TIFF, generated PDF) the operator picks one. |
| **Print Selected** | print | CTRL, ALT+I | Prints current document, folder (all its documents) or page. |
| **Import Files** | file_import | CTRL, CTRL+O | Imports files. |
| **Merge Documents** / **Split Document** | merge_job / split_document | CTRL, SHIFT+M / CTRL, D | Merge or split. |
| **Get Source File** | pop_out_document | CTRL, SHIFT+O | Downloads the source file; a PDF source downloads with applied permanent redactions. |
| **Swap Front and Back Sides** | icon not named in the help | CTRL, CTRL+S | Swaps sides of a document. |
| **Customize Layout** | icon not named in the help | none | Nested menu per panel for swapping panels; hovering highlights affected panels. Headers of Navigator, Fields, Thumbnails and Current Error panels are hidden by default and show only when the panel is collapsed. |
| **Help** | help | CTRL, H | Activity help. |
| **Collapse/Expand the Right Side Panel** | icon not named in the help | none | |
| **Undock From Main Window** | icon not named in the help | none | Undocks the Image Viewer toolbar; adds page/document navigation buttons to the undocked Image Panel toolbar. Further undocked-viewer commands are in the Advanced Studio Help. |

Icon differences on the other activity pages (all other rows print the same icon names as the Scan activity page):
- Document navigation: Scan create new job and Document Review print folder_first / document_previous / document_next / document_last for **First Document** / **Previous Document** / **Next Document** / **Last Document**; Validation prints page_first / page_previous / page_next / page_last, as Scan activity does.
- View rotation: Scan create new job, Document Review and Validation print rotate_left_90 / rotate_right_90 / rotate_180 for **Rotate View Left** / **Rotate View Right** / **Rotate view 180 degrees**, and an icon not named in the help for **Revert View**. On the Scan activity page the same names sit one row lower (see table), so its icons look shifted by one row (not stated).
- **Lasso Snipping Tool**: Validation shows an image with file name LassoSnippingTool.png; the other three pages an image with alternative text "SnippingTool".
- **Show Source Image**: on the Validation page the source-image marker inside the toolbar icon is itself an icon not named in the help; the other three pages say "S in the toolbar icon".
- Scan create new job: **Create Job** has icon create_job; its permanent rotation buttons **Rotate Page Left** / **Rotate Page Right** have rotate_page_left / rotate_page_right.
- Document Review and Validation: **Settings** has an icon not named in the help. Activity-specific buttons and their icons are in the Document Review and Validation topics.
**Gotchas:** Applying permanent redactions cannot be undone. Several toolbar shortcuts differ from the shortcut-page table for the same command (see the keyboard shortcuts topic and Gaps). The same icon name is printed for different buttons: folder_first for **First Folder** and **First Document** (Scan create new job, Document Review); page_first / page_previous / page_next / page_last for both document and page navigation (Scan activity, Validation).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanactivitytoolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclienttoolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_toolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_toolbar.html

## Navigator panel, Document, Folder and Activity tabs, Current Error panel (shared)
- **Navigator panel**: tree of folders and documents. In Document Review activity the document type confidence shows in parentheses after the page count; after a type change the text "Reclassified" replaces the percentage. The workflow design may link document or folder names to zone field values, so names can change automatically.
- **Document tab**: shows and edits document fields; fields and their properties depend on the document type and form design. Unavailable when a folder is selected; may be hidden by form design.
- **Folder tab**: shows and edits folder fields; may be hidden by form design.
- **Activity tab**: content depends on the workflow activities associated with the document type.
- **Current Error panel**: shows errors for the selected field (none for a verified field). With the system setting **Use alerts for field errors** enabled in Advanced Studio, validation alerts float at the bottom of the fields panel instead, saving space. Error text can be copied. Hide and Show buttons toggle the panel.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanclientnavigatorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanclientdocumenttab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanclientfolderstab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_actiontab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanclientcurrenterrorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientnavigatorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientdocumenttab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientfolderstab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_actiontab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientcurrenterrorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_documentreviewactivitytab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_currenterrorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_navigatorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_navigatorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_validaitondocumenttab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_validationfoldertab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_validationactivitytab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_currenterrorpanel.html

## Image Viewer and view rotation (shared)
The Image Viewer shows the selected page; use it to see the current field in context (for example when data sits out of the extraction zone).
- Tools: Zoom In, Zoom Out, Lasso Zoom, Best Fit, Fit Page to Width, Fit Page to Height; pan with SHIFT + left-drag; mouse wheel behaviour depends on the system setting **Scroll image viewer with mouse wheel** (Advanced Studio).
- Permanent rotation: 90 degree steps either way, or 180 in one step. Image rotation is not supported in a Verification activity. Viewer and Multi-Document Thumbnail Viewer images stay in sync.
- ALT + left-click on an OCR zone scrolls to the linked table cell; if the zone is not linked but a nearby OCR zone above or below exists, it scrolls to the estimated cell. Works for extracted rows and rows missed by extraction. Not supported in Scan create new job, Document review and Verification activities.
- View rotation (temporary): 90 degree steps; OCR results and field data are kept but hidden while rotated and reappear when back to the original orientation. Scale, scroll and zoom work while rotated. Not kept after navigating away. All operators may rotate views.
**Gotchas:** A permanent rotation is blocked while a view rotation is applied; revert the view (revert button, view rotation buttons or navigating away) first.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanclientimageviewer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientimageviewer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/c_imageviewer.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/c_imageviewer.html

## Multiple page renditions (shared)
Up to five images can be tied to one page if the form is configured for it; the operator switches with rendition icons in the toolbar.
**Where:** off by default; a system administrator enables it in the System settings area of Advanced Studio.
- Zoom and temporary rotation work on renditions as on the source image; rendition rotation follows the source image orientation.
- Annotations are shown on renditions but may shift (renditions can differ in size, be cropped or deskewed). Annotations and sticky notes show on a rendition only if its dimensions match the source image. Annotations added in Web capture control show in the Image viewer with a show/hide option.
- Zone highlighting and lassos work only on the source image.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/All_Shared/c_multiplepagerenditions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/All_Shared/c_multiplepagerenditions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/All_Shared/c_multiplepagerenditions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/All_Shared/c_multiplepagerenditions.html

## Sticky notes (shared)
Comments on pages, visible to every operator who can view the page; an update refreshes the time stamp (viewer's local time) and user name. Only one note can be selected at a time.
1. Add: select **Add Sticky Note** in the toolbar, click the location, enter content, select **OK**.
2. Delete: right-click the note, **Delete Sticky Note**.
3. Edit: double-click, change, **OK**.
4. Show or hide all: **Display Annotations** toggle; hiding disables all operations on notes and annotations.
Notes can be selected, deleted, updated and resized at any zoom level; notes can be dragged to another location on the same image.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/t_usingstickynotesinadocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/t_addingstickynotestoadocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/CEBPM_documentreview_help/t_addingstickynotestoadocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/CEBPM_validationactivity_help/t_addingstickynotestoadocument.html

## Multi-Document Thumbnail viewer (shared)
Shows page thumbnails of all documents in one panel, one row per document (header: document name and page count). Available in all activities; the docs say it is likely most useful in Document Review.
- Row selector collapses or expands a document; clicking the header selects the documents in that row.
- In its default bottom position the whole panel can be collapsed; elsewhere it cannot.
- Supports all document-related restructuring: delete, move and merge a document; multi-select to merge, reject/unreject and delete.
- In Document Review, an undocked viewer in its default location moves into the Image viewer's region; if docked to the bottom of the Image viewer panel it expands to fill that region.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/All_Shared/c_multidocumentthumbnail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/All_Shared/c_multidocumentthumbnail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/DocumentReviewActivity/All_Shared/c_multidocumentthumbnail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ValidationActivity/All_Shared/c_multidocumentthumbnail.html
