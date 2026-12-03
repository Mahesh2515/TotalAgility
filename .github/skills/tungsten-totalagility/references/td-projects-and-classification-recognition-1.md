# Transformation Designer: projects and classification, Recognition (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Black and white (bitonal) conversion of documents
- Recognition concepts (engine, method, profile type, profile; OCR, OMR, XDoc)
- Recognition engines installed and licensing
- Azure AI Document Intelligence recognition engine
- Azure AI Document Intelligence page recognition profile
- OmniPage recognition engine and Asian OCR
- OmniPage page recognition profile
- Tungsten Clarity recognition engine (and Google Vision on-premise)
- Deprecated engines: A2iA, FineReader, RecoStar
- Recognition profile types and global profiles
- Default recognition profiles (created with every project)
- Mixed Print page recognition profile
- Tungsten Clarity page and zone recognition profiles
- FormXtra zone recognition profile (handwriting)
- OMR recognition profile

## Black and white (bitonal) conversion of documents
Shrinks training and test sets by converting documents to black and white.
**Where:** Open any test set, the Extraction Set or the Classification Set in List or Hierarchy view > select documents > ribbon **Documents** tab > **Documents** group > **Convert to Black & White** > save project.
**Gotchas:**
- Irreversible; small quality loss. Train before converting training documents; finish configuration and testing before converting test sets.
- PDFs become bitonal TIFFs; multi-page text-layer PDFs or well-compressed small PDFs may get bigger.
- Not allowed: benchmark sets, protected projects, .txt or protected documents (skipped with a count message).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_BitonalConversions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ConvertTrainingDocumentstoBlackandWhite.html

## Recognition concepts (engine, method, profile type, profile; OCR, OMR, XDoc)
- Recognition engine: third-party software doing OCR or OMR. Method: one engine or a combination (as in the Mixed Page Print profile type). Profile type: determines available engines and properties. Profile: profile type plus engine; several are predefined.
- OCR: whole document must be OCRed before extraction on unstructured content; results stored as an .xdc (XDoc); all later algorithms work on the XDoc. Runtime OCR is on demand only (for example only page 1 if extraction and classification need only page 1).
- OMR: detects presence or absence of a mark; runs on demand only inside an OMR zone's coordinates.
- XDoc: single container of everything collected during processing (its contents are released when processing finishes); binary, read with XDoc Browser; lets Transformation Designer generate recognition results offline for faster testing.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_ManageRecognition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_OpticalCharacterRecognition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_OpticalMarkRecognition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_WhatisAnXDoc.html

## Recognition engines installed and licensing
- Installed automatically: OmniPage; Tungsten Clarity (licence required for testing in Transformation Designer and in production).
- Optional via custom install, separately licensed: FormXtra by Parascript (no licence needed for testing in Transformation Designer; licence needed in production). See the Installation Guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_RecognitionEngines.html

## Azure AI Document Intelligence recognition engine
Cloud recognition engine (multiple ML models, global languages, printed and handwritten, mixed languages even on one line). Usable for page and zone recognition.
**Where:** Credentials configured in Project Settings > **Service Endpoints** tab.
Licensing, two options:
| Option | Billing |
|---|---|
| Tungsten provided volume license | Charged for production use only; configuring and testing in Transformation Designer or DocAI does not decrement it |
| Your own Microsoft endpoint and API key | Microsoft charges every call, including in DocAI and Transformation Designer |
**Gotchas:**
- No language setting in page or zone profiles: the engine detects language itself.
- Not available in a Mixed Print recognition profile.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_AzureAIDocumentIntelligence.html

## Azure AI Document Intelligence page recognition profile
**Where:** Ribbon **Project** tab > **Configuration** group > **Project Settings** > **Recognition** tab > **Page Profile** > **Page Recognition Method** = **Azure AI Document Intelligence**

