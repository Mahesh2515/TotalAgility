# Variables and expressions: Data models

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Local data models
- Local data model from a JSON sample
- Document sets
- Document set functions: Unique and Match
- Data models: concept and out-of-the-box models
- Data model designer
- Data models: create a global model and field types
- Data models from sample JSON
- Data models with Generative AI (Copilot)
- Maintain data models
- Chapter 3: Data models (local) and Document set
- Ch. 7 System data: Data models and Out-of-the-box data models

## Local data models
A data model local to a process, business rule, case or custom service; suited to one-off integrations; can be promoted to a global model for reuse. Inherits the process category and is saved as part of the process definition.
**Where:** process modeling bar **Data model** (page **Data models**) > **New** (dialog **Add Data model**): **Name**, **Description**, then add fields.

| Field setting | Notes |
|---|---|
| New field | Default FIELD1 of type Text; double-click to rename. |
| **Name** | Meaningful and unique. |
| **Display name** | Shown at runtime. |
| **Type** | Text, Boolean, Date, Number, Object, List. |
| **Default value** | Only for Boolean, Date, Number. |
| Display properties | Extra for Text, Number, Date (see Add fields to a data model, outside this lane). |

Reordering: drag and drop; order flows through to Data object variables. Objects/lists can move up and down, fields can move between objects, but fields cannot be moved out of a list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_localdatamodel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_datamodellocal.html

## Local data model from a JSON sample
**Where:** **Data models** > **New** > **Load from external source** (dialog **Load from external**), **Type** = **JSON expression** (default); browse or drag a file into **File**, or paste into **File content** (editable preview); optional **Populate defaults from sample JSON** (default clear, asks for confirmation); **Add**.
- Field names follow the JSON; types are inferred, ambiguous ones become string. Works with simple JSON, multiple nested objects and arrays. Edit or delete fields afterwards.
- Field names accept special characters !@#$%^&*()_+-={}|:"<>?,./;'[]\.
- Population of an object is non-strict by default: extra incoming JSON fields are ignored; only fields present in both JSON and model are populated.
**Gotchas:** Unparseable JSON gives an error. Loading a different JSON sample onto an existing tree overwrites the model after confirmation and cannot be undone. Removing a field that is referenced while the model is in use can cause a runtime error. Keep models lean.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_dmlocaljson.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_localdatamodel.html

## Document sets
A group of related documents managed individually or as one, with document rules that decide whether the set is valid (e.g. hold the process until 1 document of type A and 2 of type B arrive). Configurable on a process, case definition and case fragment.
- When on, read-only document set properties are available in the variable selector for decisions, activities and exit conditions: **Valid** (Bool), **Comment** (String), **Count**. A case-level set is available in case fragment decisions (Case document set).
**Where:** **Workflow** > **Business processes**, open process, modeling bar **Document set**, toggle **Define document set for this process** (default Off).
Document types: **New** for **Document types** (dialog **Add document type**): unique **Name**, ID (defaults to name), optional description, **Metadata** fields (Name, ID, **Type** Text/Boolean/Number/Date; **Add and close** or **Add another**), **Add**, then **Save**.
Document rules (need at least one document type; rules start disabled): **New** for **Document rules** (dialog **New rule**): unique **Name** and ID, **Comment**, **Rule** built in the rule editor (process/server variables, document set, functions, predicates), **Validate**, options below, **Add**; order with up/down; save and release.

| Rule option | Effect |
|---|---|
| **Exit if true** | Evaluation stops if the set is valid at this point. |
| **Continue if false** | By default a failing rule stops processing; this lets evaluation continue to the next rule. |

At job creation the set is evaluated; comment and status (passed/failed) show in job details. The Comment property holds the comment of the last failed rule.
Rule expression restrictions: document type fields only on the left-hand side (e.g. Document Type.Field = variable); not inside a function (except the document set functions); never compared with another document type field.
**Gotchas:** Not supported in synchronous processes; a document set enabled process/case cannot be used as an embedded process or subjob. The toggle cannot be turned off if the process contains a configured document set node; turning it off otherwise removes all types and rules.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_documentset.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_documentset.html

