# API index: DocumentTypeVariantService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (10 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_document_type_variant_service.html

| Returns | Method | Parameters |
|---|---|---|
| `ActivityVariantIdentity` | `AddActivityVariant` | string sessionId, string documentTypeId, string documentVariantName, string activityVariantName, VariantFieldSummaryCollection variantFields |
| `VariantIdentity` | `AddDocumentTypeVariant` | string sessionId, string documentTypeId, string documentVariantName, string description, DateTime?validFrom, VariantFieldSummaryCollection variantFields |
| `void` | `DeleteActivityVariant` | string sessionId, string documentTypeId, string documentVariantName, string activityVariantName |
| `void` | `DeleteDocumentTypeVariant` | string sessionId, string documentTypeId, string documentVariantName, double version |
| `ActivityVariantInfo` | `GetActivityVariant` | string sessionId, string documentTypeId, string documentVariantName, string activityVariantName |
| `VariantFieldIdentityCollection` | `GetDocumentTypeFields` | string sessionId, string docTypeId |
| `DocumentVariantInfo` | `GetDocumentTypeVariant` | string sessionId, string documentTypeId, string documentVariantName |
| `VariantFieldIdentityCollection` | `GetVisibleDocumentTypeFieldsForVariant` | string sessionId, string docTypeId, string documentVariantName, double variantVersion |
| `void` | `UpdateActivityVariant` | string sessionId, string documentTypeId, string documentVariantName, string activityVariantName, string newActivityVariantName, VariantFieldSummaryCollection variantFields |
| `void` | `UpdateDocumentTypeVariant` | string sessionId, string documentTypeId, string documentVariantName, string newDocumentVariantName, string description, DateTime?validFrom, VariantFieldSummaryCollection variantFields |
