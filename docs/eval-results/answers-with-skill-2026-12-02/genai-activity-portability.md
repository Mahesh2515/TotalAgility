# Generative AI activity works in dev but fails at run time in test

## Answer first

The usual cause is that the **Generative AI provider integration on the test system does not match the one the process was built against**. Design time does not catch this, because **TotalAgility does not validate the model name at design time**. A missing or removed model, or a model that is not valid for that provider, only fails when the activity runs. The documentation also says that on export/import the target must have a provider with the **same name and the same ID**. The same-ID condition is stated for the Generative AI activity, and the RPA app page only mentions "same name".

The "Generative AI" provider entries are under **Integration** > **Generative AI**. In the package contents list I checked (below), they are not named, so assume you must create or verify them by hand on test before the process can run.

Version and deployment type were not given. I assume TotalAgility 2026.4 documentation, and I do not know whether you are on Azure, on-premise multi-tenant or on-premise. Please confirm both. Nothing below depends on the deployment type except the Standard-tier note in step 7.

## What TotalAgility validates at design time, and what it does not

| Item | Design time | Run time |
|---|---|---|
| Model name (Static **Model**, or `ProviderModelName` in Dynamic JSON) | **Not validated.** Removed or unavailable model errors at run time only | Fails here |
| Dynamic configuration JSON in a String variable | Not stated as checked. The docs say invalid JSON is a runtime error | Fails here |
| Provider existence on the target after export/import | Not stated as checked at export or import. The docs only state the requirement (same name, same ID) | Fails here |
| Provider API key, URL and authentication | Not stated as validated by the activity | Fails here |
| Full JSON schema of Dynamic configuration, meaning of `RuleType` 25 | Not stated in the TotalAgility 2026.4 documentation | n/a |

The documentation does not say that anything in the activity is checked against the provider at design time beyond the normal field entry. Treat the table as "model name: documented as not checked". The other rows say nothing is stated, which is not the same as confirmed unchecked.

## What to check on the test system, in order

1. **Read the actual error first.** A failing Generative AI activity shows the provider details with input and response in the process debugger, and also as a job note at run time. Also open the audit entry: it records the provider and the **actual model** used. Use this to tell "provider missing", "model rejected" and "authentication or URL failure" apart. (`process-testing-and-debugging`, `activities-generative-ai-and-mcp`)
2. **Does the provider exist on test with the same name and the same ID?** Go to **Integration** > **Generative AI** on test and compare it with dev. Display names are arbitrary, so also compare the **Type** (OpenAI Compatible, Azure OpenAI, Custom LLM, AI Agent). The **ID** cannot be edited after it is saved, so if test has a provider with the wrong ID you must create a new one with the right ID, not rename it.
3. **Was the provider carried by the package?** The package item list in the import/export documentation names, under Integration: local and in-store .NET assemblies, web service references, custom service groups and OAuth servers. It does not name Generative AI providers or MCP servers. Treat them as something you create on the target yourself. Not stated in the TotalAgility 2026.4 documentation: whether a package carries them. See `packages-and-deployment-import-export` on docshield.
4. **Model resolution depends on the provider type.** Check the activity's **Model** setting against the test provider:
   - Tungsten AI type: **Model** list, where **Default** means the model in **System** > **System settings** > **System** > **Tungsten AI** > **Model**. After import or upgrade, Tungsten-provider components are reset to **Model** = **Default**. Check that the System setting on test is what you want.
   - OpenAI Compatible: the **Override model** text. An empty value means the integration's own model. A model name valid on dev may not exist on the test endpoint.
   - Azure OpenAI: no model setting; the model is in the URL (deployment name). A different deployment name on test is a common cause. Do not put an API version in the URL.
   - Custom LLM and AI Agent: no model. The provider calls a custom service or synchronous process, and that process must exist on test with the documented variables (`INPUT_PROMPT`, `TEMPERATURE`, `DOCUMENT_CONTENT`, `DOCUMENT_TYPE`, `USE_SEED`, `SEED`, `DOCUMENT`, plus Output, Error Raised, Status Code, Error Message). Keep the initialization order unchanged if you rename variables.
   - Inline provider: requires an inline model.
