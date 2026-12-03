# Generative AI and AI Knowledge Base

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Generative AI: concept, providers, retry codes
- Configure a Generative AI provider (OpenAI Compatible, Azure OpenAI, Custom LLM, AI Agent)
- Tungsten AI provider (built-in Generative AI provider)
- Maintain a Generative AI integration
- AI Knowledge Base: concept and integration settings
- AI Knowledge Base indexes, custom index fields and semantic configuration
- Tungsten AI knowledge base provider
- Maintain an AI Knowledge Base integration
- Ch. 14 Generative AI
- Ch. 17 Integrate with other systems: AI Knowledge Base

## Generative AI: concept, providers, retry codes
Integration with generative AI providers: OpenAI, Azure OpenAI, any custom LLM, and AI Agent; plus the ready-to-use Tungsten AI provider (used by Copilot for development and Copilot for extraction; supports images). Used to generate processes, cases, case fragments, flow rules, decision trees, custom services, data models and forms, and by the Generative AI chat control.
**Where:** Integration > **Generative AI**
Retry codes (transient failures that should trigger retries; do not retry bad request or auth failures):
| HTTP status | Meaning |
|---|---|
| 408 | Request timed out / canceled |
| 409 | Resource state conflict |
| 429 | Rate limit exceeded |
| 502 | Upstream service error |
| 503 | Service overloaded/unavailable |
| 504 | Upstream service timed out |
**Gotchas:** OpenAI accounts that have "custom instructions" set are not supported.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_generativeAI.html

## Configure a Generative AI provider (OpenAI Compatible, Azure OpenAI, Custom LLM, AI Agent)
More than one provider integration can be added. The Tungsten AI provider exists by default.
**Where:** Integration > **Generative AI** (**Generative AI providers** page) > **New** (**New AI provider configuration**) > **Type**
Provider types: **OpenAI Compatible** (default; any OpenAI-API-compatible endpoint, third-party results may vary), **Azure OpenAI**, **Custom LLM**, **AI Agent**. Each can be configured as a Standard model (no image) and/or Vision model (image input).

OpenAI Compatible, general settings:
| Setting | Meaning / default |
|---|---|
| **ID** | Unique; cannot be edited after save |
| **Display name** | Name in list |
| **Use legacy function syntax** | Send requests with legacy "function" syntax instead of the latest "tools" syntax. Applies when Copilot, Generative AI activity or Generative AI action uses Data objects; model must support the chosen syntax or an error occurs |
| **Use provider for Copilot for development** | Default: Clear |
| **Default provider for Copilot for extraction** | Default: Clear. Accuracy-sensitive: docs recommend Tungsten AI (default) or a tested Azure OpenAI compatible model |

Standard Model settings:
| Setting | Meaning / default |
|---|---|
| **API URL** | Provider endpoint |
| **Authentication** | **API key** or **OAuth** (select configured OAuth server; token is fetched, put in Authorization header and refreshed per the OAuth server refresh interval) |
| **Use custom API key header** | Specify your own API key header name (Default: Clear = default header name) |
| **API key** | Supported API key version 2024-10-21; max length 2,000 characters |
| **Model** | e.g. gpt-3.5-turbo |
| **Temperature** | Default 0.5, min 0, max 2. Ignored (fixed at 0) when the provider is used as Copilot for extraction |
| **Reasoning effort** | Optional: **Auto (Default)**, **None** (latency-critical), **Low**, **Medium**, **High**, **Extra High** |
| **Timeout in seconds** | Default 300, min 120, max 3600 |
| **Retry count** | Default 5, min 0, max 100. Timeout and retry apply to Copilot, Copilot for extraction, dashboard insights, Copilot insights and vision usage |

Vision Model settings: **API URL**, **Authentication**, **Use custom API key header**, **API key** (same rules), **Model** (optional, e.g. gpt-4-vision-preview), **Token limit** (Default 3000; caps tokens sent per request), **Timeout in seconds** (300/120/3600), **Retry count** (5/0/100). If vision settings are missing or the model does not support images, an error appears.

Azure OpenAI: same options as OpenAI; no model needed (Azure ignores it); do not put an API version in the URL (ignored if present); TotalAgility picks the right API version and URLs.

