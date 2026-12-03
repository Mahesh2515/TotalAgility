# Transformation Designer: projects and classification, Recognition (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Managing recognition profiles: default, rename, copy, import, export
- OmniPage zone printer types and content types
- OCR Substitution (common misreads)
- Optimising the handwriting threshold for Mixed Print
- Enable paragraph detection and train paragraphs
- Image cleanup profiles
- Image cleanup methods and layer order
- Work with image cleanup profiles
- Image rotation
- Supported file types and image requirements
- PDF files
- Colour, black-and-white conversion and reset
- Deprecated recognition engines (RecoStar, FineReader)
- Natural Language Processing engine (deprecated)
- Normalize the image source file structure
- Image cleanup: global profile and per-zone cleanup
- Chapter 2: Transformation - Optical Character Recognition (OCR) and Recognition engines

## Managing recognition profiles: default, rename, copy, import, export
**Where:** **Project Settings** > **Recognition** tab > select profile
| Action | Notes |
|---|---|
| **As Default** | Default per profile type: new Advanced Zone Locator zones use the default zone profile; manual recognition of a document set uses the default page profile |
| **Rename** | Rename copies, or mark unused/disabled profiles instead of deleting |
| **Properties** | Modify |
| **Delete** | Confirm |
| **Copy** | Edit the copy |
| **Import** | **Import profile** window, open a profile file |
| **Export** | **Export profile** window, saves an `.rp` file |
Then OK and save the project.

Preconfigured profiles (purpose):
| Profile | Purpose |
|---|---|
| `Mixed Print` | Page: OmniPage page profile plus `OP_HandAlphanum` for mixed hand and machine text |
| `OP_HandAlphanum` / `OP_HandNum` | Zone: hand printed alphanumeric / numbers (OmniPage) |
| `OP_MachineAlphanum` / `OP_MachineNum` | Zone: machine printed alphanumeric / numbers |
| `OMR_Auto_Single` | OMR, Automatic, One checked zone (for example a terms checkbox) |
| `OMR_Auto_Multi` | OMR, Automatic, Many checked zones |
| `OMR_Manual` | OMR, Manual, marks of 20-40% blackness (check marks) |
**Gotchas:** Copy a preconfigured profile before modifying. OCR/OMR type can only be changed for non-default profiles; a default profile's settings window shows a warning.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_SettingaDefaultRecognitionProfile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_WorkWithRecognitionProfiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_PreconfiguredRecognitionProfiles.html

## OmniPage zone printer types and content types
Telling OmniPage the expected font or content in a zone improves accuracy.
| Printer type | Use when |
|---|---|
| Auto | Font unknown; engine chooses |
| Machine print | Proportional machine fonts (Arial, Times New Roman) not in other categories |
| Handprint | Well-formed hand printed block letters |
| OCR-A / OCR-B | Mono-spaced OCR fonts (checks, passports, labels, postal mail); OCR-B is more human-readable |
| Dot 9 Matrix / Dot 24 Matrix | Dot matrix print (for example rental carbon copies); clear if not expected to speed recognition |
| MICR CMC-7 | Check MICR (Spain, Mexico, France); 0-9 plus five control symbols: internal, terminator, amount, routing, not used |
| MICR E-13B | Check MICR (US, Canada, Puerto Rico, Panama, UK); 0-9 plus transit, amount, on-us, dash; add ⑆ ⑈ ⑇ ⑉ to **Additional Characters** in the OmniPage zone profile |

- FineReader profiles with several printer types map to one most appropriate OmniPage printer type: review it.
- Content types for zones: Alphanumeric (includes accented/diacritic characters such as ä ö è ñ ç ê; depends on configured languages) and Numeric. Numeric and amount content types recognize `#'*,./`, `+<=>`, `0123456789`, `ERUX` and € (currency symbol depends on the Countries setting).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_RecognitionandPrintType.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_OmniPagePrinterTypeMappingsforDeprecatedEngines.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_RecognitionContentTypesforZones.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_AlphanumericContentType.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_NumericandAmountContentTypes.html

## OCR Substitution (common misreads)
Project-wide list that replaces commonly confused characters (O/0, I/1), mainly for amounts.
**Where:** **Project Settings** > **Recognition** tab > **OCR Substitution**; add rows with **If OCR reads this** and **Replace it with** > **Add**; **Delete** removes a row; OK, save project.
**Gotchas:** Applied to a field only when its format locator has **Use OCR substitution** selected. Also used by OmniPage zone **Prohibited Characters** replacement.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_SubstitutingCommonOCRMisreads.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddOmniPageZoneRecognitionProfile.html

## Optimising the handwriting threshold for Mixed Print
1. Add a Mixed Print page profile.
2. In the Documents window List View, add a set of handwritten documents; right-click subset > **Recognize** > the Mixed Print profile.
3. **Save Selected Documents** to store results.
4. Right-click a document > **Open in XDoc Browser**; the XValues object shows `PercentageHP_Page<ZeroBased-PageNr>:<percentage 0-100>`.
5. Repeat with a machine-print representative document; average the values.
6. Set **Minimum hand printed area for hand print recognition** in the profile accordingly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_DetermininganOptimizedThresholdforHandwrittenText.html

## Enable paragraph detection and train paragraphs
**Where:** **Project Settings** > **Recognition** tab > **Paragraph Detection** (right-hand side) > **Paragraph Detection Settings**

| Setting | Default | Notes |
|---|---|---|
| **Execute paragraph detection during recognition** | Not stated | Required for paragraph classification with the Classification Locator or script |
| **Vertical spacing** | 1.0 | Higher = tighter line spacing within detected paragraphs; lower finds paragraphs with wider line spacing |
| **Horizontal spacing** | 1.0 | Higher = smaller gaps between detected columns; lower finds widely spaced columns |
| **Indentation** | 1.0 | Higher = smaller indentation detected; lower allows larger indents |

Training paragraphs: in the Document Viewer, with paragraphs detected on the page and a class selected in the Project Tree, select or lasso paragraphs > shortcut menu **Save as training text for selected class**. A new *.xdc training sample (named after the original) is added to that class's training set containing the OCR results of the selected paragraphs only; it can be edited in the Document Viewer to fix recognition errors.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_EnableParagraphDetection.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_TrainParagraphs.html

## Image cleanup profiles
Image cleanup removes speckles, smudges, lines, grids and other marks before extraction, on a whole document or a zone.
**Where:** **Project Settings** > **Image Cleanup** tab (global profiles). Global profiles are selectable in an Advanced Zone Locator; local profiles are defined inside an Advanced Zone Locator zone, adding methods on top of a global profile or used alone.
| Button | Does |
|---|---|
| **Add** | New profile. |
| **Delete** | Delete selected. |
| **Copy** | Copy selected (opens Image Cleanup window). |
| **Rename** | Rename. |
| **Properties** | Edit. |
| **Import** | Import an exported profile. |
| **Export** | Export to a .icp file for other projects. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ImageCleanup/c_ManageImageCleanup.html

## Image cleanup methods and layer order
| Method | Use for |
|---|---|
| Advanced Despeckle | Removes blobs (connected pixel groups): background, stray marks, boxes, repeating patterns, images; can detect handwritten mark-up. Can be layered for different sizes. Test widely so you do not remove needed text. |
| Character Smoothing | Fills gaps and removes jagged corners on poor machine print (faxes, low ink); often combined with Smooth + Clean methods. |
| Despeckle | Removes single dots / noise, watermarks. |
| Fill Line Breaks | Repairs gaps in characters on poor scans. |
| Fill Line Breaks and Preserve | Same, and keeps horizontal and vertical lines. |
| Light Thicken Filter | Repairs gaps and expands objects; hand print or cursive. |
| Remove Lines | Removes solid, dotted or dashed horizontal and vertical lines. |
| Smooth and Clean | Removes small structures, smooths edges; may remove adjacent lines. |
| Smooth, Clean and Preserve | As above but preserves lines. |
| Thicken Filter | Thicker than Light Thicken; thin handwriting. |
| Thinning Filter | Removes edges/fine structures; very bold text. |
Layer order: methods in one profile run top to bottom as displayed (reorderable). Layered Advanced Despeckle methods should run in increasing size (smallest element first).
Example combination: despeckle + fill line breaks + light thicken for watermarked documents with light handwriting and heavy machine print.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ImageCleanup/c_ImageCleanupMethods.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ImageCleanup/c_LayerOrder.html

## Work with image cleanup profiles
**Where:** **Project Settings** > **Image Cleanup** tab.
- Add: **Add** opens the profile properties window; inside it **Add** opens **Add Image Cleanup Method**, pick a method, OK, configure it; repeat; order with **Move Up** / **Move Down**; OK.
- Copy rather than modify when a profile suits some documents but not others (original stays available).
- Delete unused profiles (best practice). Rename: **Rename**, type, Enter. Modify: **Properties**, edit, **Close**.
- Import (**Import** > select file > **Open**) and Export (**Export** > **Save**, writes a .icp file) to reuse a profile across projects.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ImageCleanup/t_WorkWithGlobalImageCleanupProfiles.html

