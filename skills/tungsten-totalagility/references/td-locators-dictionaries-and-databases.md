# Transformation Designer: locators, Dictionaries and databases

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Dictionaries: overview and where they are used
- Dictionary replacement text
- Dictionaries in regular expressions
- Databases: overview and types
- Fuzzy databases: local versus remote
- Add a local fuzzy database
- Fuzzy databases: Search fields, lookups and filtering
- Add a remote fuzzy database
- Relational databases and access rights
- Create a relational database
- Associative search databases (deprecated)
- Rename or delete a database
- Service endpoints (cloud functionality)
- Word separation characters
- Regular expressions
- String substitutions

## Dictionaries: overview and where they are used
Dictionaries support classification, extraction, validation and formatting.
**Where:** **Project Settings** > **Dictionaries** tab (lists name and file location). Sample dictionaries are installed to the Transformation Designer application directory (..\Dict).
File formats: .csv (one entry per line; multiple values separated by comma) or .txt (one entry per line; multiple values separated by a field delimiter such as semicolon).
Used in: Date formatter (month dictionary), zone recognition, Format locator keywords, regular expressions, Amount / Invoice / Order group locator weak keywords, Invoice header locator keywords, Table locator start and end of table keywords, Regular Expression Validation methods.
**Gotchas:** After updating a dictionary, save every project that uses it, or production keeps using the old content.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Dictionaries/c_ManageDictionaries.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Dictionaries/c_SampleDictionaries.html

## Dictionary replacement text
Only the first two items per line are read: item 1 is the **Word** found on the document, item 2 is the **Replacement Text** stored in the XDoc value; further items are ignored. Example: `Jan;01` turns "Jan 20, 2009" into "01.20.2009" (with the Date Formatter settings). Replacement Text is also used as the description of a combo box entry.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Dictionaries/c_DictionaryReplaceText.html

## Dictionaries in regular expressions
A dictionary can be embedded in a regular expression to match composite expressions containing words. The dictionary part does a fuzzy search that can return partial matches (entries "b" and "all" can match "allow", "all", "ball"). Also usable in Regular Expression Validation methods.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Dictionaries/c_DictionariesandRegularExpressions.html

## Databases: overview and types
Databases serve locators (extraction), validation forms and scripts. Types: Associative Search Database (deprecated), Local Fuzzy Database, Remote Fuzzy Database, Microsoft SQL Server, Oracle and ODBC relational databases. Rename and delete are available.
**Where:** **Project Settings** > **Databases** tab (**Databases** group; **Relational Connections** group).
**Gotchas:** Associative Search Databases are deprecated and will be removed in a future release; Tungsten recommends a local fuzzy database or a remote fuzzy database via Tungsten Search and Matching Server.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_ManageDatabases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_CreatingAConnectionToARelationalDatabase.html

## Fuzzy databases: local versus remote
A fuzzy database is an export of one table or view of a relational database, indexed for fast non-exact text matching. Use when the source is static, on a secured network, holds sensitive data in other tables, or is large.
| | Local Fuzzy Database | Remote Fuzzy Database |
|---|---|---|
| Configured and maintained | In the project | In Tungsten Search and Matching Server |
| Changes | Must update database and content to propagate | Handled outside the TotalAgility workflow |
| Memory limit | Memory of the Transformation Server / interactive module machine | Server runs 64-bit; much larger databases supported |
File format rules: one record per line; CR+LF or LF; ANSI or UTF-8 with BOM (UTF-8 without BOM is read as ANSI); configurable field delimiter (double characters such as `::` not supported); values may be double-quoted to contain the delimiter; header line optional; every record must have the same number of columns (empty values still delimited), otherwise the record is skipped on import with a message.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_FuzzyDatabases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_FuzzyDatabaseCSVandTextFileFormats.html

