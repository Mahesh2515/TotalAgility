# Transformation Designer: locators, Catalogue a to l (part 1)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Local image cleanup profile for a zone
- Auto Extract Locator (LLM extraction)
- Bar Code Locator: overview, types, orientation, confidence, enhanced engine
- Bar Code Locator: configuration, length, voting between engines
- Check Locator: overview, amounts, test results, configure
- Check Locator: country-specific settings
- Classification Locator
- Database Evaluator

## Local image cleanup profile for a zone
Same technique whether starting from a copy of a global profile or from scratch.
1. Locator properties > open the reference document (**Document Viewer (zone mode)**).
2. **Selection Mode**, double-click the zone, **Image Cleanup** tab, **Properties** (opens **Image Cleanup Local Properties**).
3. **Add** > choose a method in **Add Image Cleanup Method** > **OK**. A before/after snippet shows; add methods until the **After running cleanup** area improves; **OK**.
4. Optional **Test** on the tab (press again for the original image); then **Test** in the locator properties to check extraction; save.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_CreatingaLocalImageCleanupProfile.html

## Auto Extract Locator (LLM extraction)
Uses a large language model with natural language descriptions per subfield; no scripts or training. The LLM connection is configured in TotalAgility and needs an API key for the LLM provider. Extraction type "group"; no subfields at creation, so configure first, then field links or **Create and Assign Fields**.
- Only one Auto Extract Locator per class is recommended (fewer LLM calls, less time and cost).
- A descriptive field name alone (for example "Invoice Number") may work; add a description if results are wrong.
- Can return inferred values (for example document language from the first few words).
- Works best for Western languages; results for others such as Chinese or right-to-left languages cannot be guaranteed.
- Check boxes: simple scenarios only (yes/no, optional selections). For complex check boxes or tables of check boxes, use an Advanced Zone Locator with OMR groups and zones.
**Where:** Auto Extract Locator **Properties**.

| Tab / setting | Default | Notes |
|---|---|---|
| **General**: **Subfield Name** | - | No spaces allowed |
| **General**: **Description** | - | If empty, the field name is used (not ideal). **Edit** opens **Description for Subfield** |
| **General**: add/delete/up/down buttons, **Search** filter, double-click to edit | - | |
| **Settings**: **Some values located in table** | Cleared | |
| **Settings**: **Number of pages** | 10 | Limits pages processed and recognised (50-page doc at 15 = OCR on first 15 only). More pages = more volume licence consumption |
| **Settings**: **Provider** | Tungsten | LLM provider list maintained in TotalAgility; overrides **Generative AI Provider for Extraction** on **Project Settings** > **Service Endpoints**; **Refresh** reloads the list. Provider setup is in Advanced Studio Help |

Test: open a test document in the **Document** pane, **Test** (results per subfield, highlighted). **Close** saves.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AutoExtractLocator/c_AutoExtractLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AutoExtractLocator/t_AddAutoExtractLocator.html

## Bar Code Locator: overview, types, orientation, confidence, enhanced engine
Extracts bar code data (printed or stickers/stamps); finds the most common types automatically, even rotated or inverted. Extraction type "single": map to a simple field with **Create and Assign Fields** (can be done before configuring).
**Gotchas:** if recognition is suppressed for pages via script, bar code recognition (and so this locator) is suppressed too (see Scripting Help).
Types: pick the correct type to improve results, or use **Auto detect**. 1D: Australia Post 4-state Bar code, Codabar*, Code 11, Code 128*, Code 32*, Code 39*, Code 39 without start/stop character, Code 93*, EAN-13*, EAN-8*, Extended Code 39*, GS1 DataBar Expanded, GS1 DataBar Limited, GS1-128* (aka EAN-128 or UCC 128), IATA 2 of 5, Industrial 2 of 5, Interleaved 2 of 5*, International Standard Book Number (Bookland)*, Italian Post 25, ITF-14, Matrix 2 of 5, MSI (Modified Plessey), Patch Code, PLANET, POSTNET, SCC-14*, SSCC-18*, UPC-A*, UPC-E*, USPS OneCode 4-State Customer Bar code. 2D: Data Matrix*, Data Matrix High Accuracy, QR Code*, QR Code High Accuracy, PDF417*, PDF417 High Accuracy. (* = included by **Auto detect**; to use others, clear **Auto detect** and pick manually.)
- High Accuracy variants use a separate recognition engine: slower, more accurate.
- With **Auto detect** cleared you cannot select both Code 39 and Code 39 without start/stop character, nor both a 2D type and its High Accuracy variant.
- Binary bar codes are not supported.
Orientation: found regardless of orientation; you can specify orientation to help detection.
Confidence: bar codes are found or not, never partly misread. One bar code on the document = 100%; several = each 50%, and the first encountered is usually the result. To isolate: restrict type, restrict length, or use Regions (best when position is consistent).
Enhanced Bar Code engine: corresponds to TotalAgility separation bar code recognition; bar code data saved at separation is reused by the locator and compared with OmniPage results, highest confidence wins. Patch codes not supported. Separation must use the **Bar Code and Patch Code** method with **Bar Code Separation** set to Yes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/c_BarcodeLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/c_BarCodeTypes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/c_BarcodeOrientation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/c_BarCodeConfidence.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/c_EnhancedBarCodes.html

