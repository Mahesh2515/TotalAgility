# Transformation Designer: online learning and benchmarks, Training

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Knowledge bases (types and algorithms)
- Trainable locators and which to choose
- Specific training, virtual classes, templates and Layout ID
- Vendor recognition through layout
- Best practices for extraction training
- Train a project for extraction
- Conflict management and confidence after training
- Resolve Conflicts window
- Edit Document window (training documents)

## Knowledge bases (types and algorithms)
A knowledge base is a repository of binary files holding extraction patterns (not document contents). Importing one into a new project lets it extract a share of invoices immediately; patterns trained into a knowledge base benefit every project that uses it. A project may use several knowledge bases.

| Knowledge base | Extension | Stores patterns for |
|---|---|---|
| Amount Group | `*.kba` | Amount fields (subtotal, total) |
| Invoice Group | `*.kbi` | Invoice fields (invoice number, invoice date) |
| Order Group | `*.kbo` | Order fields (order number, order date) |
| Trainable Group | `*.kbtgl` | Arbitrary values not covered by the other group locators |
| Trainable Table | `*.kbtbl` | Fields within a table |

- Two algorithms build patterns: generic and specific. Create a separate knowledge base per algorithm; up to nine kinds in total, because the trainable table knowledge base supports only the specific algorithm.
- You cannot display training document contents from a knowledge base.
- With extraction online learning the feedback loop runs inside production with no manual step.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_KnowledgeBases.html

## Trainable locators and which to choose
Trainable locators extract by the geometric relationships of items, mainly on invoices. Listed trainable methods: **Amount Group Locator**, **Invoice Group Locator**, **Order Group Locator**, **Trainable Group Locator**, **Table Locator**, **Text Content Locator**, **Trainable Evaluator**.

| Situation | Use |
|---|---|
| Invoices or purchase orders | **Invoice Group Locator**, **Order Group Locator**, **Amount Group Locator** |
| Non-invoice, numeric or alphanumeric values | **Trainable Group Locator** (weaker on purely alphabetic phrases) |
| Non-invoice semi-structured, small training set | **Trainable Evaluator** (small set, trains faster than Text Content Locator) |
| Unstructured documents, large training set available | **Text Content Locator** |

**Gotchas:** to improve recognition, especially for group locators with predefined subfields, train all fields on the document even ones you do not need (for example postage and packaging).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_TrainableLocators.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_WhatLocatortoUse.html

## Specific training, virtual classes, templates and Layout ID
All trainable locators offer the specific training algorithm: it recognises a trained document's layout and correlates extraction features with it. At extraction time the locator does an internal layout classification and extracts using the training document of the same layout.
- At least one trained document per layout is needed; combining specific training with generic knowledge bases greatly reduces the number needed. A training error only affects documents of the same layout.
- Virtual classes: created automatically, extraction-only, group documents of similar layout inside one configured class (for example one per vendor inside Invoices). A production document that matches no existing virtual class gets a new one.
- Templates: per trainable locator at least one template; a trained document is matched to a template by extracting the locator's fields, or a new template is created.
- **Layout ID** column (Extraction Set in the Documents window) shows the integer virtual class; documents with the same layout share a value. Sort by it to count documents per layout. If misbehaving documents have a Layout ID different from similar-looking ones, add training documents.
- Layout ID is class-based; the same Layout ID can be used across multiple classes.
- Four documents in the Dynamic Knowledge Base at runtime give the same result as three documents trained in Transformation Designer (designer training is assumed more reliable); after import and retrain one is marked as not needed.
- **Used** column: after training, documents no locator of the class needs are marked "No" and can be deleted safely; "Yes" if at least one locator needs it. The Knowledge Base Learning Server also uses it in production to decide whether a document goes to New Samples.
- Once a conflict occurs for a layout, all documents trained afterwards for that layout are collected.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_SpecificTrainingofTrainableLocators.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_LayoutIDandOnlineLearning.html

## Vendor recognition through layout
The **Invoice Group Locator** layout recognition also identifies vendor name and vendor ID, since a layout is normally vendor-specific; integrated into Extraction Online Learning. Where several vendors share one layout, use the **Database Locator** or other methods for vendor recognition.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_VendorNameandIDRecognition.html

## Best practices for extraction training
- Only **Amount Group Locator**, **Invoice Group Locator** and **Order Group Locator** can export training data to Knowledge Bases (per this page; conflicts with the knowledge base type list, see Gaps). After export you may remove those documents from the Extraction Training Set (or move them to a set excluded from training); training gets faster and the data is kept, because online learning consults Knowledge Bases when no training-set document matches.
- Other trainable locators keep accumulating training documents until you import and retrain.
- Import New Samples often; not doing so raises the chance of conflicts and extraction errors.
- Use **Automatic training after Validation** so only documents modified in production are collected.
- Use the field property **Show in training dialog** and **Add To Training Set** in the Edit Document window so training fields are monitored and trained correctly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_BestPracticesforExtractionTraining.html

## Train a project for extraction
**Where:** **Process** tab > **Train** group > **Extraction** (labelled **Extraction & Table Extraction** when table extraction is enabled)
- Training uses the "All Documents" subset of the Extraction Training Set for documents that are in at least one other document set not excluded from training, and that are flagged with **Add to Training Set of Selected Class (Extraction)**.
- That flag is global: set on one document it applies in every subset containing that document.
- Steps: run training (progress bar; on conflicts a message appears, select **OK** to resolve them), save the project, release the project.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/t_TrainingyourProjectforExtraction.html

