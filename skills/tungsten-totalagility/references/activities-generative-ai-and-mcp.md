# Activities: Generative AI and MCP

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Generative AI activity: overview and Static configuration
- Generative AI activity: Dynamic configuration (JSON)
- Condition activity (decision tree only)
- MCP activity

## Generative AI activity: overview and Static configuration
Sends a request (text, image, or document text) to an AI provider and stores the response. Usable in all process types, flow rules and decision trees. **Configuration mode**: **Static** (default, also after upgrade) or **Dynamic**. With an AI Agent provider, standard and additional input/output variables are listed; the standard output variable populates the chat control response.
**Where:** **Type** > **Common** > **Generative AI**.
| Setting (Static) | Notes / defaults |
|---|---|
| **Provider** | Providers from **Integration** > **Generative AI** (OpenAI, AI Agent, Custom LLM, Azure OpenAI ...); or inline value / process, server or case variable. Names are arbitrary, check **Type** in the integration |
| Model | Tungsten type: **Model** list, **Default** = System > System settings > System > Tungsten AI > Model, or specific/inline/variable. OpenAI Compatible: **Override model** text (empty = integration model). Azure OpenAI: none (model in URL). Custom LLM / AI Agent: none. Inline provider requires inline model. Overrides vision model when sending an image, else standard model |
| **Input** | Text and variables incl. XML and Data object; not Document, Folder, Complex, Dynamic complex, Checklist, Data backbone. Large prompts: **Editor** (Markdown, text, variables shown in double curly brackets, e.g. {{Hello}}) |
| **Source** | **None** (default); **Image** (single-page only; Document variable = base64, or String with **Instance ID** default / **Data as base64 string**; **Mime type** GIF, JPEG, PNG default); **Text** (layout text of TIFF, JPEG, PNG, PDF; String or Document default, instance ID; uses standard model). Upgrade maps Inline image to Image |
| **Use seed** / **Seed** | Default clear; seed default 0, max 32,767; improves (not guarantees) consistency |
| **Use MCP servers** | Default clear; **Add** > **New MCP server** dialog > **MCP server** (preconfigured) > all tools listed; **Override tools** to pick a subset (design time only); **Search tools** |
| **Temperature** | Default 0.5, min 0, max 2 |
| **Retry if response empty** | Default clear; one automatic retry |
| **Suspend job on error** | Default selected. If cleared map **Error raised** (boolean), **Status code** (short), **Error message** (string); activity then completes without error and response is not populated |
| **Response** | Simple types, XML, Data object, list in a Data object; result shaped to the variable type (Boolean -> true) |
Runtime: audit entry records provider and actual model; Custom LLM gets base64 document and document type; process documentation shows provider and model.
**Gotchas:**
- Removed/unavailable model errors at runtime only; model names are not validated.
- Upgrade/import: Tungsten-provider components get Model = Default; others keep integration model.
- AI Agent or Custom LLM providers do not receive MCP servers; a Generative AI activity inside an agent/custom LLM calling another provider can use them.
- Enabling MCP servers is consent for them to execute at runtime.
- Export/import: provider must exist on target with same name and same ID; MCP settings kept if MCP server IDs match.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygenerativeAI.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitygenerativeAI.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitygenAIstatic.html

## Generative AI activity: Dynamic configuration (JSON)
One process, many configurations. **Configuration mode** = **Dynamic** > **Dynamic configuration (JSON)**: String variable with valid JSON (invalid = runtime error) or Data object variable based on the System data model `AIDynamicConfig`. JSON supplies provider and model plus other settings; fields depend on source format. Known fields: `AIProviderName` (string), `ProviderModelName`, `InputValue` (`Script`, `RuleType`), `RetryIfResponseIsEmpty`, `SourceFormat` (-1, 0, 1 mapping to AISourceFormatType), `Temperature` (0.0-2.0, one decimal). Sample:
```json
{"AIProviderName": "AzureOpenAI", "ProviderModelName": "gpt-4o",
 "InputValue": {"Script": "Translate the following text to French: Hello, how are you?", "RuleType": 25},
 "RetryIfResponseIsEmpty": true, "SourceFormat": -1, "Temperature": 0.2}
```
No model in JSON = provider's configured model. **Use MCP servers** and **Suspend job on error** work as in Static mode. **Response** = Data object variable (new, or System `AIDynamicResult`).
**Gotchas:** Full JSON schema is Not stated in the docs beyond the fields above; meaning of `RuleType` 25 is not explained.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitygenAIdynamic.html

## Condition activity (decision tree only)
Defines branching in a business rule decision tree; a simplified Synchronization activity with branching rules. Only available when configuring a decision tree; no After processing tab.
**Where:** **Type** > **Common** > **Condition**.
Paths: add destination activities from the Satellite then edit each path (**Edit path** dialog: read-only **Activity name**, **Description**, rule, **Validate**, **Update**), or add via Path on Configuration tab (**New path** dialog: **Activity name**, **Description**, rule, **Validate**, **Add**). First activity is the default; change with **Default path**. Add End nodes and release the decision tree.
Rule syntax: free text values in quotes; variables, operators, functions. Literal strings support special characters; runtime prefixes with @ when needed; you can write `@"abc\123"` or escape `"abc\\123"`.
Supported variable types: Bool (Boolean), Byte, Currency, Data object, Date, Decimal, Document, Double, Dynamic complex, Float, Folder, JSON expression, Long, Nullable date, Nullable string, Short, String, XML, XML expression.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycondition.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycondition.html

## MCP activity
Invokes a tool on an MCP (Model Context Protocol) server from a process.
**Where:** **Type** > **Common** > **MCP** > **Configure** link > **Configure MCP activity** dialog > **MCP server** > **Tools** > map **Arguments** (dynamic or static, per tool) > **Response** variable or data object > OK.
Example: a tool configured to create a job on a TotalAgility process creates the job when executed. MCP server connections are configured elsewhere (Configure MCP server connection, outside this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_mcp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_configureaMCPactivity.html
