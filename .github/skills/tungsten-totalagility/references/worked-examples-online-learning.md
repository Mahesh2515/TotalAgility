# Worked examples: Online learning

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Online Learning: machine learning concepts (trainable tools, pre-training vs Online Learning, incremental, specific vs generic)
- Online Learning: training sets, knowledge bases, execution order and project settings
- Online Learning tutorial: classification with no pre-training
- Online Learning tutorial: extraction with one pre-trained vendor
- Online Learning: maintenance (conflicts, new samples, system task, scripting, large training sets)

## Online Learning: machine learning concepts (trainable tools, pre-training vs Online Learning, incremental, specific vs generic)
- Trainable (learn-by-example) tools: content and layout classifiers, document separation, locators for fields and tables. They use Bayesian, k-Nearest Neighbor, Conditional Random Field and proprietary algorithms; rules only augment results if needed.
- Project steps: define document types and fields; provide labelled samples (pre-training); train (creates a model, the knowledge only, not the samples, used in production). Steps 2 and 3 can be skipped to rely entirely on Online Learning, in which case operators start at 0% accuracy and classify and key manually.
- Online Learning = learning in production from operator corrections. Backend: documents are added to the model, which is rebuilt and applied quickly (often on the next job); a copy of each training document is stored for an Administrator to download into the project.
- Operators can train mistakes. A single outlier is ignored; conflicting data (for example a date printed twice, or equal numbers right and wrong) is flagged for an Administrator. The model needs periodic maintenance or it deteriorates. The docs recommend Online Learning maintenance weekly at first, less often as models mature.
- Incremental learning: TotalAgility adds samples directly to the model (in Transformation Designer under a second per document vs minutes or hours to rebuild), which is why learning is available on the next job.
- Specific vs generic (Extraction only): specific learning classifies the layout internally (for example per vendor within one Invoices type) and uses learned positions and keywords; precise but does not transfer to unseen layouts. Generic learning learns keywords and properties and applies them to unseen layouts; less precise. Some locators try specific first and fall back to generic.

Tool support:

| Tool | Pre-training | Online Learning | Specific | Generic |
|---|---|---|---|---|
| Content-based classifier (needs text/OCR) | Yes | Yes | | |
| Layout-based classifier (no OCR, usually faster) | Yes | Yes | | |
| Document separation | Yes | Yes, starting with TotalAgility 7.9.0 | | |
| Invoice Specific Locator (amounts, header fields) | Yes | Yes | Yes | Yes |
| Trainable Group Locator (custom trainable fields) | Yes | Yes | Yes | Yes |
| Table Locator (line items) | Yes | Yes | Yes | No |
| Text Content Locator (data in natural-language text) | Yes | No | No | Yes |
| Trainable Evaluator (like Trainable Group Locator but only scores candidates from another locator; more control, more setup) | Yes | No | Yes | No |
Common pattern: run layout classification first (fast, no OCR); if not confident, OCR and run content classification. Separation learns first, middle and last pages per document type, classifies every page, then picks the most likely split.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_overview.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_machinelearning.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_trainabletools.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_createmachinelearnproj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_incrementlearn.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_specifvsgenlearn.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_machineandonlinelearning.html

## Online Learning: training sets, knowledge bases, execution order and project settings
Each Transformation Designer project has one Training Set for Classification/Separation and one for Extraction.
- Classification/Separation set columns: **Filename**, **Use** (exclude a sample without deleting it), **Assigned class** (the label), **Classification Result and Confidence** (a sample classified as another type hints at mislabelling or too few samples; Benchmarking is the more thorough check).
- Extraction set columns: **Filename**, **Use**, **Trained** (samples adding no new information are ignored and can be deleted), **Layout ID** (internal specific-extraction class; typically three samples per Layout ID are trained, the rest flagged not trained), **Conflicts** (same Layout ID, same field trained differently), **Validation Information** (locator validation rule warnings), classification result, assigned class.
- Knowledge base = the model; holds what was learned, not the samples, so samples need not be deployed to production. Trainable locators can also produce exportable, password-protectable extraction knowledge bases (for example a partner can ship one without sharing samples).
- Execution order at extraction: specific knowledge bases before generic; the project's internal (Administrator-trained) knowledge base before the Online Learning one; execution stops at the first confident result. Possible models: internal generic, internal specific, created or imported locator knowledge bases, the Online Learning dynamic model.

Project settings (Transformation Designer **Project Settings** > **General** tab):