## Document set functions: Unique and Match
Only these functions accept document set fields (stated on the Configure a document set page).
Syntax: `Unique(Document Set Field, operator, value, number of documents)` and `Match(Document Set Field, operator, value, number of documents)`.

| Parameter | Content |
|---|---|
| 1 | Document set metadata field |
| 2 | Operator in quotes: >, <, >=, <=, !=, = (strings: only != and =) |
| 3 | Process variable, static value or function; type must match parameter 1 |
| 4 | Number of documents that must satisfy the criterion; 0 means all |

- Unique: number, date and string fields; true if matching values across documents of a type are unique (with a minimum document count).
- Match: true if at least N documents have matching values.
Doc examples with Quantity values 100,200,200,200,500: Unique(Quantity, ">", 50, 3) and (...,2) true, (...,5) false, (...,0) false. Match(Quantity, "=", 200, 3) and (...,2) true, (...,5) false, (...,0) false.
**Gotchas:** The Unique examples are internally inconsistent (three of the five values are 200, so "unique" counting is unclear); test before relying on it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_docsetfunction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_documentset.html

## Data models: concept and out-of-the-box models
A user-defined data structure, used in processes and forms through the Data object variable; simplifies REST integration and saves database storage. Global models are available to all processes, rules, custom services and forms; local models only to the form or process that defines them (good for one-off integrations). Can be built by hand, from sample JSON, or (global only) with Generative AI. Creating/viewing requires permissions (Access control list).
Out-of-the-box models:
| Model | Use |
|---|---|
| `AIDynamicConfig` | Input of a Generative AI activity when Dynamic configuration is enabled |
| `AIDynamicResult` | Return type of a Generative AI activity for results |
| `Document Barcodes` | Barcode data found during document processing |
| `KBDynamicSearch` | Knowledge Base search with criteria defined in the data model |
| `KBSearchOnly` | Search queries only, no extended metadata/results |
| `KBSearchResult` | Knowledge base search-only results |
| `Key Words` | Keyword lists for keyword-based classification, indexing or validation |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_datamodel.html

## Data model designer
**Where:** **System data** > **Data models**, open or **New** (opens in a new browser tab)
**File** tab: **Info** (**Last modified by**, **Last modified date**, **Status** New/Saved/Released, **Version**, **Tags**), **Associations**, **Version history**, **Save**, **Release**, **Close**, **Close and unlock** (released models are locked by default). **Design** tab defines fields; search box, tree view, properties panel.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_dmdesigner.html

## Data models: create a global model and field types
**Where:** **System data** > **Data models** > **New**
Model: name (unique, max 60 characters), optional **Description**, **Category** (default working category). Add fields from the **Field** list on **Design** or with the add button (default FIELD1 of type Text). Field **Name** max 60.
| Type | Default | Display properties |
|---|---|---|
| Text | (string) | **Control type**: **Single line**, **Multi line**, **Drop down** (**Data source** **Lookup** or **Static** items with **Default**), **Email**; **Max number of characters** (default 10,000); **Mandatory** |
| Boolean | Clear | **Default Value** checkbox |
| Date | Current date | **Min date**, **Max date** |
| Number | 0 (decimals and integers) | **Min value** (default -2,147,483,648), **Max value** (default 2,147,483,647) |
| Object | none | nested objects, up to nine levels |
| List | none | repeating data, simple types or named objects |
**Default value** can be **Null** or a value for Text/Number/Date; none for Object and List.
Child fields: add under Object or List; a Column-type child under Object. No object or list at the 9th nesting level. Drag and drop reorders fields (reflected in Data object variables in workflows); fields cannot be moved out of a list.
Unnamed list child: select list, add child, **Name**, **Display name**, simple **Type**, **Unnamed**. Only simple types, only one per list; the first array item decides the element type; mixed arrays (e.g. String and Number) are not supported. Use for JSON arrays of plain values.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_datamodelglobal.html

