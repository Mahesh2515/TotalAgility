# Other connectors: Tools

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Export Connector: what it is and deployment
- Export Connector: Manage (install, properties, export/import mappings, delete)
- Export Connector: set up for a document type (process or skin)
- Export Connector: storage details (Default Storage tab)
- Export Connector: install/uninstall behaviour
- Document Converter Configuration
- XDoc Browser: what it is, what an XDoc is, how to use it
- XDoc Browser user interface (menu, toolbar, viewer, properties)
- XDoc Browser object tree (XDoc object model)
- Repository Browser: purpose and connection
- Repository Browser troubleshooting (.NET trace sources)
- Repository Browser user interface (panes, menus, toolbar, windows)
- Repository Browser tasks (load, view fields, find, export, save source files)
- Golden files (Repository Browser to Transformation Designer benchmarks)
- Transformation Converter: purpose, compatibility, wizard
- Transformation Converter: what a converted project contains

## Export Connector: what it is and deployment
Windows utility installed with the on-premise version of TotalAgility that exports documents to other enterprise applications. It runs outside TotalAgility and is not integrated into processes. You design a process map with a classification group, then associate export connectors with document types in that process. One connector can serve many document types and one document type can have many connectors. At runtime documents in the process are exported through the connector (the page says "to the database").
**Gotchas:** For on-premise multi-tenancy or Azure, install the export connector on the TotalAgility Integration Server.
Overall steps: create process map in Advanced Studio; launch the utility; install the connector (Manage); set it up for a document type; save.
Launch: Start > All Programs > Tungsten TotalAgility > **Tungsten Export Connector**. Uses Windows login by default; if that fails, a login page accepts the username and password of any resource.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/c_overview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/t_connectexportconnectortoprocess.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/t_launchexportconnector.html

## Export Connector: Manage (install, properties, export/import mappings, delete)
Each connector is added as an INF file (setup and component information); on add, INF details are stored in the TotalAgility database and the DLL registered. Configurations can be exported/imported between machines via a mapping file (processes, skins, document types, connector configs).
**Where:** **Export Connector Configuration** window > **Manage** (**Export Connectors - Manage**).
1. Add: **Add** > **Browse** to the connector (.ink or .msi; .msi must use Windows Installer) > **Install** > **Close**. Default install path: 64-bit `C:\Program Files (x86)\Tungsten\TotalAgility\ExportConnectors\bin`; 32-bit `C:\Program Files\Tungsten\TotalAgility\ExportConnectors\bin`.
2. Update properties: **Settings** opens **Export Connectors - Properties** (process, document type, connector type, name, property, value); double-click a row for **Property Update**; **Update all instances of the property with the same value** applies to all instances with the same property and connector type.
3. Export: select connector > **Export** > save the mappings file.
4. Import: **Import** > **Browse** to mappings file. Processes/skins and export connectors with the same ID/Version must already exist on the target, else import fails. Existing items: overwrite or ignore.
5. Delete: select connector and the delete icon (image lost). Not possible while mapped to a process or skin.
6. **Properties** shows the Export Connector Properties window.

Export Connector Properties window (read-only, from the .inf file):
| Property | Meaning |
|---|---|
| **Name**, **Setup progID**, **Setup version**, **Export progID**, **Export version** | Identity of setup and export programs. |
| **eDocument file support** | True if non-image files supported; change by editing the .inf. TotalAgility only supports one eDocument per document; enabling eDocument export is in "Configure an Export activity" (Advanced Studio Help). |
| **Remain loaded** | Keep connector in memory; may improve performance but connector-specific, some may be slower. Do not set to "Yes" unless the connector is designed for it. |
| **Original file name support** | True = keep original image file name; else sequential numbers. |
| **Multiple instance support** | Multiple Export service instances (see "Support export vertical scaling" in the Installation Guide). |
**Associations** tab: all processes, skins and document types mapped to the connector; use it to disassociate before uninstalling.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/t_manageexportconnectors.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/c_exportconnectorproperties.html

