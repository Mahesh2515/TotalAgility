<!--
Template: a request for TotalAgility's built-in Copilot that generates a global data model.
Product facts below are quoted from this checked note (audit findings):
  findings/as-data-bench-1.md  "Data models with Generative AI (Copilot)"
  findings/as-workflow-4.md    "Variable types overview" (Data object holds a global or local data model)
The agent fills in the parts in angle brackets. The engineer pastes the request into
Copilot in Studio; the agent cannot send it.
-->

# Copilot request: data model

## What Copilot accepts and returns (from the notes)

- "Generate a global data model from a plain-language request (e.g. "Expense claim approval")." (as-data-bench-1.md)
- Where: "**System data** > **Data models** > **New**, Copilot icon bottom-right (**Chat with Copilot**)" (as-data-bench-1.md)
- "Providers: OpenAI and Azure OpenAI." (as-data-bench-1.md)
- "Copilot returns a read-only model; send follow-up requests to change it ("Enter employee designation after claim amount"), then **Generate** (model is created, locked, redirect in 5 seconds; audit log entry records it was AI-generated) or **Clear & Start over**." (as-data-bench-1.md)

## Limits stated in the notes

- Input: the data model note names only a plain-language request. Image and file input are not stated for data models; do not rely on them.
- "using Copilot on an unsaved model replaces it; once saved or released, the Copilot icon disappears." (as-data-bench-1.md)
- "Same non-strict population and removal warnings as JSON models." (as-data-bench-1.md) Read the JSON data model topic in the references before relying on the result.
- The accept button here is **Generate**, not Accept.

## Before you paste

- [ ] The data model is new and unsaved.
- [ ] The provider is OpenAI or Azure OpenAI.
- [ ] The request holds no real customer data or secrets.

## Request (fill in, then paste as plain text)

```text
Create a data model named <name> for <purpose>.
Fields, in this order:
- <field name>: <text | number | date | yes/no | list of ...>
- <field name>: <type>
Group: <sub-object name> with fields <field>, <field>.
```

## Follow-up requests (one change per message)

```text
Add <field name> (<type>) after <existing field>.
Remove <field name>.
```

## After Copilot answers

1. Check names and order against the request.
2. Select **Generate**. The model is created and locked.
3. Use it in a Data object variable (see `assets/process-design-sheet.md`, Variables).