| Setting | Default | Notes |
|---|---|---|
| **Provider** | Tungsten | Other providers configured in TotalAgility may be listed (Service Endpoints settings) |
| **Word separation characters** | `/:()-#` | |
| **Processing method** | **Page by page** | **Full document analysis** sends the whole document, max 500 pages; required for table detection |
| **Correct split numbers** | Selected | Rejoins numbers split during recognition (for example 32,49) |
| **Remove vertical text** | Selected | Clear to extract vertical/margin text |
| **Store raw JSON results** | Cleared | Saves the Azure JSON response as the `RawEngineData` value of an XDocPage |
| **Use for table detection** | Cleared | Uses the Azure layout model for table detection (better than default Tungsten table detection). Needs **Full document analysis** and a provider that supports the layout model, else error |
| **Fallback profile** | Not stated | Profile used if the Azure endpoint request fails (network problems) |
**Gotchas:** Warning shown if no Tungsten volume license and no endpoint/API key in Service Endpoints. Rename the profile, OK, save the project.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AzureAIDocIntel.html

## OmniPage recognition engine and Asian OCR
OCR engine for page and zone profiles; installed by default.
**Gotchas:**
- Does not support RLE (Run Length Encoded) TIFF images.
- OmniPage Asian OCR (Asian Plus OCR add-on) languages: Traditional Chinese, Simplified Chinese, Japanese, Korean, Thai, Arabic, Hebrew. Each must be set alone or with English only; Arabic recognizes English words only if English is also selected; Arabic has no deskew detection.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_OmniPageRecognitionEngine.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_OmniPageAsianPlusOCRAddOn.html

## OmniPage page recognition profile
**Where:** **Project Settings** > **Recognition** tab > **Page Profile** > **Page Recognition Method** = **OmniPage 2025.1**

**Languages**: any combination; English only by default; header shows selected count. With English plus one other language, the other language gets priority. For mixed-language volumes, pre-sort into separate projects, or classify by language first and use a re-read profile for the dominant language.

**General Settings**:
| Setting | Default | Notes |
|---|---|---|
| **Word separation characters** | `/:()-#` | Chinese/Japanese words need a separator or space after them |
| **Correct split numbers** | Cleared | (Default differs from Azure profile) |
| **Recognition mode** | **Balanced** | **Fast** / **Balanced** / **Accurate** |
| **MRZ Mode** | Not stated | Specialized MRZ engine, Print Type set to OCR-B; other text recognized poorly, use zone recognition for it |
| **Image transfer mode** | **Memory** | **File** passes the file path; image pre-processing is ignored, and the profile cannot be used in a Mixed Print profile (it is removed from any Mixed Print profile that used it, with an error) |

**Dictionaries**:
- **Language dictionary**: spell checking for Brazilian, Catalan, Czech, Danish, Dutch, English, Esperanto, Finnish, French, German, Greek, Hungarian, Italian, Norwegian, Polish, Portuguese, Russian, Slovenian, Spanish, Swedish, Turkish.
- **User dictionary** (default None): one word per line; not guaranteed to replace a misspelling; not supported for Asian Plus OCR languages.
- **Business terms dictionary** (default None): **English Financial Dictionary**; Dutch, English, French, German Medical; Dutch, English, French, German Legal.

**OmniPage Raw Results**: **Provide page elements** (default Cleared); **Scope** **All elements** (default) or **Tables only**; **Data format** XML (default) or JSON.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddOmniPagePageRecognitionProfile.html

## Tungsten Clarity recognition engine (and Google Vision on-premise)
Cloud OCR over the internet for page and zone recognition; needs a separate licence.
- Page recognition, **Recognition mode**: Text mode (text anywhere: photos, street signs, ID cards, business cards, with distortion/glare) or Document mode (classic paper documents and forms).
- Zone recognition: only in the Advanced Zone Locator, using clean zone snippets; fixed-form documents only. Pages with zones are bundled and sent together; one volume licence per page in the bundle.
**Gotchas:**
- Port 443 must be open in the firewall. Data encrypted over HTTPS; cloud services reviewed as PCI DSS 3.2 compliant.
- One volume licence per page each time an internet connection is made, including testing in Transformation Designer: test Clarity on selected images only and OCR other test/training images with another engine.
- Best practice: during configuration run it a few times with no fallback engine to prove connectivity.
- Clarity zone profile cannot be the default recognition profile, a field reread profile, or input to a Mixed Print profile.
- Google Vision via Clarity: authentication is handled by Tungsten licensing services (cloud needs no further setup). On-premise: download your Google project's service account key (JSON), save locally, create registry key `HKEY_LOCAL_MACHINE\SOFTWARE\Wow6432Node\Tungsten\Mobile\AccessTokenClient` with string value `ServiceAccountCredentialPath` = path to the JSON; optional `DebugLogFile` = log path. On-premise speed is your responsibility.

