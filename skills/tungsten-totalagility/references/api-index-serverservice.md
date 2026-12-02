# API index: ServerService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (59 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_server_service.html

| Returns | Method | Parameters |
|---|---|---|
| `void` | `ActivateImportSource` | string sessionId, ImportConnectionIdentity importConnectionIdentity, ImportSourceIdentity importSourceIdentity |
| `string` | `AddAssetData` | string sessionId, string assetName, byte[] assetData |
| `string` | `AddAssetData2` | string sessionId, string assetName, byte[] assetData, short assetType, CategoryIdentity categoryIdentity |
| `JobScheduleIdentity` | `AddJobSchedule` | string sessionId, JobSchedule jobSchedule |
| `ScheduleIdentity` | `AddSchedule` | string sessionId, NewSchedule newSchedule |
| `void` | `AddSessionVariable` | string sessionId, SessionVariable sessionVariable |
| `void` | `DeactivateImportSource` | string sessionId, ImportConnectionIdentity importConnectionIdentity, ImportSourceIdentity importSourceIdentity |
| `void` | `DeleteAssetData` | string sessionId, string assetId |
| `void` | `DeleteJobSchedule` | string sessionId, JobScheduleIdentity jobScheduleIdentity |
| `void` | `DeleteRecentItems` | string sessionId |
| `void` | `DeleteSchedule` | string sessionId, ScheduleIdentity scheduleIdentity |
| `void` | `DeleteSessionVariable` | string sessionId, SessionVariableIdentity sessionVariableIdentity |
| `StringCollection` | `EncryptStrings` | string sessionId, StringCollection unencryptedData |
| `void` | `ExecuteAutoStoreNode` | string sessionId, IntegrationSiteIdentity2 integrationSiteIdentity, string documentId, string folderId, short fileType, bool submitRejectedDocuments |
| `byte[]` | `ExportPackage2` | string sessionId, PackageExportOptions2 options |
| `void` | `ForceAllUsersToChangePasswordOnNextLogon` | string sessionId |
| `void` | `GenerateNewSecurityKey` | string sessionId |
| `JsonPayload` | `GenerateSdkJsonPayload` | string sessionId, DotNetMethodIdentity dotNetMethodIdentity |
| `byte[]` | `GetAssetData` | string sessionId, string assetId |
| `byte[]` | `GetAssetDataByNameAndType` | string sessionId, string assetName, short assetType |
| `AuditCategorisations` | `GetAuditCategorisations` | string sessionId |
| `AuditEntry2Collection` | `GetAuditEntries2` | string sessionId, AuditTypeCollection auditTypes, DateTime fromDate, DateTime toDate, short category, short level |
| `AuditEntry2Collection` | `GetAuditEntries3` | string sessionId, AuditEntriesFilter filter |
| `AuditTypeCollection` | `GetAuditEntryTypes` | string sessionId |
| `ProjectIdentityCollection` | `GetCaptureProjectsToPreload` | string sessionId |
| `string` | `GetHelpURL` | string sessionId |
| `string` | `GetKCMDesignerURL` | string sessionId |
| `LatestImportConnections` | `GetLatestImportConnections` | string sessionId |
| `LookupCollection` | `GetLookups2` | LookupIdentityCollection lookupIdentityCollection |
| `MachineServiceCollection` | `GetMachineServices` | string sessionId, MachineServiceFilter machineServiceFilter |
| `MessageConnectorPoolIdentityCollection` | `GetMessageConnectorPoolIdentities` | string sessionId |
| `PageRenditionCollection` | `GetPageRenditions` | string sessionId |
| `ReportingTagCollection` | `GetReportingTags` | string sessionId |
| `RetentionPolicyFailureCollection` | `GetRetentionPolicyFailures` | string sessionId, RetentionPolicyFailureFilterCriteria filter |
| `RetentionPolicyFailureTypeCollection` | `GetRetentionPolicyFailureTypes` | string sessionId |
| `ScanVrsProfileCollection` | `GetScanVrsProfilesConfiguration` | string sessionId, ScanVrsProfileIdentityCollection vrsProfileIdentities |
| `ServerSettingsSummary` | `GetServerSettingsSummary` | string sessionId |
| `VariableSummaryCollection` | `GetServerVariables` | string sessionId, ServerVariablesFilter serverVariablesFilter |
| `SessionVariableCollection` | `GetSessionVariables` | string sessionId, SessionVariableFilter sessionVariableFilter |
| `StationLicenseUsage` | `GetStationLicenseUsage` | string sessionId, LicenseUsageFilter licenseUsageFilter |
| `VolumeLicenseUsage` | `GetVolumeLicenseUsage` | string sessionId, LicenseUsageFilter licenseUsageFilter |
| `ImportPackageResult` | `ImportPackage3` | string sessionId, byte[] packageData, PackageImportOptions3 importOptions, short packageImportType |
| `void` | `RemoveAllAuditLogEntries` | string sessionId |
| `void` | `RemoveAuditLogEntries` | string sessionId, short auditType, DateTime fromDate, DateTime toDate |
| `void` | `RemoveCompletedJobs` | string sessionId, DateTime dateFrom, DateTime dateTo |
| `void` | `SaveCustomSecurityStorageSettings` | string sessionId, CustomSecureStorageProcesses customSecureStorageProcesses |
| `void` | `SavePageRenditions` | string sessionId, PageRenditionCollection pageRenditions |
| `void` | `SaveReportingTags` | string sessionId, ReportingTagCollection reportingTags |
| `void` | `SendEmail2` | string sessionId, EmailInfo2 emailInfo |
| `void` | `TestMessageConnector` | string sessionId, ImportMessageConnector importMessageConnector, short connectionMode |
| `void` | `UpdateFederatedAuthenticationSetting` | string sessionId, bool useFederatedAuthentication |
| `void` | `UpdateJobSchedule` | string sessionId, JobSchedule jobSchedule |
| `void` | `UpdateSchedule` | string sessionId, UpdatedSchedule updatedSchedule |
| `void` | `UpdateServerSettings3` | string sessionId, ServerSettings3 serverSettingInformation |
| `string` | `UpdateServerSettings4` | string sessionId, ServerSettings3 serverSettingInformation, short settingsSection |
| `void` | `UpdateServerVariables` | string sessionId, VariableValue2Collection updatedVariables |
| `void` | `UpdateSessionVariable` | string sessionId, SessionVariable sessionVariable |
| `RuleValidationResult` | `ValidateRule` | string sessionId, Agility.Sdk.Model.Rules.Rule rule |
| `RuleValidationResultCollection` | `ValidateRules` | string sessionId, RuleCollection rules |
