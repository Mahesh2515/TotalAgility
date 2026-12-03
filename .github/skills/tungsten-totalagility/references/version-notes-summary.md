# Version notes: Summary

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Across 2026.1 to 2026.4: what a builder must know
- Naming and terminology changes

## Across 2026.1 to 2026.4: what a builder must know
| Feature | Introduced or changed in | What changed | Why it matters when building |
|---|---|---|---|
| Studio naming | 2026.1 | DocAI to DocAI Studio; TotalAgility Designer to Advanced Studio; TotalAgility Apps to TotalAgility Studio; "Quick" prefix dropped | Older docs and colleagues use old names |
| Base64 document types | 2026.1 | Deprecated and removed | Solutions using them break |
| LLM classification in TotalAgility Studio: Classification | 2026.1 | Not supported in this release | DocAI Studio offers generative AI classification in the same release |
| MCP | 2026.1 chat use; 2026.2 MCP activity; 2026.3 tool allow-list, override, progress, audit; 2026.4 TotalAgility MCP Server exposing processes/agents, MCP in Generative AI and Knowledge Discovery Agent activities, user consent | Steady expansion | On a 2026.3 tenant there is no TotalAgility MCP Server and no consent layer; those arrive in 2026.4 |
| Knowledge discovery agent activity | 2026.1 rename; 2026.2 semantic configurations and empty-response retry; 2026.3 Search only mode, skin override of provider/index (knowledge base benchmarking also arrived in 2026.3 but is a separate feature, not part of this activity) | | Search only avoids LLM tokens |
| Generative AI activity | 2026.1 **Retry if response empty**; 2026.3 skin provider override; 2026.4 provider/model override in process and forms, skin model override, MCP | | 2026.4 lets you swap model without republishing |
| Generative AI classification and Copilot for Extraction confidence | Generative AI classification stated in 2026.1; Copilot for Extraction first mentioned in 2026.2 (introduction release not stated); 2026.3 **Minimum confidence** and changed Copilot Auto Extract confidence | Upgraded solutions may show lower confidence; classification threshold defaults to 0 | Recheck validation routing after upgrading to 2026.3 |
| Salience NLP locators | 2026.3 deprecated | Sentiment, Themes, Named Entity, Summary locators will return nothing in a future release | Do not use in new work |
| OpenAI integration type | 2026.4 | Renamed "OpenAI Compatible" | UI labels differ between 2026.3 and 2026.4 |
| Token parameter | 2026.4 (resolved 2257499) | **Use Legacy Max Tokens Syntax** checkbox (OpenAI and Azure OpenAI only) | GPT-5.4, the model named in the issue, needs it off; the page does not list other models |
| Azure OpenAI API version | 2026.4 | API version in URL ignored, applied automatically | Simplifies integration setup |
| System security prompt | 2026.3 | Org-wide prompt on all AI calls except "Capture for extraction" | Affects every AI result |
| Outbound AI connections | 2026.2 | **AI Provider Outbound HTTP Connection Limit** default 2 | Throughput ceiling; set in the Configuration Utility |
| Business rules in DocAI Studio | 2026.2 formatters; 2026.3 user-defined single and multi-field validators that use business rules (validators using preconfigured, imported rules already existed); 2026.4 inline rules | | Standard tier gets rule authoring only in 2026.4 |
| DocAI SDK | 2026.3 | `Agility.Sdk.Model.DocAI`, Auto Extract fields only | Programmatic solution creation |
| Save to Local Drive/Share | 2026.4 | New Capture activity and DocAI export channel | Runs on Integration Server in a tenant |
| .NET assemblies | 2026.3 | .NET Core support; ZIP with dependencies to Store; Store assemblies as script references | Needed on multi-tenant/Azure |
| Certificates | 2026.4 | Central repository, referenced by name | Packages carry names only; upload certs first |
| Data list activity | 2026.4 | Explicit **All**; empty criteria auto-converted | Avoids accidental bulk deletes |
| **Clear on archive** | 2026.4 | Clears variable values on archive | Reduces cloud DB size |
| Data model field/name length | 2026.3 | 40 to 60 characters | Page wording ambiguous (field names vs model names) |
| Case reference | 2026.4 | 40 to 50 characters | |
| PDTL page limit | 2026.2 | 20 to 50 pages | |
| CMIS | 2026.2 | Typed Property objects | Check mappings |
| onTextChanged | 2026.3 (resolved 2239871) | Not fired on programmatic changes | Form logic relying on it changes |
| OAuth | 2026.2 mTLS, dynamic custom headers; 2026.3 retry on 408/429/5XX and audit; 2026.4 Tungsten AI custom headers | | |
| Upgrade path | 2026.3 | Upgrade to base 2026.1 first | Plan upgrades |
| Build numbers | all | 2026.1 `2026.1.0.0.119` (R2 `2026.1.0.0.243`), 2026.2 `2026.2.0.0.109`, 2026.3 `2026.3.0.0.89`, 2026.4 `2026.4.0.0.88` | Identify a tenant's release |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_mcpsupport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_otherkbenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_idpenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_versioninformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_enhancedagentandworkflow.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_advancedchunkenrichments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_AIperformance.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_idpenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_versioninformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_improvedagenticinfrastructure.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_knowledgediscoveryenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_idpenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalnetassemblies.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalmore.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_resolvedissues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_versioninformation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_improvedagenticinfrastructure.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_idpenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_resolvedissues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_versioninformation.html

## Naming and terminology changes
| Old | New | Release |
|---|---|---|
| DocAI | DocAI Studio | 2026.1 |
| Tungsten TotalAgility Designer | Tungsten TotalAgility Advanced Studio | 2026.1 |
| Tungsten TotalAgility Apps | Tungsten TotalAgility Studio | 2026.1 |
| Quick Workflow, Quick Classification, Quick RPA, Quick AI Agent, Quick Rules, Quick Skins | "Quick" removed | 2026.1 |
| "Knowledge base search" activity | **Knowledge discovery agent** | 2026.1 |
| Core Worker thread pool size settings | names now include "Queue" (e.g. **Job Thread Pool Queue Size**) | 2026.2 |
| "My Queries" / "Shared Queries" (Workspace) | "Personal" / "Shared" | 2026.3 |
| "OpenAI" Generative AI integration type | "OpenAI Compatible" | 2026.4 |
| Document Library | DocAI Accelerators | 2026.4 |
Note: offline help folders still use old names (`TotalAgility_designer`, `TotalAgilityApps`/`totalAgilityapps`) and Layout Model output still goes to `Kofax.CEBPM.RawPageData`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_otherkbenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.1-sy4i5uG9Tu/help/ReleaseNotes/TotalAgility_releasenotes/c_captureenhnacements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_generalenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_usabilityenhancements.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_changesinbehavior.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/t_accessTAdocRN.html
