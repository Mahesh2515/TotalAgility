# Documentation contradictions and gaps: transformation designer

Tungsten TotalAgility 2026.4. The "Gaps and oddities" notes of the audit lanes, word for word: places where the official pages disagree, are silent or look odd.

## Transformation Designer help part 1/7

Source set: 2026.4/TransformationDesigner help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/)

- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_FlatView_DocumentsWindow.md (Use column icons missing: "the Include for Training  icon or the Exclude from Training  icon").
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/DocumentSets/c_TableExtractionTrainingSet.md (Include/Exclude for Training icons missing in several sentences).
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_ShortcutMenu_DocumentsWindow.md (empty icon cells for Convert New Samples Database, Clear Selection, Upload/Remove benchmark set to server).
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/150_ProjectBuilder/UserInterface/Documents/r_ThumbnailView_DocumentsWindow.md (empty icon cells for Create Document, Ignore for Classification and Separation).
- Oddity: r_ProjectTreeWindow.md uses the same "Project Tree - Project icon" alt text for Search toggles, Hide All Details and Default Layout; actual icons unknown.
- Contradiction: r_DocumentsWindow.md says Hierarchy View needs the default document subset; r_Toolbar_DocumentsWindow.md says the <All Documents> subset; r_HierarchyView_DocumentsWindow.md just says Test Sets and Benchmark Sets.
- Contradiction: the Selection set is described in r_DocumentsWindow.md with the same wording as a Benchmark Set ("lists documents to provide ... benchmarks"), while c_SelectionDocumentSet.md describes it as a dynamic result set.
- Oddity: r_DocumentsWindow.md labels the unattached-benchmark icon with the name **Detach Document Set from Project** and the Test Set row with the Close Document Set icon.
- Oddity: r_Toolbar_DocumentsWindow.md lists Train for Classification as available for "New Samples Extraction Set" and Train for Extraction for "New Samples Classification Set" (looks swapped); Train for Table Extraction has an empty set-type cell.
- Oddity: r_DocumentViewer.md: **Save as training text for selected class** "adds paragraphs to the extraction training set", while **Save** edits OCR text only for Classification Set documents; which training set receives paragraphs is unclear.
- Oddity: script merge marker wording differs: ProjectUpgrades.md has "Modify script only below this line!", t_MergeProjectwithLocalChangestoNewVersion.md has "' Modify script only below this line." The exact marker text is uncertain.
- Oddity: the merge window is called "Choose Version with Local Changes" in r_ProductButtonandMenu.md but "Choose Project Version with Desired Local Changes" in t_MergeProjectwithLocalChangestoNewVersion.md.
- Oddity: t_ReadandWriteProtectingaProject.md table rows "Set / Wrong / Set / N/A" suggest a wrong read password ends the prompt; and t_ViewingProjectDetails.md says users "cannot open the project with the correct password" (likely a typo for "without").
- Oddity: c_ProjectSecurity.md lists "Protect a project" as the only security method, yet read/write passwords are documented separately.
- Oddity: c_ClassificationTrainingDocumentSet.md/c_ExtractionTrainingDocumentSet.md say the preconfigured set cannot be deleted unless replaced, while c_PreconfiguredDocumentSets.md and c_DocumentSetReference.md say preconfigured sets cannot be deleted/removed at all.
- Not stated in the docs: field/locator name character restrictions (referenced "name conventions" page not in this lane); session timeout defaults; file-based project file format; what Release Project does on the server beyond "can be used in TotalAgility".
- Oddity: r_ThumbnailView_DocumentsWindow.md lists the document **Edit** submenu while its own text says Edit is available in the Hierarchy view only.
- Oddity: r_ProductButtonandMenu.md says **Release Project** releases the project for use in TotalAgility, while t_SavingaProject.md says release versions are created in Advanced Studio.
- t_ConnectToTA.md: "Any existing conditions are listed" (likely "connections"); also "elect File".
- No text in these pages addressed an AI or asked for actions.

## Transformation Designer help part 2/7

