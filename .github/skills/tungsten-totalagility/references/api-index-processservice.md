# API index: ProcessService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (17 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_process_service.html

| Returns | Method | Parameters |
|---|---|---|
| `void` | `AddProcessNote` | string sessionId, ProcessIdentity processIdentity, ProcessNote processNote |
| `ExportedProcessCollection` | `ExportProcesses` | string sessionId, ProcessIdentityCollection processesToExport, ProcessExportOptions exportOptions |
| `IntegrationSiteIdentity2Collection` | `GetAssociatedIntegrations` | string sessionId, ProcessIdentity processIdentity |
| `VariableAssociationCollection` | `GetAssociatedServerVariables` | string sessionId, ProcessIdentity processIdentity |
| `ProcessIdentityCollection` | `GetCaseDefinitionAssociatedProcesses` | string sessionId, ProcessIdentity processIdentity |
| `ProcessIdentityCollection` | `GetProcessesSummary` | string sessionId, ProcessesSummaryFilter processesSummaryFilter |
| `string` | `GetProcessHelpText` | string sessionId, ProcessIdentity processIdentity |
| `ProcessInfo2` | `GetProcessInfo2` | string sessionId, ProcessIdentity processIdentity, short processInfoFilter |
| `ProcessInitialization` | `GetProcessInitialization2` | string sessionId, ProcessIdentity processIdentity, ProcessInitializationOptions initializationOptions |
| `MilestoneSummaryCollection` | `GetProcessMilestones` | string sessionId, ProcessIdentity processIdentity |
| `ProcessNoteCollection` | `GetProcessNotes` | string sessionId, ProcessIdentity processIdentity |
| `StateIdentityCollection` | `GetProcessStatesSummary` | string sessionId, ProcessIdentity processIdentity |
| `XpdlImportErrorCollection` | `ImportXpdl` | string sessionId, string xpdlToImport |
| `PrecompileResults` | `PrecompileSyncProcesses` | string sessionId, ProcessIdentityCollection syncProcesses |
| `void` | `ReleaseProcess` | string sessionId, ProcessIdentity processIdentity |
| `void` | `ResetQualityCounts` | string sessionId |
| `void` | `UpdateProcessNote` | string sessionId, ProcessIdentity processIdentity, ProcessNote processNote |
