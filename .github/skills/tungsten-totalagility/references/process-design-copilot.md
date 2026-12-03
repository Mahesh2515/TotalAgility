# Process design: Copilot

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Generate a process with Copilot (Generative AI)
- Generate a case or case fragment with Generative AI (Copilot)
- Generate a business rule with Generative AI (Copilot)
- Generate a custom service with Copilot (Generative AI)

## Generate a process with Copilot (Generative AI)
Sends a natural-language request (plus optional image or file) to the configured AI provider to generate a process; also applies to case definitions, case fragments and custom services.
**Where:** **Workflow** > **Business processes** > **New** (Design view opens in a new tab) > **Chat with Copilot** icon (bottom right).
Inputs:
- The default predefined request, your own text (e.g. "Validate claim"), or an attachment plus request.
- Images: JPEG, PNG, JPG, GIF, WebP (content passed to the provider; other types error). Only some models support images; the stated supported model is `gpt-4-vision-preview`.
- Files: .xml, .csv, .txt (text passed to the provider); the vision model is not supported for files.
- URLs in chat are treated as plain text.
Output: a read-only generated process with a name and read-only properties panel, then options **Accept process** (saves it into the designer, locked, properties enabled; audit log entry that it was generated with generative AI) or **Clear & Start over**. Further chat requests (e.g. "Upload supporting documents after Check claim amount") regenerate the process. Stop button cancels a request.
**Gotchas:**
- An unsaved/unreleased process in progress is replaced by the generated one. Once you save or release, the Copilot icon disappears (Copilot is only for new, unsaved processes).
- Prerequisites: AI provider configured in **Integration** (else a message with **Configure**); Core Worker Service running (else error in chat).
- Providers rate-limit; on excess you get a too-many-requests message.
- More detailed prompts give more tailored processes. Model choice matters (see Integrate Generative AI with TotalAgility). Prompts are also used by the Generative AI activity, Generative AI chat control and Generative AI form action.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bpnewusecopilot.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bptipscopilot.html

## Generate a case or case fragment with Generative AI (Copilot)
**Where:** new case definition or new case fragment design view > **Chat with Copilot** icon (bottom right).
- Chat opens with a welcome "Hello <username>, what type of process would you like to create?" and a predefined request; **Learn more** links to responsible-AI information.
- Input: the default request, a plain-text request (e.g. "Validate claim"), or an attachment plus request. Images: JPEG, PNG, JPG, GIF, WebP (thumbnail shown, image content sent to the provider; other types error); image requests need a vision model; the stated supported model is "gpt-4-vision-preview". Files: .xml, .csv, .txt (text sent; vision model not supported for files).
- Return/Enter sends; stop button cancels generation.
- Output: a read-only generated process with a name and read-only Properties panel, plus a chat prompt to accept or request changes. **Accept process** saves it into the designer (locked, properties enabled, usable like any process) and writes an audit log entry; **Clear & Start over** discards and resets the conversation.
**Gotchas:** An unsaved process in progress is replaced by the generated one. After the first save or release the Copilot icon disappears. The fragment page repeats the chat steps twice (doc duplication).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_case.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_casefragment.html

## Generate a business rule with Generative AI (Copilot)
Available for flow rule, decision tree and decision table (not work queue automation).
**Where:** Workflow > Business rules > **New** > **Flow rule** / **Decision tree** / **Decision table** > **Chat with Copilot** icon bottom right.
- Prerequisite: an AI provider must already be configured; otherwise you are prompted to configure it.
- Welcome: "Hello <username>, what type of business rule would you like to create?" plus a predefined request; **Learn more** link.
- Input: default request, plain text (e.g. "Approve expense claim"), or attached image (JPEG, PNG, JPG, GIF, WebP; needs a vision-capable model, stated as "gpt-4-vision-preview") or file (vision model not supported for files). Stop button cancels.
- Output: read-only generated rule and Properties panel; **Accept business rule** saves it to the design area (locked, properties enabled; audit log entry); **Clear & Start over** resets.
- Iterate: send follow-up change requests (e.g. "Upload supporting documents after Check claim amount") or a new image; the provider recreates the rule.
**Gotchas:** An unsaved rule in progress is replaced; the Copilot icon disappears after first save or release. The business rule pages do not restate the supported file types (.xml, .csv, .txt) that the case pages list.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brusecopilot.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brnew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brdecisiontree.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_brdecisiontable.html

## Generate a custom service with Copilot (Generative AI)
**Where:** **Workflow** > **Custom services** > **New**, then the **Chat with Copilot** icon (bottom right).
- The chat opens with a welcome message asking what type of process to create plus a predefined request; a **Learn more** link covers responsible AI.
- Input options: the default request; your own plain-text request (example given: "Validate claim"); or the attachment icon to upload an image or file.

| Input | Supported | Behaviour |
|---|---|---|
| Image | JPEG, PNG, JPG, GIF, WebP | Thumbnail shown; image content passed to the AI provider. Unsupported type gives an error. Only vision models work; the docs name "gpt-4-vision-preview" as the currently supported model. |
| File | .xml, .csv, .txt | Text of the file is passed to the provider; the vision model is not supported for file-based requests. |

- Send with the Return icon or Enter; a stop button cancels generation.
- Response: a read-only generated process with a name, a read-only Properties panel, and a prompt to accept or request changes.
- **Accept process**: saves the generated process into the designer (locked, properties enabled, usable like any process). An audit log entry records that it was generated with generative AI.
- **Clear & Start over**: discards the generated definition and resets the conversation.
- After generation you can send further change requests (for example to add a step after an existing one, or recreate from another image); the provider recreates the process.
**Gotchas:** If you started a process but have not saved/released it, using Copilot replaces it. Once the process is saved or released the **Chat with Copilot** icon disappears (generation is only for new, unsaved items). Provider/model setup is not described on this page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_customservicenew.html