## Image rotation
Wrongly oriented documents cannot be classified, so nothing extracts. Rotation happens during classification only (content, layout or both). Options: auto-rotate on full text recognition, auto-rotate in the Layout Classifier, choose how rotated documents are saved (all on **Project Settings** > **General**), script rotation / content restructuring / orientation suppression (Scripting Help), or manual rotation by users in Document Review, Validation or Thin Client Validation.
**Where:** **Project Settings** > **General** tab > **Rotation** group > **Enable automatic rotation for**:
| Option | Default | Behaviour |
|---|---|---|
| Full text recognition | Selected | If recognition finds no characters, the document is rotated and recognised again. |
| Layout Classifier | Cleared | Rotates stepwise by 90° and retries classification. |
**Gotchas:** Project-wide setting; for per-class behaviour suppress orientation detection by script. Engines differ in rotation behaviour: test. With Mixed Print, a hand print page profile can rotate a page only when (1) a page profile (not a zone profile) is used for hand print, (2) **Segmentation result handling** = "Read full page with single profile", and (3) the detected hand print area exceeds the minimum hand printed area threshold; run a classification benchmark to verify.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_ImageRotation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_ConfigureImageRotation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_RotationandMixedPrintRecognition.html

## Supported file types and image requirements
Supported: TIFF (*.tif), JPEG (*.jpg), PNG (*.png), text (*.txt), PDF (*.pdf); mixtures allowed (for example .txt to train content classification, .tif for layout classification, .pdf to test extraction). Colour and black-and-white images are both processed.
| Type | Supported | Not supported / notes |
|---|---|---|
| Images (all) | Size between ISO A6 (105 x 148 mm) and A2 (420 x 594 mm); minimum 96 DPI, recommended 200-300 DPI | Production scan/import resolution should equal the resolution of the samples used for layout classification, trainable group and table locators, or zones. Faxes usually 200 DPI; invoices, forms, mailroom 300 DPI. |
| TIFF bi-tonal | Uncompressed, Fax TIFF G3, Fax TIFF G4 (standard), RLE (not with OmniPage), Packbits | 8-bit indexed (palette) TIFF not supported. Multi-page TIFFs must be split into single pages before processing. Use samples in the scanner's compression format. |
| TIFF 256 grayscale / 24-bit RGB | Uncompressed, TIFF-JPEG | |
| JPEG | 8-bit grayscale and 24-bit RGB, standard and progressive | 32-bit CMYK, Old-JPEG, JPEG2000, JPEG-LS not supported. |
| PNG | 1-bit bi-tonal, 8-bit and 16-bit grayscale, 24-bit and 32-bit RGB, interlaced (ADAM7) and non-interlaced | Alpha channel ignored. |
| Text | ASCII, UTF-8, UTF-16 | Used only to test the Content Classifier. |
| PDF | PDF/A and child formats PDF/A-1a, -1b, -2a, -2b, -2u, -3a, -3b, -3u, PDF/A-4 | See PDF topic. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_FileTypes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_ImageFiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_TIFFImageFiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_JPEGImageFiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_PNGImageFiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_TextFiles.html

## PDF files
- Embedded full text is used directly (no recognition needed) for extraction and content classification.
- Use 300 DPI; other resolutions may give wrong extraction and classification.
- PDF/A 3 embedded files: data is not extracted from them. Email attachments can be converted to PDF/A to keep their information.
- PDFs are already separated into documents, so page delete, split and merge are disabled; rotating pages, reject, move, delete and sticky notes are allowed. Script content restructuring is limited the same way.
- PDFs cannot be used for separation testing; a separation benchmark on a set containing a PDF fails with an error.
- Security restrictions (printing, document assembly, content copying for accessibility, page extraction, commenting, filling form fields, signing, creation of template pages) do not stop extraction.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_PDFFiles.html

## Colour, black-and-white conversion and reset
Colour images and colour PDFs are processed alongside black and white. Image cleanup and zones work only on bi-tonal images, so colour is converted in memory on demand (also when the Document Viewer shows black and white). Zone tests always show results for the black and white image; you can switch between colour and black and white in the Document Viewer (zone mode). The Classification Set needs permanently stored bi-tonal images for layout classification: they are created in a project subdirectory when training runs.
**Where:** **Project Settings** > **General** tab > **Color Conversion to Black and White** group:
| Setting | Default |
|---|---|
| **Contrast sensitivity** | 3 |
| **Noise sensitivity** | 3 |
**Gotchas:** Changing these does not update existing black and white images. Reset: Documents window > Classification Set > **All Documents** subset > **List View** > right-click **Reset Black & White Images** (deletes the existing black and white images), then **Process** tab > **Train** group > **Classification** to regenerate.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_ColorImages.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/c_BlackAndWhiteImages.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/t_ConfigureColorConversion.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/FileTypes/t_ResettingBlackandWhiteImages.html

