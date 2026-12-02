# Capture profiles: VRS separation barcode

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- eVRS command strings: syntax and keyword table
- eVRS module properties: page detection, binarization and other modules
- eVRS: resolution of inconsistencies, minimum image size, examples
- MFP scan handling with or without image processing
- Separation profiles: create and General/Advanced/Resources tabs
- Separation profile for documents
- Separation profile for folders
- Work with separation profiles
- Supported bar code and patch code types
- Separation runtime rules (bar codes, patch codes, folders)
- Bar code and patch code profiles: purpose and create
- Bar code and patch code profile: properties and maintenance
- Page deletion rules (bar code/patch code profile combined with separation profile)
- Control layouts (capture form layouts)
- Ch. 8 Capture: Separation profiles, Bar code and patch code profiles, Control layouts

## eVRS command strings: syntax and keyword table
eVRS command strings go in the Scan/VRS profile **Advanced** tab (EVRS settings box). Most image processing is off by default; keywords in the operations string switch it on. Syntax: a leading underscore starts a keyword or parameter; the trailing underscore may be followed by a value (a string in angle brackets or one or more numbers). Load module properties with `_LoadInlineSetting_<PropertyName="XXXX" Value="YY" Comment="ZZZZ"/>` (examples elsewhere use `_LoadSetting_`).
| Keyword | String | Effect |
|---|---|---|
| DO_HEALTH_ANALYSIS | `_DoHealthAnalysis_` | Scanner health analysis |
| DO_HOLE_FILL | `_DoHoleFill` | Fill punch holes (dark backgrounds only) |
| DO_BLANK_PAGE_DETECTION | `_DoBlankPageDetection_` | Detect blank pages (ignores punch holes; duplex bleed-through) |
| DO_COLOR_DETECTION | `_DoColorDetection_` | Binarize only pages without colour |
| DO_COLOR_DROPOUT | `_DoColorDropOut_` | Remove most common foreground colour |
| DO_SKEW_CORRECTION_PAGE | `_DoSkewCorrectionPage_` | Deskew to page |
| DO_SKEW_CORRECTION_ALT | `_DoSkewCorrectionAlt_` | Deskew to content |
| DO_CROP_CORRECTION | `_DoCropCorrection_` | Crop to page after deskew |
| DO_NO_PAGE_DETECTION | `_DoNoPageDetection_` | Image already deskewed and cropped |
| DO_BINARIZATION | `_DoBinarization_` | To binary |
| DO_SCALE_IMAGE_TO_DPI | `_DoScaleImageToDPI_n` | Target DPI n; doubles with enhanced binarization; prefer DoScaleCGImageToDPI / DoScaleBWImageToDPI |
| DO_ENHANCED_BINARIZATION | `_DoEnhancedBinarization_` | Binary images above 300 DPI with smoother contours |
| DO_GRAY_OUTPUT | `_DoGrayOutput_` | To grayscale |
| DO_SCANNER_BKG_FILL | `_DoScannerBkgFill_` | Fill scanner background at border with page colour (dark backgrounds) |
| DO_CONTOUR_CLEANING | `_DoContourCleaning_` | Margin added to background fill |
| DO_90_DEGREE_ROTATION | `_Do90DegreeRotation_n` | 0 none, 1 = 90, 2 = 180, 3 = 270, 4 auto, 5/6/7 auto plus 90/180/270, 8 auto plus 90 if portrait, 9 auto plus 270 if portrait |
| DO_ZONE_MASKING | `_DoZoneMasking_` | Keep only zones of interest |
| DO_EDGE_CLEANUP | `_DoEdgeCleanup_` | Trim frame around final image; needs both `_DoSkewCorrectionPage_` and `_DoCropCorrection_` |
| DO_DESPECK | `_DoDespeck_n` | n 1-50 (typical 4); binary images only |
| DO_SHARPEN | `_DoSharpen_n` | n 1-3; color/gray |
| DO_FIND_GRAPHIC_LINES / DO_REMOVE_GRAPHIC_LINES | `_DoFindGraphicLines_` / `_DoRemoveGraphicLines_` | Find / remove lines (binary) |
| DO_BACKGROUND_SMOOTHING | `_DoBackgroundSmoothing_` | Smooth color/gray background |
| DO_MERGE_FRONT_BACK | `_DoMergeFrontBack_` | Merge duplex sides into one image |
| FINAL_IMAGE_SMALLER_PIXEL_DIM / LARGER / DPI | `_FinalImageSmallerPixelDim_n`, `_FinalImageLargerPixelDim_n`, `_FinalImageDPI_n` | Final image size/DPI |
| IMAGING_DEVICE_TYPE | `_DeviceType_n` | 0 scanner (default), 2 mobile camera; add `_DeviceType_2` to avoid errors on camera images with missing/wrong DPI |
| PROCESS_MRZ_DOC | `_ProcessMrzDoc_` | MRZ page detection: TD1, TD2, TD3, MRV-A, MRV-B; recognised MRZ overrides DocDim keywords |
| DocDimLarge & DocDimSmall | `_DocDimLarge_`, `_DocDimSmall_` | Document size in inches, e.g. `_DocDimSmall_2.125_DocDimLarge_3.375` (US driver licence) |
**Gotchas:** the rotation table is inconsistent: generic description says n=1..3 are counterclockwise, the DO_ROTATE_* rows say clockwise (see Gaps). Blank page detection fails if eVRS cannot find page boundaries.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_evrsstringmodules.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_evrsexamples.html