Image size guidelines (not hard limits):
| Format | Guideline |
|---|---|
| TIF/TIFF | max 2.5MB per page, unlimited pages |
| PNG | max 5MB |
| JPG/JPEG | max 1MB at high compression, 3MB at low/normal |
| PDF with encoded images | no file limit; per page the limit of the encoded image type |
Oversize failure: error shown in Transformation Designer; in production logged and the page treated as empty.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_GoogleClarityRecognitionEngine.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_KofaxClarityGoogleCloudVision.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_KofaxClarityImageGuidelines.html

## Deprecated engines: A2iA, FineReader, RecoStar
| Engine | Status and migration |
|---|---|
| A2iA Cursive Page Recognition (DocumentReader) | Deprecated, unsupported. Cursive (A2iA DR 9.1) page profiles auto-convert to an OmniPage page profile with default settings: review them |
| A2iA Zone Locator (FieldReader, CheckReader) | Deprecated. Select the locator, use **Migrate** in the Details pane, per class. CheckReader > Check Locator; FieldReader > Advanced Zone Locator with FormXtra, one FormXtra zone profile per zone |
| FineReader | Deprecated, not installed. Each FineReader profile gets a corresponding OmniPage profile; OCR falls back to it automatically. Deleting the FineReader profile renames the OmniPage fallback to its name and internal IDs, updating locators, profiles, fields (keeps scripts working). Bar Code Locator using FineReader moves to OmniPage. Unsupported languages mapped to a same-character-set language |
| RecoStar | Deprecated, not installed. Same profile treatment as FineReader (OmniPage replacement profile, automatic OCR fallback, delete renames the OmniPage fallback and keeps internal IDs, language mapping). The Bar Code Locator move is stated for FineReader only |
**Gotchas:** Project warning on opening projects using A2iA or FineReader profiles (the RecoStar page does not mention a warning). New profiles cannot use FineReader or RecoStar; add OmniPage profiles for new work.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_CursivePageRecognitionEngine.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_FineReaderRecognitionEngine.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_RecoStarRecognitionEngine.html

## Recognition profile types and global profiles
| Type | What it does |
|---|---|
| Page | Full-page recognition into the XDoc; one engine per profile. Engines: Azure AI Document Intelligence, Mixed Print, OmniPage (default), Tungsten Clarity |
| Mixed print page | Combines two predefined profiles for machine print and handwriting |
| Zone | Recognition of a specified area, on demand during extraction, only with an Advanced Zone Locator |
| OMR | Zonal mark detection; you set how much of the zone is filled when marked |

- Profiles configured on the **Recognition** tab of Project Settings are global and can be selected per class, per field using recognition reread, and per Advanced Zone Locator zone (text, OMR, manual anchors).
- A profile has one type: a profile cannot serve both zone and page.
- Best practice: copy an existing profile and modify the copy rather than editing a shared one.
**Gotchas:**
- PDF with embedded text skips page recognition only when Extended Synchronization Settings are set to "Import text from PDF files" (see Synchronization Tool Help); otherwise PDFs are treated as TIF.
- Zones skip recognition for text PDFs only if **Use PDF text if available** is selected in zone properties.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_RecognitionProfileTypes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_RecognitionProfiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_PageRecognitionProfiles.html

