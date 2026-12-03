# Activities: Knowledge base and custom service

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Custom service activity
- AI Knowledge Base activity group
- Add to knowledge base activity
- Delete from knowledge base activity
- Knowledge discovery agent activity
- Chapter 3: AI Knowledge Base activities and Custom service activity

## Custom service activity
Automatic activity that calls a released custom service. The docs list where it can be used as "business process, case definition custom service, and business rule" (ambiguous: possibly case definition, custom service, or a case definition's custom service).
**Where:** **Type** list > **Custom service** > pick group and **Custom service** (only released custom services listed)
| Setting | Notes |
|---|---|
| Input parameters | Optional; variable or static |
| Output parameters | Optional; process or server variable |
**Gotchas:** Job history records a single entry; you cannot drill into the custom service from job details. On failure the automatic activity failed exception is raised (if configured). On an Integration Server the node can be set to run on the Integration Server. Process documentation shows the custom service group and name.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycustomservice.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycustomserv.html

## AI Knowledge Base activity group
Add documents to, delete from, and search (with LLMs, natural-language queries) an AI Knowledge Base stored in Azure Search: Add to knowledge base, Delete from knowledge base, Knowledge discovery agent.
**Gotchas:** Enterprise tier only; Standard and Advanced tiers see a lock icon. Tungsten knowledge base provider needs the required licenses. Provider is configured in Integration (Integrate TotalAgility with AI Knowledge Base); default chunking preferences come from Chunking settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpknowledgebase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityaddtoknowledgebase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityaddtoknowledgebase.html

## Add to knowledge base activity
Uploads documents, folders or text into a knowledge base index for later LLM search.
**Where:** **Type** list > **AI Knowledge Base** > **Add to knowledge base**
| Setting | Notes / default |
|---|---|
| **Thread pool** | Default **Knowledge Base Thread Pool**; blank for processes imported from versions lower than TotalAgility 2026.1 (add one) |
| **AI Knowledge Base provider** | Configured provider |
| **Index** | Indexes created in Azure AI Search by the integration |
| **Input** | **Document** (one), **Folder** (all documents), String/Data object (text; returns a unique ID usable for deletion) |
| **Tag** | String variable or inline (e.g. SharePoint); only for String/Data object input |
| **Mime type** | e.g. PDF; not for String/Data object |
| **Index fields** | **Name** from integration index fields plus Job ID, Case ID, Case Ref; **Value** from a variable, an Agent (synchronous process with one String input and one output of the field's type) or a custom service. Vectorized fields accept string variables only. Each index field type at most once. |
| **Overwrite if exists** | Default: Clear; not for String/Data object |
| **Suspend job on error** | Default: Clear; only when Overwrite is not selected; suspends if document already exists |
Runtime: content added with identifiers; with an Agent or custom service, a job runs per chunk to compute the index field value (failures reported on the parent job with document name, ID, page and chunk text); mapped String/Data object variable gets the chunk's unique ID; audit log entry recorded.
**Gotchas:** Error if Overwrite is enabled and the document does not exist. Large documents may need a longer target activity duration. On upgrade/import, filter fields are set to Equals with overall operator And.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityaddtoknowledgebase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityaddtoknowledgebase.html

## Delete from knowledge base activity
Removes documents or chunks from a knowledge base index (e.g. outdated test results, fulfilled orders, expired claims).
**Where:** **Type** list > **AI Knowledge Base** > **Delete from knowledge base**
| **Identifier field** | Deletes |
|---|---|
| **None** (default) | All documents |
| Job ID, Case ID or Case Ref | Documents for that job/case |
| **Document ID** | One document |
| **Tag** | Chunks with the tag set in Add to knowledge base (inline allowed) |
| **ID** | Chunks whose ID matches the one returned by Add to knowledge base (inline allowed) |
Also set **AI Knowledge Base provider** and **Index**. Audit log entry recorded.
**Gotchas:** The default **None** deletes everything in the index; set an identifier deliberately.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydeletefromknowledgebase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydeletefromknowledgebase.html

## Knowledge discovery agent activity
Searches the knowledge base from a process (RAG): retrieves chunks and, unless **Search only**, generates an LLM response. **Configuration mode** **Static** (default, also after upgrade) or **Dynamic**.
**Where:** **Type** list > **AI Knowledge Base** > **Knowledge discovery agent**
Static settings:
| Setting | Notes / default |
|---|---|
| **Search only** | Default: Clear. Selected = return documents/references only, no LLM call, token usage 0 |
| **AI Knowledge Base provider**, **Index** | Preconfigured |
| **Input** | Plain text or variable; large prompts in a text editor supporting Markdown, text and variables shown as `{{variableID}}` |
| **Filter fields** | **Name** (Job ID, Case ID, Case Ref, filterable index fields), **Operator** (**Equals**, **Not equals**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **All excluding**, **Any**; last two only for String collection fields), **Value** (string variable). Each filter type once. |
| **Filter operator** | **And** or **Or** |
| **Content fields** | Retrievable fields passed to the LLM (plus Job ID, Case ID, Case Ref) |
| **Use MCP servers** | Default: Clear. Selecting = consent for them to run at runtime. **Add** > **New MCP server** dialog > **MCP server** (preconfigured, see Configure MCP server connection); all its tools become available. **Override tools** limits tools for this activity only (design time only); **Search tools** filter. |
| **Override query type** / **Query type** | Only if **Enable query type override** is set in the integration. **Simple**, **Semantic**, **Vector**, **Vector simple hybrid**, **Vector semantic hybrid**; activity level wins at runtime. |
| **Semantic configuration** | For Semantic or Vector semantic hybrid; default **Default** |
| **Vectorized fields** | For vector query types (with override enabled); fields that are vectorized, searchable and retrievable |
| **Override max number of matches** / **Max number of matches** | Default: Clear / 5 |
| **Use response profile** / **Response profile** | Inline (e.g. word-count/style instruction) or variable |
| **Use seed** / **Seed** | Default Clear / 0, max 32,767; improves (not guarantees) consistency |
| **Include case data** | **Case identifier** (Case ref or Case ID); default items: key case details, history (full), variables, notes. Not available with a Custom LLM provider. |
| **Retry if response empty** | Default: Clear; one immediate retry with the same inputs |
| **Response** | Data object variable; System data model `KBSearchResult`, or `KBSearchOnly` with Search only (`DocumentChunks` list: score, rerankerScore, DocumentId, DocumentName, ReferenceId, ChunkText, Coordinates) |
Dynamic mode: **Search only**, **Dynamic configuration (JSON)** (String with valid JSON, else runtime error; or Data object using System model `KBDynamicSearch`), **Use MCP servers**, **Response**. JSON shape keys: `Settings` {`AIRagConfigurationId`, `AzureAISearchIndex`, `RagFilters`, `OverrideMaxNumberOfDocuments`, `MaxNumberOfDocuments`, `UseSeed`, `Seed`, `OverrideQueryType`, `QueryType`, `FilterOperator`, `ContentFields`, `VectorizedFields`, `SemanticConfigurationId`}, `Query` {`Script`, `RuleType`}, `UseResponseProfile`, `ResponseProfile`, `CategoryId`. Enum values for `QueryType`, `FilterOperator`, `RuleType` are not stated in the docs.
**Gotchas:** Enterprise tier only. Token usage is logged. A custom response data model only gets fields matching the standard model by name/type (chunk text and scores default to 0/null). Upgraded/imported processes: retrievable and vector field lists empty; filters reset to Equals/And. The doc says the re-ranker score is between 0-4 and also "unbounded".
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitysearchknowledgebase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitysearchknowledgebase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityknowledgediscstatic.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityknowledgediscdynamic.html

## Chapter 3: AI Knowledge Base activities and Custom service activity
Add to knowledge base activity, Delete from knowledge base activity, Knowledge discovery agent activity.
- Knowledge base documents are stored in Azure Search; queried with natural language plus LLMs. Default
  chunking preferences can be set (see Chunking settings, not in this part).
- Knowledge discovery agent: search the knowledge base from a process.
- Available only to Enterprise tier customers; Standard and Advanced tiers see it locked (lock icon).
- Custom service activity: automatic; usable in a business process, case definition custom service and
  business rule.
**Gotchas:** the "Add to knowledge base" use cases in the guide are copies of the delete use cases.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