## eVRS module properties: page detection, binarization and other modules
Property names are case-sensitive. Page detection always runs first (unless `_DoNoPageDetection_`, equivalent to `CSkewDetect.page_already_deskewed_and_cropped` = 1); absence of skew/crop keywords only disables those corrections. Specify the scanner background range in the scanner XML file.
| Module | Property | Default / range |
|---|---|---|
| Page detection | `CSkewDetect.white_bkg_threshold` | 128 unknown (0 for bitonal input); below 128 black background, above white; set min and max in R, G, B |
| Page detection | `CSkewDetect.dark_gray_bkg_threshold`, `CSkewDetect.bright_gray_bkg_threshold` (also red/green/blue pairs) | 128, [0,255] |
| Page detection | error-sum thresholds (gray/color x white/black bkg) | scanned: 56, 60, 96, 96; mobile color white 18, black 36 |
| Page detection | `CSkewDetect.keep_filler_if_no_crop.Bool` | set 1 to keep scanner filler bands like VRS (eVRS removes them) |
| Health analysis | | Needs the Tungsten Automation Health Target Sheet; reports streaks, illumination uniformity, roller wear as percent (100 best) |
| Remove graphic lines | `CFindLines.Direction.Byte` | 1 horizontal, 2 vertical, 3 both (default) |
| Remove graphic lines | `CFindLines.MinLineLength.Int` / `CFindLines.MaxLineThickness.Int` | 75 / 24 (300 DPI) |
| Gray output | | Ignored for binary input |
| Index image | | Automatic from eVRS 2.2 (DO_CREATE_INDEX_IMAGE needed below 2.2) |
| Binarization | `intelligent_contrast_enabled`, `intelligent_brightness_enabled` | 1 (0 cancels Auto-Contrast / Auto-Brightness) |
| Binarization | `CBinarize.Contrast_Slider_Pos.Int` | [1,5]; 3 scanned, 2 mobile |
| Binarization | `CBinarize.Do_Adv_Clarity.Bool` | 1 (0 cancels Intelligent Cleanup) |
| Binarization | Cleanup_Slider_Pos (CBinarize) | [1,5]; 3 scanned, 2 mobile |
| Binarization | `Advanced_Threshold_Dot_Matrix_Image_Enable` | 0 |
| Binarization | `global_threshold` | 128 (when Auto-Brightness off; pixel black if gray < 255 - value) |
| Binarization | `edge_threshold` | 128 (when Auto-Contrast off) |
| Binarization | `CBinarize.Edge_Aggr.Int` | 168 |
| Binarization | `Threshold.alpha_strength` | 128 (mimic VRS4.5) |
| Binarization | `VRS.Analyze.Color.Enable` | 0 (1 = per-channel binarization, ~3x time) |
| Binarization | `CBinarize.Wei_Blue_To_Gray.Int` / Green / Red | Text: BLUE 4, RED 7, GREEN 5; but formula GRAY=(4*BLUE+7*GREEN+5*RED)/(4+7+5) gives GREEN 7, RED 5 (contradiction) |
| Binarization | `VRS.Ignore.Pictures.Enable` | 0 |
| Zone masking | `CZoneExtract.Enable`, `CZoneExtract.UseExactBB`, `CZoneExtract.NumZones`, per-zone bbX1/bbY1/bbX2/bbY2, Color, LineLabels; `CZoneExtract.Bitdepth.int` 2 gray / 3 color | Expects color/gray input; output binarized by default |
| Background smoothing | `Color.BackgroundBleach.Aggressiveness` | 128 |
| Background smoothing | Color.BackgroundBleach.Choice (name has a leading blank kept for compatibility) | 1 Automatic (default), 2 White, 3 Black |
| Blank page | `VRS.Ignore.Holes.Enable` | 0 |
| Blank page | `CBlkPage.Min_Count_Edge.Int` / `CBlkPage.Min_Count_Black.Int` | 75 [0,300] / 450 [0,90000]; prorated linearly / by square of DPI; higher = more pages blank |
| Blank page | `VRS.Blank.Page.Content.Sensitivity` | 128; higher = more pages non-blank |
| Color detection | `ColorDetect.DropBGColorForBitonalFG`, `ColorDetect.SmallObjEnable` | 0 |
| Color detection | `ColorDetect.SmallObjAggressiveness` | 128 |
| Color dropout | `CColrDrp.Slider_Pos.Int` | 128 (higher = more dropout) |
| Skew correction | `CSkwCor.Fill_Color_Scanner_Bkg.Bool` | 1; 0 uses `CSkwCor.Fill_Color_Red.Byte` / Green / Blue (default 0 black) |
| Scanner bkg fill | `CSBkgFil.Fill_Type.Int` | 1 WHITE, 2 BLACK, 3 PAGE (default), 4 PREDEFINED (uses Fill_Color_* bytes, default 255) |
| Edge cleanup | `EdgeCleanup.enable` | 0 scanner, 1 camera |
| Edge cleanup | `CBrdCrop.Crop_Dist.Int` | 8 pixels |
| Edge cleanup | `CBrdCrop.Crop_Dist_Prorate_for_DPI.BOOL` | 0 (1 prorates by DPI/200) |
| Region clip | `_DoRegionClip_15 350 25 780` = x-offset width y-offset height (pixels), or `VRS.ManualClip.Enable` with Top/Width/Left/Height | Applied from the inner frame left by Edge Cleanup |
| Region clip | `CBrdCrop.Border_Crop_Error_Action.Int` | 0 abandon (default), 1 error, 2 adjust to fit |
| Brightness | `CColorAdj.Enable` | 0 |
| Brightness | `CColorAdj.Slider_Pos.Int` | 45 [0,100]; neutral 36; higher brighter |
Final image module (FINAL_IMAGE_*): runs last, affects both duplex sides; activated when a value differs from the processed image; scales proportionally from one dimension, independently when both given, and FINAL_IMAGE_DPI overrides computed DPI. Example: 2009x1237 at 400 DPI with larger dim 1000 gives 1000x615 at 199 DPI.
`_DeviceType_2` turns on DPI estimation, rectangularization, illumination correction, auto-contrast, auto-brightness, Intelligent Cleanup for camera images; `_DeviceType_0` for scanners (default).
**Gotchas:** CAUTION in docs: final DPI and DPI computed from pixel dimensions can differ widely, since horizontal and vertical scaling are independent.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_evrsimagesettings.html