## Export Connector: set up for a document type (process or skin)
Several connectors per document type are allowed and run in the sequence listed; a connector can also run multiple times on the same document type. If the first connector sets `ReleaseData.RepositoryDocumentID`, later connectors can use it. Skins can have their own export configuration instead of the template's.
**Where:** **Export Connector Configuration** > **Setup** (**Export Connectors - Setup**).
1. **Category** defaults to ALL (all system and user processes, and skins whose **Classification group** property is overridden with a known group); can filter by Default Category, Management Console, System Category, TotalAgility Forms.
2. Choose **Skins with custom classification** (default) or **All Skins**; skins list below their template process.
3. Pick from **Process**; document types appear in **Available Document Types** (error if no classification group is defined). **Add** to **Assigned Document Types**.
4. Select an assigned document type > **Connectors** > choose from **Available Export Connectors** > **Add**; the connector's own setup window opens.
5. Enter a **Name**, map fields, configure other settings, **Apply**, **OK**.
6. Reorder with the up/down buttons (images lost); **Update** edits setup; to upgrade, pick the new version in **Available Export Connectors**, the old one in **Assigned Export Connectors**, **Upgrade** (settings carry over).
7. **Save**, then **Save** again ("connector mappings have been saved").

Field mapping:
| Field group | Maps to |
|---|---|
| **Index Fields** | Document fields |
| **Folder Index Fields** | Document folder fields |
| **Batch Fields** | Process or skin variables of type Bool, Currency, Date, Decimal, Float, Long, Nullable date, Nullable string, Short, String, System |
| **Tungsten Values** | System fields: `InstanceID`, `Name`, `Type`, `ParentID`, `NoOfPages`, `Valid`, `ErrorDescription`, `ReviewValid`, `ReviewForcedValid`, `Verified`, `Rejected`, `RejectionReason`, `RepositoryDocumentID`, `IsReadOnly`, `OnlineLearningOptions`, `OnlineLearningComments`, `FileName`, `CurrentDate`, `CurrentTime`, `CurrentUTCDate`, `CurrentUTCTime` |
`CurrentDate`/`CurrentTime` use the system's regional format at export time (e.g. "5/21/2021", "3:29:30 PM"); `CurrentUTCDate`/`CurrentUTCTime` are UTC in universal format (e.g. "2021-05-21", "08:29:30").
**Gotchas:** At runtime the process or skin needs an Export activity; documents are exported per the assigned connectors. For a skin with no connector assigned, the template's export configuration is used. For a skin with an Export activity whose **Classification group** is not overridden, the template's document types are shown. After changing the export server's time zone, restart the Export service so the time macros reflect it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/t_setupexportconnector.html

## Export Connector: storage details (Default Storage tab)
Used when the process has an Export activity: documents are converted to images and exported to a folder in the chosen format. Options vary by connector; the example is the TotalAgility Export Connector for Text.
- Image formats: Single-page and Multipage TIFF with Group 4, G31D, no compression, G32D, or JPEG compression; Multipage TIFF with LZW; PCX PackBytes; BMP no compression; JPEG no compression.
- **Default Storage Folder**: **Custom** opens **Custom Folder - Default Storage**; **Browse** for a folder or **Add folder** and pick a field so folders are named from field values; **Delete** removes a level.
- **Custom File Name** group: **Standard file name (hexadecimal number)** (default); **Decimal-based file name (integer)** with **Use leading zeroes in decimal file name**; **Custom File Name** (map index, folder index, batch fields and Tungsten values).
- **Duplicate name handling**: **Replace if duplicate is found**, **Rename if duplicate is found**, **Error if duplicate is found**.
**Gotchas:** All folder types defined in Advanced Studio appear under **Folder Index Fields**. If a folder type or folder field is renamed and the connector not updated, the field is treated as non-existent.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/t_configurestoragedetails.html

