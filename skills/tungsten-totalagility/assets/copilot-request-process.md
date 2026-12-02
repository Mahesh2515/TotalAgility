<!--
Template: a request for TotalAgility's built-in Copilot that generates a process.
Product facts below are quoted from these checked notes (audit findings):
  findings/as-workflow-2.md  "Generate a process with Copilot (Generative AI)"
  findings/as-workflow-3.md  "Generate a case or case fragment with Generative AI (Copilot)"
  findings/as-workflow-4.md  "Generate a custom service with Copilot (Generative AI)"
The agent fills in the parts in angle brackets. The engineer pastes the request into
Copilot in Studio; the agent cannot send it. Every route in the notes opens Copilot from a
Studio designer.
-->

# Copilot request: process (also case, case fragment, custom service)

## What Copilot accepts and returns (from the notes)

- Where: "**Workflow** > **Business processes** > **New** (Design view opens in a new tab) > **Chat with Copilot** icon (bottom right)." (as-workflow-2.md). Case definitions, case fragments and custom services have the same icon in their new design view (as-workflow-3.md, as-workflow-4.md).
- Input: "The default predefined request, your own text (e.g. "Validate claim"), or an attachment plus request." (as-workflow-2.md)
- Images: "JPEG, PNG, JPG, GIF, WebP (content passed to the provider; other types error). Only some models support images; the stated supported model is `gpt-4-vision-preview`." (as-workflow-2.md; the note flags that model name as possibly outdated for 2026.4.)
- Files: ".xml, .csv, .txt (text passed to the provider); the vision model is not supported for files." (as-workflow-2.md)
- "URLs in chat are treated as plain text." (as-workflow-2.md)
- Output: "a read-only generated process with a name and read-only properties panel, then options **Accept process** ... or **Clear & Start over**." Accepting writes an "audit log entry that it was generated with generative AI". (as-workflow-2.md)
- Follow-up requests change it: "Further chat requests (e.g. "Upload supporting documents after Check claim amount") regenerate the process." (as-workflow-2.md)

## Limits stated in the notes

- "An unsaved/unreleased process in progress is replaced by the generated one. Once you save or release, the Copilot icon disappears (Copilot is only for new, unsaved processes)." (as-workflow-2.md)
- "Prerequisites: AI provider configured in **Integration** (else a message with **Configure**); Core Worker Service running (else error in chat)." (as-workflow-2.md)
- "Providers rate-limit; on excess you get a too-many-requests message." (as-workflow-2.md)
- "More detailed prompts give more tailored processes." (as-workflow-2.md)

## Advice (not from the notes)

- Treat the generated result as a starting point. Check activity settings, forms, rules and integrations in the designer.

## Before you paste

- [ ] The item is new and unsaved (Copilot replaces unsaved work and is gone after the first save).
- [ ] A Generative AI provider is configured under Integration.
- [ ] If you attach a file, it is .xml, .csv or .txt. If you attach an image, it is JPEG, PNG, JPG, GIF or WebP and the model supports images.
- [ ] The request holds no personal data, secrets or tenant addresses: the text is sent to the AI provider.

## Request (fill in, then paste as plain text)

```text
Create a <business process | case | case fragment | custom service> named <name>.
Purpose: <one sentence: what the process achieves and for whom>.
It starts when <start trigger>.
Roles: <role 1> does <work>; <role 2> does <work>.
Steps in order:
1. <step name> - done by <role or "automatic">.
2. <step name> - done by <role or "automatic">.
3. Decision: if <condition> go to <step>, otherwise go to <step>.
4. <step name> - done by <role>.
Variables: <name> (<type>), <name> (<type>).
It ends when <end condition>.
```

## Follow-up requests (one change per message)

```text
Add <step name> after <existing step name>.
Rename <step name> to <new name>.
Remove <step name>.
```

## After Copilot answers

1. Compare the read-only result with the request: every step, role and decision present?
2. If wrong, send a follow-up change, or select **Clear & Start over**.
3. If right, select **Accept process**, then review it against `assets/process-design-sheet.md` and `assets/design-review-checklist.md`.
