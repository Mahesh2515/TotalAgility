# Transformation Designer: projects and classification, Projects (part 2)

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Project upgrades: merge local changes into a new version
- Deployment and staging: preserved settings and centralized database connections
- Document sets: concepts and preconfigured sets
- Keep training documents out of the TotalAgility database
- Document subsets, default subset and <All Documents>
- Document set attachment
- Build the project hierarchy from a document set
- Add and maintain a dictionary
- Configure relational connections (SQL Server, ODBC, Oracle)
- DocAI solution projects
- Name conventions
- Country settings, tax codes and design language
- Add, modify, delete, import and export string substitutions
- Custom entities (deprecated NLP)
- Custom sentiments (deprecated NLP)
- Test and optimise a project
- Keyboard shortcuts (Transformation Designer)
- Transformation Designer design-time logging
- Production application log files (Transformation Server)
- Project Settings: General tab
- Auto optimization of the AFC
- Update a project after document type changes in Advanced Studio
- Group locators: shared Advanced tab (training type and confidences)
- Transformation Designer user interface

## Project upgrades: merge local changes into a new version
For a project with local changes when the package is upgraded to a newer version.
**Where:** **File** > **Merge Local Changes from Previous Version** > **Choose Project Version with Desired Local Changes** > pick version > **Select Items to Merge** (yellow = changed, green = new, red = name conflict, renamed on merge; hover or information button to review; **Select All**) > **OK**.
Merged item types: Recognition Profiles, Classes, Field Groups, Fields, Locators, Dictionaries, Databases, Image Cleanup Profiles, Country Settings, Validation Methods, Formatters, Table Models, Global Columns, Table Header Packs, Connections, Script Variables; scripts only for custom content below the marker line.
Customization rules:
- Do not delete, move or rename existing classes, field groups, fields or locators (re-adding changes the internal ID).
- Prefix new items so they will not clash with future releases (e.g. "Custom_").
- Put script below the line reading Modify script only below this line; anything above is not merged and can break the package.
- In script, refer to lookup fields and other items by name, not index.
- Do not remove databases, dictionaries, recognition profiles, table models or other dependent settings; you may add a language to a recognition profile.
- Keep notes of all changes to redo them manually and to confirm the merge.
Manual training-set merge (document sets and training sets are not merged; do steps 1-3 before merging or all training data is lost): open each training set, find its path in the Documents pane header (or **Open in Windows Explorer**), copy it outside the project; merge; open the copy as a test set in the merged project; add documents to the right training sets; train.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ProjectUpgrades.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_MergeTrainingSetsManually.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_MergeProjectwithLocalChangestoNewVersion.html

## Deployment and staging: preserved settings and centralized database connections
When new versions of processes with classification and extraction groups are imported (multiple sites, OPMT, cloud), environment-dependent settings are preserved, so they need not be re-edited per environment.
Preserved settings: dictionary import paths; local fuzzy database import paths; Associative Search Database paths; relational database connections; Tungsten Search and Matching Server settings; script variables.
Centralized relational database connections: a connection is configured separately from tables/views, so several tables in one database share one connection; a password change means updating only the connection.
**Gotchas:**
- On the first import into a new environment, database connections must be updated manually; later imports into that environment keep them.
- Associative Search Databases are deprecated and will be removed; switch to a local fuzzy database or a remote fuzzy database via Tungsten Search and Matching Server.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_DeplymentandStaging.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ConfigurationSets/c_ConfigurationSettingPreservation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_CentralizedRelationalDatabaseConnections.html