Source set: 2026.4/TransformationDesigner help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/)

- No LOST IMAGE cases: every icon in these pages kept alternative text.
- c_CEBPM_EditaBatchintheThumbnailView.md lists Delete Document twice; the intended second operation is not stated.
- t_SplittingaDocumentusingtheThumbnailsView.md says the new document holds "the selected document" and following pages; it likely means the selected page.
- t_ConfiguringandPerformingClustering.md: Recognition on-demand is said to be enabled only for layout clustering yet described as for content clustering. Minimum confidence has no default stated.
- t_DeletingDocumentsfromaDocumentSubset.md says the document is permanently deleted; whether files on disk are removed is not stated (removing subsets or closing sets explicitly keeps files).
- t_AddingDocumentstotheSelectedClassforTableExtractionTraining.md says List View only, then says List View or Thumbnails view.
- t_AddinganOMRRecognitionProfile.md: under Zone Profile, the list is called Page Recognition Method with default OmniPage; other zone pages call it Zone Recognition Method.
- t_AddFormXtraZoneRecognitionProfile.md: End Date text says the date must be earlier than the "minimum" date (typo for maximum). Name Format has no default.
- t_AddOmniPageZoneRecognitionProfile.md: Recognition Mode has no stated default (page profile default is Balanced); Case Conversion mentions an Alphanumeric Character Type value that the Character Type list (All, Numeric, Alphabetic) does not offer.
- Correct split numbers default differs: Selected for Azure AI and Tungsten Clarity page profiles, Cleared for OmniPage page profile.
- Tungsten Clarity is listed as auto-installed but needs a separate licence even for Transformation Designer testing, unlike FormXtra.
- Not stated in the docs: how New Samples get to the server in TotalAgility (configuration of online learning at runtime) beyond these pages; the Azure Service Endpoints tab settings are referenced but not described here.
- No text addressed to an AI was found in these pages.

## Transformation Designer help part 3/7

Source set: 2026.4/TransformationDesigner help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/)

- LOST IMAGE: many toolbar and procedure steps reference icons only (for example Table Training, Assign Table Label, Train and Classify Tables, Detect Tables, Script icon in Details caption); names are given in text so steps survive. Pages: t_ManageTableHeaderPacks.md, t_EditTableTrainingDocument.md, t_AddDocumentToTableExtractionSet.md (Include/Exclude for Training icons), t_ScriptingonProjectLevel.md and t_ScriptingonClassLevel.md ("select (image: Script Icon)" with no label).
- LOST IMAGE: c_OtherPreliminaryTests.md: the retrain step reads " Trains Extraction from the Process tab", the command name appears to be lost with an icon.
- c_SampleDictionaries.md: says dictionaries are installed "in the following location" but no location follows (c_ManageDictionaries.md gives ..\Dict in the Transformation Designer application directory).
- c_OmniPageLanguageMappingsforDeprecatedRecoStarEngine.md: no mapping table in the text; the language mapping list is missing.
- c_ManageLanguageAndCountrySpecificSettings.md: "The following features can be configured" followed by no list.
- t_AddaDictionary.md: **Automatic update from import file** row states both "(Default: Selected)" and "(Default: Cleared)"; real default not determinable.
- t_AddingaRemoteFuzzyDatabase.md: procedure says to choose Database Type "Local Fuzzy Database" and opens the "local fuzzy database properties window" for a remote database (copy-paste error). Port stated as 2200 in the main table and 22000 under Advanced for a stand-alone server.
- c_WordSeparationCharacters.md calls the setting "Field delimiter" and gives fuzzy database defaults as hyphen and comma; the local and remote fuzzy database pages list space, hyphen, comma under **Word separation characters**.
- c_RegularExpressions.md: the "one character out of a set" row shows format "c1c2c3" (brackets probably lost in conversion), while the example is `[abc]`.
- t_AssigningaFormattertoaField.md: titled assign a formatter but the steps only select a Locator; the actual field formatter setting is not named on this page.
- t_AddDateFormatter.md, t_AddPercentageFormatter.md, t_SettingUpaScriptFormatter.md say "If this validation method is in a sequence of validation methods, it is not fired if the previous validation method fails" (validation-method text on formatter pages). Date and script formatter pages also tell you to enter a name "for the amount formatter" / "for the percentage formatter".
- Date formatter **Date delimiter** default renders as "(Default:.)": presumably a period, not certain.
- t_ManageTableHeaderPacks.md: Import step shows the Export icon and says to first select the pack to import.
- t_ExportingaStringSubstitution.md: export procedure tells you to select **Import**.
- t_EditingandCreatingCustomEntities.md gives the .cdl format as `Entity Search Text<tab>Entity Type<tab>Normalized Entity Name`, while c_CustomEntityFileFormat.md says the middle column is Entity Label (unsupported).
- c_BlackAndWhiteImages.md says PNG supports bi-tonal and grayscale only, but c_PNGImageFiles.md lists 24-bit and 32-bit RGB PNG.
- t_ConfigureCountriesandTaxSettings.md gives two different UK VAT descriptions in the same cell (reduced rate examples differ); treat as illustration only.
- t_TestingRuntimeScriptEvents.md: step order is muddled (sub-steps select module/event, then "The Configure window is displayed" afterwards).
- Not stated in the docs: how table detection results are addressed in script (pages defer to the Scripting Help); the Advanced Table Locator's own settings (not in this lane); how a Transformation Designer project is synchronised with TotalAgility groups beyond the DocAI note.
- No text addressed to an AI was found in these pages.

## Transformation Designer help part 4/7

Source set: 2026.4/TransformationDesigner help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/)

- LOST IMAGE: many class-level and toolbar icons were dropped (rule icons in hierarchical evaluation, Classification Results icon legend, benchmark toolbar icons, Show/Hide Class Details icons). Steps were written without them. Pages: 2026.4/TransformationDesigner/ProjectBuilder/250_Classification/c_ClassificationRulesandHierarchicalEvaluation.md, 2026.4/TransformationDesigner/ProjectBuilder/250_Classification/t_ViewingClassificationResults.md, 2026.4/TransformationDesigner/ProjectBuilder/250_Classification/c_ClassificationOptimizationwiththeResultMatrix.md (icons had alt text, so names survived; images themselves not available).
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/250_Classification/c_ThresholdsPrecisionandRecall.md refers to a precision/recall diagram (blue area, a/b/c groups) that is not in the text.
- Project-level classification table repeats the label **Run before other classifiers** for the generative AI confidence threshold row; the activation page names that row **Minimum confidence** (default 90). t_ConfigureProjectLevelClassification.md vs t_ActivateGenerativeAIClassification.md.
- **Number of pages for classification**: project-level page says default 1; activation page says (Default: Cleared). Likely: option cleared by default, value 1.
- Dynamic classifiers: t_ConfigureClassOL.md says they cannot be used with document separation; c_DynamicOnlineLearningforClassification.md and c_ClassificationOnlineLearningandTrainingDocuments.md describe them used for separation and classification. Unresolved.
- c_SetUpOnlineLearning.md says separation/classification online learning is restricted to projects with document separation configured and a Classification Group, while other pages describe classification online learning without separation.
- t_TrainingtheContentClassifiers.md says a cleared content training setting means the class is "not trained for layout classification" (copy error from the layout page).
- t_ExportingClassificationInstructions.md says "The Import Instructions window closes" after exporting (should be Export Instructions). File format of exported instructions not stated.
- t_EnablingLayoutClassificationforaClass.md says **Train this class for layout classification** is available only for Classification Group template projects; not stated for the content equivalent.
- c_ClassificationandtheOrderofProcessing.md says a document is marked invalid if all classifiers fail, while other pages say it remains unclassified or gets the default class.
- c_LogFileOverview.md / c_LogFileContents.md name the tool inconsistently (Service Configuration Tool, Server Configuration Tool, Configuration Tool). Log file name pattern uses underscores but the example uses dashes in the date.
- c_ProjectSettingsGeneralSettings.md lists only group names (Rotation, Monitoring, Color Conversion to Black and White, Online Learning, Scripting) with no settings.
- Which LLM or AI provider generative AI classification uses, and how it is connected or licensed, is not stated in these pages.
- c_Logging.md: production log list ends with just "Transformation Server"; the list appears truncated.
- Auto-optimization **Max. number of features** text mentions a "maximum length is set to 7" that does not fit the min/max/step values; unclear.
- No text in these pages addressed an AI or asked for actions.

## Transformation Designer help part 5/7

Source set: 2026.4/TransformationDesigner help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/)

- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/t_ConfigureRegions.md (step 4 "use the  Add and  Delete buttons": button icons dropped).
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/t_ConfigureATL.md (step 5 status markers "marked with  Include for Training" / "Exclude from Training": icons dropped).
- t_AutomaticallyFlaggingDocumentsforExtractionOnlineLearning.md step 2 is truncated ("Ensure the Enable Online Learning") with no setting name completed; step 9 says OK saves the Advanced Online Learning Options window after field details were edited, so the order of windows is unclear.
- c_ConflictManagement.md: text says fields of the same layout are extracted with lower confidence and are invalid after the first training, but its table gives 85 % (confident) for one correctly trained document.
- c_LayoutIDandOnlineLearning.md contradicts itself: Layout ID is "class-based" and each document of a different type gets a unique Layout ID, yet "the same Layout ID is used for multiple classes".
- c_ExtractionMethods.md says there are "five trainable locator methods"; c_TrainableLocators.md lists seven and c_TrainableLocatorMethodTypes.md lists eight (adds Advanced Table Locator). The c_KnowledgeBases page says five knowledge base types but "up to nine" kinds.
- c_TrainableLocatorMethodTypes.md says Text Content Locator cannot be trained by online learning, while c_TrainableLocators.md and c_EditTrainingDocuments.md include it among online-learning trainable locators.
- t_ConfigureKnowledgeBaseTab.md: the Activation Code button labelled **Delete:** is described as adding a new activation code (opens Create Knowledge Base Activation Code); t_CreatingaKnowledgeBaseActivationCode.md calls it **Generate**. Its Create window says three knowledge base types correspond to the three group locators while five types exist.
- t_CreatingaKnowledgeBaseActivationCode.md steps 10 and 11 repeat the generate step outside its sub-procedure.
- c_UpgradesandFieldGroups.md says an upgraded project is "no longer compatible with Tungsten TotalAgility 2026.4 or previous versions", which reads as a template error (the current version is 2026.4); the intended meaning is presumably earlier versions only. The page also gives two different rules for creating field groups on import vs first open.
- c_FieldInheritance.md icon table shows the same "Table Field icon" for regular and inherited table fields.
- c_ExtractionBenchmarks.md example images carry mismatched alt text (the Incorrect valid example is labelled "Incorrect invalid field", the Field not in class example "Incorrect valid field"); the page also calls the six detail cell states "six possible results" while the legend has four.
- t_ConfigureSimpleFieldDetails.md gives **Always CAPITAL letters** default as Selected; worth verifying in the product.
- t_ConfiguringanAddressEvaluator.md: the String Substitution Modify button uses an Import icon label.
- Script events for online learning and the list of XValues are deferred to the Scripting Help, not in this lane.
- Licensing: which locators need separate production licences is not stated (only that Transformation Server will not start without them).
- No instructions addressed to an AI were found in these pages.
- Table field support conflict: c_TableFields.md and t_ConfigureTableFieldDetails.md say only Table Locator, Advanced Table Locator, Predefined Document Type Locator, Line Item Matching Locator and Standard Evaluator support table fields, but the catalogue (c_LocatorandEvaluatorMethodTypes.md) gives a Table extraction type to AI Table Locator, Script Locator, Named Entity Locator, Summary Locator and Themes Locator, and types Predefined Document Type Locator as Group only.
- Knowledge base export conflict: c_BestPracticesforExtractionTraining.md says only the Amount, Invoice and Order Group Locators can export training data to Knowledge Bases, yet c_KnowledgeBases.md (online learning) lists Trainable Group and Trainable Table knowledge base types and t_ConfigureKnowledgeBaseTab.md offers the Knowledge Base tab (with Create) on Trainable Group Locator and Table Locator.
- Script Locator extraction type: catalogue says Group, Table; c_LocatorInheritanceType.md says group or simple.
- Regions: the supported-locators list in t_ConfigureRegions.md omits Address Locator, yet t_ReduceAddressAlternativeswithRegions.md configures its Regions tab.

## Transformation Designer help part 6/7

Source set: 2026.4/TransformationDesigner help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/)

- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedTableLocator/c_TableTraining.md: include/exclude icons and the five table and column training status icons are missing; meanings kept, icons unknown.
- Contradiction: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/CheckLocator/c_IUCountries.md marks Recognize date as supported for Malaysia, but c_CountrySpecificSettings.md lists the Date group for the United States, Brazil, Canada, Ecuador, France, and India only; neither country table lists Recognize document type, which c_CountrySpecificSettings.md says is available for all countries except Italy.
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/AITableLocator/t_ConfigureAnAITableLocator.md: the button that opens the Description window is missing from the text.
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/AutoExtractLocator/t_AddAutoExtractLocator.md: Add, Delete, Up, Down and Edit icons missing before their labels.
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_AddingaSubfield.md, 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_AddSubfieldKeywords.md, 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_AddKeywordDictionary.md, 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/KeyValuePairLocator/t_ConfigureAKeyValuePairsLocator.md: Add, Edit Keywords, Up, Down, Delete, Dictionary Settings icons missing.
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_ZonesandtheZoneViewer.md: the example figure (Zone0 to Zone8) referred to as "the above example" is missing.
- Contradiction: exclusion database threshold is "at least 80%" in c_ExclusionDatabases.md and t_ConfigureADatabaseLocator.md, but "higher than 80%" later in c_ExclusionDatabases.md.
- Contradiction: c_BarCodeTypes.md names "QR Code High Accuracy"; t_ConfigureABCL.md says "QR High Accuracy" reverts to "QR".
- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/AdvancedZoneLocator/c_CanIntersectBorder.md: example image (red and green arrows) is missing.
- Contradiction: locator anchor input. c_LocatorAnchorZoneRecognition.md and c_ManualAnchoring.md exclude Table Locator, Line Item Matching Locator, Advanced Zone Locator, group and trainable locators; t_AddingaManualAnchor.md says the only locator that cannot be used is the Classification Locator.
- Contradiction: c_AnchorZones.md says three anchor zone types but lists four.
- Contradiction: t_ChangingtheBarCodeType.md says clear Auto detect on the General tab; t_ConfigureABCL.md places Bar Code Type on the Settings tab.
- Oddity: t_ConfigureABCL.md says the Enhanced Bar Code Locator is processed in production only, so design-time results may differ.
- Oddity: c_BarCodeVoting.md script sample loops from Index 0 to Alternatives.Count, which reads one past the last zero-based index; treat as illustrative.
- Oddity: t_AddaManualZone.md says "Manual anchors are recommended" for documents with few zones; context suggests manual zones.
- Oddity: c_AdvancedZoneLocatorsandRegistration.md introduces the local registration table as "global registration" settings.
- Oddity: t_ConfigIHLSettings.md says Amount locator default is Selected, then that no locator subfield is selected by default.
- Oddity: t_ConfigureEvaulationSettings.md says eight keyword directions but lists seven (S missing).
- Oddity: subfield name spellings `CASH_RESTRITION_NO_ORDER` and `RESTRICTION_PAYEE_ONLY` (Chile) and "IMAGE_USABILTY" in c_TestResultsforChecks.md may be typos; verify on a real project before scripting against them.
- Oddity: c_LineItemMatchingLocator.md sentence "These results are also for Extraction Online Learning" is garbled; meaning unclear.
- Not stated in the docs (these pages): how the AI Table Locator, Auto Extract Locator and Key-Value Pairs engine are licensed or billed beyond the Auto Extract note on volume licences; Stream mode, Document type hint and Transport mode availability per I-U country (matrix ticks lost; they are absent from the A-F table, so not available for Argentina to France); Line Item Matching Locator configuration settings (outside this lane).
- No text addressed to an AI was found in these pages.