## Default recognition profiles (created with every project)
| Name | Type | Engine | Default for type |
|---|---|---|---|
| `OmniPage` | Page | OmniPage 2025.1 | Yes |
| `Mixed Print` | Page | Mixed Print | |
| `OP_HandAlphanum` | Zone recognition | OmniPage 2025.1 | Yes (handwritten alphanumeric) |
| `OP_HandNum` | Zone recognition | OmniPage 2025.1 | |
| `OP_MachineAlphanum` | Zone recognition | OmniPage 2025.1 | |
| `OP_MachineNum` | Zone recognition | OmniPage 2025.1 | |
| `OMR_Auto_Single` | Zone OMR | OMR | Yes |
| `OMR_Auto_Multi` | Zone OMR | OMR | (multiple mark auto detection) |
| `OMR_Manual` | Zone OMR | OMR | |
The default profile of each type supplies starting settings when you add a new profile of that type. Profiles on deprecated RecoStar or FineReader engines cannot be used; a compatible OmniPage profile is used instead.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_DefaultRecognitionProfiles.html

## Mixed Print page recognition profile
Segments a page into handwritten and machine-printed parts and sends them to two chosen profiles (or one). Use for printed documents with handwritten annotations, handwriting not in fixed zones, signature detection, receipts or prescriptions.
**Where:** **Project Settings** > **Recognition** tab > **Page Profile** > **Page Recognition Method** = **Mixed Print**

| Setting | Default | Notes |
|---|---|---|
| **Machine print page profile** | None | Page profile for machine print |
| **Hand print page or zone profile** | None | Page or zone profile for handwriting |
| **Segmentation result handling** | Read segments with separate profiles | Or Read full page with single profile: picks one profile by share of handwriting; then a hand print page profile works best |
| **Minimum hand printed area for hand print recognition** | 50 | Percentage threshold; slider only with single-profile mode |
| **Remove background** | Cleared | Removes lines |
**Gotchas:**
- Azure AI Document Intelligence cannot be selected here; Tungsten Clarity zone profiles and OmniPage profiles with **File** image transfer mode cannot be used either.
- With a zone profile for handwriting, word separators come from the machine print page profile, or default ` /:()-#` if none.
- Coordinates of handwriting and signature areas are readable from script (Scripting Help topic on detecting a signature).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddingaMixedPrintPageRecognitionProfile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_RecognitionProfileTypes.html

## Tungsten Clarity page and zone recognition profiles
**Where:** **Project Settings** > **Recognition** tab > **Page Profile** (or **Zone Profile**) > recognition method **Tungsten Clarity**

Page profile:
| Group / Setting | Default | Notes |
|---|---|---|
| **Automatic language detection** | Selected | Better than choosing wrong languages |
| **Selected languages** | - | List depends on **Recognition mode**. Chinese, Greek, Hebrew, Japanese, Korean, Thai not supported in Document mode (Text mode only): test both modes or use another engine |
| **Recognition mode** | **Document Mode** | **Document Mode** for paper documents, forms, dense text (invoice, bank letter); **Text mode** for images with little text (photo ID) |
| **Word separation characters** | `/:()-#` | |
| **Correct split numbers** | Selected | |
| **Endpoint for OCR processing** | Global endpoint | Pick the location that suits you |
| **Recognition profile to be used as fallback** | None | Used on network/internet failure, licence server unavailable, unrecognizable bad image, or oversize image |

Zone profile: **Languages**, **Endpoint for OCR processing**, **Fallback Profile** (default None).
**Gotchas:**
- Max image 10MB after encoding and conversion to PNG before sending; per-format guidelines TIF 2.5MB/page, PNG 5MB, JPG 1MB (high compression) or 3MB (low/normal).
- Page recognition cannot be called from script with Tungsten Clarity.
- Zone profile cannot be the default profile, a field reread profile, or Mixed Print input; each use opens an internet connection; licence per page in each bundle.
- Separate licence; port 443 open; one volume licence per page per connection, including testing.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddClarityPageRecogProfile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddClarityZoneRecogntionProfile.html

## FormXtra zone recognition profile (handwriting)
**Where:** **Project Settings** > **Recognition** tab > **Zone Profile** > **Zone Recognition Method** = **FormXtra 8.4**; tabs **General** and **Image Cleanup**.