| Setting | Meaning |
|---|---|
| **Enable Online Learning** | Global switch. It consumes system resources, so keep it off when not needed |
| **Advanced** > **Advanced Online Learning Options**: **Use Classification Online Learning** | Online Learning for classification |
| **Maximum documents stored for import** (classification and extraction) | Max samples collected from operators; when reached, collection stops and runtime models are not trained further until an Administrator imports, reviews, resolves conflicts and retrains; releasing the project resets the counter |
| **Use dynamic classifiers during classification** | Use operator-learned knowledge on the next job, or only collect samples for the Administrator |
| **Use Extraction Online Learning** | Online Learning for extraction |
| **Use dynamic Knowledge Base during extraction** | Same choice for extraction |
| **Automatic training after Validation** | Monitor fields automatically and mark changed documents, or let operators mark documents manually |
Only monitored document types and fields trigger Online Learning (a Document Review change to a monitored type, or a Validation change to a monitored field's location). Document type and field level settings are shown only as images.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_trainingsetsandknowbase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_projsetforonlinelearn.html

## Online Learning tutorial: classification with no pre-training
Goal: new shared project with five document types, no samples and no rules; the system learns from Document Review corrections.
1. Transformation Designer: **Project** > **New Project**; **Project Settings** > **General** > **Enable Online Learning**; **Advanced** > **Use Classification Online Learning**.
2. Add five mortgage-application document types to the project class (names only in an image). Each is trainable by layout and content by default. Tick **Classification Online Learning** on each so assigning a document to that class flags it for learning.
3. **File** > **Classification** > **Train Classification** with no samples: creates an empty model that improves over time. **File** > **Release** > **Release Project**.
4. Advanced Studio: process with the classification group selected and **Initialize from scan**; a folder type; folder as input to Classification and Document Review activities; generate a Scan create new job form and a Validation activity form; release all.
5. Workspace: scan via the new form; at Document Review all documents are unclassified ("Every document must have a type"); right-click each document and assign a type. After the Online Learning system task runs, the next job arrives classified; expect to repeat on more samples before accuracy is good.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_tutorailsandmaint.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_tutorialsclassify.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_createprojclassify.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_createprocessclassify.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_changedoctypes.html

## Online Learning tutorial: extraction with one pre-trained vendor
Goal: shared project TestOnlineLearning with one document type Invoices; pre-train one vendor's invoice (DataResolutions_01), teach the second at runtime.
1. Transformation Designer: **Project** > **New Project**; **Enable Online Learning**; **Advanced** > **Use Extraction Online Learning**.
2. Document type Invoices with fields InvoiceNumber and InvoiceDate; add a trainable Invoice Group Locator and assign its subfields to the fields. Select both fields to be monitored in Validation (monitor only the fields you want trained).
3. Right-click Invoices > **Default Classification Result** (no classification setup needed).
4. Right-click the sample invoice > **Edit Document**: point and select (or lasso) the values > **Add To Training Set**. Extraction training is incremental, so **Train Extraction** is not needed. The sample shows Use selected and Trained Yes. Release.
5. Advanced Studio: process with classification group and **Initialize from scan**, folder type, folder as input to Classification and Validation; generate Scan create new job form, Validation activity form and a Document form for Invoices; release all.
6. Workspace: load the pre-trained invoice and a second vendor's invoice. Validation shows the first extracted, the second empty. Key the two fields; because they are monitored, the document is flagged (**Mark for Online Learning**). After the Online Learning system task runs, a new job with the second invoice extracts correctly but asks for confirmation; after confirming and another system-task run, a third job extracts with no confirmation needed. **Yes** completes the activity.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_tutorialextraction.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_createprojextract.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_createprocessextract.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/t_extractdocuments.html

## Online Learning: maintenance (conflicts, new samples, system task, scripting, large training sets)
Resolve conflicts: a layout trained two different ways is a conflict. Isolated mistakes are ignored as outliers over time; with similar numbers of right and wrong samples, extraction confidence drops and an Administrator must resolve it. Transformation Designer highlights conflicts in the Extraction training set; **Resolve Conflicts** opens a side-by-side tool. Options: draw the correct value on the wrong sample; delete the field on either sample; delete a bad sample entirely. The tool moves to the next conflict and retrains in the background, so no retrain is needed after the last one. (Locators tolerate some variation, for example the Amount Group Locator handles vertical offset.)
Downloading new samples: trained Online Learning samples collect in a database folder. Download them occasionally into the project to delete bad samples, resolve conflicts and delete flagged unneeded samples. They land in a staging set New Samples; after screening, import them into the main training set as a new subset (a new generation); set **Use** and retrain to include them. When the samples are downloaded and added to the project, the collection counter is reset (the project settings page says the counter resets when the Administrator releases the project).
Online Learning system task: documents marked for learning go to a database staging folder when Validation or Document Review closes; at a configurable interval the task retrains the models and copies the documents to a downloadable folder. **Where:** Advanced Studio **System** > **System settings** > **System tasks**. Not recommended below 10 minutes except for demos; once a day is usually enough in production.
Scripting properties (force or suppress training in a Transformation Designer script, for example by vendor):

| Property | Values | Effect |
|---|---|---|
| `CscXDocument.ForceClassificationOnlineLearning` | TRUE/FALSE | TRUE forces the document to be trained |
| `CscXDocField.TrainingNeeded` | TRUE/FALSE | TRUE lets the trainable locator decide the document should be trained (not enough samples seen) |
| `CscXDocField.SuppressTraining` | TRUE/FALSE | TRUE prevents training for extraction |
If no field has TrainingNeeded=TRUE and SuppressTraining=FALSE, the document is not trained.
Large training sets: a full project copy (with training set) is stored in the database on every save or release. Keep it small: use bitonal images (colour is 10 to 100 times larger; at runtime use an image processing activity and renditions so the original colour image can still be exported); delete documents flagged Not Needed; or externalise the set: open a disk or network folder as a Test Set, right-click > **Use as Extraction Training Set** (or **Use as Classification Training Set**). An external set is not stored in TotalAgility on save, so back it up and only open the project where the folder is reachable.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_resolveconflicts.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_downloadsamples.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_advknowledge.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_onlinelearnsystask.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_usescriptingprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialOnlineLearning/TotalAgility_Tutorial_OnlineLearning/c_largetrainsets.html