5. **Check the provider's connection settings on test.** API keys are entered per system and are encrypted on save (only the last five digits are shown), so they do not come across from dev. Check **API URL**, **Authentication** (API key or OAuth), **Use custom API key header**, and the key itself (max length 2,000 characters). For OAuth, check the OAuth server on test. After a package import, OAuth **Client ID** and **Client secret** are entered again and each OAuth server is authorized again. Check **Timeout in seconds** and **Retry count** as well. Network access: the URL host must be whitelisted unless **Allow all** is on, in **System** > **System settings** > **System** > **Whitelist**. This whitelist is stated in the documentation for MCP servers; whether the provider URL is subject to it is not stated in the pages I used, but check it if the call never reaches the provider.
6. **Image or document input.** If **Source** is **Image**, the provider needs a **Vision model** configured. The documentation says that without vision settings, or with a model that does not support images, an error appears. The activity's model overrides the vision model when an image is sent, else the standard model.
7. **Licence tier.** On the Standard tier, the Generative AI activity works with the **Tungsten AI provider only** (stated in the DocAI Studio licence tier pages). If test is on a lower tier than dev and the process uses OpenAI Compatible or Azure OpenAI, the activity cannot use that provider there.
8. **MCP servers on the activity.** If **Use MCP servers** is selected, the documentation says the settings are kept only if the MCP server IDs match on the target. Check **Integration** > **MCP servers** on test for the same IDs. Note that AI Agent and Custom LLM providers do not receive MCP servers.
9. **Dynamic configuration.** If **Configuration mode** is **Dynamic**, `AIProviderName` and `ProviderModelName` come from JSON or from a variable. Check the value in test: a value that is correct in dev is wrong in test if it is a dev provider name. Validate the JSON itself, because invalid JSON is a runtime error. Known fields: `AIProviderName`, `ProviderModelName`, `InputValue`, `RetryIfResponseIsEmpty`, `SourceFormat`, `Temperature` (0.0 to 2.0).
10. **Error handling on the activity.** **Suspend job on error** is selected by default. If it is cleared, the activity completes without error and the response is not populated. Then the failure shows up later, as an empty response, unless you map **Error raised**, **Status code** and **Error message**. Check how the test process is set up. Also, a job that errors is only suspended and nobody is told, unless you designed exception handling.
11. **Transient errors.** The documented retry codes are 408, 409, 429, 502, 503 and 504. Bad request and authentication failures should not be retried, so a 400 or 401 in the job note points to the model or key, and a 429 points to the provider's rate limit.

## How to fix it so it does not repeat

1. Create the provider on test with the same **ID** and the same name as dev, set the model or deployment that exists there, and enter the key.
2. Re-run the activity in the process debugger on test to confirm the provider details and the audit entry show the expected provider and model.
3. For future moves, add "Generative AI provider present with same ID and name, model valid, key entered" to your deployment checklist, and plan model testing and switching before provider deprecation dates (vendor best practice).
4. Prefer a **Dynamic** configuration with a per-environment value only if you also validate it on each system; otherwise keep **Static**.
5. After import, open **Associations** on the provider on test. It lists the processes and forms using it, which confirms the link exists.

## Limits that apply

- Assumes the TotalAgility 2026.4 documentation. Version and deployment type are unconfirmed. I did not find a difference by deployment type for this topic.
- Not stated in the TotalAgility 2026.4 documentation: whether export or import warns about a missing provider, and whether a package contains provider definitions.
- The documentation contradicts itself in places: the Generative AI process activity pages mention form controls and form variables for inputs and the seed, apparently copied from the form-action page. Do not assume form controls can be mapped in a process activity.
- The concept page says "OpenAI and Azure OpenAI", but the provider **Type** list says **OpenAI Compatible**.
- I did not touch any tenant. Everything above is from the documentation notes.

## Sources

- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygenerativeAI.html
- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitygenerativeAI.html
- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitygenAIstatic.html
- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitygenAIdynamic.html
- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_generativeAI.html
- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_generativeAIintegrate.html
- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_generativeAImaintain.html
- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importpackage.html
- https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_importsolutionrollback.html