## Add a local fuzzy database
**Where:** **Project Settings** > **Databases** > **Databases** group > **Add** > **Add New Database**: **Database Name**, **Database Type** = **Local Fuzzy Database**.
| Setting | Default | Meaning |
|---|---|---|
| **Referenced import file (text or csv file)** | **File system** selected | Or **Web** (URL, **Browse URL**, credentials). Import starts when the window closes; 1 million lines x 3 fields is about 1 minute. |
| **Column Configuration** | | Per column: **Column name** (renamable), **Search** (include in searches: select for every field that may appear on the document), **Filter** (include in filtering index; script-only filtering; visible only with in-memory index and Advanced processing). |
| **Ignore Case** | Selected | |
| **First line contains caption** | Selected | First record = column headers; names become field names in a Database Locator. Enabling it later updates the project automatically. Leaving it off with a header row makes headers a data value. |
| **Field delimiter** | ; | One or more characters; **Tab** checkbox adds tab. Multiple delimiters can behave unexpectedly. Changing it can change the field count and invalidate locators or fields (warning shown). |
| **Word separation characters** | space, hyphen, comma | Compound words split; must match OCR delimiters. **Tab**, **Space** checkboxes. |
| **Characters to ignore** | `."'!` | Filtered from input, for example quotes used to protect a delimiter inside a value. **Space** checkbox. |
| **Filtering is case sensitive** | Selected | Script filter text must match case exactly, else no records. Needs a Filter column, in-memory index and Advanced. |
| **Automatic update from import file** | Cleared | Transformation Server overwrites the local copy when the source file (absolute path) has a newer date; needs file permissions for the server. |
| **Load database index in memory** | Selected | Speeds searches by a factor of ten or more; 1 million addresses x 3 fields is about 100 MB. Off = partly on disk, slower; disables Filter. |
| **Database processing** | **Advanced** | Advanced = more accurate, parallel searches, depends on memory and cores; enables locator speed/accuracy tuning. **Basic** = faster on weak machines, less accurate, disables Filter (replicates 5.0 search behaviour). Compare with extraction benchmarks. |
| **String Substitution** | | Search Text to Replacement Text, applied to document and database; import/export lists. |
| **Table Records Preview** | | Preview. |
Update when auto update is off: select the database > **Import** > Yes (cancellable).
**Gotchas:** Best practice is to stay under the default supported 5 million records; more needs more memory and may be slower; consider a Remote Fuzzy Database.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_AddingaLocalFuzzyDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_ImportingaLocalFuzzyDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_LocalFuzzyDatabaseAutomaticUpdates.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_LoadaLocalFuzzyDatabaseinMemory.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_DatabaseProcessingandLocalFuzzyDatabases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_LocalFuzzyDatabaseColumnHeaderNames.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_FuzzyDatabaseFieldDelimiterCharacters.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_FuzzyDatabaseCharacterstoIgnore.html

## Fuzzy databases: Search fields, lookups and filtering
- Database Locator: select **Search** only for fields printed on the document; extra Search fields enter the fuzzy index and can lower alternative confidence.
- A database lookup (validation) on a fuzzy database requires **Search** on every field it searches.
- If one database serves both a Database Locator and a lookup, use the Database Locator **Search Masks** tab to keep only on-document fields in the confidence calculation.
- Filtering (restricting candidate records) is script-only. For a lookup only, set it in an event after extraction (for example `ValidationForm_DocumentLoaded`); for a Database Locator, before extraction (`Document_BeforeExtract`).
```vb
Private Sub Document_BeforeExtract(ByVal pXDoc as CASCADELip.CscXDocument)
   Dim database As CscDatabase
   Set database = Project.Databases.ItemByName("Database")
   database.ClearFilteringItems()
   database.AddFilteringItem("Department", "Name", "Company")
End Sub
```
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_FuzzyDatabasesFieldsandDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_FuzzyDatabasesandFiltering.html