Custom LLM (and **AI Agent**, which has the same options): **ID**, **Display name**, **Process** = a custom service or synchronous process with these variables (or **Create new process** to auto-generate one, which then appears on the Business processes page):
| Variable | Type | Direction | Auto-created ID (initialization order) |
|---|---|---|---|
| Input Prompt | String | input | `INPUT_PROMPT` (1) |
| Temperature | Double | input | `TEMPERATURE` (2) |
| Document Content | String | input | `DOCUMENT_CONTENT` (3) |
| Document Type | String | input | `DOCUMENT_TYPE` (4) |
| Use seed | Bool | input | `USE_SEED` (5) |
| Seed | Short | input | `SEED` (6) |
| Document | Document | input | `DOCUMENT` (7) |
| Output | String | output | - |
| Error Raised | Bool | output | - |
| Status Code | Short | output | - |
| Error Message | String | output | - |
- Document variable gets the document instance ID when a TotalAgility document is used. When a form's Generative AI chat control or Copilot uses AI Agent as provider with an inline image source, Document Content receives the image as base64.
- Variable names may be renamed as long as the initialization order is unchanged.
**Gotchas:**
- Reasoning effort with tools: for OpenAI set it to "None" during Copilot-for-development process/form creation and MCP server interactions (they use functions/tools); for Azure OpenAI the parameter is automatically excluded when functions/tools are used. Use "Auto" for non-reasoning models.
- Only one provider (OpenAI Compatible or Azure OpenAI) can be the Copilot for development, and only one the Copilot for data extraction, when several are configured.
- After save the API key is encrypted; only the last five digits are shown.
- A process configured as a Custom LLM provider cannot be deleted.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_generativeAIintegrate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_generativeAImaintain.html

## Tungsten AI provider (built-in Generative AI provider)
Out-of-the-box provider used for Copilot for development and Copilot for extraction; supports images.
**Where:** Integration > **Generative AI** > select the Tungsten AI provider
| Setting | Meaning / default |
|---|---|
| **ID**, **Display name** | Read-only |
| **Use provider for Copilot for development** | Default: Selected |
| **Default provider for Copilot for extraction** | Default: Selected |
| **Default provider for classification** | Default: Selected |
| **Default provider for extraction** | Default: Selected |
| **Temperature** | Default 0.5 (0 to 2); fixed at 0 for Copilot for extraction |
| **Reasoning effort** | **Auto (Default)** ... **Extra High**; automatically excluded when functions/tools are used (Copilot for development, MCP server interactions) |
| **Timeout in seconds** | 300 (120 to 3600) |
| **Retry count** | 5 (0 to 100) |
| **Vision timeout in seconds** | 300 (120 to 3600) |
| **Vision retry count** | 5 (0 to 100) |
| **Token limit** | 3000 by default |
| **OAuth server** | Optional; only when reaching Tungsten AI via a proxy that needs OAuth; tokens auto-retrieved and refreshed |
| **Custom headers** | Optional, for a proxy: **Add** > header **Name** > **Type** **Standard** (Default; static **Value**) or **OAuth server** (access token inserted; requires an OAuth server selected) |
At runtime (Copilot for development, classification, extraction) the token goes into the Authorization header and custom headers are sent on every call.
**Gotchas:**
- Temperature, Timeout, Retry count, Vision timeout and Vision retry count do not apply when Tungsten AI is used as Copilot for extraction.
- Changing the Tungsten AI provider URLs (proxy with different URLs) needs a database script from Technical Support.
- Upgrade behaviour: if no provider was previously set for development or extraction, Tungsten AI gets both; if another provider was set for development (or extraction), Tungsten AI gets that flag false and the existing provider is unchanged.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_generativeAItungsten.html

## Maintain a Generative AI integration
**Where:** Integration > **Generative AI**
- Modify: select provider > **Edit AI provider configuration**; ID cannot be edited; Standard and Vision API keys are masked to the last five digits.
- Delete: context menu > **Delete** > **Yes**; only if not in use.
- **Associations**: lists processes and forms using the provider.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_generativeAImaintain.html

## AI Knowledge Base: concept and integration settings
Search across many documents with natural-language queries plus an LLM. Documents (Capture documents and non-document data) are stored in Azure Search. Supports add/delete to the knowledge base and search from forms and activities (AI Knowledge Base activities), with document references that highlight the relevant section. A built-in Tungsten knowledge base provider exists.
Prerequisite: TotalAgility Enterprise system license.
**Where:** Integration > **AI Knowledge Base** > **New** (**New AI Knowledge Base configuration**)
| Group | Setting | Meaning / default |
|---|---|---|
| General | **ID**, **Display name**, **Description** | Description optional |
| Document Chunking | **Azure AI Document Intelligence URL** | Document Intelligence model URL; splits documents into chunks |
| | **Authentication type** | **API key** (default) or **OAuth** (pick OAuth server) |
| | **Use custom API key header** | Default Clear; then **API key header name** |
| | **Azure AI Document Intelligence API key** | Encrypted; supported version 2024-11-30 |
| Storage and Search | **Azure AI Search URL** | AI Search service |
| | **Authentication type** | API key (default) or OAuth; Azure AI Search requires a dedicated OAuth server (Azure requirement) |
| | **Azure AI Search API key** | Encrypted; version 2024-07-01 |
| | **Embedding URL** | Azure OpenAI embedding model deployment, for vectors of chunk and search text |
| | **Authentication type** | API key (default) or OAuth |
| | **Embedding API key** | Encrypted; version 2024-10-21 |
| | **Indexes** | See Add indexes topic |
| LLM Analysis and Insights | **Azure OpenAI provider URL** | |
| | **Authentication type** | API key (default) or OAuth |
| | **Azure OpenAI provider API key** | Encrypted; version 2024-10-21 |
| | **Query type** | Simple (default), Semantic, Vector, Vector simple hybrid, Vector semantic hybrid |
| | **Enable query type override** | Enables "Override query type" in the Generative AI chat control (using knowledge base), AI knowledge base insight type and Search knowledge base activity; activity/control value wins at runtime |
| | **Immediate document analysis data deletion** | Default Clear: analysis data is deleted automatically after 24 hours |
| | **Max number of matches** | Default 5, min 3, max 20 |
| | **Strictness** | Default 3, min 1, max 5; higher = more precision, less recall |
| | **Timeout in seconds** | 300 (120 to 3600) |
| | **Retry count** | 5 (0 to 100) |
**Access control** tab: **Full control** or **Has access** per configuration; search runs with the current user's permissions; by default everyone has full control.
**Gotchas:** Each of the four services (Document Intelligence, AI Search, Embedding, Azure OpenAI provider) has its own **Authentication type** (API key default, or OAuth) and its own **Use custom API key header** (Default Clear; then **API key header name**), not only Document Chunking. Do not include API versions in URLs. API keys max 2,000 characters. Document Intelligence, Embedding and Azure OpenAI may share one OAuth server; Azure AI Search may not.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_AIknowledgebase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_AIknowledgebase.html

