# Generative AI and AI Knowledge Base: Benchmarking

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Benchmarking overview
- KB prompts
- KB benchmark tests: create and execute
- KB benchmark test results
- Maintain and compare KB benchmark tests
- AI prompts
- AI benchmark tests: create, execute, results, maintain, compare
- Export AI benchmark tests
- Ch. 16 Benchmarking (KB Prompts, KB Tests, AI Prompts, AI Tests)

## Benchmarking overview
Standard way to score generative AI output: AI benchmarking (the generative AI model) and AI Knowledge Base (KB) benchmarking (how well retrieval from a knowledge base grounds answers). You define prompts with reference answers, build tests, run them (now or scheduled), get automated scores on dashboards, compare runs, and can promote a generated answer to the new reference.
**Where:** main menu **Benchmarking** (**KB Prompts**, **KB Tests**, AI prompts and AI tests)
**Gotchas:** part of the knowledge base feature; Enterprise license only. For KB benchmarking the knowledge base must be pre-populated with a suitable chunking strategy, which strongly affects results.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/c_benchmarking.html

## KB prompts
A KB prompt is the benchmark question with expected answer, expected references and tags (tags filter prompts when building tests). Prompts should be comprehensive, specific and fairly long.
**Where:** **Benchmarking** > **KB Prompts** > **New** (dialog **New prompt**)
Fields: **Name** (unique), **Prompt**, **Category**, **Tags** (Enter after each). **Expected results**, either manual: **Expected answer**, **Expected references** (**Document name**, **Page number**, **Add**), **Expected tokens**; or **Auto populate** (**Auto Populate configuration**: **AI Knowledge Base**, **Azure AI Search Index**, advanced settings, **Run Auto populate**). Then **Save** or **Save and add another**.
Auto populate queries only the selected knowledge base, fills expected answer from retrieved content, expected references from ranked retrieval, and estimates expected tokens from the answer; all editable. If documents are missing it answers "The information you requested is not available in the retrieved documents." and references stay empty.
List page: summary cards **Total prompts**, **With references**, **Tagged**; search; filter by category and tags. Maintain: edit (**Edit prompt**) or delete from the **Actions** column.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/c_kbprompts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_kbprompts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_kbpromptsmaintain.html

## KB benchmark tests: create and execute
Predefined evaluation scenarios run against a knowledge base with fixed prompts and scoring. Execution measures retrieval accuracy (right document in top results), answer quality (correct, grounded, no hallucinations), latency, and stability across model/prompt/index changes.
**Where:** **Benchmarking** > **KB Tests** > **New** (dialog **Create benchmark test**)
| Setting | Notes |
|---|---|
| **Test name**, **Description**, **Category** | |
| prompts | at least one; select individually, all, search or filter by category/tags |
| **AI Knowledge Base** | a configured AI Knowledge Base integration; its filter and content fields become available |
| **Index** | index to search |
| **Filter operator**, **Filter field** | narrow results |
| **Content field** | one or more fields to return |
| **Override max number of matches** | default 10 |
| **Override query type** | defaults to the integration's query type |
| **Use response profile** | e.g. "Summarize the response in 200 words or less." |
| **Use seed** | more consistent results across repeats |
| **Execution options** | **Run now** (then **Save and run**) or **Schedule for later** (date/time, **Save**) |
Tests page: cards **Total tests**, **Pending**, **Scheduled**, **Running**, **Completed**; filter by category and status (Running, Completed, Scheduled, Canceled, Suspended). **Cancel test** stops a run (cannot resume). Suspended tests: **Rerun**.
**Gotchas:** needs at least one prompt first; runs can take minutes and use tokens.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/c_kbtestsbm.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_kbtestbmcreate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_kbtestbmexecute.html

## KB benchmark test results
**Where:** results page "<testname> - Results", or test card **Latest results**
| Item | Meaning |
|---|---|
| **Test status** | Running, Completed, Suspended, Scheduled, Cancelled |
| **Provider** | AI Knowledge Base used |
| **Summary metrics** | average score (0-5), prompts executed, average response time, success rate (share of responses scoring 4 or higher) |
| **Score card** | count of responses per score 1 to 5 |
| **Result filters** | **All**, **Score 5**, **Score 4**, **Score <3** (3 or below), **Slow (>3s)**, **Result 1 higher**, **Result 2 higher** |
| **Detailed results** | expected answer, actual response, reference match validation (sources used vs expected references), **Set as expected result** (new reference answer, audit-logged) |
| **AI evaluation** | AI-generated scoring comments |
Test card: **Provider**, **Prompts**, **Test status**, **Progress**, **Duration**, **Performance rating** (0-5), **Latest results**, **View runs** (history, newest first, delete runs), **Compare**, **Cancel**, **Re-run** and **View error** (suspended only).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_kbtestbmviewresults.html

