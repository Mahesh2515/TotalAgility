# Transformation Designer: locators, Catalogue a to l (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Database Locator: overview, exclusion database, search masks
- Format Locator: format definitions
- Format Locator: evaluation (keywords) and general settings
- Invoice Header Locator
- Key-Value Pairs Locator and enabling key-value extraction
- Key-Value Pairs Locator: subfields, keywords, dictionaries, testing
- Line Item Matching Locator: overview, input locators, price calculation
- Chapter 2: Transformation - Bar code recognition

## Database Locator: overview, exclusion database, search masks
Matches the document against records in a fuzzy database; matches are returned as alternatives (for example identify an invoice sender from a supplier database). Data in a relational database must first be imported into a fuzzy database. Extraction type "group": after selecting a database, subfields are created per column and cannot be renamed; then field links or **Create and Assign Fields**. All databases are added via the **Project Settings** window.
**Where:** Database Locator **Properties**. Prerequisites: method added; document set with test documents.
General tab:

| Setting | Default | Notes |
|---|---|---|
| **Select existing database for locator** | none | Mandatory. Matches raise confidence and reduce recognition error impact |
| **Select a database with records that should not be found by this locator (e.g. own addresses)** | none | Exclusion database. Relational Database and Associative Search Database types are not listed (not supported) |
| **Database Settings** | - | Opens Project Settings - Databases tab |
| **Maximum number of alternatives** | 1 | At least 2 recommended if the distance setting is used. With an Associative Search Database (for example over 100,000 records, duplicates or similar records) raising to around 50 can help, at a cost in speed; decide with tests and benchmarks |
| **Minimum confidence** | 40 | Only matches above it are returned |
| **Penalty for empty fields** | 50 | Share of the maximum penalty (= percentage of empty fields in the record) applied: 10 fields, 2 empty, value 50 = 10% |
| **Optimization** | **Improve speed** | **Improve accuracy** not available for a local fuzzy database configured for basic database processing |
| **Maximum distance to concatenate numbers (mm)** | 5 mm | Numbers closer than this are one number (for example phone numbers with spaces) |

Fields tab (auto-filled from the database):
- Field properties: **Field name** (read-only), **Group index** (default Not grouped; geometric relationship between field values), **Distance** (near, very close, same line, medium; default near), **Importance** (normal, low, very low, high, must exist), **Replace** (default selected; return the database value instead of the document text).
- Group properties: **Group name**, **Distance** (default near), **Contained fields**.

Search Masks tab: a search mask is a subset of database fields expected together on a document, so a record can match confidently even when other fields are missing (example: first name + last name + insurance number, or + date of birth, or + street, zip code, city). Matching runs two steps: all words in the specified regions are matched against all selected columns; then confidence is calculated per search mask. **Add** creates a mask with every field selected; clear fields to exclude; optional **All fields mandatory**. **Delete** removes a mask; the last mask cannot be deleted (at least one is required to return results).
Tungsten Automation recommends separate fuzzy databases (same source, different search columns) when one database serves several purposes, such as a Database Locator and a Validation form lookup.
Exclusion database rules:
- Searched first; any result with at least 80% confidence is excluded from the main search. The 80% cannot be changed and is unrelated to the locator **Minimum confidence**; the locator algorithm settings do not apply to it.
- Need not have the same columns as the main database; must have at least three columns; should contain only columns that appear on the document (extra columns make 80% unlikely); fields marked "Field present on document" in **Fuzzy Database Properties** should be physically close together. Confidences of exclusion alternatives are not displayed.
- Only the main database supports field relationships (Fields tab) and search masks; exclusion fields must be close together to be recognised.
- To raise the chance of reaching 80%: **Project** tab > **Configuration** group > **Project Settings** > **Databases** tab > the exclusion database **Properties** > in **Field Names** clear fields not on the document or irrelevant (for example Country when all vendors share one, IDs not printed) > **OK**.
Example: Suppliers database as main, CorporateDetails (own sites) as exclusion; the corporate address is removed and only the supplier record returned.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseLocator/c_DatabaseLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseLocator/c_ExclusionDatabases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseLocator/t_TweakExclusionDatabaseSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseLocator/c_DatabasesandtheDatabaseLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseLocator/c_DatabaseSearchMasks.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseLocator/t_ConfigureADatabaseLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseLocator/t_AddingaDatabaseSearchMask.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/DatabaseLocator/t_DeletingaDatabaseSearchMask.html