## Document sets: concepts and preconfigured sets
A document set is a container of document subsets used to configure, test, train and optimize a project; managed in the Documents window.
- New projects get three training sets automatically: **Classification Set**, **Extraction Set**, **Table Extraction Set**; plus **Selection** and **New Samples** (New Samples only if online learning is enabled). Preconfigured sets cannot be deleted, detached or removed.
- Projects from before 2026.4: all training sets (and hierarchies) are converted to document sets with subsets.
- Management tasks listed: add/remove sets; add, duplicate, rename, remove, set default, copy & split subsets; add documents; copy/move by drag-and-drop; set Classification/Extraction Set; exclude a subset from training; change view; Thumbnails-view split, merge, move, rotate, classify, delete page; manage New Samples; configure the project hierarchy from a document set.
**Classification Set:** documents stored as .xdc (image, text and coordinates viewable after training). One document now trains both layout and content classification. Cannot be deleted unless another set is made the Classification Set (e.g. an existing directory hierarchy added as a set).
**Extraction Set:** ideal examples with good extraction results per class; List View and Thumbnail View only; same replace-then-delete rule; supports resolving training conflicts.
**Table Extraction Set:** trains table detection. No online learning for table detection: retrain manually, then release. Only the <All Documents> subset; Table Training works with the <selected class> filter. Unclassified documents show only under <no filter> and are excluded. Classified documents start excluded until at least one table label is added, then are included automatically. Toggle inclusion via the **Use** column. Excluded documents still show predicted labels in Table Training. Training uses all confirmed and protected documents of the selected class.
**Gotchas:**
- Table Extraction Set: no more than 2000 training documents, or performance suffers.
- Add documents to the Table Extraction Set already classified and with recognition results.
- Manually including a table document with no labels may cause training issues.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_ManageDocumentSets.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_PreconfiguredDocumentSets.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_ClassificationTrainingDocumentSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_ExtractionTrainingDocumentSet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_TableExtractionTrainingSet.html

## Keep training documents out of the TotalAgility database
For security or size concerns (database size, project download for editing).
1. Open the project; right-click a training document > **Open in Windows Explorer** to find the temporary location.
2. Copy the ClassificationTraining or ExtractionTraining folders to a safe location (a persistent UNC path available to all project developers is recommended).
3. Open the copies as new Test Sets; right-click > **Use as Classification Training Set** or **Use as Extraction Training Set** (the old training sets become test sets).
4. The old sets are still stored and synchronized with the database: select their <All Documents> subset and delete all documents (this removes the documents from disk); on save the database holds an empty training set. Repeat for the other old training set if needed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_ExcludingTrainingSetsfromDatabase.html

## Document subsets, default subset and <All Documents>
- Set > subsets > documents. Adding a set creates a default subset (named with the current date and time, renamable) and the <All Documents> subset.
- All subsets share the set's directory structure; a subset that does not follow it cannot be added; some subsets may therefore be empty for some directories.
- Default subset: holds most documents. In training sets it stores documents flagged for online learning (for the Extraction Set, all newly added training documents). For test sets, copied/moved documents land here when no subset is chosen.
- <All Documents>: created automatically, holds read-only references (not copies) to every unique document in the set's subsets; cannot be the default subset and cannot be deleted. Useful to test or benchmark the whole set at once. Edit documents in their real subset.
**Gotchas:** deleting a document from a subset leaves it in <All Documents>; remove it there too to remove it from the project.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DocumentSetsandDocumentSubsets.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DefaultDocumentSubset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_AllDocumentsSubset.html

## Document set attachment
New document sets are not attached by default: after reopening they appear only in Recent Documents. Attached sets appear in the Documents window every time and load quicker than loading each document separately. Detach with **Detach Document Set from Project** (still in Recent Documents). Preconfigured sets cannot be removed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DocumentSetReference.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/t_AttachingaDocumentSettoProject.html

