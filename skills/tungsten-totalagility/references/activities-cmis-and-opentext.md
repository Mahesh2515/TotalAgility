# Activities: Cmis and opentext

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- CMIS activity group
- CMIS get document activity
- CMIS add document activity
- CMIS update document activity
- CMIS create folder activity
- CMIS check in document activity
- CMIS cancel checkout document activity
- CMIS find document activity
- OpenText (Content Manager) activity group
- Content Manager create folder activity
- Content Manager add document activity
- Content Manager get document activity
- Chapter 3: CMIS activities
- Chapter 3: OpenText activities

## CMIS activity group
Activities for any CMIS-compliant EDMS without writing adapters: CMIS get document, CMIS add document, CMIS update document, CMIS create folder, CMIS check in document, CMIS cancel checkout document, CMIS find document. Each uses a CMIS site (site plus CMIS web service URL) and a repository.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpcmis.html

## CMIS get document activity
Copies or checks out a document (by name or unique identifier) from a CMIS-compliant site.
**Where:** **Type** list > **CMIS** > **CMIS get document**
| Property | Notes |
|---|---|
| **CMIS site**, **Repository**, **Relative path** | Location; path static or variable |
| **Document title**, **Document ID** | Static or variable |
| **Download location** | Not available in on-premise multi-tenant and Azure; there the document is stored in the tenant's default path |
| **Check out** | Selected = check out; clear = copy only |
| **Private working copy ID** | Result variable holding the checkout return value |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycmisgetdoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmisgetdoc.html

## CMIS add document activity
Adds a document to a CMIS repository (library, sub-folders or list root) with metadata.
**Where:** **Type** list > **CMIS** > **CMIS add document**
| Property | Notes |
|---|---|
| **CMIS site**, **Repository** | Upload location |
| **Type** | Document type; populates metadata list |
| **Versioning state** | **None** (no version), **Major** (1.0), **Minor** (0.1), **Checked-out** (add and check out) |
| **Relative path** | Sub-folder; static or variable |
| **Source document** | Static or variable; document variable allows **Specify file type** / **Source file type** |
| **Metadata** | **Configure**, map in **Mapping** column; a document variable can map to a String parameter; all mandatory fields required |
| **Document ID** | Result variable |
**Gotchas:** Major/Minor requires Versioning enabled on the CMIS site, else job suspended; Versioning enabled with **None** also suspends. Azure: source document must already exist in the repository's Generated documents folder (give file name or document variable).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycmisadddoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmisadddoc.html

## CMIS update document activity
Updates a document's properties (metadata).
**Where:** **Type** list > **CMIS** > **CMIS update document**
| Property | Notes |
|---|---|
| **CMIS site**, **Repository** | Location |
| **Document ID** | Static or variable |
| **Type** | Document type; populates metadata |
| **Metadata** | Map static/dynamic; a document variable can map to a String parameter; all mandatory fields required |
| **Updated document ID** | Result process/server variable (page says it holds the identifier "of the folder", likely a doc slip) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycmisupdatedoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmisupdatedoc.html

## CMIS create folder activity
Creates a folder in a CMIS repository, at root level or under an existing folder.
**Where:** **Type** list > **CMIS** > **CMIS create folder**
| Property | Notes |
|---|---|
| **CMIS site**, **Repository** | Location |
| **Location** | **Folder** (root level) or **Parent folder ID** (under existing folder) |
| **Relative path** | Static or variable; for Parent folder ID enter the parent's ID |
| **Folder name** | Static or variable |
| **Folder ID** | Result variable |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycmiscreatefolder.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmiscreatefolder.html

## CMIS check in document activity
Checks a document back in to a CMIS repository, optionally updating properties.
**Where:** **Type** list > **CMIS** > **CMIS check in document**
| Property | Notes |
|---|---|
| **CMIS site**, **Repository**, **Type** | Location and document type |
| **Private working copy ID** | ID from checkout; static or variable |
| **Source document** | Static or variable; file type option for document variables |
| **Version** | **Major** (+1, e.g. 2.0 to 3.0) or **Minor** (+0.1, e.g. 1.2 to 1.3) |
| **Comments** | Static or variable |
| **Metadata** | Mandatory fields required |
| **Document ID** | Result variable |
**Gotchas:** File location option not available in on-premise multi-tenant and Azure; in Azure the source document is picked from the Generated documents folder and must already be there.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycmischeckindoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmischeckindoc.html

## CMIS cancel checkout document activity
Undoes a checkout, discarding changes and restoring the pre-checkout state.
**Where:** **Type** list > **CMIS** > **CMIS cancel checkout document**
Settings: **CMIS site**, **Repository**, **Private working copy ID** (variable or inline value from the checkout).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycmiscancelcheckout.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmiscancelcheckout.html