## Maintain and compare KB benchmark tests
**Where:** **Benchmarking** > **KB Tests**
- Modify: select test, **Edit benchmark test**, **Save**.
- Copy: copy icon; name gets "Copy" appended; same configuration; runs are not copied and no run starts.
- Delete test: deletes the test and all its runs permanently.
- Delete runs: **View runs** > **Test run history** > delete icon > **Delete test run**: **Delete only this run** or **Delete this run and all previous runs**. Irreversible; every run deletion is audit-logged.
- Compare: **Compare** on a test card > "<benchmark test name> - Compare results" page, choose **Result 1** and **Result 2** runs, **Compare**. Shows status indicators (tooltip = test description at run time), summary (average score, success rate, average response time, total prompts, tokens used), per-prompt expected answer, expected references, expected token count, response answer, token count, time taken, references match status (References match / References do not match), AI Evaluator comment. **Set as expected result** on either run's response replaces the reference answer (audit-logged).
Score scale: 5 excellence, 4 acceptable, 3 partial, 2 weak, 1 poor, 0 incorrect. Success = score 4 or higher. Token comparison only counts prompts executed in both runs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_kbtestbmmaintain.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_kbtestbmcompare.html

## AI prompts
A reusable prompt sent to a generative AI model (no knowledge base), reusable across many AI tests.
**Where:** **Benchmarking** > **AI Prompts** > **New** (dialog **New prompt**)
Fields: **Name**, **Prompt**, **Category**, **Tags**; **Expected results** manual (**Expected answer**, **Expected tokens**) or **Auto populate** (**AI Auto Populate Configuration**: **Generative AI provider**; for the Tungsten provider pick a Tungsten AI model, which overrides the system-configured model for benchmarking only, without affecting production; **Use seed**; **Temperature**; **Run Auto populate**). **Save** / **Save and add another**. Summary cards: **Total prompts**, **Tagged**. Maintain via **Actions** column (**Edit prompt**, delete).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/c_AIprompts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_AIprompts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_AIpromptsmaintain.html

## AI benchmark tests: create, execute, results, maintain, compare
An AI test runs one or more AI prompts against one generative AI model and records results.
**Where:** **Benchmarking** > **AI Tests** > **New** (dialog **Create benchmark test**)
Settings: **Test name**, **Description**, **Category**, prompts (at least one), **Generative AI provider** (from Integrate TotalAgility with Generative AI provider), **Use seed**, **Execution options** (**Run now** + **Save and run**, or **Schedule for later** + **Save**). No index/filter/query settings (those are KB only).
Results page, test cards, filters, scoring, **Set as expected result**, **Cancel test**, **Rerun** for suspended runs, copy/edit (**Edit AI benchmark test**)/delete, run deletion and **Compare** behave exactly as for KB tests, except AI results have no reference match validation.
**Gotchas:** needs at least one AI prompt first. Re-run steps say **Benchmarking** > **Tests** while other pages say **AI Tests**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/c_AItestsbm.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_AItestbmcreate.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_AItestbmexecute.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_AItestbmviewresults.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_AItestbmmaintain.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Benchmarking/t_AItestbmcompare.html

## Export AI benchmark tests
Exports AI benchmark tests with their prompts as a ZIP (for moving tests between environments).
**Where:** **Export** > **Export** list = **Benchmark tests** > **Add** for **Files to export** > **Add files to export**, **AI tests** tab (or **Add all**)
Steps: optionally clear **Categories** (categories and category parentage are included by default), **Done**, **Export**, confirm download with **Yes**.
**Gotchas:** results are not exported; a prompt shared by several tests is exported once. A KB benchmark test export page is referenced but not in this lane.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Export/t_exportAIbenchmarktests.html

## Ch. 16 Benchmarking (KB Prompts, KB Tests, AI Prompts, AI Tests)
Standardized evaluation using user-provided prompts, reference answers and automated scoring. AI benchmarking evaluates the generative AI model; AI Knowledge Base benchmarking evaluates how well the AI retrieves and uses a specific knowledge base. Dashboards show results; a generated answer can be set as the reference for later runs. For KB benchmarking the knowledge base is pre-populated using a chunking strategy, which directly affects retrieval quality. Create benchmark tests, run against a model or knowledge base, compare results.
| Item | What it is |
|---|---|
| KB Prompts | Structured input to the model combining the user query, system instructions and retrieved context. Should be comprehensive, specific and significant in length. Tags classify prompts for filtering when creating tests (example tags: VPN, authentication, password-change). |
| KB Tests | Benchmark tests: predefined scenarios to evaluate accuracy and reliability against expected results using uniform prompts and scoring. |
| AI Prompts | Reusable input (task or question) sent to a generative AI model; reusable across AI tests. |
| AI Tests | Benchmark execution running one or more AI prompts against a specific AI model, recording results. |
**Gotchas:** benchmarking is part of the knowledge base functionality and available only with an Enterprise license.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