## Build the project hierarchy from a document set
A pre-sorted folder hierarchy of documents can be used to create the project and class structure automatically; the same documents can later be used for testing. Exact steps are on the page "Add a custom document set for testing" (not in this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_DocumentSettoConfigureProjectHierarchy.html

## Add and maintain a dictionary
Prerequisite: content in a .txt or .csv file reachable at design time and in production.
**Where:** **Project Settings** > **Dictionaries** > **Add** > name > **Dictionary Options** window.
| Setting | Default | Meaning |
|---|---|---|
| **Referenced import file (text or csv file)** | | **File system** (browse) or **Web** (URL; only http://, https://, ftp:// prefixes). **Browse URL** opens **Web Resource**: **URL**, **Test** (green check or red exclamation), **Use Windows authentication** (default No), **User Name** / **Password** (stored encrypted in the project file). |
| **Automatic update from import file** | contradictory: page states both Selected and Cleared | Transformation Server checks the source and copies changes into the project the next time it runs. Enable only if the source changes regularly (checks cost performance). |
| **Word** | | List of entries; a **Replacement Text** column appears when a delimiter is set and auto replacement is on. |
| **Ignore Case** | Selected | Lower-cases search and lookup strings. |
| **Additional delimiter** | space, hyphen, comma | Splits compound words ("Diagon-Alley") into separately searched terms; should match recognition delimiters. SPACE is mandatory; removing it can break use in format locators. |
| **Characters to delete** | empty | Filters unwanted characters from input. |
| **The import file contains auto replacement values** | Cleared | Second item per line becomes Replacement Text. Without it, multi-value lines are one entry. |
| **Field delimiter** | ; | Separates word from replacement value. |
Maintenance: **Remove** deletes; **Rename** (then **Import** to refresh content); **Properties** edits; **Import** (confirm Yes) manually refreshes from source when auto update is off.
**Gotchas:**
- One million lines with two columns takes about 1 minute to import.
- To use the project on another machine the dictionary file must be reachable at the same path (or copy and re-select it).
- Thin Clients: combo boxes filled from dictionaries are loaded once per cached project unless the `ForceDictionaryUpdate` web.config setting is set (see Thin Client Server Installation Guide). Dictionaries referenced by validation rules update regardless.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Dictionaries/t_AddaDictionary.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Dictionaries/t_WorkWithDictionaries.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Dictionaries/t_ConfiguringaDictionarytoUpdateAutomatically.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Dictionaries/t_ManuallyUpdatingaDictionaryfromSource.html

## Configure relational connections (SQL Server, ODBC, Oracle)
Prerequisite: a connection created in **Relational Connections**. Every type has a **Connection String** (built from the other settings, password fully encrypted and hidden; editable, but any later settings change regenerates and overwrites manual edits), **Test Connection**, and OK (window stays open with an error if the connection fails; **Cancel** to abandon).
| Type | Settings | Gotchas |
|---|---|---|
| Microsoft SQL Server (**Configure Microsoft SQL Server Connection**) | **Server Name** (network list, **Refresh**), **Login information** (**Use Windows Authentication** / **Use SQL Server Authentication**), **User Name / Password** (SQL auth only), **Database name** | A connection that fails its test cannot be added. |
| ODBC (**Configure ODBC Connection**) | **Data source name (DSN)** (system and user DSNs on the local machine, **Refresh**), **User Name / Password** | Only 32-bit ODBC drivers (C:\Windows\SysWOW64\odbcad32.exe). The same DSN must exist on the Transformation Designer machine, every Transformation Server and every User Interactive Module workstation. Table or view names must not end in ".txt" or ".csv". |
| Oracle (**Configure Oracle Connection**) | **Oracle Server/TNS** (name or IP plus TNS), **User Name / Password** | Oracle .NET driver required (else a warning and Oracle cannot be added); restart the server after installing or upgrading drivers. Connects to a table, view or private synonym; only private synonyms, and only for tables and views. |
Authentication: **Use Windows Authentication** uses the current user's sign-on; if the Transformation Server Batch Processing Service accesses the database, run that service under a Windows user account, not the default local system account (set in the Service Configuration tool). **Use SQL Server Authentication** uses a SQL account regardless of which user validates. Credentials given for a connection should be valid for all users and scripts using it; passwords are encrypted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_AddingaMicrosoftSQLServerRelationalDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_AddinganODBCRelationalDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_AddinganOracleRelationalDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_RelationalDatabaseAuthentication.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_CreatingAConnectionToARelationalDatabase.html

## DocAI solution projects
DocAI (web-based) builds a classification and extraction solution with process maps and forms from a few samples; it creates a classification or extraction group Transformation Designer project. If you modify that group in Transformation Designer (or Advanced Studio), the DocAI designer is no longer available for the solution. Existing jobs are unaffected; new jobs use the modified group once released. Extend in Transformation Designer when you need more complex locators or scripting.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_CaptureSolutionProjects.html

## Name conventions
| Item | Rules |
|---|---|
| Classes | Any characters (including non-western and right-to-left), but with online learning Windows reserved names cannot be used (folders are created from class names). |
| Fields | No spaces; must not start with a digit; not allowed: `/\"*?:<>|` and `#!£$%^&,.` |
| Formatters | No spaces or underscores (cannot be typed; pasting them gives a warning). |
| Locators | No spaces; all other characters allowed. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_NamingConventions.html

## Country settings, tax codes and design language
Country-specific settings make extraction fit the country: tax model, tax rates, rounding (**Project Settings** > **Country Settings**), and date/amount formats via field formatters (**Formatting** tab). Group locators (invoice date, order date, total amount) depend on these; field formatting can also apply when a user edits a field in Validation.
**Configure countries:** **Country Settings** > **Add**/**Delete** countries (**Country Selection** window); per country:
| Setting | Default | Meaning |
|---|---|---|
| **Tax rate settings** | **VAT (e.g. Europe)** | Add/Delete rates. VAT: `NetAmount * TaxRate = TaxAmount`, `NetAmount + TaxAmount = Total` (Amount Group Locator). **Sales and Use Taxes (e.g. US)**: `SubTotal + Postage + Packaging - Discount + TaxAmount1 +…+ TaxAmount4 = Total`; rates often unknown. International invoices without tax work with either model. |
| **Maximum allowed rounding error** | 0.02 | How close calculated values must match the document. |
**Design language:** **Project Settings** > **Localization** > **Select project design language**; save and restart the application. Default = application language. Transformation Designer supports only English and Japanese (application language set in Transformation Designer Options; help in both).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/LanguageandCountrySettings/c_ManageLanguageAndCountrySpecificSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/LanguageandCountrySettings/c_ProjectsLanguageAndCountrySpecificSettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/LanguageandCountrySettings/c_ExtractionLanguageAndCountries.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/LanguageandCountrySettings/t_SettingtheProjectDesignLanguage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/LanguageandCountrySettings/t_ConfigureCountriesandTaxSettings.html

## Add, modify, delete, import and export string substitutions
Open the relevant properties window first (Address Evaluator or Local Fuzzy Database), then work in the **String Substitution** group.
- Add: type **Search Text** (a possible locator result or database lookup search string; replaced before comparison with the database), type **Replacement Text**, **Add**. Search text should be unique and longer than the replacement text.
- Modify: select the row, edit **Search Text** / **Replacement Text**, **Modify**.
- Delete: select the row, **Delete**, confirm Yes.
- Import (databases only): **Project Settings** > **Databases** > **String Substitution** group > **Import** > select a *.sdl file > **Open**. A database holds only one set of substitutions; importing over an existing set replaces it (you are warned and can abandon).
- Export: same group, save as *.sdl to reuse in another project using the same database (the procedure text says to select Import; see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/StringSubstitutions/t_AddingaStringSubstitution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/StringSubstitutions/t_ModifyingaStringSubstitution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/StringSubstitutions/t_DeletingaStringSubstitution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/StringSubstitutions/t_ImportingaStringSubstitution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/StringSubstitutions/t_ExportingaStringSubstitution.html

## Custom entities (deprecated NLP)
Map recognised text to a normalised entity value (for example model numbers to a product category). Requires the language pack.
- Folder (create if missing), next to the project (Project node in the Project Tree shows the project path as a link): `\Custom\SalienceData\<language>\salience\entities\<EntityTypeName>\`
- `<language>` codes: de, en, es, fr, it, ja, ko, nl, pt, ro, zh.
- The entity type folder name (singularised if the engine sees a plural noun, for example Cars returns "Car") is the returned Entity Type, visible in a table field with the Named Entity Locator or in the XDoc Browser.
- File: any name, extension .cdl, tab-delimited `Entity Search Text<tab>Entity Label<tab>Normalized Entity Name`. Label and normalised name optional; the normalised name, if present, is returned. Entity Label is not currently supported (leave empty).
- Example: lines "Ford F250 / Car / Ford F-series truck" and "Honda CBR 125 / Motorcycle / Honda CBR motorbike" return "Ford F-series truck" and "Honda CBR motorbike" from a sentence naming both vehicles.
- After creating or editing a .cdl file: class with the Named Entity Locator > **Natural Language Processing** group > **Stop Engine**; reload test documents without OCR data; if still missing, restart Transformation Designer.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/c_ManageCustomEntites.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/c_CustomEntityFolderStructure.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/c_CustomEntityFileFormat.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/c_CustomEntitiesSampleinProduction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/t_EditingandCreatingCustomEntities.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/t_EditACustomEntityFile.html

## Custom sentiments (deprecated NLP)
The engine's sentiment dictionary scores words and phrases from -1 to 1; only listed entries count. Override per project:
1. Create `\Custom\SalienceData\<language>\salience\sentiment\` next to the project.
2. Copy `\Program Files (x86)\Common Files\Tungsten\Salience7.0\<language>\salience\sentiment\general.hsd` there.
3. Add or change lines `Word or Phrase<tab>Value between -1 and 1`, keeping alphabetical order (for example slang like "da bomb" that scores wrongly).
4. Save, select a class > **Stop Engine**, test.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/c_CustomSentiments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/CustomEntities/t_AddCustomSentiments.html

## Test and optimise a project
Recommended order:
1. Test each class's locators on as large a document set as possible.
2. Run preliminary tests on a comprehensive set; adjust settings.
3. Optional: separation benchmark against golden files.
4. Classification benchmark against golden files.
5. Extraction benchmark against golden files.
6. **Process Batch** (Process menu) on a document set; repeat 2-6 until satisfied.
7. Process batches of unseen documents through TotalAgility; repeat 2-7 if results are low.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/TestingandOptimizingaProject/t_TestingandOptimizingaProject.html

## Keyboard shortcuts (Transformation Designer)
| Key | Action |
|---|---|
| Ctrl + H | Show the Assign Class pane in the Documents window |
| Ctrl + N / Ctrl + O / Ctrl + S | New project / open project / save project |
| Ctrl + P | Open Project Settings |
| F1 / Alt + F1 | Help / About |
| F2 | Rename the focused item |
| F4 / Shift + F4 | Full text recognition with default profile / recursively |
| F9 / Ctrl + F9 | Document separation (results in Document Separation Results window) / separation benchmark |
| F5 / Shift + F5 | Classify selected documents / recursively |
| F6 / Shift + F6 | Extract selected documents of the selected class / recursively |
| F7 / Shift + F7 | Classify and extract / recursively |
| F10 | Open Edit Training Document window for a document from the Extraction Set |
| Ctrl + F10 | Open Edit Training Document window for a test set document (to add it to the Extraction Set) |
| F11 | Previous document in a batch |
| Ctrl + F11, F12 | Test a content-related runtime script event (both listed with the same description) |
| Pause / Ctrl + Pause | Open Script Code window / open it and break when the script executes (only outside the Script Code window) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_ShortcutKeys.html

## Transformation Designer design-time logging
Off by default. When enabled it records project open, classification training and extraction training. A new log file per project open.
**Where:** edit `\Program Files (x86)\Tungsten\TotalAgility\ProjectBuilder.exe.config`, section `<logSettings>`.

| Key | Default | Values |
|---|---|---|
| `EnableLogging` | `false` | set `"true"` to enable |
| `LogLevel` | `Debug` | `Debug`, `Error`, `Info`, `Warning` |
| `LogPath` | `C:\Temp` | folder for logs |
| `PurgeDays` | `5` | days to keep logs |

File name pattern: `Tungsten_PB_YYYY_MM_DD_HH24.MI.SE-UniqueID.txt` (example in docs uses dashes in the date: `Tungsten_PB_2024-10-14_14.57.49-20196.txt`).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_ProjectBuilderLogs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/t_ConfigureProjectBuilderLogging.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Logging/c_LogFileOverview.html

## Production application log files (Transformation Server)
Production logs for interactive and non-interactive modules are controlled via the Service Configuration Tool (docs also call it Server Configuration Tool / Configuration Tool); location set in the Service Configuration window of the Transformation Server module. Only Transformation Server is listed as generating application logs.
- Tab-separated text file, opens in Excel; new file each day even for multi-day runs.
- File name contains module name, date and time to the second, process ID, and step number where relevant (e.g. several Validation steps).
- Two Transformation Server instances are NOT separated into separate files; iteration numbers go into one file.
- Fixed columns (not configurable): **Time**, **Level** (Error / Warning / Info / Debug), **ProcId**, **Memory(KB)**, **Message (Class.Method)**.
- Retention: **Purge log entries older than (days)** in the Configuration Tool window.
**Gotchas:** Time column may differ from the date in the file name (processing spans days). The Thin Client Server does not support application logging.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Logging/c_LogFileOverview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Logging/c_Logging.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Logging/c_LogFileContents.html

## Project Settings: General tab
Commonly used features. Groups: **Rotation**, **Monitoring**, **Color Conversion to Black and White**, **Online Learning**, **Scripting**. The page lists only group names; individual settings are not described on this page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_ProjectSettingsGeneralSettings.html

## Auto optimization of the AFC
Searches AFC parameter combinations automatically on a document subset.
**Where:** Documents window > select set and subset > **Process** tab > **Train** group > **Optimize Content Classifier** > Adaptive Feature Classifier - Auto Optimization window; **Advanced** opens Optimization Settings.

| Parameter (all selected by default) | Min / Max / Step defaults |
|---|---|
| **Max. number of features** | 1000 / 10,000 / 1000 |
| **Min. feature length** | 3 / 5 / 1 |
| **Max. feature length** | 16 / 64 / 8 |
| **Min. feature frequency** | 2 / 5 / 1 |
| **Min. class entropy** | 0.2 / 0.8 / 0.1 |
| **Use words only** | Selected (full words only) |
| **Use fuzzy string match** | Selected |

Run with **Start**; ends at no further improvement or 100%; **Stop** keeps improvements so far. On **Close** you are prompted to save if quality improved. Then retrain and save; optionally benchmark.
**Gotchas:** Best practice is a separate training set, not the Classification Set (may be too small). Benchmark before and after each change and record changes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_EnablingAutoOptimizationtoTryandImproveClassification.html

## Update a project after document type changes in Advanced Studio
When a document type in the project is renamed, deleted or moved to another parent in Advanced Studio:
1. Non-shared Extraction Group: open it, train for extraction, Save, Release; then open every Classification Group containing it, train for classification, Save, Release.
2. Shared Extraction Group: open it, train for classification, train for extraction, Save, Release.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/t_UpdatingProjectAfterDocumentTypeChangesinTA.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/250_Classification/c_SetUpClassification.html

## Group locators: shared Advanced tab (training type and confidences)
Applies to Trainable Group, Amount Group, Invoice Group and Order Group Locators (identical text on each page). Then configure the **Knowledge Base** tab (covered in another lane) and regions.
| Setting | Default | Notes |
|---|---|---|
| **Training Type** | not stated | **Generic** (keywords and their location; needs good OCR; works on unknown documents with similar keywords), **Specific** (learns a layout; only applies to same layout, for example same vendor; significantly better accuracy), **Both** (specific runs first; if no result, generic searches the whole page). Takes effect after retraining. Does not restrict which knowledge bases are used. Docs recommend generic knowledge bases with training type restricted to specific for newly trained documents. |
| **Search Confidence** | 40 | Generic or Both only; per-field minimum. |
| **Evaluation Confidence** | 60 | Generic or Both only; minimum for the combined group alternative. |
| **Weak Keyword Dictionary** | no dictionary | Generic or Both only. Predefined weak-keyword dictionaries installed per group locator for US English, UK English, German, Spanish, French; update for other languages. |
Group locator gotcha (all four): keep fields in one locator that belong together (same page, same block); use extra instances per block or page, and regions to set the page. Missing or moved trained fields reduce quality.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/TrainableGroupLocator/t_ConfigTGL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/AmountGroupLocator/t_ConfigAGL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/InvoiceGroupLocator/t_ConfigIGL.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/450_Extraction/OrderGroupLocator/t_ConfigOGL.html

## Transformation Designer user interface
Ribbon and Quick Access toolbar on top; dockable windows. Default panes: **Project Tree** (classes, locator methods, fields), **Details** (settings of the selected item), **Documents** (document sets, switched with the Documents toolbar). Status Bar shows the connected TotalAgility server and logged-on user; the connection link opens Advanced Studio. Settings may be greyed out when the user lacks permission.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/100_UserInterface/c_ProjectBuilderUserInterface.html