**General** tab:
| Setting | Default | Notes |
|---|---|---|
| **Field Type** | Alphanumeric | See field type table; drives other settings |
| **Language** | English | English, German, French, Russian, Portuguese (Brazilian), Spanish (Latin American); greyed out if not valid for field type |
| **Writing Style** | **Handprint** | **Cursive** (continuous writing, signatures), **Boxed Handprint** (characters in boxes) |
| **Recognition Mode** | **Default** | **Accurate** / **Fast** / **Default** |

Field types and their extra settings:
| Field Type | Notes | Extra settings |
|---|---|---|
| Alphanumeric, Alpha, Numeric | | User dictionaries, Template, Special Characters |
| Age | Numbers or text like "12 years old"; day/week/month/year abbreviations supported; English, Handprint and Boxed Handprint only | User dictionaries |
| Amount | Space , - . $ allowed; currency symbol not returned; English, Handprint/Boxed only; try Numeric for other currencies | User dictionaries |
| Credit Card Number | Credit cards only (not debit, prepaid, cash); name/expiry need own zones | User dictionaries |
| Date | | User dictionaries, Date Format, Valid Dates |
| First Name (may include middle initial), Middle Name, Last Name | | User dictionaries |
| Full Name | When components cannot be zoned separately | User dictionaries, Name Format |
| Phone Number | | User dictionaries, Phone Format |
| Social Security Number | 0-9, space . - /; not Russian | User dictionaries, Use Checksum, Country |
| Length | Feet/inches with ' and " (3 2, 3-2, 3'2" ...); English, Handprint/Boxed only | User dictionaries |

Field-type-specific settings:
| Setting | Default | Notes |
|---|---|---|
| **User dictionaries** | - | 1-4 ASCII text files, one keyword per line, no whitespace; mandatory for every language other than English |
| **Template** | - | hash = numeral, at sign = letter (not for Numeric), dollar = special symbol, asterisk = any symbol; example: three at signs then four hashes for three letters plus four digits |
| **Special Characters** | - | Comma-separated extras (for example @ for email with Alphanumeric, : for time with Numeric); dashes and periods already part of Alphanumeric |
| **Date Format** | MMDDYYYY | MMMMDDYYYY, DDMMYYYY, DDMMMMYYYY, YYYY, MM, DD, MMYYYY, MMDD, YYYYMMDD, Generic US, Generic European, Unspecified (US, European); some unavailable per language |
| **Valid Dates** | - | **Start Date** / **End Date** range |
| **Name Format** | Not stated | First Last, or Last, First |
| **Phone Format** | [###-]###-#### (optional area code) | ###-###-####, ###-####, ###; US-style only, use Numeric for other countries |
| **Use Checksum** | Cleared | Language must be English when Country is USA, French for all other countries |
| **Country** | USA | |
| **Multiline Mode** | Cleared | Value may span lines (for example address) |

**Image Cleanup** tab: **Remove Noise** (Cleared), **Correct Skew** (Cleared), **Remove Lines** (None; Vertical, Horizontal, Vertical and Horizontal, Vertical and Horizontal Dash Lines), **Remove Boxes and Combs** (None; Box Around Whole Field, Box and Clean Around the Box, Combs, Boxes Around Characters, Spaced Boxes Around Characters).
**Gotchas:** FormXtra licence needed in production (not for Transformation Designer testing).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddFormXtraZoneRecognitionProfile.html

## OMR recognition profile
Detects whether a mark is present in a zone.
**Where:** **Project Settings** > **Recognition** tab > **Zone Profile** > method **OMR** (the page names the list **Page Recognition Method**, default OmniPage)

| Setting | Default | Notes |
|---|---|---|
| **Result Texts**: **Unmarked** / **Marked** / **Unsure** | `0` / `1` / `~` | Values returned |
| **Mode** | **Automatic** | **Manual** overrides engine defaults |
| Automatic: **Same size boxes** | Cleared | All boxes same size |
| Automatic: **Number of zones** | Many checked zones | One checked zone = select one (gender, title); Many = select many |
| Manual, unmarked: **Min. blackness** / **Max. blackness** | 0 / 15 | Percent |
| Manual, marked: **Min. blackness** / **Max. blackness** | 20 / 40 | Percent |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddinganOMRRecognitionProfile.html
