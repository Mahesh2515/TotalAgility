# Transformation Designer: locators, Zone

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Document Viewer (zone mode) for the Advanced Zone Locator
- FormXtra recognition engine (handwriting zones) and language/writing-style support
- Zone recognition profiles: Azure AI Document Intelligence and OmniPage
- Advanced Zone Locator (overview)
- Advanced Zone Locator: Registration tab
- Advanced Zone Locator: General tab (reference and sample documents)
- Zones and the Document Viewer (zone mode)
- Manual zone recognition and the Zones tab
- Zone properties (configure an existing zone)
- OMR group zones, copy for voting, duplicate zones
- Anchor zones and manual anchoring
- Text and locator anchors: recognition profile and input locator rules
- Add a manual anchor (anchor properties)
- Anchor maintenance: move, resize, map, hide, view mappings
- Advanced Zone Locator: Subfields tab (add, combine, best result)
- Zone Wizard (automatic zone recognition)
- Advanced Zone Locator: field confidence and testing zones

## Document Viewer (zone mode) for the Advanced Zone Locator
Available only while Advanced Zone Locator properties are open; reverts to default mode when they close.
| Toolbar item | Notes |
|---|---|
| **Previous Document**, **Next Document**, **Previous Page**, **Next Page**, **Zoom In**, **Zoom Out**, **Best Fit** | Navigation. |
| **Copy Zone** / **Paste Zone** | Enabled when at least one zone is selected / a zone is on the clipboard. |
| **Selection Mode** | Select zones and anchor zones; drag a rectangle for multi-select. |
| **Add Text Zone**, **Add OMR Zone**, **Add Anchor** | Draw zones on the reference document. |
| **Add OMR Group Zone** | Draw around two or more OMR zones to output one result (e.g. several check boxes). |
| **Remove Background** | Removes background to improve zonal recognition; needs five unique sample documents including the reference document. Default: Cleared. |
| **Displays zones with registration applied** | Turns registration on/off in test mode; anchors are processed before recognition. |
| **Show Black and White Image** | Color to black and white. |
| **Document Set** | Reference Document / Test Documents / Sample Documents. |
**Gotchas:** zones can be added, modified or configured only on the **Reference Document**; test and sample documents only test zones. If the viewer was already open, switch it to the Reference Document.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/r_ZoneViewer.html

## FormXtra recognition engine (handwriting zones) and language/writing-style support
Zone recognition profile for handwritten text: choose field type, language and writing style (cursive, handprint, boxed handprint), with image cleanup settings. Replaces the deprecated A2iA Zone Locator FieldReader functionality.

Field types available per language (all six languages = English, German, French, Russian, Portuguese (Brazilian), Spanish (Latin American)):
| Field type | Languages |
|---|---|
| Alphanumeric, Alpha, Numeric, Credit Card Number, Date, First Name, Middle Name, Last Name, Full Name, Phone Number | All six |
| Social Security Number | All except Russian |
| Age, Amount, Length | English only |

Writing style restrictions (from the writing-style table): Age, Amount and Length (English) support Handprint and Boxed Handprint but not Cursive; every other available field type/language combination supports all three styles.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_FormXtraRecognitionEngine.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_FormXtraZoneFieldTypeLanguageSupport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_CursiveWritingStyleFieldTypeAndLanguageSupport.html

## Zone recognition profiles: Azure AI Document Intelligence and OmniPage
Zone engines offered: Azure AI Document Intelligence, OmniPage, FormXtra (plus OMR and Tungsten Clarity, covered in their own topics). Zone recognition runs on demand in extraction, only with an Advanced Zone Locator.
**Where:** **Project Settings** > **Recognition** tab > **Zone Profile** > **Zone Recognition Method**

Azure AI Document Intelligence zone profile: only **Fallback profile** (used when the endpoint request fails).

