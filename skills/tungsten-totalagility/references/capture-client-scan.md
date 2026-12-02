# Capture client: Scan

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Scan activity: what it is (activity-specific)
- Scan Settings: Scanner Settings tab, scanner selection, profiles, auto rotation (Scan activity and Scan create new job)
- Scan Settings: Document Separation and Folder Separation tabs (Scan activity and Scan create new job)
- Scanning, abandoned sessions and file import (Scan activity and Scan create new job)
- Replacing a page (Scan activity and Scan create new job)
- Scan create new job form: differences from the Scan activity (activity-specific)
- Web Capture Service: install, forward and backward compatibility (Scan create new job help)

## Scan activity: what it is (activity-specific)
Scan activity is a TotalAgility activity added to a workflow; the operator scans sheets into jobs within a workflow process, rearranges pages, splits and deletes documents, places documents in folders and adds sticky notes.
- Deleting pages and deleting whole documents need different permissions; depending on what the administrator set, the operator may be unable to do either or both.
- Depending on the form design, data is extracted from the sheet at scan time to fill fields; after scanning the operator can verify or enter missing field data.
- First use may prompt the operator to download and install additional software; the docs say this should happen only once and the steps vary by browser.
- The screen is web-based: a toolbar with panels beneath it. Panel size and position changes are remembered between sessions.
- In a Capture activity all folders are collapsed by default; the **Expand folders by default** option expands them when the activity opens (where this option is set is not stated on the page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_overviewofscanclient.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanclientscreen.html

## Scan Settings: Scanner Settings tab, scanner selection, profiles, auto rotation (Scan activity and Scan create new job)
**Where:** toolbar **View or Change Scan Settings**, tab **Scanner Settings**.
| Setting | Values / behaviour |
|---|---|
| **Select a Scanner** | Installed TWAIN scanners, or **File Import** to import image files. |
| **Scan from Device Vendor Dialog** | Uses the manufacturer's dialog; disables every other setting except Select a Scanner. If the scanner driver supports blank page deletion, the docs say do not enable it. |
| **Select a Profile** | Scanner profile list. |
| **Color** | **Black and White (Image Enhancement required)**, **Black and White**, **Gray**, **Color**, **Automatic (Image Enhancement required)** (detects colour vs black-and-white per sheet). The two "required" options need image enhancement selected. |
| **Resolution** | dpi; 200 dpi is generally the recommended minimum for acceptable character recognition. |
| **Size** | Paper size; list depends on the scanner. |
| **Orientation** | **Any**, **Portrait** (short edge first), **Landscape** (long edge first). |
| **Paper Source** | **Any**, **ADF**, **Flatbed**. |
| **Duplex** | **Simplex**, **Duplex**, **Automatic**; **Each Side as Separate Page** (disabled in simplex). |
| **Apply Image Enhancement Settings** | **Deskew**, **Auto Rotate**, **Auto Crop** (crop to actual paper), **Delete Blank Page**. |
| **OK** | Saves the scanner as default and ties vendor window and profile settings to it; restored next time unless **Reset** was used. |
| **Reset** | Restores the default profile to the system profile settings. |
- Most settings are disabled for a TWAIN driver scanner or with Scan from Device Vendor Dialog. Profile settings need special permissions; without them, and for settings the scanner does not support, they appear grayed out.
- The scanner connected to the computer is detected automatically.
- Scanner profile: a saved group of settings for a specific scanner and job type; selecting a scanner fills the Profile list. A profile can be edited by loading it, but an edited profile cannot be saved as a new profile.
- Auto Rotate turns images to the text direction. Effective for text-only sheets that are not uniformly oriented; not recommended for uniformly arranged sheets; may fail on pictures or unclear text (no rotation if not confident); may slow processing depending on content, language, scanner speed, resolution, colour mode and computer.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scansettingswindowscannertab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/t_selectingascanner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_profiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_autorotation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scansettingswindowscannertab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/t_selectingascanner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_autorotate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanprofiles.html

## Scan Settings: Document Separation and Folder Separation tabs (Scan activity and Scan create new job)
Separation splits a stack into documents (or creates folders) at scan or import time, automatically or manually.
**Where:** View or Change Scan Settings, tabs **Document Separation** and **Folder Separation**.
| Option | Document Separation | Folder Separation |
|---|---|---|
| **Bar Code and Patch Code Separation** | Combination of bar and patch codes. | Same, for folders. |
| **Bar Code Separation** → **Bar Code Type** | New document each time a selected bar code type appears; bar code on the back side splits the whole sheet into the next document. | New folder each time; later documents go into it. |
| **Bar Code Checksum** | Checksum handling for types where checksums are optional (Codabar, Code 39, Interleaved 2 of 5). Mandatory-checksum types always checked; no-checksum types never. The checksum character is not part of the returned value. | Same. |
| Trigger | **Start New Document When**: **Bar Code Type Found**, **Bar Code Value Changes**, **Bar Code Value Found** | **Create New Folder When**: same three values. |
| **Value Search Text** | Exact match text. | Same. |
| **Value search text uses regular expression** | Treat the text as a JavaScript regular expression; do not use the check digits in it. | Same. |
| Naming | **Use Bar Code Value For Document Type** | **Set Folder Name Custom Text from Bar Code Value** |
| **Delete Bar Code Separator Sheet** | Removes the bar code image. | Same. |
| **Patch Code Separation** → **Patch Code Type** | Patch I, Patch II, Patch III, Patch IV, Patch VI, Patch T. Separator sheet is typically deleted; can be retained. | Same. |
| **Delete Patch Code Separator Sheet** | Removes the patch code image. | Same. |
| **Fixed Sheet Separation** / **Sheets Per Document** | Fixed number of sheets per document. | Not offered. |
| **Manual Separation** | Operator separates manually. | Operator places images in folders. |
**Gotchas:** New folders are always created in the root folder (drag to move). Folder separation applies only to activities that support subfolders.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scansettingswindowdocumentseparationtab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scansettingswindowfolderseparationtab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scansettingswindowdocumentseparationtab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scansettingswindowfolderseparationtab.html

## Scanning, abandoned sessions and file import (Scan activity and Scan create new job)
Supported file types to scan or import: tif, tiff, bmp, png, gif, jpg, jpeg, pdf.
Scan steps: connect a scanner (or use file import), open the form, **View or Change Scan Settings**, confirm scanner and profile on **Scanner Settings**, check the other tabs, **OK**, load sheets (flatbed or feeder), then scan one or all. Scanned documents appear as thumbnails in the Multi-Document Thumbnail Viewer.
Abandoned sessions (Scan create new job form): if the browser closes, the operator navigates away or waits too long, scanned documents would be lost; on reopening the form a "Resume an abandoned session" pop-up lists earlier sessions (form name, time stamp, document count).
- **OK** with a session selected reloads its documents and pages; it loses its abandoned status unless abandoned again. **Cancel** opens an empty form. Each session has a Delete button; deleting all opens an empty form. Reload the browser page to see other sessions.
- Only the user's own sessions for that form are listed. Sessions with no documents are removed automatically if left without action. Resuming transfers the reporting data from the earlier session.
File import (**Select a Scanner** = **File Import**): uses the scan profile's Color and image enhancement settings (eVRS string).
- Image files (tiff, tif, bmp, png, gif, jpeg/jpg) import in alphabetical order; unless document separation is enabled, multiple files go into a single document.
- PDF files: one document per PDF; read-only, cannot be marked up with sticky notes; sent intact to the rest of the workflow. Viewing needs Adobe PDF Reader or a compatible browser plugin; PDFs show in the Navigator Panel but not as thumbnails. The docs suggest processing PDFs later in the workflow, after the job is created and the PDF is saved as TIFF, to add sticky notes.
**Gotchas:** The Scan activity copy of the scanning procedure says to open the Scan Create New Job form and names buttons Scan One Sheet / Scan All Sheets, whereas the toolbar labels are Scan One Document / Scan All Documents.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/c_scanningdocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/t_scanningdocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/CEBPM_scanactivity_help/t_importingdocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanningdocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/t_scanningdocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/t_importingdocuments.html

## Replacing a page (Scan activity and Scan create new job)
The thumbnail context menu option **Replace** rescans or re-imports pages to replace current images. It removes old renditions, annotations and OCR words, and the new images are treated as unprocessed.
- Multiple pages must be consecutive and in one document.
- Available only when a scanner driver or File import is selected in the Scanner Settings.
**Gotchas:** PDF files cannot be imported during Replace (error, operation cancelled); in a mix of images and PDFs only the images are uploaded and PDFs are skipped.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanActivity/All_Shared/c_replacepage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/All_Shared/c_replacepage.html

## Scan create new job form: differences from the Scan activity (activity-specific)
A web-based form that creates new jobs and scans sheets into jobs in a workflow; otherwise the same operator capabilities, permissions note, first-use install prompt and panel persistence as the Scan activity.
- Toolbar: **View or Change Scan Settings**, **Scan One Document** and **Scan All Documents** have no keyboard shortcut ("Not available"). Adds **Create Job** (icon create_job; CTRL, SHIFT+C): creates a new job, terminating the current job. No Cancel Activity, Complete Activity, Complete and Take Next Activity or Undock From Main Window entries. Permanent rotation buttons are named **Rotate Page Left** / **Rotate Page Right** (icons rotate_page_left / rotate_page_right). Icon names for the other buttons, and where they differ from the Scan activity page, are in the toolbar topic.
- Navigator panel keyboard navigation: TAB, SHIFT+TAB, UP and DOWN ARROWS move focus, not selection. On a folder, Space or left/right arrows expand or collapse; ENTER selects. With a document focused, left/right arrows move between its pages. Selecting a document selects it in the Multi-Document Thumbnail Viewer; a folder shows an empty viewer.
- Navigator drag and drop: drop between documents moves into that parent folder between them; between a folder and its first document makes it the first; onto a folder makes it the last document. A folder dropped on a folder becomes its last child folder and keeps its type; folders can only be dropped on folders at the same level as the original parent. The dropped item stays selected.
- Context menu: **Delete**; **Create Folder** (last child folder; only item on the root folder; disabled if more levels are not allowed).
- Images dropped from the thumbnail viewer onto a document become its last images in original order.
- Upload status: a red indicator left of a document name means at least one image failed to upload (red "X" on the thumbnail). Upload retries until it succeeds or the image is deleted; if persistent, delete and rescan.
- **Document Type panel**: selects the document type; the Document tab follows it. The activity-dependent tab is titled **Process tab** here (Activity tab in the Scan activity).
**Gotchas:** The current activity cannot be completed and a new job cannot be started until every failed image is uploaded or deleted. Abandoned-session resume (see scanning topic) is described for this form.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_overviewofscanclient.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientscreen.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclienttoolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientnavigatorpanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_scanclientpropertiespanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_actiontab.html

## Web Capture Service: install, forward and backward compatibility (Scan create new job help)
Web Capture Service is a client-side application that lets TotalAgility scan from a web browser and import supported image types from storage.
- Installation is triggered when the Scan create new job form, the Scan form, or any form containing the Web capture control is used. If it is missing or outdated, a message prompts install or update. After installing, refresh the Scan client page to enable scan controls; the service icon appears in the Windows system tray (right-click, **About** shows the version).
- If the service is not installed or its version is incompatible, import options and scan controls are disabled on the Scan client form.
**Where:** the **Web Capture Service compatibility mode** option is enabled only in Advanced Studio, System settings.
| Mode | Behaviour |
|---|---|
| Forward compatibility (**Web Capture Service compatibility mode**) | Older service versions work with the new Capture Client, but only down to a minimum compatible version; below it an update is still required. The operator can dismiss the "use latest version" warning and scan/import if the version is compatible. |
| plus **Skip alert message for the mismatched Web Capture Service and Capture Client version** | No warning is shown for an older but compatible version. |
| Backward compatibility | On by default, no configuration: the service works with up to three recent TotalAgility releases. Example given: the service from 2025.2 works with servers 8.1, 8.0 and 7.11. |
**Gotchas:** The docs recommend forward compatibility mode only when necessary, because older service versions lack recent fixes and features and may behave unpredictably.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/CaptureClient/ScanCreateNewJobForm/CEBPM_scanclient_help/c_webcaptureservice.html