## AI Knowledge Base indexes, custom index fields and semantic configuration
**Where:** **New AI Knowledge Base configuration** > add icon for **Indexes** > **Add Index**
Index: **Name**; **Dimensions** (default or inline numeric value matching the embedding model; cannot be changed after the index is created); index fields; semantic configurations; **OK**.
Custom index field (add icon for **Index fields**):
| Setting | Meaning / default |
|---|---|
| **Display name** | |
| **ID** | Defaults to display name; letters, digits, underscores only; cannot start with a number; 1-100 characters |
| **Type** | String, Bool, Int32, Int64, Double, Date, String collection |
| **Vectorized** | Default Clear; creates a value field plus a vector field; vectorized fields must be searchable and retrievable to be used in the chat control and KB activities |
| **Searchable** | Include in text search (String and collection of strings only) |
| **Retrievable** | Return in results (String and collection of strings only) |
| **Filterable** | All types; selected by default and cannot be cleared |
Semantic configuration (add icon for **Semantic configuration** > **Add Semantic configuration**): a Default semantic configuration exists. Settings: **ID**, **Display name** (used when picking it in KB activities/forms), **Title field**, **Content fields** and **Keyword fields** (String or Collection of string; add, remove, reorder). Usable in the AI discovery agent activity, Copilot insights and the Generative AI chat control with a knowledge base. Improves relevance without recreating the index.
**Gotchas:** On saving the KB configuration, indexes are created automatically in Azure AI Search; existing indexes are validated for the internal fields TotalAgility needs. Index fields then appear for mapping in Add to / Delete from knowledge base activities. On upgrade, existing filter fields are converted to the String type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_AIkbaddindexes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_AIkbaddcustomindexfields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_AIkbsemanticconfig.html

## Tungsten AI knowledge base provider
Built-in knowledge base provider; cannot be deleted. Display name is read-only. Configurable: **Indexes** (with semantic configuration), **Query type** (Simple default), **Enable query type override**, **Max number of matches** (5; 3 to 20), **Strictness** (3; 1 to 5), **Timeout in seconds** (300; 120 to 3600), **Retry count** (5; 0 to 100).
**Gotchas:**
- Shared license: you cannot create new indexes; you only see indexes created on this instance (stored in the database).
- On-premise multi-tenant: a tenant sees only its own indexes (tenant database), but index names must be unique across all tenants because the indexing service is shared; a duplicate name gives an error.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_AIknowledgebaseTungsten.html

## Maintain an AI Knowledge Base integration
- Modify (**Update AI Knowledge Base configuration**): ID cannot be edited; indexes can only be added or removed, not edited. Removing an index prompts to delete it from Azure; deleting may cause unexpected behaviour.
- Delete: context menu > **Delete** > **Yes**, then confirm removing indexes from Azure; the integration is deleted after indexes are removed.
- **Associations**: processes and forms using it.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_AIknowledgebasemaintain.html

## Ch. 14 Generative AI
Providers: **OpenAI** and **Azure OpenAI**, plus integration with any custom LLM and AI Agent. The built-in **Tungsten AI provider** is ready to use for **Copilot for development** and **Copilot for extraction** and supports images.
Uses stated:
- Create workflows, business rules, forms, data models and lookups, and translate them into other languages in real time.
- Upload an image or a file such as csv or text, submit a request, and Copilot creates the initial version of a workflow that you can extend.
- Get insights from chart, tile, table, work queue and job list, with responses of a specific word count or style.
- In workflows: extract information from documents, draw inferences.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 17 Integrate with other systems: AI Knowledge Base
Search many documents for answers to natural language queries. Upload Capture documents and non-document data, stored in Azure Search; query with natural language together with an LLM. Configure the integration, add to and delete from the knowledge base, search with a form and activity, view document references with highlighted text. An out-of-the-box Tungsten AI provider can be used with it.
**Gotchas:** requires the TotalAgility Enterprise system license.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