## eVRS: resolution of inconsistencies, minimum image size, examples
Conflict rules in the operations string:
- DO_BINARIZATION / DO_ENHANCED_BINARIZATION beat DO_GRAY_OUTPUT regardless of order.
- DO_SKEW_CORRECTION_PAGE and DO_SKEW_CORRECTION_ALT can coexist: deskew to content is used if the found page is rejected.
- Repeated keyword with different values (e.g. `_Do90DegreeRotation_0_Do90DegreeRotation_4`): last value wins. `_LoadInlineSetting_` values load in order; last wins.
Minimum size: width and height at least 24 pixels, otherwise error `EVRS_IP_BAD_WIDTH_HEIGHT_ERROR (-4)` and no processing.
Examples: binarization with advanced clarity: `_DoBinarization_` plus a `_LoadSetting_` entry setting `CBinarize.Do_Adv_Clarity.Bool` = 1; full chain: `_DoHoleFill__DoDespeck_3_DoEdgeCleanup__DoBinarization__DoBlankPageDetection_` followed by `_LoadSetting_` for `intelligent_contrast_enabled` and `CBlkPage.Min_Count_Edge.Int` = 300.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_evrsresolutionofincons.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_evrsminimagesize.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_evrsexamples.html

## MFP scan handling with or without image processing
- Device Create New Job form on a process WITHOUT a "Device Scan/VRS profile": scan settings pushed to the MFP, no image processing; image matches the MFP front-panel settings.
- WITH a "Device Scan/VRS profile": settings pushed, then the Transformation Server runs image processing immediately on receipt, which may rescale colour and resolution (e.g. MFP 600 dpi, profile 300 DPI gives 300 DPI).
- Use **EVRS settings only** to stop image processing from scaling colour depth or resolution.
**Gotchas:** the page announces three common setups but describes only two.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_profscanvrshandlemfpscan.html

