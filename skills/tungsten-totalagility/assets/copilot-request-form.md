<!--
Template: a request for TotalAgility's built-in Copilot that generates a form.
Product facts below are quoted from these checked notes (audit findings):
  findings/as-ui-2.md     "Generate a form using Generative AI (Copilot)" and its Gaps list
The agent fills in the parts in angle brackets. The engineer pastes the request into
Copilot in Studio; the agent cannot send it.
-->

# Copilot request: form

## What Copilot accepts and returns (from the notes)

- Where: "Advanced Studio Home > **Design a form** card (opens New form Design view in a new tab) > **Chat with Copilot** icon bottom right." (as-ui-2.md)
- Input: "the default predefined request, plain text (e.g. "Create a form for onboarding a new employee"), or an attachment: images JPEG, PNG, JPG, GIF, WebP; files .xml, .csv, .txt (file text is sent to the AI provider)." (as-ui-2.md)
- Output: "a read-only form with name, basic controls (Text box, Multi-line text field, Check box, Radio button list) and Submit and Cancel buttons, a read-only Properties panel, then options **Accept form** ... or **Clear & Start over**". Accepting writes an audit log entry. (as-ui-2.md)
- "Follow-up prompts modify the form (e.g. "Add employee address after phone number")." (as-ui-2.md)

## Limits stated in the notes

- "image-based generation: docs say only `gpt-4-vision-preview` is supported currently; file-based generation does not support the vision model. Unsupported image type gives an error." (as-ui-2.md; the Gaps list says this "looks stale".)
- "Using Copilot on an unsaved form replaces it; once the form is saved or released the Chat with Copilot icon disappears." (as-ui-2.md)
- "Which AI provider the form-generation Copilot uses is not stated in the docs." (as-ui-2.md, Gaps)

## Advice (not from the notes)

- The output lists only basic controls. Plan to add actions, events, rules and security in the designer afterwards.

## Before you paste

- [ ] The form is new and unsaved.
- [ ] Attachments are JPEG, PNG, JPG, GIF or WebP images, or .xml, .csv or .txt files.
- [ ] The request holds no personal data or secrets: the text is sent to the AI provider.

## Request (fill in, then paste as plain text)

```text
Create a form named <name> for <who uses it> to <what they do with it>.
Fields, in this order:
- <label> (<text box | multi-line text | check box | radio buttons: option A, option B>), <required or optional>
- <label> (<control>), <required or optional>
Buttons: Submit and Cancel.
```

An option for a sketch or screenshot: attach the image and write "Create a form that matches this image, named <name>."

## Follow-up requests (one change per message)

```text
Add <label> (<control>) after <existing label>.
Remove <label>.
Change <label> to a <control>.
```

## After Copilot answers

1. Check every field is present and in order.
2. **Accept form**, then add actions, events and security in the designer. Script for a JavaScript action: start from `assets/form-javascript-skeleton.js`.