## CMIS find document activity
Searches a repository by document metadata and returns all matches.
**Where:** **Type** list > **CMIS** > **CMIS find document**
| Property | Notes |
|---|---|
| **CMIS site**, **Repository** | e.g. Shared documents |
| **Type** | Document type; populates metadata |
| **Search criteria** | Right-click in rule editor. Syntax below. |
| **Document details** | Result variable with search results |
Search criteria syntax (verbatim rules):
- Operators: AND, OR, `<>`.
- String and date literals in single quotes: `Name(Metadata) = 'document1' ; CreationDate(Metadata)= '2009-11-11'`
- LIKE / NOT LIKE forms: `NAME LIKE '%aa(processvariable)'`, `NAME LIKE 'aa(processvariable)%'`, `NAME LIKE '%aa(processvariable)%'`
**Gotchas:** Works only if the Discovery service is configured on the CMIS site.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycmisfinddoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycmisfinddoc.html

## OpenText (Content Manager) activity group
Integrates with the OpenText Content Management system: Content Manager create folder, Content Manager add document, Content Manager get document.
**Gotchas:** Only for TotalAgility on-premise; not available in on-premise multi-tenant and Azure. Help file names still say "microfocus".
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpmicrofocus.html

## Content Manager create folder activity
Creates a folder in a Content Management system at the default location, relative to it, or elsewhere; returns the folder URI used by later add/get activities.
**Where:** **Type** list > **OpenText** > **Content Manager create folder**
| Property | Notes |
|---|---|
| **Server** | Content Manager server |
| **Fileplan shortcut** | Defaults from server; override static or variable |
| **Relative path** | Static or variable |
| **Folder path**, **Folder title** | Static or variable |
| **Record type** | Record template; its metadata with server defaults appears in **Metadata** dialog |
| **Metadata** | **Configure**; map variable or static per value |
| **Ignore metadata failures** | Default: clear (job suspends if any metadata update fails) |
| **Folder URI** | Return variable |
**Gotchas:** Insufficient privileges, wrong values, or location vs fileplan shortcut mismatch: folder not created, job suspended, event log.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitymicrofocuscmcreatefolder.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitymicrofocuscmcreatefolder.html

## Content Manager add document activity
Adds a new document, or checks in a checked-out document, to an OpenText Content Management system; returns a Document URI for later get/check-out.
**Where:** **Type** list > **OpenText** > **Content Manager add document**
| Property | Notes |
|---|---|
| **Server**, **Fileplan shortcut**, **Relative path**, **Folder path** | Location; static or variable |
| **Document path** | Path to the document to add; static or variable |
| **Document title** | For check-in must equal the checked-out document's title, otherwise it is added as a new document. You can check in a different file under the old title (e.g. B.doc checked in as "A.doc" replaces A.doc). |
| **Record type** | Record template; metadata (with server defaults) shown only when adding a new document |
| **Metadata** | **Configure**; map process or case variables in **Value** |
| **Ignore metadata failures** | Default: clear (job suspends on metadata update failure) |
| **Check-in document** | Check in a document currently checked out; shows **Record number** list instead of **Record type**: enter Record ID or a variable with Record ID or Document URI |
| **Declare as final** | Declares the record final; users cannot modify it |
| **Document URI** | Return variable |
**Gotchas:** With duplicate names in the system, use a unique record number or URI variable. Not available in Azure and on-premise multi-tenant. Privilege/parameter/fileplan mismatch: not added; details in event log.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitymicrofocuscmadddoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitymicrofocuscmadddoc.html

## Content Manager get document activity
Downloads or checks out a document from a Content Management system.
**Where:** **Type** list > **OpenText** > **Content Manager get document**
| Property | Notes |
|---|---|
| **Server**, **Fileplan shortcut** (default shown, overridable), **Relative path**, **Folder path** | Location |
| **Document title**, **ID** | Static or variable; ID = unique record number |
| **Download location** | Static or variable |
| **Check out** | Selected = check out; clear = copy only |
**Gotchas:** With duplicate names, use the record number or a URI variable.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitymicrofocuscmgetdoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitymicrofocuscmgetdoc.html

## Chapter 3: CMIS activities
Interact with a CMIS-compliant EDMS without custom adapters.
| Activity | Facts |
|---|---|
| CMIS get document | Copy or check out by document name or unique identifier |
| CMIS add document | Add to library, subfolders or root of a list, with metadata |
| CMIS update document | Update document properties |
| CMIS create folder | Create folders in the repository |
| CMIS check in document | Check in, optionally update properties. Specifying the file location is not available in on-premise multi-tenant and Azure |
| CMIS cancel checkout document | Discard changes and restore pre-checkout state |
| CMIS find document | Search by metadata; returns all matches; only works if the Discovery service is configured on the CMIS site |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: OpenText activities
Content Manager create folder, Content Manager add document, Content Manager get document, for the
OpenText Content Management system. Available only for TotalAgility on-premise; not in on-premise
multi-tenant and Azure.
- Create folder: default location, relative to default, or another location.
- Add document: adds new or checks in a checked-out document; returns Document URI for later get/checkout.
- Get document: download or check out. With duplicate names, use the unique Record number (the ID) or a
  variable holding the URI.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
