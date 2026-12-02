# Capture groups and fields: Extraction groups

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Capture overview
- Extraction groups: concept, designer, modeling bar, design bar
- Create an extraction group and its properties
- Work with extraction groups (lock, versions, delete, associations)
- Macros for devices (MFP default values)
- Classification groups: create and properties
- Work with classification groups
- Ch. 8 Capture: overview, Extraction groups, Classification groups, Folders

## Capture overview
Capture covers ingesting content from any source (including mobile/tablet), then separation, classification, extraction, validation and delivery. Capture items designed in Advanced Studio: extraction groups, classification groups, folders, document / activity variants, field formatters, field validators, field zoom settings, document conversion profiles, PDF generation profiles, scan/VRS profiles, separation profiles, bar code and patch code profiles, control layouts.
**Gotchas:** images of paper size larger than A3 are not supported. Exports can be PDF or other formats (images, or images plus extracted text), including HTML/XML conversion for assistive software.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_capture.html

## Extraction groups: concept, designer, modeling bar, design bar
An extraction group is a set of one or more document types used to classify and process documents. Every group contains a default document type `RootDocumentType`; all document types are created inside it.
**Where:** **Capture** > **Extraction groups** > **New** (opens in a new browser tab; a group `Group 1` with `RootDocumentType` is created on the **Design** tab).
Designer areas: **Modeling bar** (tabs), **Design bar** (add **Document type**, **Field group**, field; Undo/Redo), **Search box** (find document type / field group / field in the tree), **Extraction group tree**, **Properties panel**.
Modeling bar **File** tab: **Info** (**Last modified by**, **Last modified date**, **Status** = New / Saved / Released, **Version**, **Tags**), **Associations**, **Version history**, **Save**, **Save with comments**, **Release**, **Release with comments**, **Close**, **Close and unlock** (released groups are locked by default).
**Gotchas:** Undo/redo holds a maximum of 30 updates (property changes and canvas changes); the list is cleared when any update is made outside the **Design** tab. Applies to extraction groups and folders.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_eg.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_egui.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_egmodelbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_egdesignelements.html

## Create an extraction group and its properties
**Where:** **Capture** > **Extraction groups** > **New**; select the group and set properties; save or release.
| Tab | Setting | Notes |
|---|---|---|
| General | **Name** | e.g. Accounting; double-click node to rename |
| General | **Description** | Optional |
| General | **Category** | Defaults to your working category |
| Maintenance access | **Name** + **Type** + **Add** | Access per group/individual |

Maintenance access types:
| Type | Rights |
|---|---|
| **Full control** | Create, modify, delete, set permissions. Everyone group has it by default |
| **Read write** | Modify and delete, cannot change permissions |
| **Read** | View only |
| **Limited to online learning** | Open in Transformation Designer only to update Extraction Online Learning: import New Samples, retrain, resolve conflicts, release. No design/settings changes |

**Gotchas:** only the released version of an extraction group can be used in a process. On import of a process/form/package, or upgrade, maintenance access is reset to Everyone with Full control; on package export, permissions are retained.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egprop.html

## Work with extraction groups (lock, versions, delete, associations)
**Where:** **Capture** > **Extraction groups** list; context menu of a group.
- **Unlock**: released groups are locked; unlock to allow edits. Opening an unlocked group prompts to lock it.
- **Versions**: dialog lists versions, modifier, date, comments. Previous versions can be viewed but not opened.
- **Delete**: deletes the selected version and all lower versions. Allowed even when jobs are associated with the group.
- **Associations** (File tab > **Associations**, **View associations by type** list, default **Formatters**):
| Type | What is listed | Where it can be used in a document type |
|---|---|---|
| **Formatters** | Formatter name + DocType.FieldGroup.Field | Field validation rules (type Date), document fields, columns of Table fields |
| **Process** | Process name (link opens it) + property | Post handling validation |
| **Business rules** | Rule name (link) + document type | Document validation rules, document field validation rules |
| **Forms** | Form name (link) + document type | Scan, validation, verification and document review form per document type |
**Gotchas:** child fields inherit formatter from the parent; to override, select **Override formatter** on the child field's General property and pick another **Formatter**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egworkwith.html

