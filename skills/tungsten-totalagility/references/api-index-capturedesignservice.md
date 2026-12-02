# API index: CaptureDesignService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (8 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_capture_design_service.html

| Returns | Method | Parameters |
|---|---|---|
| `void` | `CancelEditing` | string sessionId, BasicDocumentGroup basicDocumentGroup |
| `BasicDocumentGroup` | `GetBasicDocumentGroupForEditing` | string sessionId, string name |
| `StringCollection` | `GetBasicDocumentGroupNames` | string sessionId |
| `ClassificationGroupClassificationDescriptions` | `GetClassificationDescriptions` | string sessionId, Agility.Sdk.Model.Capture.ClassificationGroupIdentity classificationGroupIdentity |
| `DocumentGroupExtractionDescriptions` | `GetExtractionDescriptions` | string sessionId, Agility.Sdk.Model.Capture.DocumentGroupIdentity documentGroupIdentity |
| `void` | `SaveBasicDocumentGroup` | string sessionId, BasicDocumentGroup basicDocumentGroup |
| `void` | `UpdateClassificationDescriptions` | string sessionId, ClassificationGroupClassificationDescriptions classificationDescriptions, bool release |
| `void` | `UpdateExtractionDescriptions` | string sessionId, DocumentGroupExtractionDescriptions extractionDescriptions, bool release |
