# API model classes: integration

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `IntegrationAddInIdentity` [integration]: Id (string); Name (string)
- `IntegrationSiteDetails` [integration]: Id (string); Name (string)
- `IntegrationSiteIdentity` [integration]: AddInId (IntegrationAddInIdentity); Category (CategoryIdentity); Id (string); Location (string)
- `IntegrationSiteIdentity2` [integration]: AddInId (IntegrationAddInIdentity); Category (CategoryIdentity); Id (string); IntegrationType (short); Location (string); Name (string)
- `DocumentRecipient` [integration]: DisplayName (PropertyValueSource); EmailAddress (PropertyValueSource); Id (string); Name (string); Optional (bool); RoleType (short)
- `DocumentRecipientCollection` [integration]: no properties listed
- `GeneratedDocumentTemplateSettings` [integration]: DocumentTemplateName (string); EmailBody (DynamicInlineText); EmailSubject (DynamicInlineText); InputDocument (VariableIdentity); Recipients (DocumentRecipientCollection); SigningMethods (SigningMethodCollection); SigningOrder (short)
- `SignDocTemplateIdentity` [integration]: Id (string); Name (string)
- `SignDocTemplateIdentityCollection` [integration]: no properties listed
- `SignDocTemplateSettings` [integration]: Documents (SigningDocumentCollection); EmailBody (DynamicInlineText); EmailSubject (DynamicInlineText); Recipients (DocumentRecipientCollection); Template (SignDocTemplateIdentity)
- `SigningDocument` [integration]: CheckboxFields (SigningDocumentFieldCollection); Id (string); InputDocument (VariableIdentity); Name (string); TextFields (SigningDocumentFieldCollection)
- `SigningDocumentCollection` [integration]: no properties listed
- `SigningDocumentField` [integration]: Id (string); Name (string); SignerId (string); Value (PropertyValueSource)
- `SigningDocumentFieldCollection` [integration]: no properties listed
- `SigningMethodCollection` [integration]: no properties listed
- `SigningMethodFilter` [integration]: SigningMethodType (short)