## Bar Code Locator: configuration, length, voting between engines
**Where:** Bar Code Locator **Properties**. Prerequisites: locator method added; document set with suitable test documents.
General tab:

| Setting | Default | Notes |
|---|---|---|
| **Bar Code Recognition Engines** | **OmniPage** | Or **Enhanced Bar Code** or **OmniPage and Enhanced Bar Code**. The last enables voting when both engines find a code at the same coordinates: **Use OmniPage result**, **Use Enhanced Bar Code result**, **Use Both results** (voting by script) |
| Restrict length | Cleared | Filters results by length (in the **Length** group) |
| Min. length | 5 | Only with Restrict length; filters results |
| Max. length | 10 | Only with Restrict length |

Settings tab:

| Setting | Default | Notes |
|---|---|---|
| Bar Code Type | Auto detect | At least one type required. Auto detect hurts performance and accuracy and covers only a subset; the docs advise specific types plus page number or region. When Auto detect is on, other types are unavailable. Only one of Code 39 / Code 39 without start/stop character |
| Min. length to avoid 1D misrecognition | 3 | Shorter bar codes are never recognised (unlike General tab Min. length, which filters after recognition) |
| Enable 1D bar code checksum | Cleared | Reduces misinterpretation errors |
| Remove 2D bar code noise on image | Cleared | |
| High Accuracy | Selected | Prioritises accuracy and lists high accuracy types. Clearing reverts selected high accuracy types to normal ones (Data Matrix High Accuracy to Data Matrix, PDF417 High Accuracy to PDF417, QR High Accuracy to QR) |

- Multiple bar codes in multiple locations: the docs recommend a separate Bar Code Locator per bar code, restricted by page and region.
- Test tab shows type, confidence, value and page per recognised code. Optional regions. Then assign fields or **Create and Assign Fields**.
- Length guidance: for 1D codes with OmniPage, use the Settings tab **Min. length to avoid 1D misrecognition**; for several 2D codes, use the General tab length settings (works with any engine).
- Changing type: clear **Auto detect** (the change-type page says on the **General** tab; the configure page puts **Bar Code Type** on the **Settings** tab; see Gaps), select types, test, save.

Voting (needed only when both engines are used and both find a bar code at the exact same location; test each engine first):

| Voting method | Effect |
|---|---|
| Use the OmniPage result | OmniPage 100%; Enhanced result lowered to max 50% if texts differ; if texts match only OmniPage returned. Use if OmniPage extracts more in testing |
| Use the Enhanced Bar Code result | Mirror of the above for Enhanced |
| Use both results | Both returned at 50%; vote in script |

