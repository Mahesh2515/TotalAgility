# Capture groups and fields: Folders and variants

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Folders: folder types, modeling bar, create
- Folder: General and Resources tabs
- Folder: Validation tab (structure rules)
- Folder: Field validation and Forms tabs
- Folder field groups and System field group for folder
- Folder fields: add, properties, verification, validation
- Maintain a folder type (unlock, versions, delete, generate forms, associations)
- Document variants and activity variants (concept and runtime rules)
- Create and maintain a document variant
- Create and maintain an activity variant
- Ch. 8 Capture: Document and activity variants

## Folders: folder types, modeling bar, create
A folder groups folder types for classifying and processing documents (e.g. Human Resources with Recruitment, Salary Revision). A root folder has system fields Instance ID, Type, No. of documents; build a hierarchy of child folders; custom folders inherit fields from the default folder.
**Where:** **Capture** > **Folders** > **New** (new tab; `Root Folder` created on **Design** tab). Modeling bar **File** tab mirrors extraction groups: **Info**, **Associations** (folder form associations), **Version history**, **Save**, **Save with comments**, **Release**, **Release with comments**, **Close**, **Close and unlock**.
**Gotchas:** folder type name cannot contain `\\, /, :, *, ?, <, >, $`. Only a released folder type can be used in a process.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_folder.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_foldermodelbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_foldernew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderprop.html

## Folder: General and Resources tabs
Tabs: **General**, **Resources** (root folder only), **Validation**, **Field validation**, **Forms**.
| Setting | Notes |
|---|---|
| **Name** | Default `Root Folder` |
| **Name template** | **Properties** list `CustomText` or `FolderType`, plus **Fields**; placeholders reusable; no Table, Choice or Boolean |
| **Description** | Optional |
| **Category** / **Version** / **Status** | Root folder only |
Resources (**Maintenance access** tab): **Full control**, **Read write**, **Read**, **Limited to online learning**; **Add**.
**Gotchas:** after upgrading, to use a bar code value as folder name replace [FolderName] or [FolderType] with [CustomText] (or insert it). Import/upgrade resets access to Everyone/Full control; package export keeps it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_foldergeneral.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderresources.html

## Folder: Validation tab (structure rules)
**Where:** **Capture** > **Folders** > open folder > **Validation** tab > add icon > **New folder validation rule**.
| Setting | Default |
|---|---|
| **Include sub folders** | applies to subfolders; counts summed; a failing subfolder fails the parent |
| **Name** | |
| **Type** | **Number of documents** (default) or **Business rule** |
| **Number of documents** | 1; **At least** / **At most** / **Exactly** (default) |
| **Document type** | **Any** (default) or **Specific** |
| **Failure message** | "The folder must have N documents" |
Business rule: map inputs (folder input can take the InstanceID system property); outputs `IsValid` (Boolean), `ErrorMessage` (String) set the folder review Valid status.
**Gotchas:** runs only in the Document review activity, not in Validation. Same `CaptureDocumentService` pre-update data caveat in Classification/Extraction.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_foldervalidation.html

## Folder: Field validation and Forms tabs
Field validation: **Validation rules** > **New validation rule**: **Name**, **Type** = **Business rule**, **Date**, **Regular expression** (default), **Standard** (Inline rule is not listed for folders). Rules run in creation order; reorder with arrows.
Forms: **Validation**, **Verification**, **Scan**, **Document review** forms per folder; same form reusable; auto-filled by Build a folder form.
**Gotchas:** form generation: folder locked by another user = message, no forms created; locked by you = warning, proceed creates forms and updates folder properties. Regenerating can overwrite existing forms or create new ones (named after the folder).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderfieldvalidation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderforms.html

