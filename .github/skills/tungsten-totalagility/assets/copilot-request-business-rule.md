<!--
Template: a request for TotalAgility's built-in Copilot that generates a business rule.
Product facts below are quoted from these checked notes (audit findings):
  findings/as-workflow-3.md  "Generate a business rule with Generative AI (Copilot)"
  findings/as-basics.md      "Common icons and Copilot chat"
  findings/pdf-best-practices.md  "Ch. 7 Business rules (maintainability and testing)"
The agent fills in the parts in angle brackets. The engineer pastes the request into
Copilot in Studio; the agent cannot send it.
-->

# Copilot request: business rule

## What Copilot accepts and returns (from the notes)

- "Available for flow rule, decision tree and decision table (not work queue automation)." (as-workflow-3.md)
- Where: "Workflow > Business rules > **New** > **Flow rule** / **Decision tree** / **Decision table** > **Chat with Copilot** icon bottom right." (as-workflow-3.md)
- Input: "default request, plain text (e.g. "Approve expense claim"), or attached image (JPEG, PNG, JPG, GIF, WebP; needs a vision-capable model, stated as "gpt-4-vision-preview") or file (vision model not supported for files)." (as-workflow-3.md)
- Output: "read-only generated rule and Properties panel; **Accept business rule** saves it to the design area (locked, properties enabled; audit log entry); **Clear & Start over** resets." (as-workflow-3.md)
- "Iterate: send follow-up change requests ... or a new image; the provider recreates the rule." (as-workflow-3.md)

## Limits and conflicts stated in the notes

- "Prerequisite: an AI provider must already be configured; otherwise you are prompted to configure it." (as-workflow-3.md)
- "An unsaved rule in progress is replaced; the Copilot icon disappears after first save or release." (as-workflow-3.md)
- "The business rule pages do not restate the supported file types (.xml, .csv, .txt) that the case pages list." (as-workflow-3.md). Treat file input for rules as not confirmed.
- Conflict: the icon table in as-basics.md lists the **Image** upload icon for "processes, cases, case fragments and forms only", while as-workflow-3.md describes image input for business rules. If the image icon is missing, use plain text.
- Rule design limits to put in the request: "Business rules cannot contain manual activities and must not update systems of record; use a synchronous process for that" (pdf-best-practices.md, Ch. 7).

## Before you paste

- [ ] The rule is new and unsaved, and is a flow rule, decision tree or decision table.
- [ ] A Generative AI provider is configured.
- [ ] Inputs and outputs are decided; the request does not ask for manual steps or updates to other systems.
- [ ] The request holds no personal data or secrets.

## Request (fill in, then paste as plain text)

```text
Create a <flow rule | decision tree | decision table> named <name>.
Inputs: <name> (<type>), <name> (<type>).
Outputs: <name> (<type>), <name> (<type>).
Logic:
- If <condition>, set <output> to <value>.
- Else if <condition>, set <output> to <value>.
- Otherwise set <output> to <value>.
```

## After Copilot answers

1. Check inputs, outputs and every condition against the request.
2. **Accept business rule**, then run the rule's own test with varied inputs (the quick test is **File** tab > **Execute test**, as-workflow-3.md "Test a business rule (quick execute)").
3. Record the inputs and outputs: "Never change a rule's contract (inputs/outputs) after production" (pdf-best-practices.md, Ch. 7).