## Data models from sample JSON
Parse a sample JSON into a field tree; names match JSON keys, types inferred, ambiguous types become string. Works for simple objects, nested objects, multiple objects and arrays (all array elements are scanned so every property is added).
**Where:** data model **Design** > **Load from external source** (dialog **Load from external**)
Steps: **Type** = **JSON expression** (default), browse/drag file or paste into **File content** (editable preview), optional **Populate defaults from sample JSON** (default clear; confirm prompt), **Add**.
Examples in the docs: ISO timestamp string becomes Date; numbers become Numeric; nested object becomes Object; array of objects becomes Complex.
**Gotchas:**
- Field names only support `_` as a special character.
- Unparseable JSON shows an error. Loading a different sample over an existing tree overwrites it (warning, cannot be undone).
- If the JSON root is a list you must map it to the list field inside the created model, not to the data object itself.
- Populated defaults do not fill list fields (no rows at design time).
- Population at runtime is non-strict: extra incoming fields are ignored, only matching fields are filled. Removing a field in use can cause a runtime error.
- Local data models can also be created from JSON (named in the how-to list; no separate procedure in this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_dmjsonexamples.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_dmglobaljson.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/c_datamodel.html

## Data models with Generative AI (Copilot)
Generate a global data model from a plain-language request (e.g. "Expense claim approval").
**Where:** **System data** > **Data models** > **New**, Copilot icon bottom-right (**Chat with Copilot**)
Providers: OpenAI and Azure OpenAI. Copilot returns a read-only model; send follow-up requests to change it ("Enter employee designation after claim amount"), then **Generate** (model is created, locked, redirect in 5 seconds; audit log entry records it was AI-generated) or **Clear & Start over**.
**Gotchas:** using Copilot on an unsaved model replaces it; once saved or released, the Copilot icon disappears. Same non-strict population and removal warnings as JSON models.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_datamodelgenAI.html

## Maintain data models
**Where:** **System data** > **Data models**
- Modify: open (new tab), change, save or release.
- **Copy** ("Copy 1 of").
- **Unlock**: released models are locked; unlock from context menu; opening an unlocked model asks to lock it.
- **Delete**: only if no process, business rule or custom service uses it; deletes the selected version and all lower versions.
- **Versions** > **Delete**: deletes that version and all earlier ones (to free items referenced by old versions).
- Associations: **File** > **Associations**, **View associations by type**: **Process** (processes, cases, custom services) or **Business Rule**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemData/t_datamodelmaintain.html

## Chapter 3: Data models (local) and Document set
- Local data model: defined for a process, rule or custom service; for one-off integrations; can be
  promoted to a global model. Can be created from a sample JSON file: field names match the JSON, types are
  inferred, ambiguous types become string; nested objects and arrays supported; editable afterwards.
- Document set: group of related documents with document rules deciding validity (e.g. halt until 1 doc of
  type A and 2 of type B). Configurable in a process, case definition and case fragment. Read-only
  properties Valid (Bool), Comment (String) and Count usable in decisions, activities, exit conditions;
  case-level set usable in fragment decisions (Case document set).
**Gotchas:** document set not supported in a synchronous process; a document-set enabled process/case
cannot be used as an embedded process or subjob.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 7 System data: Data models and Out-of-the-box data models
User-defined data structure; used in processes and forms through the data object variable; simplifies REST API integration and reduces database storage.
- Global (all processes and forms) or local (only the form or process it is defined for; for one-off integrations).
- Create from a sample JSON: parsed into a tree; field names match the JSON; types implied, ambiguous types set to string; edit types or delete fields afterwards. Works for simple JSON, nested objects and arrays. Default values can be populated from the JSON data.
- Global data models can be generated with Generative AI.
**Gotchas:** list fields stay unpopulated when defaults are taken from JSON, because rows cannot be added to lists at design time.

| Out-of-the-box model | Use |
|---|---|
| AIDynamicConfig | Input of a Generative AI activity when Dynamic configuration is enabled |
| AIDynamicResult | Return type of a Generative AI activity for AI/dynamic results |
| Document Barcodes | Barcode data detected during document processing; classify or populate fields |
| KBDynamicSearch | Dynamic Knowledge Base search with criteria defined in the data model |
| KBSearchOnly | Search queries only, no extended metadata or results |
| KBSearchResult | Knowledge base search-only results |
| Key Words | Keyword lists for keyword-based classification, indexing or validation |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