## Folder field groups and System field group for folder
**Where:** select `Root Folder` > **Field group** on the Design bar (default `Field Group 1`): **Name**, **Resource access**.
System field group (visible only when using folder fields in Advanced Studio):
| Property | Type |
|---|---|
| Created at, Last accessed at | Date |
| Documents, Folders | Complex |
| Error description, Instance ID, Name, Parent ID, Type | String |
| Name pattern custom text | String (replaces [CustomText] in the display name) |
| No of documents, No of subfolders | Long |
| Has rejections, Has unclassified document, Has unconfidently classified document | Bool (this folder) |
| Hierarchy has invalid document, Hierarchy has unclassified document, Hierarchy has unconfidently classified document | Bool (folder and subfolders) |
| Rejected by failure, Review forced valid, Review valid, Valid, Verified | Bool |
Collections: `Folder.Documents` (Document Id, Document Display Name, Document Type Name), `Folder.Folders` (Folder Id, Folder Display Name, Folder Type Name, Number Of Subfolders Integer).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderfieldgrp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderfieldgrpssystem.html

## Folder fields: add, properties, verification, validation
**Where:** **Capture** > **Folders** > open folder > select field group > **Field** on the Design bar (new `Field1`, type Text).
| Setting (General) | Notes |
|---|---|
| **Name** | Field ID |
| **Display name** | Shown on generated forms |
| **Description** | Optional |
| **Type** | Text, Boolean, Choice, Date, Number (Table is not listed for folder fields) |
| **Default value** | Used at runtime when no value |
| **Allow empty field** | Nullable; on extraction text/date/dropdown empty, check box filled |
| **Formatter** | Business rule formatter: map rule inputs to folder fields or static values |
| **Display field for verification** | Clear; then **Verification mode** **Confirm** (default; **User may change field value**), **Blind double keying** (**Show field values if no match**, Clear), **Read-only** |
Validation tab: **Validators** > **Add field validators** (**Local** / **Global** tabs, **Remove all**, **Done**); reorder with arrows; executed in order.
System properties of a folder field are the same set as for document fields (Confidence, Date value, Double value, Error description, Extraction confident, Field alternatives, Forced valid, Height, Left, Page Index, Preserve, String tag, Suppress training, Tag, Top, Training needed, Use for statistics, Valid, Valid value, Value, Verified, Width).
**Gotchas:** child folder types inherit field groups and field properties but NOT the parent's verification settings. Process/classification group export or import that refers to a folder includes field verification settings. The folder field Validation tab lists only validators (no inline rule is described for folders).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderfield.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_folderfieldprop.html

## Maintain a folder type (unlock, versions, delete, generate forms, associations)
**Where:** **Capture** > **Folders** (working category by default; **Category** list; **Search**).
- **Unlock** (only for locked folders); reopen prompts to lock.
- **Versions**: list with modifier/date/comments; delete a version = it and all lower versions.
- **Delete**: allowed with associated jobs; not allowed while the folder is in use as an initialization variable (its documents can be deleted).
- **Generate forms** > **Generate folder forms** dialog: **Folder type**, **Form types** (Scan, Validation, Verification, Document review), **Form name** (default folder name prefix plus form type, e.g. Employee_Scan), category (working category), **Generate and save** / **Generate and release**. Not possible if locked by another user.
- **Associations** (File tab): **View associations by type** = **Forms** (default), **Business rules**, **Formatters** (used in Date field validation rules and folder fields); **Refresh**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_foldermodify.html

## Document variants and activity variants (concept and runtime rules)
A document variant marks fields of a document type as ignored, so one generic document type/form presents differently per variant (e.g. Invoice / Purchase order / Receipt variants of one master type). An activity variant is defined on a document variant and hides further fields per activity, enabling multi-stage validation (visible fields valid for the activity, possibly invalid for the document).
Availability:
- Document variant option: only when generating a Scan create new job or Scan - Activity form. Not on File upload or other capture controls; documents captured that way can get a variant via the SDK.
- Activity variant option: only when generating a Take Activity form for Scan, Validation, Verification or Document review. Used in a Capture form via Capture composite control properties.
Runtime rules:
- Ignored fields exist on the form but are hidden and are considered valid for the document's lifetime.
- Multi-field business rule using fields hidden by an activity variant still runs; one mapped to fields hidden by a document variant does not run. Hidden fields cannot be corrected if a multi-field rule fails.
- Variant is stamped at job creation / activity take with the latest active version; if the variant does not exist then, the version is 0 and only re-classification updates it.
- If the activity variant does not exist when the activity is taken, the document variant applies.
- Export (process/package) keeps variants; upgrade keeps them; removed fields drop from variants; added fields are added unignored.
**Gotchas:** use variants only for fields without extra conditional usage rules; a Display rule action is the alternative for hiding fields. Ensure fields needed by multi-field rules stay visible.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_docvariant.html

