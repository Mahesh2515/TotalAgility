# API model classes: capture_design

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `BasicDocumentGroup` [capture_design]: BasicDocumentTypes (BasicDocumentTypeCollection); Description (string); Id (string); Name (string)
- `BasicDocumentType` [capture_design]: AvailableForManualClassification (bool); BasicFieldGroups (BasicFieldGroupCollection); Description (string); Id (string); Name (string)
- `BasicDocumentTypeCollection` [capture_design]: no properties listed
- `BasicField` [capture_design]: AllowEmptyField (bool); DefaultValue (object); Description (string); DisplayName (string); FieldType (short); Id (string); Name (string); TableColumns (BasicFieldCollection)
- `BasicFieldCollection` [capture_design]: no properties listed
- `BasicFieldGroup` [capture_design]: BasicFields (BasicFieldCollection); Id (string); Name (string)
- `BasicFieldGroupCollection` [capture_design]: no properties listed
- `ClassificationDescription` [capture_design]: Description (string); DocumentTypeIdentity (Agility.Sdk.Model.Capture.DocumentTypeIdentity)
- `ClassificationDescriptionCollection` [capture_design]: no properties listed
- `ClassificationGroupClassificationDescriptions` [capture_design]: ClassificationDescriptions (ClassificationDescriptionCollection); ClassificationGroupIdentity (Agility.Sdk.Model.Capture.ClassificationGroupIdentity)
- `DocumentGroupExtractionDescriptions` [capture_design]: DocumentGroupIdentity (Agility.Sdk.Model.Capture.DocumentGroupIdentity); DocumentTypes (DocumentTypeExtractionDescriptionsCollection)
- `DocumentTypeExtractionDescriptions` [capture_design]: DocumentTypeIdentity (Agility.Sdk.Model.Capture.DocumentTypeIdentity); Locators (LocatorExtractionDescriptionsCollection)
- `DocumentTypeExtractionDescriptionsCollection` [capture_design]: no properties listed
- `ExtractionDescription` [capture_design]: Description (string); SubFieldName (string)
- `ExtractionDescriptionCollection` [capture_design]: no properties listed
- `LocatorExtractionDescriptions` [capture_design]: ExtractionDescriptions (ExtractionDescriptionCollection); LocatorName (string)
- `LocatorExtractionDescriptionsCollection` [capture_design]: no properties listed