OmniPage zone profile (**OmniPage 2025.1**): **Languages** (English only by default; Asian Plus OCR adds languages), then:
| Setting | Default | Notes |
|---|---|---|
| **Character Type** | All | All / Numeric / Alphabetic |
| **Recognition Mode** | Not stated | **Fast** / **Balanced** / **Accurate** |
| **MRZ Mode** | Not stated | OCR-B forced; put non-MRZ text in a separate zone with another profile |
| **Case Conversion** | **Auto Case** | **Small Case**, **Capital Case**; disabled for Numeric; not for Asian languages |
| **Prohibited Characters** | - | Non-delimited, case-sensitive, literal (no ranges: `A-F` means A, -, F). Applied after case conversion; replaced with `^`, or with the OCR substitution if one is defined |
| **Additional Characters** | - | Comma-separated extra accepted characters, for example MICR E-13B symbols ⑆ ⑈ ⑇ ⑉, or missed accented characters |
| Printer Type | Auto | One or more of Auto, Machine Print, Handprint, OCR-A, OCR-B, Dot 9 Matrix, Dot 24 Matrix, MICR CMC-7, MICR E-13B |
| Dictionaries | None | Same **Language dictionary**, **User dictionary**, **Business terms dictionary** options as the OmniPage page profile |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/c_ZoneRecognitionProfiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddAzureAIZoneRecognitionProfile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Recognition/t_AddOmniPageZoneRecognitionProfile.html

## Advanced Zone Locator (overview)
Extracts data that sits in a consistent position across all documents of a class (structured documents such as forms). Zones are configured on a reference document; at runtime each zone is read character by character. It is the only locator that performs its own recognition instead of reusing full-page recognition results.
- Each zone can use its own recognition zone profile (hand print, machine print, alphanumeric, character subsets) and its own image preprocessing (cleanup) profile.
- Zone registration (positioning zones precisely): automatic registration works well for documents with significant background structure and is the stated best practice whenever possible; manual anchors for drop-out colour forms or poor background structure (more setup, more control).
- Configure the **General** tab first, although tabs can be selected in any order.
- Extraction type is "group": each zone corresponds to a subfield. Create simple fields per subfield via the individual links, or all at once with **Create and Assign Fields**.
**Gotchas:**
- Projects from earlier versions using the old Zone Locator are converted automatically to the Advanced Zone Locator when opened.
- No default value can be set for a zone; if nothing is found the field is empty.
- Confidence levels in **Field Settings** for a field populated by an Advanced Zone Locator subfield are ignored; the field is filled regardless of thresholds.
- Subfields: each zone produces one subfield, each can be mapped to its own field.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_AdvancedZoneLocator.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_AdvancedZoneLocatorSubfields.html

## Advanced Zone Locator: Registration tab
Registration compensates for shifted, stretched and skewed documents globally, without you naming page features. Manual anchors are the alternative where you define the features.
**Where:** Advanced Zone Locator - Registration tab, setting **Registration Type**.

| Registration Type | Use |
|---|---|
| **None** | Only manual anchors are used, or no registration at all |
| **Automatic** | Default. Default global and local registration; corrects small shifts, skew, linear stretching using graphical and background elements. Suits forms with fixed features such as application forms |
| **Custom** | Define your own global and local registration settings. Suits forms with drop-out graphical elements (for example red shading or boxes removed at scan) |

Global registration (Custom only). Methods can be combined; each has its own threshold. If a method's confidence is below its minimum, the next selected method is tried. If all fail, zones are empty and confidence 0%.

| Setting | Default | Notes |
|---|---|---|
| Anchors | Disabled | Uses anchors from the **Anchoring** tab. Needs at least three anchors selected for registration; fewer = skipped with a flashing warning icon. Valid only if at least three are found with minimum confidence |
| Lines | Selected | Needs at least four horizontal and four vertical lines |
| OCR | Cleared | Aligns on typewritten text; corrects shifts, skew, linear stretching. Needs full text recognition reads for all pages |
| Layout | Selected | For forms with significant background structure. Usually not for drop-out colour forms; avoid with table-like structures (may mismatch regions) |
| Min. registration confidence | - | Per selected global method |