## Export Connector: install/uninstall behaviour
- After uninstalling and reinstalling TotalAgility, a configured connector still shows in Control Panel but does not work: repair, uninstall and reinstall it.
- Removing a connector in Control Panel does not remove it from TotalAgility; delete it in TotalAgility too.
- If it is in Control Panel but not in TotalAgility, reinstall it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ExportConnector/TotalAgility_exportconnector_help/c_additionalinfo.html

## Document Converter Configuration
Configures conversion settings used by TotalAgility and Transformation Server. It comes with Transformation Server and must be configured separately for each Transformation Server.
**Where:** Windows Start > Tungsten > **Document Converter Configuration**. Buttons: **Save** (then **Go back to edit configuration** or **Exit configuration**), **Exit**, **Advanced/Basic**. Basic tab: **Document conversion tab**; advanced: **Adobe Experience Manager tab**, **Trace settings tab**.
**Gotchas:** In an Azure environment only the default configuration is used and settings cannot be changed; only KFXConverter is used.

Document conversion tab (third-party tools must be on the same computer; customer supplies licences; KFXConverter needs none):
| Setting | Options / default |
|---|---|
| **MS Office and selected Open Office documents** | Office, plain text, Open Office (ODT, ODS, ODP only): Microsoft Office, Open/Libre Office, KFXConverter (default); `<disabled>` = no conversion. |
| **MHTML and HTML documents** | Microsoft Office, Total HTML Converter, KFXConverter (default); `<disabled>`. |
| **EML files** | Email to PDF body with header: Total EML Converter, KFXConverter (default), Microsoft Office. |
| **Image to TIFF** | ImageMagick-32Bit or ImageMagick-64Bit (default); 64-bit recommended on 64-bit OS. |
| **MS Office user** | Only required on Windows Server 2016, Windows 10 or higher. **Interactive user** (default; user logged on, windows visible, troubleshooting), **Current configuration** (DCOM Config account), **This user** with **Name** / **Password** (production with nobody logged in needs an administrator user). |
| **PDF to PDF/A conversion engine** | Legacy (Limited support) or Tungsten Integrated (default); switch to Tungsten Integrated if Legacy errors. |
| **Custom extension list** | Blank-separated extensions converted by `CustomToPdf.bat`, which must be in the Scripts subfolder. |
Switching tools changes output appearance.

Adobe Experience Manager tab: **Output service URL** (e.g. `http://<server name>/soap/services/OutputService?blob=base64`), **Output service user name**, **Output service password**; converts XFA forms to PDF (LiveCycle also usable if supported).

Trace settings tab: **Trace level** 0 off, 10 startup, 20 low, 40 more intense (large files), 60 restricted performance (max 10 channels recommended), 100 extensive troubleshooting, more than 100 reserved for third-level support; **Message trace size** (0 off, 1 one line, >1 byte limit); **Trace location**; **Size of trace files** (KB); **Number of trace files** (oldest overwritten when reached); **Append trace**; **Keep blobs**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/TotalAgility_documentconverterhelp/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/TotalAgility_documentconverterhelp/c_intro.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/TotalAgility_documentconverterhelp/c_get_started.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/TotalAgility_documentconverterhelp/c_configuringdocumentconverter.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/TotalAgility_documentconverterhelp/c_documentconversiontab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/TotalAgility_documentconverterhelp/c_adobelivecycletab.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/DocumentConverter/TotalAgility_documentconverterhelp/c_trace.html

## XDoc Browser: what it is, what an XDoc is, how to use it
Standalone program installed with TotalAgility that opens an XDoc (and referenced images) for testing, demonstration and debugging. An XDoc (XDocument) is the single container in which TotalAgility stores all information generated by each step while a batch is processed; its contents are released when the batch finishes. It is binary and not directly accessible. During design/testing, XDocs let Transformation Designer generate OCR results offline to speed testing.
- Open: Start menu (file browser appears), or double-click any `*.xdc` file; or toolbar **Open** / **Recent XDocuments** list.
- Referenced images must be in the same directory as the XDoc, otherwise the viewer shows a blank pane and a "no image" message.
- The docs recommend using it only if familiar with the XDoc concept (Scripting Help). It is useful to look up object references when writing scripts.
- Copy an object: select it in the tree, **Copy**, paste into the project or class script (avoids typing errors).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/c_Welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/c_Introduction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/t_UsingXDocBrowser.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/c_WhatisAnXDoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/t_OpeningAnXDoc.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/t_CopyingAnObject.html