## Format Locator: format definitions
Finds values by pattern (regular expressions, simple expressions) or error-tolerant algorithms (Levenshtein, trigram), combined with dictionaries and keywords; no zones; works on full or partial page reads. Several definitions per locator; all matches of any definition are collected; confidence depends on whole-word vs partial match and on keywords. Extraction type "single" (simple field via **Create and Assign Fields**). Open a document set for the class before editing. Order to configure: format definitions, evaluation settings, general settings (**Format Definitions** tab opens by default).
Definition types:
- **Regular expression**: predefined amounts (Amount With Coma, Amount With Dot, Amount With Blank) and dates (Numerical Date DDMM(YY)YY, Numerical Date MMDD(YY)YY, German Date I/II, English Date I-IV). Default expression `\d{1,5}`.
- **Simple expression**: default #[1-5] (number 1 to 5 times). Syntax: # = any digit or the letter O in either case (### matches 123 or O01); @ = any letter; ? = any alphanumeric character; quotes = word start or end ('ABC' matches ABC, not ABCD); [ ] = number or range of repetitions of the previous character (a[1-2] matches a and aa); comma or period = one of the characters . , / \ ?
- **Levenshtein**: finds strings with one or two character errors ("Invoike", "Invoke" for "Invoice"); confidence drops per error, very sensitive to OCR errors.
- **Trigram**: splits into three-character groups; more shared groups = better match; for short phrases, phonetic text, OCR errors.
- Simple expression, Levenshtein and trigram do not support Arabic or other right-to-left text.
Insert sample: for simple expressions (Numeric, Alphabetic, Alphanumeric partials) or for regular expressions (Numbers such as `\d+`, Characters such as `.+`, or a **Dictionary**).
**Configure Dictionaries**: **Dictionary Settings** (choose a dictionary added in Project Settings; entries are located on the document; can also map values, for example month names to 01-12 so "January 3, 2013" returns "01 3, 2013") and **Refresh dictionary**.

Per-definition columns:

| Column | Notes |
|---|---|
| **Use** | Enable or disable a definition (top box toggles all); the docs suggest disabling rather than deleting a weaker format |
| **Format Type** | Changeable; expression kept |
| **Format Expression** | Syntax |
| **Whole Word** | Regex only; lowers confidence for matches inside longer strings (5-digit zip inside an 11-digit phone number) |
| **Ignore Case** | Ignores case. When cleared, alternatives that differ in case are not returned ("Last name" not found for "Last Name") |
| **Ignore Blanks** | Ignores spaces (for example SSN with spaces) |
| **Search Exact** | Regex containing a dictionary only; return only exact dictionary matches ("Janvary" not returned) |
| **Ignore Characters**, **Description**, **Error Description** | Description should include sample matches; error is read-only |

**Test value** field marks matching expressions with a green check while typing.
**Gotchas:**
- OCR substitution and ignoring characters in keywords do not work when a dictionary is added to the same format locator.
- With a dictionary in a regex and **Ignore Blanks** on, spaces wide enough to count as a tab are not ignored; consider adding `\t?`.
- A dictionary must be added to the project (dictionary settings) before inserting it into a definition.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/FormatLocator/c_FormatLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/FormatLocator/c_FormatDefinitions.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/FormatLocator/t_ConfigureFLFormatDefinitions.html

## Format Locator: evaluation (keywords) and general settings
Evaluation settings (buttons **Delete**, **Add**, **Modify**, **Clear**):

| Setting | Default | Notes |
|---|---|---|
| **Ignore these characters** | source reads "!/().:, and ;" (whether the comma is in the set is unclear) | Ignored when matching keywords ("Address:" matches "Address"). Does not work with a dictionary in the same locator |
| **Keyword** | - | Word, phrase or dictionary; lasso words in the viewer to add. Deactivated keywords are not used at runtime |
| **Match each word exactly (not fuzzy)** | Cleared | If any word of the phrase is missing, the phrase is ignored and related alternatives get 0%. Safe on PDFs with embedded text (no recognition) |
| **Match all words as a phrase** | Cleared | Partial phrase match gives partial confidence ("customer number" for "customer order number" loses about a third) |
| **Weight** | 100 | -100% to 100%; negative = stop word (for example "delivery date" at -100% when looking for invoice date). Weights of relevant keywords are summed, capped at 100%. Fuzzy matching finds misspellings |
| **Distance** | Near | **Near** at most 1/12 page width with no word in between; **Medium** at most a third of page width; **Far** only direction counts |
| **Keyword in relation to match** | W, NW, N | Direction of keyword relative to the value; W = same line to the left, E = same line to the right |

General tab:

| Setting | Default | Notes |
|---|---|---|
| **Use results from locator** (**Advanced Settings**) | Cleared | Reuse another locator's results (input must be above this locator in the hierarchy); disables the **Format Definitions** tab. Example: one locator finds all dates, others reuse it |
| **Use OCR substitution** (**Settings for Regular Expressions**) | Cleared | Corrects common misreads (5 vs S); **Define OCR Substitution** opens the **OCR Substitution** window. Not with a dictionary in the same locator |
| **Maximum search tolerance** (**Settings for Non-Regular Expressions**) | 30% | Tolerance = 1.00 - chars(search) / chars(comparison). 0% exact, 100% matches everything. "name": 20% finds "names"; 43% "surname"; 50% "forename" |
| **Maximum word count** | 6 | Multi-word values (123-456-7890 is three words) |
| **Maximum gap between words** | 5 mm | Concatenation limit |
| **Maximum alternative length** | 100 mm | Longer alternatives rejected |

**Gotchas:** the direction list is described as eight directions but the page lists only seven (S missing).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/FormatLocator/t_ConfigureEvaulationSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/FormatLocator/t_ConfigureFLGeneralSettings.html

## Invoice Header Locator
Layout-independent extraction of common invoice header data from the results of four input Format Locators, without per-supplier classes. Header data: Invoice Number, Invoice Date, Order Number, Order Date. Amounts: Invoice Total Amount, Net Value, Tax Amount, Tax Rate, Currency. Define these Format Locators first (formats only, no keywords or regions needed): InvoiceNumbers, OrderNumbers, Amounts, Dates. The locator picks the optimal combination.
Extraction type "group" with a fixed set of subfields created on add; subfields cannot be added, removed or renamed. Fields can be created first and the locator configured later.
**Where:** Invoice Header Locator **Properties** > **Settings** tab (four horizontal tabs). Prerequisite: input locators added and tested.

| Horizontal tab | Setting | Default | Notes |
|---|---|---|---|
| **General settings** | **Support multiple invoices** | Cleared | Only if needed (attachments, copies); may lower quality |
| | **Select formatter for dates** | DefaultDateFormatter | **Formatting** opens Project Settings - Formatting tab |
| | **Select formatter for amounts** | DefaultAmountFormatter | |
| | **Countries** | - | At least one; helps amount calculation; tax rates on Project Settings - Country Settings tab |
| **Locators** | **Invoice number locator**, **Order number locator**, **Date locator**, **Amount locator** | Selected | Choose the input subfield for each; clearing disables related settings. For Amount the page also says no subfield is selected by default |
| | **Minimum confidence** (each) | 50 | |
| **Currencies** | **Abbreviation** / **Result** | - | Map abbreviations (USD, CAD, GBP) to output text (US Dollar...) |
| **Highlighting** | colours | - | Order Number, Order Date, Invoice Number, Invoice Date, Net Amount, Total Amount, Tax |

Keywords: tabs **Invoice Number Keywords**, **Invoice Date Keywords**, **Order Number Keywords**, **Order Date Keywords** (identical). Columns **Keyword**, **Keyword/Dictionary** (default Keyword), **Weight** (default 100). Weights -100% to 100%, summed per alternative and capped at 100%; negative weights as stop words (for example "Order Number" at -100% for the invoice number). Fuzzy, case-insensitive matching of words or phrases. Dictionaries from the Project Settings **Dictionaries** tab can replace long lists; weight a whole dictionary (for example a strong and a weak keyword dictionary).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/InvoiceHeaderLocator/c_InvoiceHeaderLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/InvoiceHeaderLocator/t_ConfigIHLSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/InvoiceHeaderLocator/c_InvoiceHeaderLocatorKeywords.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/InvoiceHeaderLocator/t_AddingaKeywordforanInvoiceHeaderLocator.html

## Key-Value Pairs Locator and enabling key-value extraction
Uses results from a separate pre-trained AI engine that finds keys and their values. Configure pairs as subfields and add keywords per subfield so a pair is found when the key wording differs (Customer Number: Customer No, Policy Number, Account Number, Customer ID...). Keywords can be entered manually or come from a dictionary (useful above ten keywords or for several languages).
Enable per class: select the class in the **Project Tree** > class details > **Key-Value Pairs Extraction** section > **Extract key-value pairs**. When enabled, the specialised recognition (Semantic AI) runs after classification and before locators; predictions are stored as dedicated objects in the XDoc, visible in the **XDoc Browser**, and accessible by script. Repeat for every class that needs it.
**Gotchas:**
- Exporting the locator does not include its keyword dictionaries; export them separately, or the import reports missing dictionaries.
- Works best for Western languages; other languages such as Chinese or right-to-left languages cannot be guaranteed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/c_KeyValuePairLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_EnableKeyValuePairExtraction.html