Script sample (VB-style, `Document_AfterLocate` event): for locator "BarcodeLocator" with more than one alternative, it loops the alternatives and sets `Confidence = 1.0` on the alternative whose `BarcodeSource` is "EnhancedBarCode" when `pXDoc.ExtractionClass` is "INVOICES", else on the "OmniPage" one. `BarcodeSource` is a string property on the alternative: "EnhancedBarCode", "OmniPage" or "" (empty).
**Gotchas:** Enhanced Bar Code is processed during production only, so design-time results may differ from runtime with Enhanced settings. The sample loop runs from 0 to the alternatives Count (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/c_BarCodeVoting.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/t_ConfigureABCL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/t_ChangingtheBarCodeType.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/BarcodeLocator/t_SpecifyingBarCodeLengthRestrictions.html

## Check Locator: overview, amounts, test results, configure
Returns many check fields from one locator (amount, date, payee, account and check numbers). Extraction type "group"; no subfields until configured; each selected setting creates its subfields automatically; subfields cannot be renamed. Then field links or **Create and Assign Fields**.
**Where:** Check Locator **Properties** > **Settings** tab > choose **Country** first (settings vary by country), configure, open a test document in the **Document** pane, **Test**, **Close**.
Amount subfields: `CAR`, `LAR`, `CROSS`, `CAR_LAR_MISMATCH`. CROSS cross-references CAR and LAR (may have higher confidence than CAR when LAR agrees; falls back to CAR if LAR not extracted); the docs recommend mapping CROSS. `CAR_LAR_MISMATCH` is for testing only: value "Mismatch Test Score" means CROSS confidence was lowered by mismatch severity. With **Enable advanced accuracy**, only CAR and LAR are extracted (no CROSS, no mismatch); map CAR.
Example mappings: amount = `CROSS` (or `CAR` with advanced accuracy), check number = `CHECK_NUMBER`, account number = `MICR_ACCOUNT_NUMBER`, date = `DATE`, payee = `PAYEE`. Use `FIELD_USABILITY` and `IMAGE_USABILITY` results to drive further processing (for example extract a readable endorsement; script extra image preprocessing when image usability values are high). Test Results tab: click a name to see the value highlighted green.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_CheckLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_CheckLocator_Amounts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_TestResultsforChecks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/t_ConfigureACheckLocator.html

## Check Locator: country-specific settings
Supported countries (from the A-F and I-U tables): Argentina, Australia, Brazil, Canada, Chile, Colombia, Dominican Republic, Ecuador, France, India, Italy, Malaysia, New Zealand, Papua New Guinea, Portugal, Puerto Rico, United Kingdom, United States. Each table says settings not included in it are not supported by any of its countries.

Countries A - F (c_AFCountries.md):

| Setting | Argentina | Australia | Brazil | Canada | Chile | Colombia | Dominican Republic | Ecuador | France |
|---|---|---|---|---|---|---|---|---|---|
| Enable detection of image defects | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Enable usability detection for fields | no | no | yes | no | no | no | no | no | yes |
| Recognize amount | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Recognize MICR line | yes | no | yes | yes | yes | yes | no | yes | yes |
| Recognize date | no | no | yes | yes | no | no | no | yes | yes |
| Recognize top line | no | no | yes | no | no | no | no | no | no |
| Recognize place of issue | no | no | yes | no | no | no | no | no | no |
| Recognize payor ID | no | no | yes | no | no | no | no | no | no |
| Recognize cashing restrictions | no | no | no | no | yes | no | no | no | no |
| Recognize payor block | no | no | no | no | no | no | no | no | yes |
| Recognize RLMC | no | no | no | no | no | no | no | no | yes |

Countries I - U (c_IUCountries.md):

| Setting | India | Italy | Malaysia | New Zealand | Papua New Guinea | Portugal | Puerto Rico | United Kingdom | United States |
|---|---|---|---|---|---|---|---|---|---|
| Enable detection of image defects | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| Enable advanced accuracy | no | no | no | no | no | no | no | no | yes |
| Enable usability detection for fields | yes | no | no | no | no | no | no | no | yes |
| Stream mode | no | no | no | no | no | no | no | no | yes |
| Document type hint | no | no | no | no | no | no | no | no | yes |
| Transport mode | no | no | no | no | no | no | no | no | yes |
| Recognize amount | yes | no | yes | yes | yes | yes | yes | yes | yes |
| Recognize MICR line | yes | yes | yes | no | no | no | yes | yes | yes |
| Recognize date | yes | no | yes | no | no | no | no | no | yes |
| Recognize payee | no | no | no | no | no | no | no | no | yes |
| Recognize check number | no | no | no | no | no | no | no | no | yes |
| Recognize account number | yes | no | no | no | no | no | no | no | no |

Neither table lists **Recognize document type**, while the settings page says it is available for all countries except Italy. The I-U table marks **Recognize date** as supported for Malaysia, while the settings page lists the Date group for the United States, Brazil, Canada, Ecuador, France, and India only. The Availability column below is what the settings page states.

| Setting | Availability (settings page) | Default / notes |
|---|---|---|
| **Country** | - | United States |
| **Enable detection of image defects** | All countries | Cleared. Returns many `IMAGE_USABILITY_FRONT` / `IMAGE_USABILITY_BACK` values; higher values can interfere and may call for more cleanup |
| **Enable advanced accuracy** | United States only | Cleared. Different extraction method, no CAR/LAR cross-validation; hides **Stream mode** and **Transport mode**. Test with and without |
| **Enable usability detection for fields** | United States, Brazil, France, India | Cleared. Adds FIELD_USABILITY fields (vary by country) |
| **Stream mode** | Not stated | **Personal** (99.5% personal), **Personal and Business**, **Personal, Business and Deposit Slips**, **All** (default) |
| **Document type hint** | Not stated | **Unknown** (default), **Money Order**, **Not Money Order**, **Deposit Slip** (recommended for boxed custom amount fields), **Business**, **Internal** |
| **Transport mode** | Not stated | 7780 (default), 3890, E Series (scanner hardware) |
| **Recognize amount** | All except Italy | Several amount subfields |
| **Recognize MICR line** | All except Australia, Dominican Republic, New Zealand, Papua New Guinea, Portugal | With two MICR lines, the bottom one is read |
| **Recognize date** | United States, Brazil, Canada, Ecuador, France, India | Dates within 3 months of processing date; any format, converted to standard. **Use current date** or **Use custom reference date** for older checks |
| **Recognize top line** | Brazil | Top character group (bank, agency, account, serial, internal number) as one value; not highlighted |
| **Recognize place of issue** | Brazil | Left of the date; not highlighted |
| **Recognize payor ID** | Brazil | Account holder ID under the signature line |
| **Recognize account number** | India | Reads front (machine print) and back (hand print); not highlighted |
| **Recognize payee** | United States | Works best with a dictionary; **Dictionary** is then mandatory: ASCII text file, one keyword per line, no spaces or other white space. **Dictionary coverage** default 0% (expected share of checks whose payee is in the dictionary) |
| **Recognize payor block** | France | Name and address block; not highlighted |
| **Recognize RLMC** | France | Recomposition de la Ligne Magnétique number, lower right in parentheses; not highlighted |
| **Recognize check number** | United States | Cleared; top-right number |
| **Recognize cashing restrictions** | Chile | Cleared. Subfields value 1 or 0: `CASH_RESTRICTION_DEPOSIT_ONLY` (two vertical parallel lines), `CASH_RESTRITION_NO_ORDER` ("o al portador" struck out), `RESTRICTION_PAYEE_ONLY` ("a la orden de" struck out) |
| **Recognize document type** | All except Italy | Values depend on country |
| **Required Licenses** | - | May need Check Processing Worldwide, Check Usability, Check Processing US High Accuracy, depending on selections |

Field usability by country (Text value; closer to 100 = more confident; -1 = extraction error for US):
- United States: per front field `FIELD_USABILITY_<FIELD>_PRESENCE`, `FIELD_USABILITY_<FIELD>_READABILITY`, `FIELD_USABILITY_<FIELD>_ISHANDPRINT`; back-side `FIELD_USABILITY_<FIELD>_ENDORSEMENT_PRESENCE`, `FIELD_USABILITY_<FIELD>_ENDORSEMENT_READABILITY`, `FIELD_USABILITY_<FIELD>_ENDORSEMENT_ISHANDPRINT`.
- Brazil: presence only (`FIELD_USABILITY_<FIELD>_PRESENCE`). France: presence only, including the back-side endorsement.
- India: a single `CTS_COMPLIANCE` value.

Document type values: United States 0 Unknown (default), 1 Personal, 2 Business or cash ticket, 3 Deposit slip, 4 Money order, 5 IRD personal, 6 IRD business, 7 Travelers check, 8 Business check, 9 Internal document, 65540 Not a money order, gift check, or travelers check. Other countries: 0 Unknown, 1 Check, 2 Business or cash ticket, 3 Deposit slip.
Endorsements (back side), only these countries:
- United States: scan horizontal with the endorsement signature on the right; clear **Enable automatic rotation for values** in **Project Settings** > **General** tab; test thoroughly.
- France: nothing extracted from the back, but usability detection shows whether an endorsement is present; script further processing.
- India: account number on the back; scan horizontal with account number upright; test thoroughly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_CountrySpecificSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_AFCountries.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_IUCountries.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_CountryUsabilityDetectionforFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_DocumentTypesByCountry.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_CheckEndorsements.html

## Classification Locator
Uses the classification scheme of a separate, externally defined and trained TotalAgility project to add classification results as locator alternatives (multi-view and multi-topic classification). Use cases: document language; product group per order line (train the external project with the product database). Extraction type "single" (map to a simple field via **Create and Assign Fields**).
**Where:** Classification Locator **Properties** > **General** tab. Prerequisite: the classification project exists.

| Setting | Default | Notes |
|---|---|---|
| **Referenced project file** | - | A copy (without images) is stored in the current project's data files and used at processing |
| **Automatic update from project file** | Cleared | Transformation Server checks the original and updates the copy if newer; both must be accessible in production. Select only if the referenced project is updated regularly |
| **Classification Mode** | **Complete document (text only)** | Ignores hierarchical rules (subtree, default results); text can be limited to regions or pages |
| | **Line by line (text only)** | Each line classified, returned as alternatives sorted by confidence with coordinates and highlights |
| | **By Paragraph (text only)** | Honours chapter/section numbers and lists |
| | **Complete document (hierarchical)** | Layout and text classification per the referenced project's settings; regions decide OCR pages; no locator default result (the referenced project's default is used); final result may have low confidence |
| **Min. confidence** | 70 | Results below are not returned |
| **Set classification result to 100%** | Selected | Hierarchical mode only; final result always 100% so it is distinguishable |
| **Min. words in a paragraph** | 20 | By Paragraph mode only |
| **Result Mode** | **Single topic** | **Multi topic** returns a semicolon-delimited list of best classes |
| **Max. number of results (0 = all)** | 5 | |
| **Default result** | None | Only with Complete document (text only); for example "Unclassified"; none = no value |