## Add a remote fuzzy database
Prerequisite: access to Tungsten Search and Matching Server (64-bit OS only) with the database configured and activated there.
**Where:** **Project Settings** > **Databases** > **Add** (the page tells you to pick Local Fuzzy Database as type; see Gaps).
| Setting | Default | Meaning |
|---|---|---|
| **Host name** | | Search and Matching Server host. |
| **Port** | stated as 2200 (server) and 22001 (Load Balancer) on this row; 22000 under Advanced | Must match server or load balancer config. |
| **Database name** | | Read-only list after connecting. |
| **Connect / Disconnect** | | Connects and lists databases. |
| **Credentials** | **Use Windows authentication** Selected | Clear to give **User** / **Password** used for searches in production. |
| **Advanced** | | **Database Hosts** list: **Host name** (name, IP or localhost; network search button), **Port**, **Type** = **All** / **Extraction** (Transformation Server only) / **Validation** (Validation module only). Buttons Add, Remove, Search, Test. |
| **Ignore case during import and search** | Selected | |
| **Word separation characters** | space, hyphen, comma | |
| **Characters to ignore** | `."'!` | |
| **String Substitution**, **Field Names** | read-only | Imported from the server; Field Names previews the first 20 lines and shows column behaviour: bold green header = filter column; disabled italic = not used for fuzzy match; disabled italic + green = filter only. Filter columns must be chosen in Search and Matching Server at import. |
Load balancing / high availability: **Properties** > **Advanced** > **Add** host, set port and optional Extraction or Validation type. All hosts must hold identical (synchronised) databases or results differ. A host can be a stand-alone server or a Load Balancer fronting a cluster. Typical split: one server for Database Locator extraction, another for Fuzzy Database Lookup in Validation.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_AddingaRemoteFuzzyDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_ConfiguringLoadBalancingandHighAvailabilityforRemoteFuzzyDatabases.html

## Relational databases and access rights
Supported: Microsoft SQL Server, ODBC connected databases, Oracle. Flow: create a connection, configure it (SQL Server / ODBC / Oracle), set authentication, create the relational database.
Add connection: **Project Settings** > **Databases** > **Relational Connections** group > **Add** > **Add New Connection**: **Select a connection type** (Microsoft SQL Server, ODBC, Oracle) and **Name**; OK opens the type-specific configure window.
Oracle: set up access rights, install the Oracle .NET driver and restart the server; Oracle 11g or 12c clients are not supported. Minimum login permissions: CONNECT SQL, CREATE SESSION, SELECT ANY TABLE or READ ANY TABLE; SELECT on each view, table or synonym (and on the object behind a synonym).
SQL Server: login needs CONNECT SQL and VIEW ANY DATABASE and must not be denied VIEW ANY DEFINITION. Database user in the public role with CONNECT, VIEW DEFINITION (or server-level VIEW ANY DEFINITION) to list tables/views, SELECT at database or object level, SELECT on sys.databases, sys.tables, sys.types, sys.assemblies, sys.objects, sys.assembly_types, sys.synonyms, and EXECUTE on sys.sp_columns_managed (defaults on the public role).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_RelationalDatabases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/All_Shared/WholeSharedTopics_Task/shared_t_ConfiguringanOracleDatabaseasSourceforaDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_AccessRightsforMSSQLServerDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_CreatingAConnectionToARelationalDatabase.html

## Create a relational database
**Where:** **Project Settings** > **Databases** > **Databases** group > **Add** > **Database Type** = **Relational Database**.
| Setting | Meaning |
|---|---|
| **Connection** | The relational connection to use. |
| **Table or View Name** | List shown after the connection tests successfully; **Refresh** loads the preview. |
| **Table Records** | Read-only preview of the first 50 records; an error icon with a hover message flags connection or table problems. |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_CreatingARelationalDatabase.html

## Associative search databases (deprecated)
Deprecated and to be removed in a future release; Tungsten recommends local or remote fuzzy databases instead.
- Fuzzy algorithm that separates best from second-best alternative better than a fuzzy database (fewer false negatives); described as faster and more accurate.
- Only fuzzy databases offer: source file by URL, replacement-text normalisation, exclusion databases (for example to exclude sender addresses when a document has several addresses), UTF-8 and Big Endian encodings.
- CSV must be ANSI or Unicode little endian, starting with a BOM (Notepad++ can re-save).
- On Azure, **Automatic update from import file** is not supported.
- Database Locator results are not highlighted on the document (they are for fuzzy databases).
- For invoices, define Database Locator regions for the top 35% and bottom 30% of each page instead of the default whole-page search, then test.
Add: **Database Type** = **Associative Search Database**; settings **Import from a semicolon-separated CSV file**, **First line contains captions** (default Selected), **Automatic update from import file** (default Cleared; updates when Transformation Server runs), **Field Configuration** (Field Name, Search, Filter for script filtering), **Column used as record identifier** (unique alphanumeric; first column by default).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_AssociativeSearchDatabases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/c_AssociativeSearchvsFuzzyDatabases.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_AddanAssociativeSearchDatabase.html