## Deprecated recognition engines (RecoStar, FineReader)
RecoStar and FineReader are deprecated; projects using their profiles are converted to OmniPage profiles automatically. Languages without an exact OmniPage equivalent are mapped to a similar language with a similar character set (the mapping list itself is not in the page text).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/LanguageandCountrySettings/c_OmniPageLanguageMappingsforDeprecatedRecoStarEngine.html

## Natural Language Processing engine (deprecated)
The Natural Language Processing engine and all its locators are deprecated and will be removed in a future version. It extracts named entities and sentiments for the Named Entity Locator, Sentiment Locator, Summary Locator and Themes Locator, and also performs paragraph detection (Project Settings - Recognition tab).
**Gotchas:**
- Requires a manual NLP engine installation (Installation Guide).
- Several seconds per page: slower than normal recognition.
- Class setting **Extract named entities**: must be selected when a script processes named entities without a locator; with the Named Entity Locator, extraction happens on demand while it is cleared.
- Per class: **Natural Language Processing** group > **Stop Engine** reloads custom files (the engine restarts on demand).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/c_NaturalLanguageProcessing.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/c_SalienceRecognitionEngine.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/t_EditingandCreatingCustomEntities.html

## Normalize the image source file structure
Rewrites source images so each XDocument maps to one TIFF with exactly its pages in its order.
**Where:** Documents window > **Hierarchy View** (only for test or benchmark sets with the default subset selected) > select documents (not pages) > right-click **Edit** > **Normalize Source File Structure** > OK.
**Gotchas:** All images become TIFF. Only image-based XDocuments; TXT and PDF cannot be normalised. Originals are not changed (new files are created, since an image can be shared), but image files not used by any XDocument in the current set are deleted, and XDocuments pointing to deleted images then error. Changed XDocuments and the batch/root folder are saved automatically, including earlier unsaved changes to the subset.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TestingandOptimizingaProject/t_NormalizingSourceFileStructure.html

## Image cleanup: global profile and per-zone cleanup
**Where:** **Project** tab, **Configuration** group, **Project Settings**, **Image Cleanup** tab, **Add** (profile), then **Add** (method) in the **Add Image Cleanup Method** window. Most methods need no settings. Order methods with **Move Up**/**Move Down**; rename the profile optionally.
| Method | Settings (defaults) |
|---|---|
| **Advanced Despeckle** | **Mass (pixels)** min/max (max defaults to 50; 0 ignores), **Proportion (%)** (real characters about 40%, so set the maximum below that; a minimum of about 60% removes larger blobs; 0 ignores), **Width (pixels)**, **Height (pixels)**, **Separation (pixels)**, **Include diagonal connections** (Cleared) |
| **Despeckle** | **Width** 4, **Height** 4 |
| **Remove Lines** Horizontal | **Remove horizontal lines** Selected, **Min run length (mm)** 5.0, **Min line length (mm)** 10.0, **Max line thickness (mm)** 30.0 |
| **Remove Lines** Vertical | **Remove vertical lines** Selected, **Min run length (mm)** 5, **Min line length (mm)** 8.0, **Max line thickness (mm)** 30.0 |
| **Remove Lines** Special | **Remove special horizontal lines** Cleared; **Line types** **Dotted lines**/**Dashed lines** (Cleared), **Min run length (mm)** 6.0, **Min line length (mm)** 14.0 |
Per zone (Advanced Zone Locator): open locator properties and the reference document (Document Viewer zone mode), **Selection Mode**, double-click the zone, **Image Cleanup** tab. **Enable** cleans using background information (requires background removal configured first; its **Test** button appears only when background removal data exists). Then pick a global profile, or **Profiles** (create global), **Copy** (local copy of a global profile), **Properties** (create local). **Test** at the bottom toggles cleaned and original snippet; test the locator to confirm improvement. Examples: Remove Lines for boxed handwriting, Advanced Despeckle for overlapping stamps.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ImageCleanup/t_AddAGlobalImageCleanupProfile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_AddingImageCleanupforaZone.html

## Chapter 2: Transformation - Optical Character Recognition (OCR) and Recognition engines
OCR is the basis for classification and extraction; OCR full text can be stored for indexing and search.
More than 170 languages are supported.
| Engine | Page / zone | Notes |
|---|---|---|
| Azure AI Document Intelligence | Both | Cloud; needs a Microsoft Azure account and API key |
| FormXtra | Zone | Handwriting in a zone; field types for a set group of languages; handwriting type cursive, handprint or boxed handprint |
| OmniPage | Both | Default engine in Tungsten Transformation |
| Tungsten Clarity | Both | Cloud; separate licence required |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