## Transformation Designer help part 7/7

Source set: 2026.4/TransformationDesigner help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TransformationDesigner/)

- LOST IMAGE: 2026.4/TransformationDesigner/ProjectBuilder/450_Extraction/VendorLocator/c_VendorLocatorFields.md refers to "the preceding graphic" showing the vendor detection workflow steps; the graphic is not in the text.
- Line Item Matching Locator configure page, step 1 says "Open the Table Locator Properties" (copy error from the Table Locator page).
- Order Group Locator configure page (t_ConfigOGL) says "Amount Group Locator" throughout its prerequisites and steps; settings are Order Group ones.
- Trainable Group Locator configure page step 1 says "Open the Invoice Header Locator Properties"; no such locator elsewhere in these pages.
- Standard Evaluator overview calls it "Advanced Evaluator" once and says Simple field gives "table" (should evidently be Table field); config page confirms Table field.
- Sentiment Locator ranges as printed overlap and leave gaps: Neutral 0.025 to 0.11, Negative 0.026 to -1.00, Positive from 0.12; values between 0.11 and 0.12, and the 0.025/0.026 boundary, are unclear.
- Automatic registration in manual table mode is described as "the default mode", but the Master Item tab lists **Automatic** registration as Default: Cleared.
- Algorithm naming differs: "Line-based" (automatic extraction page) vs "Lines-based" (expert mode page); expert mode order is Amount, Position, Header, Lines, Layout while the concept page lists Position first.
- Predefined Document Type Locator licensing page says one document type needs an additional license but does not name it.
- Amount Group Locator **Countries** row has an empty description cell (only a button reference).
- Training Type default for the group locators and Reference Date default for date validation are not stated.
- Named Entity, Sentiment, Summary and Themes Locators are all marked deprecated and to be removed in a future version; no replacement is named on these pages.
- Line Item Matching `Match` method and script validation signatures are deferred to the Scripting Help; not in these pages.
- Knowledge Base tab configuration for Table Locator and group locators is referenced but not on these pages (other lane).
- Text Content Locator: page says documents collected at runtime are not included in online learning, yet the setting is named **Collect online documents for training**; wording is confusing.
- No text addressing an AI was found in these pages.

## Transformation Designer scripting

Source set: 2026.4/ScriptDocumentation help (https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ScriptDocumentation/)