## Separation profiles: create and General/Advanced/Resources tabs
Separate scanned pages into documents and folders automatically during scanning.
**Where:** **Capture** > **Separation profiles** > **New** > **New separation profile** (tabs General, Advanced, Resources; **Document** and **Folder** tabs for separation settings).
| Setting | Notes |
|---|---|
| **Name** | Max 50 characters |
| **Description** | Max 255 characters |
| **Bar code Settings** (Advanced) | JSON, e.g. `{"dataMatrixPermissive":true,"code39Permissive":true}` for permissive Code 39 / Data Matrix detection |
| **Maintenance access** (Resources) | **Full control** (Everyone default), **Read write**, **Read** |
**Gotchas:** with `{"code39Permissive":true}` do not include Code 39 (Full ASCII) in the bar code types.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_profileseparation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profileseparationnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilemaintainenceseparation.html

## Separation profile for documents
**Where:** **New separation profile** > **Document** tab > **Separation**: **Bar code and patch code**, **Fixed sheet** (documents only), **Manual** (default).
Bar code group:
| Setting | Default |
|---|---|
| **Bar code separation** | Selected |
| **Bar code type** (**Add** > **Add bar code type**, **Add all**, **Remove all**, **Done**) | |
| **Bar code checksum** | Clear; strips checksum for Codabar, Code39, Interleaved 2 of 5 |
| **Create a new document when bar code** | **Type found** (default), **Value changes**, **Value found** |
| **Value search text** / **Search text uses regular expression** | For Value found, e.g. `Page 1$`; regex is standard JavaScript syntax |
| **Use bar code value for document type** | |
| **Delete bar code separator sheet** | |
Patch code group: **Patch code separation** (Clear), **Patch code type**, **Delete patch code separator sheet** (Clear = sheet retained). With single document processing, each separated document becomes its own batch which is closed before the next.
Fixed sheet: **Sheets per document** (e.g. 2 when every document has two pages).
**Gotchas:** with Value found and multi-page forms carrying a bar code per page (e.g. "Form 1040 - Page 1"), every page becomes its own document unless the search text targets page 1. The patch-code text says the separator sheet is deleted by default, but the checkbox default is Clear (retained): contradictory.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilesepforadocument.html