## Key-Value Pairs Locator: subfields, keywords, dictionaries, testing
The engine returns every pair it finds on documents of the enabled class; subfields select the pairs you want. Any number of subfields per locator (for example name, address, telephone, mobile, emergency contact).
**Where:** Key-Value Pairs Locator **Properties** > **General** tab. Prerequisites: method added; document set with test documents; class-level extraction enabled.

| Column | Default | Notes |
|---|---|---|
| **Subfield Name** | - | Your own name |
| **Keywords** | - | At least one keyword or a dictionary; semicolon-separated list shown |
| **Minimum confidence** | 75% | Threshold for a pair to be returned as confident |

- Add subfield: add/delete/up/down buttons; a new row is editable at once. A subfield without keywords finds nothing (locator has no effect).
- Keywords: Keywords column drop-down > **Edit Keywords** > **Keywords** window > add, edit, reorder > **OK**.
- Dictionary: guidance is a dictionary for ten or more keywords, keywords that change often, or several languages. Pick the dictionary from the Keywords drop-down; if not yet added, **Dictionary Settings** opens Project Settings - Dictionaries tab.
- Testing returns only defined subfields; selected subfield highlighted green, others blue; each subfield lists all alternatives, highest confidence first (expand to see the rest).
Then assign fields or **Create and Assign Fields**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/c_KeyValuePairSubfields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_AddingaSubfield.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_AddSubfieldKeywords.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_AddKeywordDictionary.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/c_KeyValuePairTesting.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_ConfigureAKeyValuePairsLocator.html

## Line Item Matching Locator: overview, input locators, price calculation
Extracts invoice line items and matches them with purchase order data from the ERP system (back-extraction). Designed for standard invoices with column order Quantity, Unit Price, Total; if the first two are swapped it relies on Total, and a warning is shown whenever the order is unexpected.
What it does: uses a database table for purchase order and vendor data; uses input locators for purchase order number and Vendor ID; finds line items based on open purchase orders (including invoices spanning several purchase orders); matches invoice and PO lines; when enabled, generates training data for online learning at runtime.
- As input to a Table Locator it lets the Table Locator find additional columns; results also feed Extraction Online Learning.
- Extraction type "table": the table field can be mapped only after configuration; then **Create and Assign Fields**.
Prerequisites: a database of open purchase orders that is complete, accurate, current (remove fulfilled POs), with columns similar to the ERP's; a matching vendor database if Vendor ID is used.
Input locators: a purchase order number locator is required and success depends on it; if PO results are poor, purchase order discovery finds more records for the same vendor. Adding a Vendor ID locator lets PO numbers be found from all Vendor IDs it returns; a higher Minimum confidence on it returns fewer Vendor IDs.
Price values: Quantity (Q), Initial Unit Price (IUP), Discount Rate (DR), Discount Amount (DA), Tax Rate (TR), Tax Amount (TA); Discount Unit Price DUP = IUP - IUP x DR; Gross Unit Price GUP = DUP + DUP x TR; Initial Total Price ITP = Q x IUP; Discounted Total Price DTP = Q x DUP; Gross Total Price GTP = Q x GUP. Missing tax rate is calculated from tax amount using the selected country's tax rate settings; missing tax amount from rate; missing discount rate from amount and vice versa. Output: global column "Unit Price" = calculated DUP; "Total Price" = calculated DTP.
**Gotchas:** configuration settings of this locator are not in this lane's pages (the configure page belongs to the next part).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LineItemMatchingLocator/c_LineItemMatchingLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LineItemMatchingLocator/c_ThePrinciplesofPriceCalculation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/LineItemMatchingLocator/c_InputLocators.html

## Chapter 2: Transformation - Bar code recognition
Bar code extraction is supported for 1D (linear) and 2D (matrix) types.
- 1D varieties listed: Australia Post 4-state Bar code, Codabar, Code 11, Code 128, Code 32, Code 39,
  Code 39 without start/stop character, Code 93, EAN-13, EAN-8, Extended Code 39, GS1 DataBar Expanded,
  GS1 DataBar Limited, GS1-128 (aka EAN-128 or UCC 128), IATA 2 of 5, Industrial 2 of 5, Interleaved 2 of 5,
  International Standard Book Number (Bookland), Italian Post 25, ITF-14, Matrix 2 of 5, MSI (Modified
  Plessey), Patch Code, PLANET, POSTNET, SCC-14, SSCC-18, UPC-A, UPC-E, USPS OneCode 4-State Customer Bar
  code. (The PDF lays these out in three columns; names were rejoined across line breaks.)
- 2D varieties: Data Matrix, Data Matrix High Accuracy, QR Code, QR Code High Accuracy, PDF417, PDF417
  High Accuracy.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