## Create and maintain a document variant
**Where:** **Capture** > **Document/Activity variants** > **New** > **New document variant** (or context menu of a document type > **New document variant**).
| Setting | Default / notes |
|---|---|
| **Name**, **Description** | |
| **Document type** | Pick under the extraction group |
| **Active from** | Empty = always active. Active variant: validated with fields ignored. Inactive: document not stamped, validated without variant |
| **Include in children** | Clear. Same-named variant on a child is not overwritten; a message lists types not applied |
| **Ignored fields** table, **Ignore** check box (header = all) | |
| **Keep locked** | |
Maintain (context menu): **Copy** (creates "Copy 1 of ..."), **Copy to child** (**Copy document variant to child** dialog, **Add** / **Add all** / **Done**; skipped where a same-named variant exists), open for **Edit document variant**, **Delete**, **Unlock**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_docvariantnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_docvariantmaintain.html

## Create and maintain an activity variant
**Where:** **Capture** > **Document/Activity variants** > **New** > **New activity variant** (or context menu of a document variant > **New activity variant**).
Settings: **Name**; **Document variant** (pick under extraction group and document type); field list includes table fields and individual table columns, plus fields ignored in the parent document variant (pre-checked); **Ignore** column; **Mask** column (only ignored fields can be masked). Saved variants appear under **Show Activity Variants**; saving creates a new activity variant version without changing the document variant version.
Maintain: open (confirm lock with **Yes**) > **Edit activity variant**; **Copy** ("Copy 1 of"); **Delete**.
**Gotchas:** every field must be validatable at some stage or the document can never be marked valid. Masking loses effectiveness when the document type changes or a page is rotated with the "Preserve OCR data on rotate" system setting off.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_activityvariantnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_activityvariantmaintain.html

## Ch. 8 Capture: Document and activity variants
Variants hide fields (set as ignored) for a document type (document variant) or for an activity on a document variant (activity variant). Ignored fields still exist on the form but are hidden, and are considered valid for the lifetime of that document. Use a variant only for fields without additional condition rules around usage.
- Document variant option is only available when you generate a Scan create new job or Scan - Activity form. Not available on File upload or other Capture controls; documents captured that way can get a variant via the SDK. The use case: one master document type with invoice, purchase order and receipt variants each showing only its fields.
- Activity variant enables multi-stage validation (visible fields valid for the activity, possibly invalid for the document). Option only available when you generate a Take Activity form for a Scan, Validation, Verification or Document review activity; usable in a Capture form. The use case: Data Entry, Review and Approve, Finance Verification, Payment Verification, Compliance Verification variants of the Invoice variant.
**Gotchas:**
- Ensure required fields are visible for multi-field validation rules. Fields hidden by an activity variant that a multi-field business rule uses: the rule still runs; fields hidden by the document variant: the rule is not executed. With fields hidden by an activity variant you cannot correct them if a multi-field rule fails.
- Variant is applied at document creation (take activity or new job via Scan) with the latest active version; if the variant does not exist then, the document is stamped with the variant at version 0, and only re-classifying the document updates it.
- If the activity variant does not exist when the activity is taken, the document variant is applied.
- Variants can be copied within a document type or from parent to child type; retained on export in a process or package and on upgrade. Removed document-type fields are removed from variants; added fields are added unmarked (not ignored).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