## Macros for devices (MFP default values)
Macros put job information into device form fields; pass them as the default value (initialized process variable, folder or document field). The MFP client replaces the macro with the value.
| Macro | Value |
|---|---|
| `{Current Date}` / `{Current Time}` | TimeZone 0 = UTC, 1 = server local time; also set `datetimemacro.timezone` in the `kfs.properties` namespace in Devices |
| `{Current User Name}` / `{Current User Email}` | Logged-on user (falls back to user session record) |
| `{DeviceProfile:<fieldname>}` | Value from the Device Profile Custom Metadata tab |
| `{Scan Time}` | Time scan job was generated (shortcut open time, or manual creation) |
| `{Scan Operator ID}` | Logged-on user ID |
| `{Scan Station ID}` | Remote client FQDN |
| `{Scan Station Language}` | English, French, German, Italian, Brazilian Portuguese, Spanish |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/r_macrosfordevices.html

## Classification groups: create and properties
A classification group is a set of extraction groups used to classify documents; an extraction group can be in several classification groups.
**Where:** **Capture** > **Classification groups** > **New** (dialog **New classification group**; edit opens **Edit classification group**).
| Tab | Setting | Notes |
|---|---|---|
| **General** | **Name**, **Description**, **Category** | Category defaults to working category |
| **General** | **Extraction groups** | Released extraction groups only |
| **General** | **ID** | GUID; put it in a String process/server variable to set the classification group dynamically in a capture process |
| **General** | **Keep locked** | |
| **Resources** | **Maintenance access**: **Full control** / **Read/Write** / **Read** / **Limited to online learning** | Online learning on shared projects requires extraction group access first (not needed for classification-only projects) |
| **Info** | **Status**, **Version** (saved = minor e.g. 0.001, released = major e.g. 1.0), **Tags** (**Create new** / **Add**) | Tags only on saved/released; tag text unique, max 30 chars, spaces allowed |
| **Associations** | **View associations by type**: **Process** (default), **Skin template** | |
| **Options** | Override document types available for manual classification in Capture activities (Clear) | Takes precedence over the document type's Available for manual classification setting; **Add**, **Add all**, **Remove all** |
**Gotchas:** only a released classification group can be used in a process. Previous versions cannot be opened, only deleted. Import/upgrade resets maintenance access to Everyone/Full control; package export keeps it. Deleting a document type or removing its extraction group drops it from the override list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/c_cg.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_cgnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_cgprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_cgmaintain.html

## Work with classification groups
**Where:** **Capture** > **Classification groups**, context menu.
- **Unlock** / re-lock on open (confirmation).
- Modify: opens **Edit classification group**; add tags on **Info**.
- **Delete**: allowed even with associated jobs.
- Delete a version: context menu **Version** > version > **Delete**; deletes it and all earlier versions. Needed before you can delete an item (e.g. an extraction group) still referenced by an older version.
- **Associations** tab: processes (process or activity level) with latest using version; earlier-version associations still show; **Refresh** after new use or renames.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_cgmaintain.html

## Ch. 8 Capture: overview, Extraction groups, Classification groups, Folders
Capture content from any source for classification, extraction, validation and delivery; separate documents into folders; export images (optionally with extracted text) to PDF or other formats; produce HTML/XML and accessible output.
- Extraction group: one or more document types; contains a default document type `RootDocumentType` within which all document types are created.
- Classification group: a set of extraction groups; an extraction group can be in several classification groups; can be tagged.
- Folders: one or more folder types (example HR: Recruitment, Skill Set, Salary Revision). Default root folder with system fields Instance ID, Type, No. of documents; hierarchy of child folders; custom folders inherit fields from the default folder.
**Gotchas:** TotalAgility does not support images of paper size larger than A3.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
