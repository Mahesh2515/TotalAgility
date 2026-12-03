# API index: ManagementService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (22 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_management_service.html

| Returns | Method | Parameters |
|---|---|---|
| `ServiceProfileIdentity` | `AddCoreWorkerServiceProfile` | string sessionId, CoreWorkerServiceProfile profile |
| `ServiceProfileIdentity` | `AddExportServiceProfile` | string sessionId, ExportServiceProfile profile |
| `ServiceProfileIdentity` | `AddTransServerServiceProfile` | string sessionId, TransServerServiceProfile profile |
| `void` | `DeleteServiceProfile` | string sessionId, ServiceProfileIdentity identity |
| `CoreWorkerServiceProfile` | `GetCoreWorkerServiceProfile` | string sessionId, ServiceProfileIdentity identity |
| `ExportServiceProfile` | `GetExportServiceProfile` | string sessionId, ServiceProfileIdentity identity |
| `MachineCoreWorkerServiceProfile` | `GetMachineCoreWorkerServiceProfile` | string sessionId, string machineName |
| `MachineExportServiceProfile` | `GetMachineExportServiceProfile` | string sessionId, string machineName |
| `MachineServiceProfileCollection` | `GetMachineServiceProfiles` | string sessionId, MachineServiceProfileFilter filter |
| `MachineTransServerServiceProfile` | `GetMachineTransServerServiceProfile` | string sessionId, string machineName |
| `int` | `GetServiceProfileRefreshInterval` | string sessionId |
| `ServiceProfileSummaryCollection` | `GetServiceProfiles` | string sessionId, ServiceProfileFilter filter |
| `TransServerServiceProfile` | `GetTransServerServiceProfile` | string sessionId, ServiceProfileIdentity identity |
| `long` | `GetWorkerTaskHistoryRetention` | string sessionId, short workerTaskType |
| `WorkerTaskDetailsCollection` | `GetWorkerTasks` | string sessionId, WorkerTasksFilter filter |
| `WorkerTaskStats` | `GetWorkerTaskStats` | string sessionId, WorkerTaskStatsFilter filter |
| `void` | `SaveMachineServiceProfiles` | string sessionId, MachineServiceProfileCollection profiles |
| `void` | `UpdateCoreWorkerServiceProfile` | string sessionId, CoreWorkerServiceProfile profile |
| `void` | `UpdateExportServiceProfile` | string sessionId, ExportServiceProfile profile |
| `void` | `UpdateServiceProfileRefreshInterval` | string sessionId, int serviceProfileRefreshInSeconds |
| `void` | `UpdateTransServerServiceProfile` | string sessionId, TransServerServiceProfile profile |
| `void` | `UpdateWorkerTaskHistoryRetention` | string sessionId, short workerTaskType, long retentionPeriodInSeconds |