- LOST IMAGE: c_ScriptEditorUserInterface.md (numbered editor screenshot; legend survives), c_XDocumentObjectModel.md and c_XDocFieldObjectModel.md (object model diagrams are images only; no member list in text), c_ScriptLogic.md, c_ProjectScript.md, c_ClassScript.md (script sheet screenshots), c_ServerScriptEvents.md (task figure), c_StandardDocumentSeparation.md, c_TrainableDocumentSeparation.md, c_ProcessProjectFields.md, c_Classification.md, c_Extraction.md, c_ExtractionEventsinClassHierarchy.md, c_ScriptLocator.md, c_OCRReread.md, c_Formatting.md (event-sequence figures), shared_t_GetProductVersion.md (Thin Client "select About  or press CTRL, I" has a dropped icon).
- Full object API (CscXDocument, CscProject, CscXDocField members) is in the separate Scripting Object References Help, which is not in this lane. Signatures not stated anywhere in these pages: the BeforeClassifyText/AfterClassifyText pair, BeforeClassifyImage, AfterProcessXDoc, field-level BeforeExtract/AfterExtract, and the validation-form events other than ButtonClicked and DocumentValidated. Other event signatures are only known from samples (see the sample-signature topic).
- c_StandardDocumentSeparation.md and c_TrainableDocumentSeparation.md say separation is disabled "by setting the pXDoc to TRUE"; the Boolean parameter is `bSkip`. The standard page also calls `Document_AfterSeparatePages` "the final event of the trainable document separation" (copy-paste), and refers to `Document_XDocRotated` and "AfterSeparatedPages" while the declared names are `Document_XDocPageRotated` and `Document_AfterSeparatePages`.
- `Document_SeparateCurrentPage` declares `bSplitPage` ByVal yet the text says to set it to force a split.
- c_Formatting.md: prose for part 2 (Double) describes `DateVal`/`DateFormatted` and part 3 (Date) describes `DoubleVal`/`DoubleFormatted`; the signatures are the reliable source. Formatter event names differ across samples (`MyFormatter_FormatField`, `Formatting_FormatDoubleField`, `EmptyAmounts_FormatDoubleField`); the pattern appears to be `<FormatterName>_<Event>` but this is not stated.
- c_ScriptLocator.md says the script locator uses "the Sax Basic script engine"; everywhere else is WinWrap Basic. Its date sample assigns `pNewAlternative = pLocator.Alternatives.Create` without `Set` and duplicates a line.
- c_ProcessDocuments.md OCR sample comment says "after 3" but loops from index 3 (zero-based pages), so pages 1-3 keep OCR; consistent with the prose.
- Reclassify limits differ by page: Thin Client DocumentLoaded limited to 10 sequential executions (c_ReclassifyDocumentsviaScript.md); once per classification step and up to 100 per extraction step (c_ReclassifyifClassificationResultHasaSpecificValue.md); once per class executing extraction (c_ReclassifyDocumentsviaScript.md). The supported-event list on c_ReclassifyDocumentsviaScript.md omits `Document_AfterClassifyXDoc`, which the samples use.
- Line Item Matching library name varies: "Tungsten Cascade Line Item Locator Type Library", "Tungsten Cascade Line Item Matching Locator", "Cascade Line Item Matching Locator". c_MatchFunction.md sample tests `Len(sPONumbers)` on an array and declares `bOverwriteAll` without a type.
- c_FinalizeFunction.md text says call Finalize in Document_Validated; its sample uses `ValidationForm_DocumentValidated`, which is not in the validation Reclassify event list.
- c_AdvancedDespeckleImageCleanup.md sample passes MaxMass 0 to AddBlobRule2 (with prose saying minimum mass 250) and reads `bi.Prop`, while c_CscBlobInfo.md names the property `Proportion`. Despeckle page says reference "CscForms library", sample says "Tungsten Cascade Forms Processing".
- c_DatabaseLookupinSpecificColumns.md says FieldIDs are "only properly supported in Tungsten TotalAgility 5.5 and higher" (version number looks inherited from an older product). Its ignore-characters snippet replaces removed characters with a blank rather than removing them.
- c_FilterwithanAssociativeSearchDatabase.md sample contains an unreachable `lbl_Error` block with no `On Error GoTo lbl_Error`.
- c_SkipLayoutClassificationAfterSecondPage.md text says insert "Document_AfterClassifiy"; the code uses `Document_AfterClassifyImage`. Title says "for second page" but the code exits at PageNr >= 2 (page numbering base not stated).
- c_ConsiderationsfortheUsagewithKofaxTransformationModules.md advises "implement variables" instead of globals without explaining the difference; maximum number of sheets is not stated (editor page says up to ten sheets shown).
- c_ClassificationbyGraphicalLines.md comment mentions class "Zeichnungen" while the code uses "Charts"; blackness sample comment says "Foto" vs class "Pictures". c_InvoketheAssembly.md does not declare `m_ProjectFolder`.
- c_UseaScriptVariabletoSetFieldConfidence.md sets a class field `LocatorThreshold` on the project definition at runtime; whether that persists across documents is not stated.
- No page addressed an AI or contained instructions to the reader.
