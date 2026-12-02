# API model classes: management

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `CoreWorkerServiceProfile` [management]: ArchiveDeleteRetryIntervalInSeconds (int); ArchiveDeleteWorkerTasksToRetrieve (int); AutoActivitiesPoolId (short); AutoActivitiesPoolName (string); AutoActivityThreadPoolQueueSize (int); CoreWorkerActivityOrder (short); CoreWorkerActivityTimeoutIntervalInMinutes (int); CoreWorkerDBIntervalInSeconds (int); CoreWorkerIntervalInSeconds (int); CoreWorkerResetActivityIntervalInSeconds (int); CoreWorkerResetTaskIntervalInSeconds (int); CoreWorkerThreadPoolMonitoringIntervalInSeconds (int); CoreWorkerWorkQueueSize (int); CustomJobThreadPools (JobThreadPoolSettingsCollection); DirectIngestBurstDurationInSeconds (int); DirectIngestConfirmTimeoutInSeconds (int); DirectIngestTimeoutInSeconds (int); Identity (ServiceProfileIdentity); ImportConnectorName (string); IsUtcTime (bool); JobThreadPoolQueueSize (int); MaximumDirectIngestThreads (int); MaximumNumberOfActivitiesToLock (int); MaximumNumberOfEvaluateJobTasksToTake (int); MaximumNumberOfMessagesToImport (int); MaxTenantActiveAutoActivities (int); MaxTenantActiveAutoActivitiesBackOffInSecs (int); ProcessActivitiesThreadPoolQueueSize (int); ReadBinaryContentSizeInKB (int); UpgradeJobsThreadPoolSize (short)
- `ExportServiceProfile` [management]: CoreWorkerActivityOrder (short); CoreWorkerActivityTimeoutIntervalInMinutes (int); CoreWorkerResetActivityIntervalInSeconds (int); Identity (ServiceProfileIdentity)
- `MachineServiceProfile` [management]: Identity (ServiceProfileIdentity); MachineId (int); MachineName (string); ServiceType (ServiceType)
- `MachineServiceProfileFilter` [management]: MachineId (int); ServiceType (short)
- `ServiceProfileFilter` [management]: ServiceType (short)
- `ServiceProfileIdentity` [management]: Id (string); Name (string)
- `ServiceProfileSummary` [management]: Identity (ServiceProfileIdentity); ServiceType (short)
- `ServiceProfileSummaryCollection` [management]: no properties listed
- `TransServerServiceProfile` [management]: EnableSynchronousCalls (bool); Identity (ServiceProfileIdentity); MaxProcessingSlotsNumber (int); MaxTenantActiveAutoActivities (int); MaxTenantActiveAutoActivitiesBackOffInSecs (int); OnlineLearningExecutionEnabled (bool); PoolName (string); ReservedSlotsNumber (int); ResetActivitiesIntervalMinutes (int); TakenActivitiesResetTimeoutInMinutes (int); TransformationServerActivityOrder (short)
- `WorkerTaskDetails` [management]: CompletedDateTime (DateTime); CreatedDateTime (DateTime); TakenDateTime (DateTime); WorkerTaskIdentity (WorkerTaskIdentity)
- `WorkerTaskDetailsCollection` [management]: no properties listed
- `WorkerTaskStats` [management]: AverageDuration (TimePeriod); AveragePendingTime (TimePeriod); Count (long); MaxDuration (TimePeriod); MaxPendingTime (TimePeriod); MinDuration (TimePeriod); MinPendingTime (TimePeriod)
- `WorkerTaskStatsFilter` [management]: GetAverageDuration (bool); GetAveragePendingTime (bool); GetCount (bool); GetMaxDuration (bool); GetMaxPendingTime (bool); GetMinDuration (bool); GetMinPendingTime (bool); MachineName (string); Status (short); TaskType (short)
- `WorkerTasksFilter` [management]: MachineName (string); Status (short); TaskType (short)