## Rename or delete a database
**Where:** **Project Settings** > **Databases** > select database > **Rename** (type, Enter) or **Remove** (confirm Yes). Removing a database from the project does not delete the source; for local fuzzy databases delete the .csv/.txt manually if no other project uses it. Best practice: remove unused databases.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_RenamingaDatabase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/Databases/t_DeletingaDatabase.html

## Service endpoints (cloud functionality)
Change only as instructed by your administrator.
**Tungsten DocAI Accelerators** (pre-trained models for the Predefined Document Type Locator):
| Location | Endpoint |
|---|---|
| Europe | https://eu.cex.kofaxcloud.com/Services/SDK/Extract/v1/ |
| North America | https://na.cex.kofaxcloud.com/Services/SDK/Extract/v1/ |
**Azure AI Document Intelligence Service** > **Provider** (default **Tungsten**; list can include providers configured in TotalAgility, see Advanced Studio Help):
- **Tungsten**: read model with a Tungsten volume licence.
- **Tungsten with Layout**: layout model with a Tungsten volume licence.
- **Bring Your Own License**: your Endpoint and API Key; use model version 3.1 or higher. On-premise: dedicated Azure account, install the `mcr.microsoft.com/azure-cognitive-services/form-recognizer/read-3.1` docker container, add connection info (the container supplies the API key, none needed in Transformation Designer).
- If Azure AI page recognition profiles use table detection with the project-wide provider, you cannot switch to a provider without the layout model (error).
**Generative AI Provider for Classification** and **Generative AI Provider for Extraction**: **Provider** = large language model for generative AI classification or extraction in this solution (default **Tungsten**, the model configured in TotalAgility; list maintained in TotalAgility). Each section has **Refresh** to reload lists after changes in TotalAgility.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/ServiceEndpoints/c_ManageServiceEndpoints.html

## Word separation characters
A separation character ends a word so compound words ("Diagon-Alley") are searched as separate words. Defaults per page recognition profile: OmniPage 2025.1, Tungsten Clarity 1.0 and Mixed Print (when no machine print input profile is chosen): `/:()-#`. Fuzzy databases: stated here as hyphen and comma (the fuzzy database pages say space, hyphen, comma).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_WordSeparationCharacters.html

## Regular expressions
Used in format locators, validation methods and formatters; predefined templates exist. Syntax from the docs (plain text, pipe written as "or" inside this table):
| Format | Meaning | Example | Matches |
|---|---|---|---|
| c | one character | a | a |
| . | any character | b.g | bug, bag |
| \d | one digit | a\d | a5 |
| set in square brackets | one of a set | [abc] | a, b, c |
| [c1-cn] | one of a range | [a-z] | b, g, x |
| ? | previous term optional | x\d? | x, x7 |
| + | previous term one or more times | \d+ | 4, 2323 |
| * | previous term zero or more times | x\d* | x, x100 |
| {n} | exactly n | y{3} | yyy |
| {m, n} | m to n | \d{5,9} | 12345 |
| \ | escape special characters | \$ \\ \- \? \. | $ \ - ? . |
| () | group | a(\$\$)?b | a$$b, ab |
| (e1 or e2), written with a pipe | choice | (abc or ABC) | abc, ABC |
| \n | back reference | (\d)x\1 | 1x1, 2x2 |
- Dictionary inside a format locator expression: type the dictionary name between two § signs (§ via Alt + 0167).
- Special ASCII characters by hex code: \x21 (!) to \x2B (+), \x5E (^), \xA7 (§); ranges allowed, for example [\x21-\x29] matches !"#$%&'().
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/c_RegularExpressions.html

## String substitutions
Replace Search Text variants with one Replacement Text (for example "Ave.", "Aven." to "Av.") so results are consistent. Usually many Search Text values map to one Replacement Text.
Managed in the Address Evaluator **General** tab properties or in the Local Fuzzy Database properties. Add, modify, delete everywhere; export and import only for database string substitutions (not in the Address Evaluator).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/StringSubstitutions/c_ManageStringSubstitutions.html