## Separation profile for folders
**Where:** **Folder** tab > **Separation**: **Bar code and patch code** or **Manual** (default).
Bar code: **Bar code separation** (Selected), **Bar code type**, **Bar code checksum** (Clear), **Create a new folder when bar code** (**Type found** default, **Value changes**, **Value found** with **Value search text** / **Search text uses regular expression**), **Set folder name custom text from bar code value**, **Delete bar code separator sheet**.
Patch code: **Patch code separation** (Clear), patch code type, **Delete patch code separator sheet** (Clear = retained). With single folder processing each separated folder becomes its own batch.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilesepforafolder.html

## Work with separation profiles
**Where:** **Capture** > **Separation profiles**: open > **Edit separation profile**; **Copy** (name CopyOf_ plus profile name); **Delete**; **Associations** tab (processes with latest version, earlier-version links kept, **Refresh**).
**Gotchas:** a separation profile in use cannot be deleted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilesepmaintain.html

## Supported bar code and patch code types
Bar codes (multiple selectable): Aztec, Codabar, Code 128, Code 39, Code 39 (Full ASCII), Code 93, Data matrix, EAN-13, EAN-8, Interleaved 2 of 5, Micro PDF 417, Micro QR Code, PDF 417, POSTNET, QR, UPC-A, UPC-E.
Patch codes: Patch code I, II, III, IV, VI, T.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_profilesepbarcodetypes.html

## Separation runtime rules (bar codes, patch codes, folders)
- Bar codes are searched in all directions (0, 90, 180, 270 plus skew correction); if several match, the first found (sorted left-to-right, top-to-bottom) is used.
- Bar code results are used before patch code results; both can be on one page (e.g. bar code sets document type/folder name, patch code deletes the separator).
- When configured to create a single document, separation is ignored when scanning into a document; otherwise new documents/folders become children of the document's parent folder.
- Folder separator followed by a normal sheet: new folder with a new document containing both sheets. A sheet that is both folder and document separator creates both. A last sheet that is a folder separator yields a new folder with a document containing it.
- A separation profile mapped to a classification activity overrides separation logic configured in Transformation Designer.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_profilesepaddnlinfo.html

## Bar code and patch code profiles: purpose and create
Make detected bar codes and patch codes easy to use in a process (e.g. bar code gives form type, account number or department, used to set fields or route documents).
**Where:** **Capture** > **Bar code and patch code profiles** (a default profile exists) > **New** > **New bar code and patch code profile**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_barcodeandpatchcode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_profilebarandpatch.html

## Bar code and patch code profile: properties and maintenance
Tabs: **General** (**Name**, **Description**), **Bar codes**, **Patch codes**; edit view also has **Associations**.
Bar codes tab:
| Setting | Default / options |
|---|---|
| **Bar code detection** | Shows the other settings |
| **Bar code type** | Supported types |
| **Bar code checksum** | Clear; checksum stripping for Codabar, Code39, Interleaved 2 of 5 |
| **When bar code found** | **Keep page**, **Delete page** (any configured bar code), **Delete page with specific bar code value** (**Value search text** static, or **Search text uses regular expression**), **Delete page with specific bar code type** |
| **Delete duplicate bar code values** (only with Keep page) | **Never**, **Within the page**, **Within the document**, **Within the activity** (base folder incl. subfolders; behaves like Within the document when the activity works on a single document) |
Patch codes tab: **Patch code detection**, **Patch code type**, **When patch code found** = **Keep page**, **Delete page**, **Delete page with specific patch code**.
Maintain: **Capture** > **Bar code and patch code profiles**: open > **Edit bar code and patch code profile**; **Copy** (CopyOf_ plus name); **Delete**; **Associations** lists processes incl. case definitions and business rules, with **Refresh**.
**Gotchas:** duplicate detection compares only the value (case-insensitive), not type, orientation or coordinates; first value kept. With specific bar code type deletion, the doc says if you detect Aztec, Codabar and Code 128 you cannot add Data Matrix (unexplained). During page replacement, rules apply as in scanning except the replaced page is never deleted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_propertiesofbarandpatch.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_barcodepatchcodemaint.html

