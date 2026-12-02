# API model classes: doc_a_i

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `DocAIDocument` [doc_a_i]: Base64Data (string); Id (string); Name (string)
- `DocAIDocumentCollection` [doc_a_i]: no properties listed
- `DocAIDocumentType` [doc_a_i]: Description (string); ExcludeForGenerativeAIClassification (bool); Fields (DocAIFieldCollection); IsDefault (bool); Name (string); TrainingDocuments (DocAIDocumentCollection)
- `DocAIDocumentTypeCollection` [doc_a_i]: no properties listed
- `DocAIField` [doc_a_i]: Description (string); Name (string)
- `DocAIFieldCollection` [doc_a_i]: no properties listed
- `DocAISolution` [doc_a_i]: Description (string); DocAIFolderHandle (string); DocumentTypes (DocAIDocumentTypeCollection); GenerativeAIClassificationMode (int); Language (string); Name (string); RecognitionProvider (string); WorkflowConfig (DocAIWorkflowConfig)
- `DocAIWorkflowConfig` [doc_a_i]: DeleteDocumentsAfterDays (int); EnableDelete (bool); EnableDocumentConversion (bool); EnableExtraction (bool); EnablePDFGeneration (bool); EnableRescan (bool); EnableReview (bool); EnableValidation (bool); EnableVerification (bool); RescanAssignedResources (Agility.Sdk.Model.Resources.ResourceIdentityCollection); ReviewAssignedResources (Agility.Sdk.Model.Resources.ResourceIdentityCollection); ValidationAssignedResources (Agility.Sdk.Model.Resources.ResourceIdentityCollection); VerificationAssignedResources (Agility.Sdk.Model.Resources.ResourceIdentityCollection)
- `UploadParametersWithoutStream` [doc_a_i]: DocAIFolderHandle (string); FileName (string); Language (string); MimeType (string); RecognitionProvider (string); SessionId (string)
- `UploadTrainingDocumentParameters` [doc_a_i]: DocAIFolderHandle (string); FileName (string); FileStream (Stream); Language (string); MimeType (string); RecognitionProvider (string); SessionId (string)