## Conflict management and confidence after training
Training during validation lacks the testing done in Transformation Designer, so confidences are damped until a layout is trained consistently. Best practice: train a document for a customer twice (confirm the field and mark for online learning a second time).

Correctly trained only:
| Correct docs | Result | Confidence |
|---|---|---|
| 0 | Correct | 50 % (not confident) |
| 1 | Correct | 85 % (confident) |
| 2 | Correct | 90 % (confident) |
| >=3 | Correct | 100 % (confident) |

With one initially incorrect training:
| Correct | Incorrect | Result | Confidence |
|---|---|---|---|
| 0 | 1 | Incorrect | 50 % |
| 1 | 1 | Incorrect | 40 % |
| 2 | 1 | Correct | 60 % (not confident) |
| 3 | 1 | Correct | 80 % (confident) |
| 4 | 1 | Correct | 85 % |
| >4 | 1 | Correct | 90 % |

(The page text says fields are invalid after the first training, while the first table shows 85 % confident for one document; see Gaps.)
**Gotchas:**
- Conflicts are only detected between documents with layout similarity of 80% or greater; documents that look alike but score lower are handled separately and never shown as conflicting.
- Fields not printed on the document (for example vendor ID from the Vendor Locator) cannot be fixed in Resolve Conflicts; the Edit Document window opens instead.
- Conflicting table fields: delete the conflicting document (only one document can train a table layout), or keep it for other fields by clearing the check box beside **Table Definition** in Edit Document.
- If a layout is in conflict, production keeps collecting documents for it until the conflict is resolved in Transformation Designer and the project is published.
- If a frequent layout piles up many conflicted documents under one Layout ID, first exclude some of them and retrain, or check the Edit Document window for obvious errors and retrain.
- If every trainable field is trained, a layout needs three documents; extra ones are not used. Different sets of trained fields multiply this (Amount Group Locator needs three per set). Prefer deleting a whole document over deleting one conflicting field when a field cannot be resolved.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ConflictManagement.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_BestPracticesforConflictResolution.html

## Resolve Conflicts window
Side-by-side view of two documents with conflicting training data; correct the field position by lassoing, or delete field data or documents.
**Where:** Documents window, **List View**, select the class in Project Tree, select the Extraction Set, Documents toolbar **Resolve Conflicts** (confirm that the document set is saved automatically).

| Control | Shortcut |
|---|---|
| **Previous Conflict** / **Next Conflict** | Shift+F11 / Shift+F12 |
| **Previous Unresolved Conflict** / **Next Unresolved Conflict** | F11 / F12 |
| **Delete Left Document or Delete Right Document** | Ctrl+F9 / Ctrl+F10 |
| **Delete Both Documents** | none stated |
| **Delete Left Conflicting Field Data or Delete Right Conflicting Field Data** | Shift+F9 / Shift+F10 |
| **Delete Conflicting Data from Both Documents** | none stated |
| **Zoom In**, **Zoom Out**, **Best Fit**, **Synchronize Zoom** (on by default), **Show All Fields** (off by default), page navigation | |

- Highlight colours: red conflict, blue recently resolved, green no conflict, yellow conflicts with a document later in the row.
- Status bar: conflicts remaining; resolved split into corrected manually, deleted, corrected indirectly.
- Fixing a conflict retrains automatically; it can resolve other conflicts or create new ones.
- If the correct value is missing or illegible, delete the whole document to reduce later conflicts for that Layout ID. Delete field data only when the document's other fields are worth keeping.
- Ensure training documents contain data for all trainable fields.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_ResolveConflicts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/t_ResolvingTrainingConflicts.html

## Edit Document window (training documents)
Interactive training of fields assigned to trainable locators (Amount, Invoice, Order and Trainable Group Locators, Table Locator, Text Content Locator, Trainable Evaluator). Fields pane lists only fields assigned to trainable locators, in Project Tree order; viewer on the right.
Toolbar/menu: **Save + Exit**, **Validate Document** (consistency check, errors in status bar), **Add To Training Set**, **Delete**, page and document navigation, **Next Field**, **Clear Current Field**, **Clear All Fields**, **No Highlighting**, **Highlight Fields**, **Highlight Fields and Keywords**, zoom.
- Skip training a field by clearing the check box to its left; scripts can use the same flag to suppress training of a field on a document marked for online learning.
- Single value: select the field and point at the value; a tooltip shows the recognised value. Lassoing data that spans more than one line is not supported.
- Split values: hold Ctrl and click each value (same line only), or draw a rectangle around the items; Shift while drawing removes blanks between items.
- Keywords: trained fields highlight their keywords; Ctrl + right mouse button toggles a word as keyword; Edit menu **Show Keywords** and **Reset Keywords**.
- Field navigation: holding Ctrl keeps the current field; releasing moves to the next. Right-click in viewer = next field; Shift + right-click = previous.
- Viewer keys: Shift pan, mouse wheel zoom, Ctrl + / Ctrl - size, arrows scroll, Page Up/Down by page height.
- Table fields: **Table Definition** opens a separate training window (master item, line item template, columns, optional anchors). Status line states: invalid template, valid template, no data, or the table field has N rows.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/ProjectBuilder/400_OnlineLearning/c_EditTrainingDocuments.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/All_Shared/Windows/shared_c_TrainTableFields.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/All_Shared/Windows/shared_c_AssignaSingleValue.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/All_Shared/Windows/shared_c_AssignSplitValues.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/All_Shared/Windows/shared_c_EditKeywords.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/All_Shared/Windows/shared_c_FieldNavigation.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/All_Shared/Windows/shared_c_DocumentValidation.html
