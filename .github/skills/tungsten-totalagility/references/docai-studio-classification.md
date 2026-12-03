# DocAI Studio: Classification

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Classification: types, sequence and settings
- Writing generative AI classification descriptions
- Test classification
- Classification accuracy (enable, calculate, read results)
- Trainable separation

## Classification: types, sequence and settings
Classification assigns a document type; failed classification means no extraction.
Default sequence: **Layout classification** (default enabled) > **Content classification** (default enabled) > **Generative AI classification** (default disabled). Stops at the first confident result; disabled steps are skipped. With defaults, gen-AI runs only when both trainable classifiers return nothing or no training documents exist. **Run before other classifiers** puts gen-AI first.
**Where:** ribbon **Settings** > **Processing** > **Classification** groups.

| Group | Setting | Values / default |
|---|---|---|
| **Layout Classification** | **Enabled** | Default Yes; needs 2 to 5 training documents; for consistent structures (forms, applications, receipts) |
| | **Scope** | **Classify first page only** (default) / **Classify each page** (stops at first classified page) |
| | **Minimum confidence (%)** | Default 70 |
| **Content Classification** | **Enabled** | Default Yes; needs 10 to 20 training documents; for free-form letters, financial, legal, healthcare documents |
| | **Scope** | **Classify first page only** (default) / **Classify each page** / **Classify all pages at once** (merges text of all pages) |
| | **Minimum confidence (%)** | Default 50 |
| **Generative AI Classification** | **Enabled** | Default No (also settable at solution creation) |
| | **Generative AI provider** | Default Tungsten; a deleted provider shows a warning and blocks saving until a valid one is chosen |
| | **Page count** | Pages from the start sent to the LLM; default 1 |
| | **Minimum confidence (%)** | Default 90; solutions from earlier versions get 0 to keep behaviour |
| | **Run before other classifiers** | Default No |
**Gotchas:**
- Classifier choice applies to all document types: if any type is layout-based, layout classification is required; same for content. Disable only when no type needs it, then retest.
- Solutions created in TotalAgility 2025.2 or older have gen-AI classification disabled by default.
- Gen-AI uses the document type name, or the optional description. With training documents, trainable classification runs first. A user-defined type with no training documents is classified only by gen-AI, and extraction cannot be configured for it. A predefined type with no training documents uses gen-AI and out-of-the-box extraction, with no field modifications possible.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_Classification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EnableLayoutClassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureContentClassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_GenerativeAIClassification.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureGenAIClassification.html

## Writing generative AI classification descriptions
Descriptions must work whatever classifiers run. For consistent layouts with a prominent title, the name alone may do (examples: Truth-In-Lending, Loan-Application, Tax-Form-Request, HUD1). For inconsistent layouts or content, give name plus a description of what the document contains, what distinguishes it from look-alikes (e.g. a Note "does not contain legal property terms like a Mortgage"), typical titles, and what does not make it a given type (the Funding-Transmittal example lists terms that do not make it an escrow disclosure). Max 1000 characters.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_GenerativeAIExamples.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_AddUserDefinedDocumentType.html

## Test classification
**Where:** **Documents** > document type > pick a test document > **Test**. The document is classified against all types. Results (tooltip shows classifier and confidence): classified correctly, not classified, or classified to another type.
Fix loop: delete poor samples; compare with **Full screen**; drag a failed test document to training (or **Move to training documents**) when its layout differs; move unsuitable training documents out; **Train** (resets earlier test results); test again until all pass.
**Gotchas:** use only enough training documents for consistent results; an orange circle can still classify well, especially for predefined types; fewer training documents also helps field extraction.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_TestClassification.html

## Classification accuracy (enable, calculate, read results)
A fuller report than testing: compares ground truth with predictions over test documents.
**Enable:** **Settings** > **Processing** > **Classification** group > **Enable classification accuracy calculation** = Yes (default No).
**Calculate:** prerequisites = enabled, test documents uploaded and marked for classification accuracy, solution saved. **Documents** page > **View classification accuracy** > **Classification Accuracy Details** > **Calculate Classification Accuracy** > confirm the time estimate with **Continue** (**Cancel** stops it).
Metrics:

| Metric | Meaning |
|---|---|
| **OVERALL SCORE** | F1 = 2 × (Precision × Recall) / (Precision + Recall), 0 to 100% |
| **PRECISION** | Correctly Classified / (Correctly Classified + Misclassified) |
| **RECALL** | Correctly Classified / Document Count |
| **DOCUMENTS TESTED** | Count of test documents |
| **LAST RUN** | Timestamp |
Summary counts: **CORRECTLY CLASSIFIED** (green), **MISCLASSIFIED** (red), **UNCLASSIFIED** (yellow).
Result matrix: rows = actual types (with F1), columns = predicted types plus an **Unclassified** column; green = correct, red = misclassified, grey = zero. Click a cell to jump to that document type.
Improve by: more training samples for confused types; check samples and settings for unclassified types; tune confidence thresholds in **Settings** > **Processing** > **Classification**; edit gen-AI descriptions; clear **Run before other classifiers** and enable layout/content; combine classifiers.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_ClassificationAccuracy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EnableClassificationAccuracy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_ClassificationAccuracyResults.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CalculateClassificationAccuracy.html

## Trainable separation
Classifies each page and splits pages into documents based on those results; for documents of inconsistent length. Disabled by default.
**Where:** ribbon **Settings** > **Processing** > **Separation** group > **Enable Trainable Separation** = Yes.
**Gotchas:** uses the same training documents as classification and runs together with it in production; cannot be tested at design time (only classification can); needs layout or content classification enabled and training documents.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_TrainableSeparation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ConfigureTrainableSeparation.html