Local registration (Custom only): a second registration pass around each zone's perimeter; can improve results, costs time. Avoid for forms with drop-out colours near zones.

| Setting | Default | Notes |
|---|---|---|
| Account for local distortion | Cleared | Uses shift vectors near the zone |
| Local re-registration | Selected | Image matching around each zone; most accurate when zones have a definite background (boxes, labels); extra computation |
| Max. horizontal offset / Max. vertical offset | 5.0 mm | Range for local re-registration; lower for good scans, higher for faxes |
| Registration failure makes zone invalid | Selected | Failed local re-registration sets zone confidence 0% and empties it |
| Max. percentage of failures per page | 25 | If more zones than this percentage fail on a page, all zones on that page are invalid (empty, 0%) |

**Gotchas:** the doc's lead-in for the local table says "global registration"; the table is the local settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_AdvancedZoneLocatorsandRegistration.html

## Advanced Zone Locator: General tab (reference and sample documents)
The **General** tab holds the reference document and sample documents. A reference document is always required and is the only document where zones and anchors can be defined.
**Where:** Advanced Zone Locator **Properties** > **General** tab.
Sample selection guidance (reference plus four other samples): same layout and same form; same page count, orientation, horizontal and vertical resolution; distinguishable layout; no noise, punch holes, marks; not skewed or stretched; handwriting stays within field space; typical values and clearly marked check boxes. Not the same form: different page order, US letter printed on legal paper and shrunk, small document (ID card) scanned in large format at varying position, repeatedly faxed and shrunk documents.
Steps:
1. Open the locator **Properties**.
2. On **General**, **Insert Sample**. One sample is required for zones and anchors; five are required to remove background artifacts; five in total is recommended.
3. With five samples, select **Create Info** to generate background information (basic background removal); a progress window shows.
4. Optional: **Delete Sample**.
**Gotchas:** anchors and single zones are best added in the **Document Viewer (zone mode)** window (double-click the reference document); multiple zones with the **Zone Wizard**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_ConfigureAZLGeneralTab.html

## Zones and the Document Viewer (zone mode)
Zones are viewed, edited and removed in the **Document Viewer (zone mode)** window. Multi-select: Ctrl+click, lasso, or Ctrl + A; Ctrl+click again to deselect; then delete or move.
Zone types added manually:
- Text Zone: handwritten and machine printed text, multi-line (address), single line (PO number) or boxed (credit card number).
- OMR Zone (Optical Mark Recognition): whether a check box is selected; used with other OMR zones and an OMR group zone when one field has several check boxes.
- OMR Group Zone: groups OMR zones (for example a method of payment field).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_ZonesandtheZoneViewer.html

## Manual zone recognition and the Zones tab
Manual zones suit consistent-layout forms with fewer than 10 data items; above ten, the **Zone Wizard** may be more efficient.
**Where:** Advanced Zone Locator > **Zones** tab.

| Button | Does |
|---|---|
| **Add** | Adds a zone (best done in the zone viewer to see size, location, type) |
| **Delete** / **Rename** | Remove / rename the selected zone |
| **Copy for voting** | Copy a zone so it can use a different recognition profile (one profile per zone); best result wins |
| **Properties** | Zone properties |
| **Profiles** | Opens Project Settings Recognition tab |
| **Zone Wizard** | Detect and accept zones automatically; insert five high-quality samples, or one if it is a high-quality empty form |

