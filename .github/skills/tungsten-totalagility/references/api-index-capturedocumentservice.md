# API index: CaptureDocumentService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (158 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_capture_document_service.html

| Returns | Method | Parameters |
|---|---|---|
| `bool` | `AddPageMaskForField` | string sessionId, string documentId, int pageIndex, string fieldName, int color |
| `bool` | `AddPageMaskForRegion` | string sessionId, string documentId, int pageIndex, int left, int top, int right, int bottom, int color |
| `void` | `AddPdfBookmarks` | string sessionId, string documentId, PdfBookmarkCollection bookmarks, short target, PdfBookmarksOptions options |
| `string` | `CopyDocument` | string sessionId, string sourceDocumentId, string targetDocumentId, StringCollection fieldNames, short copyDocumentOptions |
| `void` | `CopyDocumentFieldValues` | string sessionId, string sourceDocumentId, string targetDocumentId |
| `string` | `CopyDocumentWithPages` | string sessionId, string documentId, int insertIndex |
| `DocumentIdentity` | `CreateDocument3` | string sessionId, ReportingData reportingData, string parentId, RuntimeFieldCollection runtimeFolderFields, string folderTypeId, DocumentDataInput2 documentDataInput, int insertIndex |
| `DocumentIdentityCollection` | `CreateDocuments2` | string sessionId, ReportingData reportingData, string parentId, RuntimeFieldCollection runtimeFolderFields, string folderTypeId, DocumentDataInput2Collection documentData |
| `DocumentIdentity` | `CreateDocumentWithPages` | string sessionId, ReportingData reportingData, string parentId, RuntimeFieldCollection runtimeFields, string documentTypeId, string folderTypeId, PageDataCollection pages |
| `string` | `CreateExportZip` | string sessionId, string folderId, string documentId, string fileLocation, string fileName |
| `string` | `CreateFolder` | string sessionId, ReportingData reportingData, string parentId, RuntimeFieldCollection runtimeFields, int insertIndex, CategoryIdentity folderTypeCategory, FolderTypeIdentity folderTypeIdentity |
| `string` | `CreateOnlineLearningFolder` | string sessionId, int maxSamples |
| `void` | `CreatePage` | string sessionId, ReportingData reportingData, string documentId, RuntimeFieldCollection runtimeFields, string filePath, int insertIndex |
| `void` | `CreatePageFromSnippetRectangle` | string sessionId, ReportingData reportingData, string documentId, RuntimeFieldCollection runtimeFields, string pageSnippetRectangleJson, int insertIndex |
| `void` | `CreatePageUsingStream` | string sessionId, ReportingData reportingData, string documentId, RuntimeFieldCollection runtimeFields, byte[] data, int insertIndex, string mimeType |
| `void` | `DeleteBinaryChunks` | string sessionId, ReportingData reportingData, string chunkGroupId |
| `DeletionResult` | `DeleteDocument` | string sessionId, string documentId, ReportingData reportingData, bool failOnError |
| `DeletionResult` | `DeleteDocument2` | string sessionId, string documentId, ReportingData reportingData, bool failOnError, bool allowDeleteOnlineLearningDocument |
| `DeletionResult` | `DeleteDocuments` | string sessionId, StringCollection documentIds, ReportingData reportingData, bool ignoreError |
| `DeletionResult` | `DeleteDocuments2` | string sessionId, StringCollection documentIds, ReportingData reportingData, bool ignoreError, bool allowDeleteOnlineLearningDocument |
| `void` | `DeleteExtension` | string sessionId, ReportingData reportingData, string documentId, string name |
| `DeletionResult` | `DeleteFolder` | string sessionId, string folderId, ReportingData reportingData, bool failOnError |
| `DeletionResult` | `DeleteFolder2` | string sessionId, string folderId, ReportingData reportingData, bool failOnError, bool allowDeleteOnlineLearningFolder |
| `void` | `DeleteFolderExtension` | string sessionId, ReportingData reportingData, string folderId, string name |
| `void` | `DeletePageExtension` | string sessionId, ReportingData reportingData, string documentId, string pageId, string extensionName |
| `void` | `DeletePageRendition` | string sessionId, string documentId, string pageId, short renditionNumber |
| `void` | `DeletePages` | string sessionId, ReportingData reportingData, string documentId, PageIndexCollection pageIndexes |
| `void` | `DeleteSourceFile` | string sessionId, ReportingData reportingData, string documentId |
| `void` | `DeleteTableFieldRow` | string sessionId, ReportingData reportingData, string documentId, string tableFieldId, RowIndexCollection rowIndexes |
| `void` | `ForceUnlockItem` | string sessionId, ReportingData reportingData, LockedItemIdentity identity |
| `FormattingResult` | `FormatField2` | string sessionId, string value, FormatterIdentity formatterIdentity, BusinessRuleInputCollection ruleInputs |
| `WordCollection` | `GetAllMaskedWords` | string sessionId, string documentId, int pageIndex |
| `PageMaskCollection` | `GetAllPageMasks` | string sessionId, string documentId, int pageIndex |
| `AnnotationDataCollection` | `GetAnnotations` | string sessionId, string documentId |
| `AnnotationDataCollection` | `GetAnnotations2` | string sessionId, string documentId |
| `int` | `GetBinaryChunksCount` | string sessionId, ReportingData reportingData, string chunkGroupId |
| `BinaryData` | `GetBinaryExtension` | string sessionId, ReportingData reportingData, string documentId, string name |
| `Document` | `GetDocument` | string sessionId, ReportingData reportingData, string documentId |
| `Document2` | `GetDocument2` | string sessionId, ReportingData reportingData, string documentId |
| `string` | `GetDocumentAsFile` | string sessionId, string documentId, string fileLocation, string fileName |
| `string` | `GetDocumentAsFile2` | string sessionId, string documentId, DocumentAsFileOptions options |
| `FieldAlternative2Collection` | `GetDocumentFieldAlternatives2` | string sessionId, string documentId, FieldIdentity fieldIdentity, int numberOfRowsToReturn |
| `FieldPropertiesCollection` | `GetDocumentFieldPropertyValues` | string sessionId, ReportingData reportingData, string documentId, FieldPropertiesIdentityCollection fieldProperties |
| `FieldAlternatives2Collection` | `GetDocumentFieldsAlternatives2` | string sessionId, string documentId, FieldIdentityCollection fields, int numberOfRowsToReturn |
| `RuntimeField2Collection` | `GetDocumentFieldsProperties` | string sessionId, string documentId, RuntimeFieldIdentityCollection fields |
| `Agility.Sdk.Model.Capture.DocumentFieldValue` | `GetDocumentFieldValue` | string sessionId, ReportingData reportingData, string documentId, RuntimeFieldIdentity fieldIdentity |
| `Agility.Sdk.Model.Capture.DocumentFieldValueCollection` | `GetDocumentFieldValues` | string sessionId, ReportingData reportingData, string documentId, RuntimeFieldIdentityCollection fieldIdentities |
| `Stream` | `GetDocumentFile` | string sessionId, ReportingData reportingData, string documentId, string fileType |
| `Stream` | `GetDocumentFile2` | string sessionId, ReportingData reportingData, string documentId, DocumentFileOptions documentFileOptions |
| `Stream` | `GetDocumentRenditionsFile` | string sessionId, string documentId, string renditionName, string fileType |
| `DocumentSortResult` | `GetDocumentsInOrder` | string sessionId, string folderId, string field1NameForSort, string field2NameForSort, string field3NameForSort, bool ascending |
| `System.Data.DataSet` | `GetDocumentTableFieldValue` | string sessionId, ReportingData reportingData, string documentId, TableFieldIdentity tableFieldIdentity |
| `DocumentTypeIdentityCollection` | `GetDocumentTypeIdentities` | string sessionId, ClassificationGroupIdentityCollection classificationGroups |
| `byte[]` | `GetDocumentTypeImage` | string sessionId, DocumentTypeIdentity documentTypeIdentity |
| `Folder` | `GetFolder` | string sessionId, ReportingData reportingData, string folderId |
| `Folder2` | `GetFolder2` | string sessionId, ReportingData reportingData, string folderId |
| `BinaryData` | `GetFolderBinaryExtension` | string sessionId, ReportingData reportingData, string folderId, string name |
| `Agility.Sdk.Model.Capture.FolderFieldValue` | `GetFolderFieldValue` | string sessionId, ReportingData reportingData, string folderId, RuntimeFieldIdentity fieldIdentity |
| `Agility.Sdk.Model.Capture.FolderFieldValueCollection` | `GetFolderFieldValues` | string sessionId, ReportingData reportingData, string folderId, RuntimeFieldIdentityCollection fieldIdentities |
| `string` | `GetFolderTextExtension` | string sessionId, ReportingData reportingData, string folderId, string name |
| `DocumentImage` | `GetImage` | string sessionId, ReportingData reportingData, string imageId, int desiredWidth, int desiredHeight, string desiredFormat |
| `LockedItemCollection` | `GetJobVariableLockStatus` | string sessionId, ReportingData reportingData, JobIdentity jobIdentity |
| `LockedItemCollection` | `GetJobVariableLockStatusWithHierarchy` | string sessionId, ReportingData reportingData, JobIdentity jobIdentity |
| `BinaryData` | `GetPageBinaryExtension` | string sessionId, ReportingData reportingData, string documentId, string pageId, string name |
| `Stream` | `GetPageImage` | string sessionId, string docId, string pageId, int desiredWidth, int desiredHeight, string desiredFormat |
| `Stream` | `GetPageImageByIndex` | string sessionId, string docId, int pageIndex, int desiredWidth, int desiredHeight, string desiredFormat |
| `string` | `GetPageImageByIndexAsBase64` | string sessionId, string docId, int pageIndex, int desiredWidth, int desiredHeight, string desiredFormat |
| `PagePropertiesCollection` | `GetPagePropertyValues` | string sessionId, string documentId, PagePropertiesIdentityCollection pagePropertyIdentityValues |
| `byte[]` | `GetPageRendition` | string sessionId, string documentId, string pageId, short renditionNumber |
| `ImageSummary` | `GetPageRenditionImageSummary` | string sessionId, string documentId, string pageId, short renditionNumber |
| `PageSummary` | `GetPageSummary` | string sessionId, string documentId, string pageId |
| `string` | `GetPageTextExtension` | string sessionId, ReportingData reportingData, string documentId, string pageId, string name |
| `StringCollection` | `GetPageTextExtensions` | string sessionId, ReportingData reportingData, string documentId, string pageId, string[] names |
| `RejectedPages` | `GetRejectedPages` | string sessionId, string documentId |
| `DocumentSourceFile` | `GetSourceFile` | string sessionId, ReportingData reportingData, string documentId |
| `string` | `GetTextExtension` | string sessionId, ReportingData reportingData, string documentId, string name |
| `StringCollection` | `GetTextExtensions` | string sessionId, ReportingData reportingData, string documentId, string[] names |
| `ValidationExecutionContext` | `GetValidationExecutionContext` | string sessionId |
| `WordCollection` | `GetWordsInRectangle` | string sessionId, WordCollection words, int top, int left, int height, int width |
| `void` | `InsertTableFieldRow` | string sessionId, ReportingData reportingData, string documentId, string tableFieldId, int rowIndex |
| `void` | `InsertTableFieldRows` | string sessionId, ReportingData reportingData, string documentId, string tableFieldId, int insertIndex, int rowsNumber |
| `void` | `InterpolateTableField` | string sessionId, ReportingData reportingData, string documentId, string tableFieldId, int selectedIndex |
| `bool` | `IsPageRenditionDefined` | string sessionId, string documentId, string pageId, short renditionNumber |
| `void` | `MarkDocumentAsFinished` | string sessionId, ReportingData reportingData, string documentId |
| `void` | `MarkFolderDocumentsAsFinished` | string sessionId, ReportingData reportingData, string folderId |
| `string` | `MergeBinaryChunks` | string sessionId, ReportingData reportingData, string chunkGroupId, string mimeType |
| `void` | `MergeDocuments` | string sessionId, StringCollection documentIds |
| `void` | `MoveDocument` | string sessionId, ReportingData reportingData, string documentId, string folderId, int insertIndex |
| `void` | `MoveFolder` | string sessionId, ReportingData reportingData, string folderId, string toFolderId, int insertIndex |
| `void` | `MovePages` | string sessionId, ReportingData reportingData, string documentId, string toDocumentId, PageIndexCollection pageIndexes, int insertIndex |
| `void` | `RejectDocument` | string sessionId, string documentId, string reason |
| `void` | `RejectDocuments` | string sessionId, StringCollection documentIds, ReportingData reportingData, string reason |
| `void` | `RejectPages` | string sessionId, string documentId, PageIndexCollection pageIndexes, string reason |
| `bool` | `RemoveAllPageMasks` | string sessionId, string documentId, int pageIndex |
| `int` | `RemovePageMasks` | string sessionId, string documentId, int pageIndex, int left, int top, int right, int bottom |
| `void` | `RotatePages` | string sessionId, ReportingData reportingData, string documentId, PageIndexCollection pageIndexes, short rotationAngle, bool preserveTextData |
| `void` | `RotatePagesRendition` | string sessionId, ReportingData reportingData, string documentId, PageIndexCollection pageIndexes, short rotationAngle, short renditionNumber |
| `FieldValidationResult2Collection` | `RunDocumentFieldsValidation` | string sessionId, string documentId, RuntimeFieldIdentityCollection runtimeFields |
| `FieldValidationResult2Collection` | `RunFolderFieldsValidation` | string sessionId, string folderId, RuntimeFieldIdentityCollection runtimeFields |
| `void` | `SaveBinaryExtension` | string sessionId, ReportingData reportingData, string documentId, string name, string mimeType, byte[] data |
| `void` | `SaveFolderBinaryExtension` | string sessionId, ReportingData reportingData, string folderId, string name, string mimeType, byte[] data |
| `void` | `SaveFolderTextExtension` | string sessionId, ReportingData reportingData, string folderId, string name, string text |
| `void` | `SavePageBinaryExtension` | string sessionId, ReportingData reportingData, string documentId, string pageId, string name, string mimeType, byte[] data |
| `PageImageData` | `SavePageImage` | string sessionId, string batchId, byte[] data, string mimeType |
| `PageImageData` | `SavePageImage2` | string sessionId, string batchId, byte[] data, string mimeType, bool initializeBatch |
| `void` | `SavePageRendition` | string sessionId, string documentId, string pageId, short renditionNumber, string mimeType, byte[] imageStream |
| `void` | `SavePageTextExtension` | string sessionId, ReportingData reportingData, string documentId, string pageId, string name, string text |
| `void` | `SaveTextExtension` | string sessionId, ReportingData reportingData, string documentId, string name, string text |
| `DocumentCollection` | `SearchDocuments` | string sessionId, ReportingData reportingData, DocumentSearchCriteria documentSearchCriteria |
| `FolderCollection` | `SearchFolders` | string sessionId, ReportingData reportingData, FolderSearchCriteria folderSearchCriteria |
| `SearchResult` | `SearchFuzzyDatabase` | string sessionId, FuzzyDatabaseIdentity databaseIdentity, SearchQuery query, DocumentTypeIdentity documentTypeIdentity |
| `void` | `SetDocumentFieldsStatus` | string sessionId, ReportingData reportingData, string documentId, FieldStatusCollection fieldsStatus |
| `void` | `SetDocumentFieldStatus` | string sessionId, ReportingData reportingData, string documentId, RuntimeFieldIdentity fieldIdentity, short documentFieldStatus, string message, object fieldValue |
| `void` | `SetDocumentStatus` | string sessionId, ReportingData reportingData, string documentId, short documentStatus, string message |
| `void` | `SetFolderFieldsStatus` | string sessionId, ReportingData reportingData, string folderId, FieldStatusCollection fieldsStatus |
| `void` | `SetFolderFieldStatus` | string sessionId, ReportingData reportingData, string folderId, RuntimeFieldIdentity fieldIdentity, short folderFieldStatus, string message, object fieldValue |
| `void` | `SetFolderStatus` | string sessionId, ReportingData reportingData, string folderId, short folderStatus, string message |
| `void` | `SetPageSourceImageFromRendition` | string sessionId, string documentId, string pageId, short renditionNumber |
| `string` | `SplitDocument` | string sessionId, ReportingData reportingData, string documentId, int pageIndex |
| `DocumentIdentityCollection` | `SplitDocumentAndClassify` | string sessionId, ReportingData reportingData, string documentId, SplitDocumentInfoCollection splitDocumentInfoCollection |
| `string` | `SplitFolder` | string sessionId, ReportingData reportingData, string folderId, int index |
| `string` | `SplitFolder2` | string sessionId, ReportingData reportingData, string folderId, int index |
| `void` | `StoreBinaryChunk` | string sessionId, ReportingData reportingData, string chunkGroupId, int chunkIndex, byte[] data, int offset, int length |
| `FormattingResult` | `TestFieldFormatter2` | string sessionId, string value, FieldFormatter fieldFormatter, BusinessRuleInputCollection ruleInputs |
| `Agility.Sdk.Model.Capture.Validation.ValidationResult` | `TestFieldValidator2` | string sessionId, string value, ValidatorIdentity validatorIdentity |
| `void` | `UnrejectDocuments` | string sessionId, StringCollection documentIds, ReportingData reportingData |
| `void` | `UnrejectPages` | string sessionId, string documentId, PageIndexCollection pageIndexes |
| `void` | `UpdateDocumentFieldPosition` | string sessionId, ReportingData reportingData, string pageSnippetRectangleJson, string selectedFieldName |
| `void` | `UpdateDocumentFieldPropertyValues` | string sessionId, ReportingData reportingData, string documentId, FieldPropertiesCollection fieldProperties |
| `void` | `UpdateDocumentFieldValue` | string sessionId, ReportingData reportingData, string documentId, RuntimeField runtimeField |
| `void` | `UpdateDocumentFieldValues` | string sessionId, ReportingData reportingData, string documentId, RuntimeFieldCollection runtimeFields |
| `void` | `UpdateDocumentsProcessingCompleted` | string sessionId, StringCollection documentIds |
| `void` | `UpdateDocumentType` | string sessionId, string documentId, DocumentTypeIdentity documentTypeIdentity |
| `void` | `UpdateDocumentType2` | string sessionId, ReportingData reportingData, string documentId, DocumentTypeIdentity documentTypeIdentity |
| `void` | `UpdateDocumentType3` | string sessionId, ReportingData reportingData, string documentId, DocumentTypeIdentity documentTypeIdentity, ClassificationGroupIdentity classificationGroupIdentity |
| `void` | `UpdateDocumentTypeWithConfidence2` | string sessionId, string documentId, DocumentTypeIdentity documentTypeIdentity, double confidenceLevel, bool classificationConfident |
| `void` | `UpdateDocumentTypeWithConfidence3` | string sessionId, ReportingData reportingData, string documentId, DocumentTypeIdentity documentTypeIdentity, double confidenceLevel, bool classificationConfident |
| `void` | `UpdateDocumentTypeWithConfidence4` | string sessionId, ReportingData reportingData, string documentId, DocumentTypeIdentity documentTypeIdentity, ClassificationGroupIdentity classificationGroupIdentity, double confidenceLevel, bool classificationConfident |
| `void` | `UpdateDocumentVariant` | string sessionId, string documentId, string variantName |
| `void` | `UpdateFolderFieldValue` | string sessionId, ReportingData reportingData, string folderId, RuntimeField runtimeField |
| `void` | `UpdateFolderFieldValues` | string sessionId, ReportingData reportingData, string folderId, RuntimeFieldCollection runtimeFields |
| `void` | `UpdateGeneratedPdf` | string sessionId, ReportingData reportingData, string documentId, byte[] data, string binaryDataId |
| `void` | `UpdatePages` | string sessionId, ReportingData reportingData, string docId, PageData2Collection pageData2Collection |
| `void` | `UpdateSourceFile` | string sessionId, ReportingData reportingData, string documentId, DocumentSourceFile sourceFile |
| `void` | `UpdateSourceFileUsingFileId` | string sessionId, ReportingData reportingData, string documentId, string sourceFileId |
| `void` | `UpdateWords` | string sessionId, ReportingData reportingData, string documentId, string pageId, WordUpdateCollection wordUpdates |
| `FieldValidationResult2Collection` | `ValidateAllDocumentFields` | string sessionId, DocumentTypeIdentity documentTypeIdentity, RuntimeField2Collection documentFields, DocumentSystemProperties documentSystemProperties |
| `bool` | `ValidateDocument` | string sessionId, string documentId |
| `ValidationResult` | `ValidateDocumentField` | string sessionId, string documentTypeId, RuntimeFieldValue field |
| `ValidationResultCollection` | `ValidateDocumentFields` | string sessionId, string documentTypeId, RuntimeFieldValueCollection fields |
| `ReviewValidationResult` | `ValidateDocumentForReview` | string sessionId, string documentId |
| `ReviewValidationResult` | `ValidateDocumentForReviewWithType` | string sessionId, string documentId, DocumentTypeIdentity documentTypeIdentity |
| `bool` | `ValidateFolder` | string sessionId, string folderId |
| `ValidationResult` | `ValidateFolderField` | string sessionId, string folderTypeId, RuntimeFieldValue field |
| `ValidationResultCollection` | `ValidateFolderFields` | string sessionId, string folderTypeId, RuntimeFieldValueCollection fields |
| `ReviewValidationResult` | `ValidateFolderForReview` | string sessionId, string folderId |
| `ReviewValidationResult` | `ValidateFolderForReviewWithType` | string sessionId, string folderId, FolderTypeIdentity folderTypeIdentity |
| `bool` | `ValidateHierarchy` | string sessionId, string folderId |
