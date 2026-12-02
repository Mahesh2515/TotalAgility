# Transformation Designer: projects and classification, Separation

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Document separation overview and choosing a type
- Classification settings and their effect on separation
- Trainable document separation (TDS) concept
- Configure trainable document separation (TDS)
- How TDS classifies pages
- Standard document separation
- Train and test document separation

## Document separation overview and choosing a type
Splits multi-page files into documents or groups loose pages. Disabled by default. When enabled, Transformation Server separates and classifies before extraction, using the same layout and content classifiers.
**Where:** Project Settings > **Document Separation** tab.
| Type | Use when |
|---|---|
| **No document separation** | Single document per content, or separator pages / bar codes delimit documents |
| **Trainable Document Separation** (TDS) | Most common; first pages vary within a class or lengths vary; trains first, middle and last pages |
| **Standard Document Separation** | First page is easily recognisable; fixed or variable length |
- No separate separation training set: the Classification Set (including multi-page documents) trains separation. Without online learning, training documents are required.
- Standard: first page recognised starts a new document. TDS: each page classified, then pages grouped by relation to neighbours.
- Best practice: workflow with two Transformation Server steps: first classify and separate, fix errors, second extract and validate.
- Project Planner TDS models can be imported; TDS is now configured inside Transformation Designer.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_SetUpDocumentSeparation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_WhatTypeofDocumentSeparationtoUse.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_DocumentSeparationandtheClassificationTrainingSet.html

## Classification settings and their effect on separation
- **Do not use layout classification** / **Do not use content classification** on the Classification tab: separation does not use that classifier either.
- TDS: all pages of training documents are always trained (first/middle/last) regardless of classification behaviour; after separation, classification follows **How should the TDS classification result be used for document classification** on the separation tab (e.g. discard and classify again uses Classification tab settings).
- Standard: classification behaviour drives training: **Classify first page only** trains only page 1; **Classify each page** / **Classify all pages at once** train all pages.
- No separation: classifiers unaffected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_ClassificationSettingsandtheirEffectonDocumentSeparation.html

## Trainable document separation (TDS) concept
Disabled by default for new projects. Separates based on how each page is classified; trains first, middle and last pages per class (e.g. correspondence of varying length). Without online learning, use a large typical training set in the Classification Set. With separation online learning, documents a user manually separates or reclassifies are collected to improve later separation; best results combine manual training and online learning.
**Gotchas:** Retrain after classifier property or training set changes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_TrainableDocumentSeparation.html

## Configure trainable document separation (TDS)
Each class needs many documents. When TDS is configured, Advanced Online Learning Options also offers separation online learning.
**Where:** Project Settings > **Document Separation** tab > **Trainable Document Separation (TDS)**.
| Setting | Default | Notes |
|---|---|---|
| **Compatibility Mode** | Cleared | Only to use an old Project Planner model. When on, no dynamic online learning for separation; collected documents serve dynamic classification online learning only |
| **How should the TDS classification result be used for document classification** | **Run subtree classification based on TDS classification result if possible** | Other values: **Keep TDS classification result also for document classification** (only with Compatibility Mode), **Discard TDS classification result and classify document again**. The subtree option reclassifies when there is no TDS result and behaves like Keep when no subtree is defined |
| **TDS Model import path** | | Only with Compatibility Mode; **Browse** then **Import TDS Model** |
| **TDS Page Classifier** | Auto-enabled (TDS without Compatibility Mode) | Classifies each page then evaluates the best split; **Properties** / **Reset** |
Then per class set the separation settings in Details (same as standard separation, below), optionally enable separation online learning, save, add documents to the Classification Set, train (**Separation & Classification**), test.

Import an old Project Planner model: TDS > **Compatibility Mode** > optionally pick the TDS result usage > TDS Model import path **Browse** > select model > OK > save. Only for legacy projects that used one (legacy projects are updated automatically but the model is not imported); otherwise configure TDS natively.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_ConfiguringTrainableDocumentSeparation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_ImportinganOldProjectPlannerTDSModel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_TrainingDocumentSeparation.html

## How TDS classifies pages
Each page gets start, middle or last page results with confidences (single-page documents typically a confident start page); results are compared with neighbouring pages to choose the most logical split (e.g. start-middle-end = three-page document). Runs in the first Transformation Server instance.
**Gotchas:** At least one classification method must be enabled: do not select both **Do not use content classification** and **Do not use layout classification** (also relevant if not licensed for content classification). A gap under 10% between the best and next page confidence is a page classification conflict and sends the document to Document Review.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_HowPagesareClassifiedforTrainableDocumentSeparation.html

## Standard document separation
New document each time a first page is recognised; for consistent, easily recognised first pages (e.g. fixed-length application forms). Disabled by default. Errors are fixed in Document Review. Online learning can improve it.
Processing: if separation is on, all loose pages are combined into one multi-page document; each multi-page document is processed page by page (classify page, then new document or append), and the new documents are then classified. If separation is off, each loose page becomes a single-page document.
**Where:** Project Settings > **Document Separation** tab > **Standard Document Separation** (classification must already be configured).
| Project setting | Default | Notes |
|---|---|---|
| **Duplex scan mode (front and back side will never be split)** | Cleared | Back side ignored |
| **Unclassified pages should be handled as** | **attachment to previous document** | Or **first page of new document** (each unclassified page becomes its own document) or **attachment if previous document was unclassified** |

Class Details separation settings (TDS and standard):
| Setting | Default | Notes |
|---|---|---|
| **Ignore for separation** | Cleared | Pages of this class treated as unclassified pages |
| **Class represents** | | First page, Middle page or Last page |
| **Fixed page length** | 0 (unlimited) | Only for First page. With N>0 the next N-1 pages are appended without classification |
| **Corresponding first page** | | Only for Middle/Last page: append to the current document only if its first page is this class; otherwise close and start a new document. `<none>` = middle page always appended; last page closes the document |
**Gotchas:** **Fixed page length** has priority: with 1 or more, middle/last page definitions are ignored, so keep it 0 when defining middle/last pages. With length 0 the next page is appended if it is unclassified or is a middle/last page of the matching class; another class closes the document.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_StandardDocumentSeparation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/c_HowtoHandleUnclassifiedPageswithStandardDocumentSeparation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_ConfiguringStandardDocumentSeparation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_ConfiguringTrainableDocumentSeparation.html

## Train and test document separation
- Train: add separation training documents to the Classification Set > **Process** > **Train** > **Separation & Classification** > save. With separation and classification online learning enabled the manual step can be skipped, but combining both is recommended.
- Test: only multi-page documents (separation never merges single pages). Documents window (optionally **Hierarchy View** of a test set) > select documents > right-click **Process** (classifies and extracts) > F9 > Document Separation Results window (**Pages**, **Class / Comment**).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_TrainingDocumentSeparation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/300_DocumentSeparation/t_TestingDocumentSeparation.html
