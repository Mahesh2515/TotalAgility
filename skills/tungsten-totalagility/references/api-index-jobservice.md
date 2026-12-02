# API index: JobService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (105 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_job_service.html

| Returns | Method | Parameters |
|---|---|---|
| `void` | `ActivateJob` | string sessionId, JobIdentity jobIdentity |
| `void` | `ActivateJobs` | string sessionId, JobIdentityCollection jobIdentityCollection |
| `void` | `ActivateJobsWithSuspendReason` | string sessionId, string suspendReason |
| `void` | `AddJobNote` | string sessionId, JobIdentity jobIdentity, NoteInfo noteInfo |
| `void` | `AddRoleMember` | string sessionId, JobIdentity jobIdentity, RoleIdentity roleIdentity, ResourceIdentity resourceIdentity |
| `void` | `AddToNumericVarValue` | string sessionId, VariableIdentity2 variableIdentity, object variableValueToAdd |
| `void` | `ArchiveJobs` | string sessionId |
| `string` | `CreateCustomProcessForJob` | string sessionId, string jobId, string categoryName, string newProcessName |
| `JobIdentity` | `CreateJob` | string sessionId, ProcessIdentity processIdentity, JobInitialization jobInitialization |
| `JobProgressOutput` | `CreateJobAndProgress` | string sessionId, ProcessIdentity processIdentity, JobInitialization jobInitialization |
| `JobIdentity` | `CreateJobAndStartAt` | string sessionId, ProcessIdentity processIdentity, JobInitialization jobInitialization, ProcessActivityIdentity processActivityIdentity |
| `JobIdentity` | `CreateJobInCase` | string sessionId, ProcessIdentity caseProcessIdentity, CaseIdentity caseJobIdentity, JobInitialization jobInitialization |
| `JobProgressOutput` | `CreateJobInCaseAndProgress` | string sessionId, ProcessIdentity processIdentity, CaseIdentity caseIdentity, JobInitialization jobInitialization |
| `JobIdentity` | `CreateJobInCaseWithDocuments` | string sessionId, ProcessIdentity caseProcessIdentity, CaseIdentity caseJobIdentity, JobWithDocumentsInitialization jobWithDocsInitialization |
| `JobWithDocumentsProgressOutput2` | `CreateJobInCaseWithDocumentsAndProgress2` | string sessionId, ProcessIdentity processIdentity, CaseIdentity caseIdentity, JobWithDocumentsInitialization jobWithDocsInitialization, VariableIdentityCollection variablesToReturn |
| `SyncJob` | `CreateJobSync` | string sessionId, ProcessIdentity processIdentity, JobInitialization jobInitialization, VariableIdentityCollection variablesToReturn |
| `SyncJobWithDocument` | `CreateJobSyncWithDocument` | string sessionId, ProcessIdentity processIdentity, JobWithDocumentInitialization jobWithDocInitialization, VariableIdentityCollection variablesToReturn |
| `SyncJobWithDocuments` | `CreateJobSyncWithDocuments` | string sessionId, ProcessIdentity processIdentity, JobWithDocumentsInitialization2 jobWithDocsInitialization, VariableIdentityCollection variablesToReturn |
| `JobIdentity` | `CreateJobUsingProcessType` | string sessionId, short processType, string caseReference, ProcessIdentity processIdentity, JobInitialization2 jobInitialization |
| `JobIdentity` | `CreateJobWithDocuments` | string sessionId, ProcessIdentity processIdentity, JobWithDocumentsInitialization jobWithDocsInitialization |
| `JobWithDocumentsProgressOutput2` | `CreateJobWithDocumentsAndProgress2` | string sessionId, ProcessIdentity processIdentity, JobWithDocumentsInitialization jobWithDocsInitialization, VariableIdentityCollection variablesToReturn |
| `void` | `DeleteJobNote` | string sessionId, JobIdentity jobIdentity, DateTime dateNoteEntered |
| `void` | `DeleteRoleMember` | string sessionId, JobIdentity jobIdentity, RoleIdentity roleIdentity, ResourceIdentity resourceIdentity |
| `int` | `EvaluateScore` | string sessionId, JobIdentity job |
| `JobExceptionSummaryCollection` | `GetExceptionMaps` | string sessionId, JobExceptionFilter jobExceptionFilter |
| `JobRoleCollection` | `GetJobCaseRoles` | string sessionId, JobIdentity jobIdentity |
| `ComplexVariableValueRowCollection` | `GetJobComplexVariableForTable` | string sessionId, JobIdentity jobIdentity, VariableIdentity variableIdentity |
| `JobCount2Collection` | `GetJobCount2` | string sessionId, JobCountFilter jobCountFilter |
| `JobEventCollection` | `GetJobEvents` | string sessionId, JobIdentity jobIdentity |
| `JobHistoryCollection` | `GetJobHistory2` | string sessionId, JobIdentity jobIdentity, JobHistoryFilter jobHistoryFilter |
| `JobInfo` | `GetJobInfo` | string sessionId, JobIdentity jobIdentity, JobHistoryFilter filter |
| `string` | `GetJobLanguage` | string sessionId, JobIdentity jobIdentity |
| `JobMilestoneCollection` | `GetJobMilestones` | string sessionId, JobIdentity jobIdentity |
| `JobNoteCollection` | `GetJobNotes` | string sessionId, JobIdentity jobIdentity, JobNoteFilter jobNoteFilter |
| `ProcessIdentity` | `GetJobProcessIdentity2` | string sessionId, JobIdentity jobIdentity, short embeddedProcessCount |
| `JobProperties2` | `GetJobProperties2` | string sessionId, JobIdentity jobIdentity, JobHistoryFilter filter |
| `JobRole2` | `GetJobRole2` | string sessionId, JobIdentity jobIdentity, RoleIdentity roleIdentity |
| `JobRole3` | `GetJobRole3` | string sessionId, JobIdentity jobIdentity, RoleIdentity roleIdentity |
| `RoleCollection` | `GetJobRoles` | string sessionId, JobIdentity jobIdentity |
| `JobList` | `GetJobs4` | string sessionId, JobFilter4 jobFilter |
| `int` | `GetJobsAggregateWithQuery` | string sessionId, QueryIdentity queryIdentity, JobQueryFilter jobQueryFilter, short aggregateType, short aggregateStandardField, string aggregateMetadataField |
| `int` | `GetJobsAggregateWithQueryAndMergedFilter` | string sessionId, QueryIdentity queryIdentity, short aggregateType, short aggregateStandardField, string aggregateMetadataField, JobFilterOverride jobFilterOverride |
| `int` | `GetJobsCountWithQuery` | string sessionId, QueryIdentity queryIdentity, JobQueryFilter jobQueryFilter |
| `int` | `GetJobsCountWithQueryAndMergedFilter` | string sessionId, QueryIdentity queryIdentity, JobFilterOverride jobFilterOverride |
| `string` | `GetJobSource` | string sessionId, string jobId |
| `JobsSummaryCollection` | `GetJobsSummary` | string sessionId, JobSummaryFilter jobSummaryFilter |
| `JobsSummaryResults` | `GetJobsSummaryWithQuery` | string sessionId, QueryIdentity queryIdentity, JobField groupByField |
| `JobsSummaryResults` | `GetJobsSummaryWithQueryAndMergedFilter` | string sessionId, QueryIdentity queryIdentity, JobField groupByField, JobFilterOverride jobFilterOverride |
| `string` | `GetJobState` | string sessionId, JobIdentity jobIdentity |
| `JobQueryResult2` | `GetJobsWithQuery2` | string sessionId, bool useDefaultQuery, QueryIdentity queryIdentity, JobQueryFilter jobQueryFilter |
| `JobQueryResult2` | `GetJobsWithQueryAndFilter` | string sessionId, QueryIdentity queryIdentity, JobFieldValue jobFieldValue |
| `JobQueryResult2` | `GetJobsWithQueryAndMergedFilter` | string sessionId, QueryIdentity queryIdentity, JobFilterOverride jobFilterOverride |
| `JobVariableHistoryCollection` | `GetJobVariableHistory` | string sessionId, JobNodeIdentity jobNodeIdentity, JobVariableHistoryFilter jobVariableHistoryFilter |
| `JobVariableCollection` | `GetJobVariables` | string sessionId, JobIdentity jobIdentity |
| `VariableValueCollection` | `GetJobVariablesValues` | string sessionId, JobIdentity jobIdentity, VariableIdentityCollection variableIdentityCollection |
| `VariableValue` | `GetJobVariableValue` | string sessionId, JobIdentity jobIdentity, VariableIdentity variableIdentity |
| `ProcessViewerData` | `GetJobViewerData` | string sessionId, JobIdentity jobIdentity, bool associatedJobs |
| `ProcessViewerData2` | `GetJobViewerData2` | string sessionId, JobIdentity jobIdentity, bool associatedJobs |
| `JobProperties` | `GetMinJobDetails` | string sessionId, JobIdentity jobIdentity, JobHistoryFilter filter, short maxWQFieldCount |
| `StateHistoryCollection` | `GetStateChangeHistory` | string sessionId, JobIdentity jobIdentity |
| `SubJobProperties` | `GetSubJobProperties` | string sessionId, SubJobIdentity subJobIdentity, short jobDatabase |
| `ProcessViewerData` | `GetSubJobViewerData2` | string sessionId, SubJobIdentity subJobIdentity, ProcessIdentity processIdentity, bool getSubJobProperties |
| `ProcessViewerData2` | `GetSubJobViewerData3` | string sessionId, SubJobIdentity subJobIdentity, ProcessIdentity processIdentity, bool getSubJobProperties |
| `JobMilestoneCollection` | `GetUpdatedMilestones` | string sessionId, DateTime lastUpdatedDateTime, short databaseConnectionType |
| `void` | `HoldJob2` | string sessionId, JobIdentity jobIdentity, OnHoldOptions2 onHoldOptions |
| `void` | `HoldJobs` | string sessionId, JobIdentityCollection jobIdentityCollection, OnHoldOptions onHoldOptions |
| `bool` | `IsAccessPermitted` | string sessionId, JobIdentity jobIdentity, short accessType |
| `bool` | `PerformChecking` | string sessionId, JobIdentity jobIdentity, ResourceIdentity resourceIdentity |
| `bool` | `PerformSampling` | string sessionId, JobIdentity jobIdentity |
| `void` | `PurgeJobs` | string sessionId, PurgeJobsOptions options |
| `void` | `PurgeJobsByID` | string sessionId, StringCollection jobIds |
| `void` | `RaiseAnonymousEvent` | JobIdentity jobIdentity, string eventName, string eventSource, InputVariableCollection updatedVariables |
| `void` | `RaiseEvent` | string sessionId, JobIdentity jobIdentity, string eventName, string eventSource, InputVariableCollection updatedVariables |
| `void` | `RecoverJob` | string sessionId, JobIdentity jobIdentity |
| `void` | `RecoverJobs` | string sessionId, JobIdentityCollection jobIdentityCollection |
| `void` | `ReevaluatePrecondition` | string sessionId, JobIdentity jobIdentity |
| `void` | `ReEvaluateSkin` | string sessionId, JobIdentity jobIdentity, SkinEvaluationOptions skinOptions |
| `void` | `ReplaceJobRoleMembers` | string sessionId, JobIdentity jobIdentity, RoleIdentity roleIdentity, ResourceIdentityCollection resources |
| `void` | `ResetJobVariables` | string sessionId, JobActivityIdentity jobActivity, JobIdentity subJob, bool useLatestHistory, DateTime setTime |
| `void` | `RestartJob` | string sessionId, JobActivityIdentity jobActivityIdentity, ProcessActivityIdentityCollection embeddedProcessList, short restartType, JobIdentity subJobIdentity |
| `void` | `SuspendJob` | string sessionId, JobIdentity jobIdentity, JobNote jobNote |
| `void` | `SuspendJob2` | string sessionId, SuspendJobInfo suspendJobInfo |
| `void` | `SuspendJobs` | string sessionId, JobIdentityCollection jobIdentityCollection, JobNote jobNote |
| `void` | `SuspendJobs2` | string sessionId, SuspendJobsInfo suspendJobsInfo |
| `void` | `TerminateJob` | string sessionId, JobIdentity jobIdentity |
| `void` | `TerminateJobs` | string sessionId, JobIdentityCollection jobIdentityCollection |
| `void` | `UnHoldJob` | string sessionId, JobIdentity jobIdentity |
| `void` | `UnHoldJobs` | string sessionId, JobIdentityCollection jobIdentityCollection |
| `void` | `UpdateJobComplexVariableFromTable` | string sessionId, JobIdentity jobIdentity, VariableIdentity variableIdentity, ComplexVariableValueRowCollection complexVariableRows |
| `void` | `UpdateJobCustomerData` | string sessionId, JobIdentity jobIdentity, string customerData, OutputVariableCollection variables |
| `void` | `UpdateJobExpectedFinishTime` | string sessionId, JobIdentity jobIdentity, DateTime expectedFinishTime, bool resetException |
| `void` | `UpdateJobLanguage` | string sessionId, JobIdentity jobIdentity, string languageName |
| `void` | `UpdateJobMilestoneActualDate` | string sessionId, JobIdentity jobIdentity, MilestoneIdentity milestoneIdentity, DateTime newActualDate |
| `void` | `UpdateJobMilestoneTargetDate` | string sessionId, JobIdentity jobIdentity, MilestoneIdentity milestoneIdentity, DateTime newTargetDate |
| `void` | `UpdateJobNote` | string sessionId, JobIdentity jobIdentity, DateTime dateNoteEntered, NoteInfo noteInfo |
| `void` | `UpdateJobOwner` | string sessionId, JobIdentity jobIdentity, ResourceIdentity jobOwner |
| `void` | `UpdateJobOwners` | string sessionId, JobIdentityCollection jobIdentityCollection, ResourceIdentity resourceIdentity |
| `void` | `UpdateJobOwnerUsingSearchCriteria` | string sessionId, JobFilter jobFilter, ResourceIdentity jobOwner |
| `void` | `UpdateJobPriority` | string sessionId, JobIdentity jobIdentity, short jobPriority |
| `void` | `UpdateJobSource` | string sessionId, string jobId, string jobSource |
| `void` | `UpdateJobSpend` | string sessionId, JobIdentity jobIdentity, double value |
| `void` | `UpdateJobState` | string sessionId, JobIdentity jobIdentity, string jobState |
| `void` | `UpdateJobVariables` | string sessionId, JobIdentity jobIdentity, UpdatedVariableCollection updatedVariables |
| `string` | `UpgradeJobs2` | string sessionId, UpgradeJobFilter upgradeJobFilter |
| `void` | `UpgradeJobsAsync` | string sessionId, UpgradeJobFilter upgradeJobFilter |
