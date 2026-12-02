# API model classes: forms

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `FuzzyDatabaseField` [forms]: Hidden (bool); IsFilterable (bool); Name (string)
- `FuzzyDatabaseFieldCollection` [forms]: no properties listed
- `FuzzyDatabaseFieldMapping` [forms]: DatabaseField (FuzzyDatabaseField); DocumentTypeField (string); Filter (string); ResultsDisplay (FuzzyDatabaseColumnDisplay)
- `FuzzyDatabaseFieldMappingCollection` [forms]: no properties listed
- `FuzzyDatabaseIdentity` [forms]: DisplayName (string); Name (string)
- `FuzzyRecordItem` [forms]: Columns (string[]); Confidence (float)
- `FuzzyRecordItemCollection` [forms]: no properties listed
- `SearchQuery` [forms]: FuzzySearchFilters (FuzzySearchFilterCollection); NumberOfRowsToReturn (int); SearchWords (string[])
- `SearchResult` [forms]: FieldMappingCollection (FuzzyDatabaseFieldMappingCollection); RecordItems (FuzzyRecordItemCollection)
- `FormExportOptions` [forms]: ExportBusinessRules (bool); ExportGlobalVariables (bool); ExportHeader (bool); ExportNavigation (bool); ExportRoleMembers (bool); ExportSecurityRoles (bool); ExportSecurityTokens (bool); ExportWebServices (bool); ProcessExportOptions (ProcessExportOptions); ProtectedItems (ProtectedItemCollection)
- `FormFilter` [forms]: CategoryIdentity (CategoryIdentity); FormStatus (short); SearchText (string); UseStatus (bool)
- `FormFilter2` [forms]: ApplySecurity (bool); CategoryIdentity (CategoryIdentity); FormStatus (short); FormType (FormTypeIdentity); FormTypes (FormTypeIdentityCollection); GetLocalizedFormTitles (bool); IgnoreMaintenanceAccess (bool); Language (string); ReturnFormImage (bool); ReturnFormImageAssetIdentity (bool); SearchText (string); UseFormType (bool); UseStatus (bool)
- `FormIdentity` [forms]: Id (string); Name (string); Version (double)
- `FormIdentityCollection` [forms]: no properties listed
- `FormImportOptions` [forms]: ImportBusinessRules (bool); ImportGlobalVariables (bool); ImportHeader (bool); ImportNavigation (bool); ImportRoleMembers (bool); ImportSecurityRoles (bool); ImportSecurityTokens (bool); ImportWebServices (bool); OverwriteExistingGlobalVariables (bool); ProcessImportOptions (ProcessImportOptions)
- `FormSummary2` [forms]: Category (CategoryIdentity); FormIdentity (FormIdentity); LockedBy (ResourceIdentity)
- `FormSummary3` [forms]: Category (CategoryIdentity); Comments (string); FormIdentity (FormIdentity); FormStatus (short); FormType (short); LastModifiedByName (string); LastModifiedDate (DateTime); LockedBy (ResourceIdentity); Title (string)
- `FormSummary3Collection` [forms]: no properties listed
- `FormSummary4` [forms]: Category (CategoryIdentity); Comments (string); FormIdentity (FormIdentity); FormStatus (short); FormType (short); Image (byte[]); ImageAssetIdentity (AssetIdentity); LastModifiedByName (string); LastModifiedDate (DateTime); LockedBy (ResourceIdentity); SourceControlStatus (short); Title (string)
- `FormSummary4Collection` [forms]: no properties listed
- `FormTemplateIdentity` [forms]: Id (string); Name (string); Version (double)
- `FormTypeIdentity` [forms]: Id (short); Name (string)
- `FormElement` [forms]: Name (string)
- `FormElementCollection` [forms]: no properties listed
- `FormElements` [forms]: DesktopFormElements (FormElementCollection); PhoneFormElements (FormElementCollection); TabletFormElements (FormElementCollection)
- `FormVariant` [forms]: Category (CategoryIdentity); Description (string); FormElements (FormVariantElements); FormIdentity (FormIdentity); LockedBy (ResourceIdentity); VariantIdentity (VariantIdentity)
- `FormVariantElement` [forms]: LabelText (string); Name (string); State (short)
- `FormVariantElementCollection` [forms]: no properties listed
- `FormVariantElements` [forms]: DesktopFormElements (FormVariantElementCollection); PhoneFormElements (FormVariantElementCollection); TabletFormElements (FormVariantElementCollection)
- `RevertFormOptions` [forms]: FormStatus (short)
- `SiteIdentity` [forms]: Id (string); Name (string)
- `ThemeIdentity` [forms]: Id (string); Name (string)