## XDoc Browser user interface (menu, toolbar, viewer, properties)
Menu: **File** (**Open XDocument**, **Recent XDocuments**, **Exit**); **View** (**Zoom In**, **Zoom Out**, **Best Fit**, **Fit Width**); **Document** (**Previous Document**, **Next Document** in the current folder, **Refresh Current Document**); **Page** (**Previous Page**, **Next Page**); **Help** (**Contents**, **About**).
Toolbar adds **Open Document**, page index box (pages can be a multipage TIFF or several single-page images), **Show Highlighting** (extraction word highlighting), **Show Sticky Notes**.
Viewer: shows source images and highlights words of the selected tree object; clicking a word selects it; the selected area is enlarged below the page.
Properties pane: property/value table for the selected object with a description below; sort by category or alphabetically.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_XDocBrowser_UserInterface.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_Menu.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_Toolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_ViewerPanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_PropertiesPanel.html

## XDoc Browser object tree (XDoc object model)
Hierarchical tree of XDoc objects (object model documented in the Scripting Help). Selected objects linked to words are highlighted blue with a red border; for word objects the pixel coordinates (left/top/width/height) show in the status area. You can copy the full object name to the clipboard for scripts.
| Node | Contents |
|---|---|
| CDoc (compound document) | Referenced source image. **Pages** (original filename per page; check path if image not shown), **SourceFiles** (path of source file if available). |
| Representations | OCR results; more than one full-text conversion possible. **Pages** (normally 1:1 with CDoc pages), **TextLines**, **Blocks** (tables with knowledge bases), **Boxes** (handwritten/typewritten text from the Mixed Print engine), **Barcodes**, **Words**, **Paragraphs** (if enabled in the project), **Tables** (header, row, column, cell data), **KeyValuePredictions** (if key value pairs enabled; keys yellow, values blue). |
| Fields | Extraction results with all alternatives; shows best-confidence value; includes the **TrackedProperties** object (extraction change history; see Transformation Designer Help). |
| Locators | Results with alternatives and confidences; expand an alternative and select a SubField to highlight it. |
| Annotations | Sticky notes added in a previous module; view only, cannot add. |
| XValues | Makes information about corresponding Capture objects available in script. |
| Nlp | All NamedEntities and their Themes; each entity has mentions showing where it occurs. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_ObjectTreePanel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_ObjectTreePanel_Compound.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_ObjectTreePanel_Representations.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_ObjectTreePanel_FieldsLocators.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_Locators.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_ObjectTreePanel_Annotations.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_ObjectTreePanel_XValues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/XDocBrowser/XDocBrowser/r_ObjectTreePanel_Nlp.html

## Repository Browser: purpose and connection
Utility for development and testing of TotalAgility projects; it uses direct SQL access to the database, so the docs say not to use it in production or against large data sets. Windows application that connects to TotalAgility to retrieve Capture settings.
**Where:** Start menu > **TotalAgility Repository Browser** opens **Connect to TotalAgility**.
1. Enter the TotalAgility URL (base site URL) and TotalAgility System Session ID.
2. **Connect**; Capture settings are retrieved.
- The page says that if you clear the "Don't show again" checkbox, the data is saved and used automatically next time.
- On-premise multi-tenant: base URL must point to the tenant website, e.g. `http://<tenant1.mykta.com>/totalagility`.
**Gotchas:** Authentication is by System Session ID; how to obtain it is not stated in these pages.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/c_welcome.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/c_intro.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/c_RepositoryBrowserConfiguration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_connectrepbrwsr.html