## Page deletion rules (bar code/patch code profile combined with separation profile)
For a page arriving from scanner or file import in a Scan create new job process, the bar code and patch code profile decides deletion: the page is deleted if either the "When bar code found" condition or the "When patch code found" condition is met (Keep page on both = never deleted; Delete page = any configured code; specific value/type/patch code = only matching ones).
Scan activity: same, but on an existing batch duplicates are searched only on newly ingested pages.
Combined with a separation profile:
- All unique bar code types from document/folder separation settings and the bar code profile are collected.
- **Bar code checksum** comes from the bar code and patch code profile when the Scan create new job form or Scan activity has one assigned; otherwise from document separation settings.
- Delete options act independently: a page is deleted if any profile's removal condition is met (e.g. separation deletes the Code 39 separator sheet even if the bar code profile says Keep page).
**Gotchas:** the result table repeats "Delete page with specified bar code value" rows for what reads as the specific-type option (doc labelling error).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_activitybarpatchcodeusage.html

## Control layouts (capture form layouts)
Layouts for the capture control used in Scan, Scan create new job, Verification, Validation and Document review forms; shareable between forms of the same control type only. Four panels: Navigator, Thumbnails, Image viewer, Fields (swap, dock, resize, collapse, hide).
**Where:** **Capture** > **Control layouts** > **New** > **New capture control layout**.
| Setting | Notes |
|---|---|
| **Name** | Unique |
| **Control type** | Scan, Scan create new job, Document review, Validation, Verification |
| **Default** | One default per control type; used when a form has no layout; with neither, the ThinClient form uses the built-in layout |
| **Layout type** > **Configure** | Template; black-bordered panel = permanent region (always shown) |
| **Width mode** / **Height mode** | **Fixed** or **Percentage** |
| **Panel type** | **Navigator**, **Fields**, **Image viewer**, **Thumbnails** |
| **Visible**, **Collapsed** | Permanent region not collapsible (bottom of two panels in it can be) |
| **Width** / **Height** | Fixed values are relative units scaled to control size; no Width for docked panels |
| **Error panel** (**Collapsed**, **Height**) | Navigator (Document review) and Fields (other activities) only |
| **Undock on other monitor** (Image viewer only) | **Maximized**, or **Top** / **Left** position |
Undock to a second monitor needs Google Chrome or Microsoft Edge (not Opera or Firefox), HTTPS, site permissions **Pop-ups and redirects** and **Window management** = Allow; for Chrome/Edge 99 and earlier enable Experimental Web Platform features via `chrome://flags/#enable-experimental-web-platform-features` / `edge://flags/#enable-experimental-web-platform-features`; accept the Window Management Permission prompt on first undock.
**Gotchas:** a layout can only be assigned to a form of the same control type. Undocked documents are best viewed in Chrome.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_controllayouts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_controllayout.html

## Ch. 8 Capture: Separation profiles, Bar code and patch code profiles, Control layouts
- Separation profiles: separate documents and place them in folders during scanning.
- Bar code and patch code profiles: expose detected bar/patch codes to the process (set fields, route to reviewers by value).
- Control layouts: capture form layouts for Scan, Scan create new job, Verification, Validation, Document review controls; shareable between forms of the same capture control type only. Panels: Navigator, Thumbnails, Image viewer, Fields; swap, dock, resize, collapse or hide.
**Gotchas:** a layout can only be assigned to a form of the same control type. If a Capture form has an undocked document, the guide recommends the Chrome browser.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