**Gotchas:** the Classification Locator does not support script execution, so classification results cannot be adjusted by script; the modes do not run scripts, even classification scripts. It only classifies; it does not extract.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ClassificationLocator/c_ClassificationLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ClassificationLocator/t_ConfigureClassLoc.html

## Database Evaluator
Finds the database record matching data from other locators' subfields (unlike the Database Locator, which matches full-page or region recognition text). Commonly fed by an Advanced Zone Locator; most useful for hand-printed forms with poor full-page recognition. Extraction type "group": subfields are created automatically per database column after selecting a database; they cannot be renamed. Then field links or **Create and Assign Fields**.
**Where:** Database Evaluator **Properties**. Prerequisites: method added; document set with test documents.
General tab:

| Setting | Default | Notes |
|---|---|---|
| **Select database** | None | **Database Settings** opens Project Settings - Databases tab |
| **Assign Locators to Database Fields** | - | **Database Field** auto-filled; choose a subfield in **Locator**. Subfield must be in the same class or a parent class |
| **Evaluation type** (per row, in **Properties for Field <field>**) | **No match required** | **Exact match required** (any small difference fails; for sensitive fields), **Partial match required** (tolerates poor extraction; the docs say Exact match required should be used for values of 4 characters or fewer) |
| **Replace with database value** (per row) | **Always allow** | **Never allow**, **Allow by partial match** (replace only if enough characters in common, "plue" to "blue" but not "red" to "blue"), Always allow replaces even with an empty or totally different database value |

Advanced tab:

| Group | Setting | Default |
|---|---|---|
| **Requirements for Single Fields** | Min. confidence / Min. distance | 60 / 10 |
| **Requirements for Complete Record** | Min. confidence / Min. distance | 60 / 10 |

Min. distance = required confidence gap between first and second match.
Test: shows one alternative (the matched record) with field confidences. Not matched = input values returned; matched = database or input values per replacement settings.
Worked example (AZL subfields): First Name Partial match required ("J." vs "John", not "David"); Middle Name No match required; Last Name and Social Security Number Exact match required.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseEvaluator/c_DatabaseEvaluator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseEvaluator/t_ConfigureaDatabaseEvaluator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseEvaluator/t_MappingDatabaseFieldstoLocatorSubfields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseEvaluator/t_SpecifyingtheCriteriaNeededtoMatchaDatabaseRecord.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseEvaluator/t_SpecifyingtheDataReturnedbytheDatabaseEvaluator.html