Zones tab columns: **Name** (descriptive, include type, for example OMR_Title, Text_Surname), **Page**, **Profile**, **Type** ("Group" for an OMR group; "Member of <GroupName>" for members, profile inherited and hidden; "Voting" on the original; "Voting with <VotingZoneName>" on the copy, page inherited and hidden).
Add a manual zone (recommended via the zone viewer rather than the Zones tab **Add**):
1. Locator **Properties** > **General**, double-click the reference document (opens **Document Viewer (Zone Mode)**).
2. Pick text, OMR or OMR group zone in the toolbar; lasso the area. The new zone's properties window opens on **General**.
**Gotchas:** prerequisite is a reference document. The page opens with "Manual anchors are recommended when..." for few zones, which reads like a slip for manual zones (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_ManualZoneRecognition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_AddaManualZone.html

## Zone properties (configure an existing zone)
**Where:** locator **Properties** > **General** > double-click reference document > double-click a zone (all zones highlighted yellow). Rename via **Name**.
General tab:

| Setting | Notes |
|---|---|
| Position: **Left**, **Top**, **Width**, **Height**, **Page** | Leave buffer; a tight border can fail on slightly skewed or offset documents |
| Rotation | 90° steps, default 0°; for rotated content such as margin IDs. Disabled for OMR and OMR group zones |
| Dynamic Zone Adjustment | Auto-adjust **Left**, **Top**, **Right**, **Bottom** for slight layout variation; check with **Test** |
| Blank Out Regions | Excluded parts of a zone (**Add**, **Delete**, **Clear**); disabled when Dynamic Zone Adjustment is used |

Image Cleanup tab (text and OMR zones; hidden for OMR group zones): local profile or global profiles.

| Setting | Notes |
|---|---|
| Enable | Background removal; only available once background information is created (Create Info on the General tab) |
| Profile | Global cleanup profile for testing (defined on Project Settings - Image Cleanup tab) |
| **Properties** | Opens Image Cleanup window for the local profile |
| Copy | Copy global methods to use locally without affecting other zones |
| Profiles | Opens Project Settings - Image Cleanup tab |
| **Test** | Tests the profile on the snippet at the top |

Anchors tab: manual anchors override global registration if the minimum number is recognised. Several zones can share one anchor; zones on one page can use different anchors. **Available Anchors**, **Selected Anchors**, **Required number of recognized anchors** (default all). Fewer recognised than required = zone invalid.
All tabs: **Use PDF text if available** (skips recognition for PDFs with embedded text), **Profile** (recognition profile; **Profiles** opens Project Settings - Recognition tab), **Recognition Test** (reference document only).
Then: test on documents not used as samples via the locator **Test Results** tab > **Test**; tweak; save the project. Next: assign fields manually or **Create and Assign Fields**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_ModifyingaZone.html

## OMR group zones, copy for voting, duplicate zones
OMR group: the group's result is the value of the selected member zone; for check box groups where only one box is ticked.
1. In zone mode, select the page; **Add OMR Zone**; draw one zone tightly around each check box (similar sizes), closing the zone properties each time.
2. **Add OMR Group Zone**; draw around all of them; edit zone properties. The group name is appended to each member zone name. Save.

Copy for voting: one recognition profile per zone, so to try more than one profile, duplicate the zone with a different profile; the result with the highest confidence is used. Example: same layout with hand- and machine-printed forms; copy the machine-print zone and switch the copy to hand print; configure the subfield to choose the best result. Steps: **Zones** tab, select zone, **Copy for voting** (original type becomes Voting, copy gets "Voting with <Original Zone>"), modify, **Test**, save.

Duplicate zones (copy and paste in zone mode): **Selection Mode**, select zones, **Copy Zones** (Ctrl + C), go to target page, **Paste Zones** (Ctrl + V; stays active for repeated pastes). Pasted zones are selected so they can be moved.
- Same page or repeated paste: offset 1 cm right and down; copies may overlap; names get a number appended.
- Kept: everything except coordinates, including **General** and **Image Cleanup** settings, OCR voting zones, subfield mappings. Blank out regions copy but may need repositioning.
- Anchor zones cannot be copied. A zone's anchor mapping survives only when pasted on the same page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_AddingZonesforaGroupofCheckBoxes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_CopyingaZoneforVoting.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_DuplicatingZones.html

## Anchor zones and manual anchoring
Add with **Add Anchor**. Anchor types:
- Structural: lines, boxes, crosses, fold marks, corners. Supported elements: horizontal line, vertical line, corner (lower left, lower right, upper left, upper right), cross, T-structure (right, left, up, down, such as a fold mark), small black box or rectangle.
- Graphic: logo or prominent graphic always printed in the same place with clear structure. Unsuitable: bar codes, pixelated structures varying in grayscale after scanning, very small graphics; check structural or text first.
- Text: consistent text read inside the anchor zone; registers on stored character positions; tolerates recognition errors. Does not support regular expressions.
- Locator: result of another locator defined above this Advanced Zone Locator in the project hierarchy; the input must find exactly one alternative.
Manual anchoring gives the best results for forms with non-static layout and a highly dynamic background where automatic registration may fail. It combines with global registration: once an anchor is matched to a zone, that zone registers by the anchor; if the anchor is not found, global registration is used, except as below.
**Required number of recognized anchors** (zone Anchors tab): `<all>` or a number above zero means that many anchors must be found or the field confidence is 0% and global registration is not used; `<none>` means global registration is performed when no anchor is found.
Testing: in the zone viewer, zones move to registered positions and matched anchor elements are highlighted.
Reference point: choose one of the four document corners as the anchor's reference point (should be consistent across the class); best practice is to place the anchor zone at a suitable corner.
Anchor confidence (minimum confidence of match; test several samples):

| Anchor type | Confidence behaviour |
|---|---|
| Structural | Confidence available only when **Can intersect border** is cleared |
| Graphic | Default 70% (70% of pixels positioned like the anchor image); default recommended |
| Text | 90% on a 10-letter anchor matches words of nine to eleven letters |
| Locator | 90% input locator confidence means the anchor is found; use default or higher |

Can intersect border: structural elements intersecting the anchor zone border are removed from the available structural anchors list; solitary lines crossing the border twice are always discarded, even with **Can intersect border** selected.
**Gotchas:** the page says "three types" of anchor zones but lists four (Structural, Graphic, Text, Locator).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_AnchorZones.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_ManualAnchoring.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_AnchorReferencePoints.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_SuitableandUnsuitableAnchors.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_CanIntersectBorder.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_AnchorTolerance.html

## Text and locator anchors: recognition profile and input locator rules
Text anchor: choose a suitable zone recognition profile (set in the anchor properties window); a warning shows if unsuitable. Review country, language, print type, content type. Editing an existing zone recognition profile propagates across the whole project; the docs advise copying or creating a new zone profile instead.
Locator anchor: the reference locator must sit above the Advanced Zone Locator in the **Project Tree** (locator order is extraction order). Input must return a single alternative on the reference image. Not supported as input: Table Locator, Line Item Matching Locator, Advanced Zone Locator, group locators, trainable locators. Supported examples: Format Locator, Bar Code Locator, Script Locator, any single-value locator. Examples: a bar code before the customer data; a 10-digit customer ID found by a Format Locator.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_TextAnchorZoneRecognition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_LocatorAnchorZoneRecognition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_ManualAnchoring.html

## Add a manual anchor (anchor properties)
**Where:** locator **Properties** > **General** > double-click reference document > **Add Anchor** on the **Document Viewer (zone mode)** toolbar > draw around the anchor. Prerequisite: a reference document.
Anchor types: **Structural**, **Graphic** (may warn that processing is time-consuming, depending on search zone and graphic size), **Text**, **Locator**.

| Setting | Default | Notes |
|---|---|---|
| Name | Anchor_N | N increments per anchor |
| Left / Top / Width / Height | - | Anchor margins |
| Page | 1 | |
| Reference point | Top left corner | One of four page corners |
| Image Cleanup | - | Profile for testing; **Properties** (local profile), **Copy** (copy global methods locally), **Profiles** (Project Settings - Image Cleanup tab) |
| Anchor Search Zone (Reference Document) | - | Viewer of the area |
| Structural: Available structural anchors | first | Elements found in the zone; selected one green, others blue. Two or more elements with identical dimensions in the zone are discarded; an element must be unique in the zone |
| Structural: Minimum width / Minimum height | 15.0 mm | Ignored if the element is a box |
| Structural: Minimum confidence | 90% | |
| Structural: Can intersect border | Selected | Lines only, not boxes. Confidence is ignored at runtime when the element intersects a border. Clearing reduces structural anchors found |
| Graphic: Minimum confidence | 70% | |
| Text: Anchor text | - | Recognition result, case-sensitive, no delimiters |
| Text: **Refresh Anchor Results** | - | Needed after changing width, height, page, cleanup or recognition profile; **Anchor text** stays deactivated until refreshed |
| Text: Recognition profile | - | Zone profiles using Azure AI Document Intelligence or Tungsten Clarity engines are not listed (cannot be text anchors) |
| Text: Minimum confidence | 90% | |
| Locator: Input Locator | - | Must be above this locator in the project hierarchy. Page says the only locator that cannot be used is the Classification Locator (see Gaps) |
| Locator: **Test** | - | Runs input locator and dependent evaluators on the reference document; modes: Run Only '<Locator>', Run All Dependent Locators and Evaluators used as Input for '<Locator>', **Run All Previous Locators and Evaluators** |
| Locator: **Run text recognition on Reference Document** | - | OCR is needed before testing anchors |
| Locator: Minimum confidence | 90% | |

**OK** saves; save the project.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_AddingaManualAnchor.html

## Anchor maintenance: move, resize, map, hide, view mappings
- Move or resize (for example when the form layout changes): **Selection Mode**, drag or use handles. The anchor turns red (invalid; generates project warnings) after any move or resize in the zone viewer. Open the **Anchor Properties** window and confirm the anchor type; it turns yellow. Test, save.
- Map a zone to an anchor: anchors only help when mapped to a zone. **Selection Mode**, double-click zone (or right-click > **Properties**) > **Anchors** tab > pick from **Available Anchors** > **Add** (appears in **Selected Anchors**) > **Close**. Test, save.
- Map multiple zones: Ctrl+select zones, right-click > **Properties** (several properties unavailable in multi-edit) > **Anchors** tab > **Add**; more anchors optional.
- Hide registration in the viewer: by default all zones and anchors show with registration applied, which is slow for large documents or sets. Toolbar **Displays zones with registration applied** toggles it off for this and later documents; positions then show as defined on the reference document.
- View mappings: **Selection Mode**, Shift+select a zone; mapped anchor zones turn grey.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_MovingorResizinganAnchorZone.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_MappingaZonetoanAnchor.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_MappingMultipleZonestoanAnchor.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_HideAnchorsandZonesonaDocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_ViewingCorrespondingZonesandAnchors.html

## Advanced Zone Locator: Subfields tab (add, combine, best result)
By default one subfield per zone, named after the zone with prefix "SF_" (OMR group "PaymentMethod" gives "SF_PaymentMethod"; members "Check", "CreditCard" give "SF_Check", "SF_CreditCard").
**Where:** locator properties > **Subfields** tab: **Subfield Definition** group and **Zone/Subfield Mapping** group.
Add: **Add** in Subfield Definition (default name and result type), **Rename** to SF_<Descriptive Name>, then in Zone/Subfield Mapping pick the zone and choose the subfield in the **Subfield** column. **Delete** removes; **Generate** recreates subfields automatically after deletion. Manual mapping is intended for manually added zones whose subfields were not generated.
Combine several zones in one subfield: new subfield (for example "SF_<Field Name>_Combined"), **Result** = **All**, optional delimiter in the **Delimiter** column, map the zones. Example: 123-456-7890 read as three zones and joined with "-" to avoid misreading separators.
Best of several zones (typically zones copied for voting): new subfield (for example "SF_<Field Name>_Best"), **Result** = **Best**, map the zones.
**Gotchas:** subfields defined but not mapped to any zone produce no data; delete them. Delete redundant subfields after combining.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_AddingaSubfield.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ConfigureZones/t_CombiningtheResultsfromMultipleZones.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ConfigureZones/t_UsingtheBestResultfromMultipleZoneResults.html

## Zone Wizard (automatic zone recognition)
Detects and adds zones from the form layout; ideal for many data items. With 10 or fewer items, manual zones may be easier. Use it for a new large form or to add many zones to an existing locator.
Steps in the wizard: **Detect Zones** (count shown in the status bar), then **Accept Zones** (saves remaining zones plus a subfield for each). New zones are then editable in zone mode or on the **Zones** tab.
Sample guidance: same as the General tab list (reference plus four samples, same form, page count, orientation, resolution, clean, unskewed). With one sample it should be an empty copy of the form; with several, only one empty and the rest unique filled-in examples.
Work in small groups: accept a handful of zones, close, edit each (name, **General**, **Image Cleanup** background removal and profile, **Anchors**, recognition engine), reopen the wizard for the next area.
Existing zones in the wizard: grey, unlabelled, not selectable; anchor zones and voting copies are hidden (prevents accidental changes).
Presets (margins): by default detected zones match the box exactly. OMR marking is decided by the count of black pixels, so the whole box must be inside the zone; add margins for padding.

| Preset | Range | Default |
|---|---|---|
| **Presets for Text Zones**: Horizontal margin, Vertical margin | -10.00 mm to 20.00 mm | 0.00 mm |
| **Presets for OMR Zones**: Horizontal margin, Vertical margin | -10.00 mm to 20.00 mm | 0.00 mm |

Margins apply on each side (2 mm horizontal, 3 mm vertical makes a text zone 4 mm wider, 6 mm taller). Changing margins after detection updates all zones of that type live; kept across pages. Margins beyond the page edge are truncated. Margins are applied to zones only on **Accept Zones**. For OMR, include the whole box plus a few pixels of white space.
Procedure: locator properties, add reference plus four samples, **Zones** tab > **Zone Wizard**, choose page (**Next Page** / **Previous Page**), set presets, **Detect Zones** (existing zones grey without border; detected text zones yellow; detected OMR zones purple), delete unwanted (**Delete**), select zones, **Accept Zones**, repeat per page, **Close**, then open the reference document and edit each new zone.
Toolbar: **Previous Page**, **Next Page**, **Zoom In**, **Zoom Out**, **Zoom to 100%**, **Best Fit**, **Fit to Width**, **Fit to Height**, **Delete**, **Undo**, **Redo**, **Help**.
Selection: click one (replaces selection); Ctrl+click or drag (partial overlap selects); lasso adds to selection; click empty area to clear; status bar shows the selected count; selected zones are darker with handles.
**Gotchas:** the docs advise optimising documents before zone discovery. Prerequisite: reference and sample documents.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_AutomaticZoneRecognition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_TipsforOptimalZoneDiscovery.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_ZoneWizardandExistingZones.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_PresetsandAutomaticZoneRecognition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/t_AddingZoneswiththeWizard.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_ZoneSelectionInTheZoneWizard.html

## Advanced Zone Locator: field confidence and testing zones
- Field Settings confidence thresholds are ignored for fields filled by Advanced Zone Locator subfields; the value is always written.
- Testing in a zone's properties window (**Recognition Test** area) uses the reference document only, even if another document is open in zone mode. To test other documents, test in the locator properties. Procedure: locator properties, open reference document, **Zones** tab, select zone, **Properties**, test, refine.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_AdvancedZoneLocatorFieldConfidence.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/ConfigureZones/t_TestingZonesontheReferenceDocument.html