## Repository Browser troubleshooting (.NET trace sources)
Logging is controlled through the standard .NET application or web configuration file (`system.diagnostics`).
| Trace source | Content |
|---|---|
| `Kofax.CEBPM.DataLayer` | Main Data Layer source; most important log statements. |
| `Kofax.CEBPM.DataLayer.NHibernate` | Supplementary NHibernate logging; very verbose, use with care. |
| `Kofax.CEBPM.DataLayer.Imaging` | Image processing operations. |
The sample config sets `switchValue="Warning"` on the DataLayer and NHibernate sources, `<trace autoflush="true"/>`, and a shared listener `DataLayerAll` of type `System.Diagnostics.XmlWriterTraceListener` writing `Kofax.CEBPM.DataLayer.log`. Which config file name/location to edit is not stated.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/c_Troubleshooting.html

## Repository Browser user interface (panes, menus, toolbar, windows)
Panes: **Repository** (browse folders; expand to see documents), unlabelled central image viewer (loads a selected page), **Properties** (details of the selected item). Plus menu bar, toolbar, status bar (size and viewing mode of the viewer), and a context menu that depends on the object type.
Menus: **File** (**Disconnect**, **Load root files**, **Exit**); **Edit** (**Find**); **View** (**Mode** > **Actual Size** / **Fit Page**, **Refresh**, **Show Properties**); **Properties** (**Fields**, only when the folder/document has fields); **Help** (**View Help**, **About**). Toolbar: **Refresh**, **Actual Size**, **Fit to Window**, **Find**.
Windows:
- Fields window: **Fields** pane (fields of selected folder/document), **Properties** (field properties and extraction results; collapsible categories), **Table** (documents only, table fields; cells selectable).
- Find window: **Folder or document unique or internal id** (partial ID allowed; drop-down of recent searches), **Clear**, **Paste from clipboard**, **Search** (results in the Repository pane), **Cancel**.
- Renditions window: variations of page images (e.g. original colour source kept aside while a black-and-white image is processed); **Renditions** list with properties, **Preview**.
- Collections: in the Properties pane under Misc, plural-named entries (e.g. Results, Textlines, Alternatives, Barcodes, Annotations); the ellipsis button opens a Collection window with **Members** (with **Add** / **Remove** buttons) and **Properties**.
Context menu (unavailable items greyed): folder: **Fields**, **Export to disk**; document: **Fields**, **Save source files as**, **Export to disk**; page: **Save source file as**, **Renditions**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_UserInterface.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_menubar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_toolbar.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_statusbarmenu.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_FieldsWindow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_FindWindow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_RenditionsWindow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_Collections.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/r_ContextMenu.html

## Repository Browser tasks (load, view fields, find, export, save source files)
Used to view extraction results for a set of folders and documents.
- Load: **File** > **Load root folders** (menu page calls it **Load root files**); folders appear in the Repository pane; select a folder or document to see its properties.
- View folder or document fields: select it, **Properties** > **Fields**; pick a field to see its extraction properties.
- Find: **Edit** > **Find**, enter ID, **Search**, pick a result.
- Export to disk: right-click folder or document > **Export to disk** > choose folder > **OK**. Everything inside is exported as XDocuments: `<Doc.ID>.xdc` per document, plus `<SourceFile.ID>.tiff` per TIFF source or `<SourceFile.ID>.pdf` per PDF source. The output can be opened as a document set in Transformation Designer and used as golden files.
- Save source file: right-click document or page > **Save source file as**; types `.bmp`, `.gif`, `.jpeg`, `.png`, `.tiff`, `.wmp`, `.jbig2`, `.jpeg2000`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/c_UseRepositoryBrowser.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_OpenaRepositoryandSelectaFolder.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_ViewFolderFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_SelectaDocument.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_ViewDocumentFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_FindanItem.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_ExporttoDisk.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_SaveSourceFilesAs.html

