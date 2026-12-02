# Why your document-level validation rule does nothing in the Validation activity

## Answer

Nothing fires because of where you put the rule. Document-level rules on the document type's **Validation** tab (the **Check the number of pages** check and the business rule validator) run only in the **Document review** activity. They do not run in a **Validation** activity. The rule is probably fine. The process step that runs it is the wrong one.

The documentation says this plainly for the document type's Validation tab. It is also easy to miss, and the vendor-page contradiction notes list it as a known gotcha.

## What to do

1. Open the process in Advanced Studio. Check which capture activity your operators work. If it is **Type** > **Capture** > **Validation**, that is why the rule is silent.
2. Add a **Document review** activity (**Type** > **Capture** > **Document review**) after, or instead of, the Validation activity. Set its **Input document/folder** to the same Document variable. A Document review activity takes exactly one Document or Folder variable as input.
3. Make sure the document type has a Document review form. Open **Capture** > **Extraction groups** > your group > the document type, go to its **Forms** tab, and associate a **Document review** form. You can generate one with this document type. One form can serve several document types.
4. Check the rule configuration itself:
   - **Capture** > **Extraction groups** > document type > **Validation** tab.
   - **Check the number of pages**: pick **At least**, **At most** or **Exactly** and set **No of pages (N)**. The default is **Exactly** with N = 1, and the default failure message is "Every document of this type must have N pages". If you did not change the default, every document that is not exactly one page fails.
   - Business rule: use the **New business rule validator** dialog (**Name**, **Business rule**, input mapping, **Add**). The business rule must return `IsValid` (Boolean) and `ErrorMessage` (String), and you must map them. Inputs can be document fields, System fields or static values.
5. Release or save the extraction group version and the process. Then run a new job. A job that is already past the step will not pick up the change.
6. Test in Document review. A failing rule should now mark the document invalid, and the failure message should show. The business-rule failure message comes from your `ErrorMessage` output.

## If you need a check inside the Validation activity

The references say only that the document-type and folder-type Validation tab rules are Document review only. They do not describe a document-level rule that runs in the Validation activity. What does run per field is field validation:

- **Capture** > **Extraction groups** > document type > **Field validation** tab. Rule types are **Business rule**, **Date**, **Inline rule**, **Regular expression** and **Standard**.
- The execution order is formatters, then single-field rules, then multi-field rules. Multi-field rules are kept at document level and run in list order. A failed business rule marks every field associated with the rule invalid.
- The references do not say in which activity field validation runs. Check that on your tenant before relying on it for a page-count style check. This is not verified on a tenant.

A page count check is a document-level rule. For it, use Document review, or enforce it earlier in the process, for example in a business rule or script between activities. That design choice is yours; the references do not prescribe it.

## Other things that can look like "nothing happens"

- **Allow validation to complete with invalid fields** (Validation activity setting, off by default). When on, the operator can complete the activity with invalid fields. This setting belongs to the Validation activity, and the references do not say it affects Document review.
- **Post validation handling** on the Field validation tab: default is **Clear**, so a process map you set there is not run. This is about field validation, not your document rules.
- Business rules that read documents through `CaptureDocumentService` in Classification or Extraction activities see document data from before that activity's updates.
- If the rule runs on the Transformation Server, integration nodes such as Email and SharePoint do not work inside it.
- Folder-level Validation tab rules (**Number of documents** or **Business rule**) have the same restriction: Document review only.

## Limits and assumptions

- Version: the notes cover TotalAgility 2026.4. You did not say which version or deployment type (Azure cloud tenant, on-premise multi-tenant, on-premise) you use, so I assume 2026.4. No deployment-specific restriction on this rule was found in the references. I did not check your version against the version notes. If you run an older release, confirm the behaviour in that release's help.
- Not verified on a tenant.

## Sources

- Document type Validation tab: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocpropvalidation.html
- Document type Field validation tab and execution order: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocpropfieldv.html
- Document type Forms tab: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_egdocpropform.html
- Folder Validation tab: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Capture/t_foldervalidation.html
- Document review activity: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitydocreview.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitydocreview.html
- Validation activity: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityvalidation.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityvalidation.html