## Golden files (Repository Browser to Transformation Designer benchmarks)
Golden files are ideal example documents with correct classification and extraction data, used to test classification/extraction in Transformation Designer with benchmarks. Create them by running test documents through a process map in TotalAgility, then exporting them with Repository Browser (right-click document > **Export to disk** > folder > **OK**; exported as an XDocument with each page as a TIFF image).
Review guidance from the docs:
- Do not include PDF files if you want a separation benchmark; they are not supported for that benchmark type.
- Choose typical rather than obscure documents, and clean ones (no blotches or dark areas).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/c_GoldenFiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/RepositoryBrowser/TotalAgility_repositorybrowser_help/t_ExportGoldenFiles.html

## Transformation Converter: purpose, compatibility, wizard
Converts Tungsten Capture and Tungsten Transformation projects into TotalAgility format so they need not be rebuilt.
Compatible sources: Tungsten Capture 11.0 or higher; Tungsten Transformation 6.3, 6.4, 7.0 or higher.
**Gotchas:**
- Projects that use external training sets cannot be converted.
- Tungsten Transformation and the Transformation components of Tungsten RPA (Thin Client Server, Document Transformation Server, Project Builder) cannot be installed on the same machine as TotalAgility Transformation Server and Transformation Designer.
- The same TotalAgility user cannot have several converter instances connected to the same server, and the converter and Transformation Designer cannot run at the same time with the same credentials (error, then timeout or failure).

Wizard steps (all required):
1. Connect to Tungsten TotalAgility: **Web service connection** (path to server), **User name**, **Password** (both disabled with Federated security). TotalAgility credentials: enter both, then **Log On**. Windows authentication: leave both blank, **Log On**. Federated security: **Log On** redirects to the federated sign-in page. **Log Off** disconnects.
2. Select file: **Select file to convert** (`.fpr` Transformation project or Capture `.cab`; a .cab may contain a Capture project, an .fpr, or both). **Select Batch** appears only when there is more than one batch; one batch class per conversion, come back for others.
3. Project category: **Select Category**; **Extraction Group name** and **Classification Group name** default to names based on the project file and must be unique (warning on duplicate). **Convert**.
4. Finish: **Close**; **Back** returns to step 2 to convert another project or CAB file.
Log: records every step and error, held in memory only while the tool is open. **Open Log** opens it in Notepad; save it there (File > Save) or it is lost when the tool closes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/c_Introduction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/c_MigrationTool.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/r_WebserviceConnection.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/r_SelectFiletoImport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/r_TACategory.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/r_Success.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/t_SavetheLogFile.html

## Transformation Converter: what a converted project contains
Transformation (.fpr) project produces a Classification Group (all original classification settings, mapped to the Extraction Group) and an Extraction Group with the same class hierarchy, except the top-level class is named after the project instead of "Project Class". Each class carries:
- Fields with all settings, including Formatters from Project Settings.
- Locators with settings and supporting data (e.g. the Database Locator's database, the Format Locator's dictionary).
- Scripted Formatters: each one assigned to at least one field becomes a business rule formatter (same name) in the Field Formatters menu; shared formatters produce one business rule mapped to all fields; inheritance works.
- Validation Rules and Validation Methods, except rules in the root project class (not converted). If multiple validation rules use the same Validation Method, multiple copies of that method appear in the Extraction Group.
- Scripted Validation Methods/Rules: each scripted method used by a rule assigned to at least one field becomes a validation rule of type business rule (same name); shared methods produce one business rule; inheritance works.
- Multi-field script validation methods are not converted.

CAB files: an embedded .fpr converts as above. Each batch class is converted separately (use **Back**). A Capture project becomes an Extraction Group and Classification Group, but no classification data is saved to the Classification Group. Per batch class: `RootDocumentType` is the top document type (batch class name not visible); all document types nest under it in the Capture hierarchy; fields sit under a Field Group whose number shows its hierarchy level; greyed fields are inherited. Classification Group is mapped to the Extraction Group.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/c_ConvertedProjectFiles.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Transformation_Converter/Transformation_Converter_help/c_ConvertedCABFiles.html
