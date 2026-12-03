# API index: ActivityService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (56 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_activity_service.html

| Returns | Method | Parameters |
|---|---|---|
| `void` | `AddActivityResources` | string sessionId, JobActivityIdentity jobActivityIdentity, ResourceIdentityCollection resourceIdentityCollection |
| `void` | `AllocateActivities` | string sessionId, ResourceIdentity resource, JobActivityIdentityCollection activities |
| `void` | `AllocateActivity` | string sessionId, ResourceIdentity resource, JobActivityIdentity jobActivityIdentity |
| `void` | `CancelActivity` | string sessionId, JobActivityIdentity jobActivityIdentity |
| `void` | `CompleteActivity` | string sessionId, JobActivityIdentity jobActivityIdentity, JobActivityOutput jobActivityOutput |
| `JobProgressOutput` | `CompleteActivityAndProgress` | string sessionId, JobActivityIdentity jobActivityIdentity, JobActivityOutput jobActivityOutput |
| `void` | `CompleteActivityWithDocuments` | string sessionId, JobActivityIdentity jobActivityIdentity, JobActivityWithDocumentsOutput jobActivityWithDocumentsOutput |
| `JobProgressOutput` | `CompleteActivityWithDocumentsAndProgress` | string sessionId, JobActivityIdentity jobActivityIdentity, JobActivityWithDocumentsOutput jobActivityWithDocumentsOutput |
| `void` | `CompletePendingActivity` | string sessionId, JobActivityIdentity jobActivityIdentity, JobActivityOutput jobActivityOutput |
| `void` | `CompletePendingActivityWithDocuments` | string sessionId, JobActivityIdentity jobActivityIdentity, JobActivityWithDocumentsOutput jobActivityWithDocumentsOutput |
| `void` | `CreateAdhocActivity` | string sessionId, AdhocActivity adhocActivity |
| `void` | `CreateAlertActivity` | string sessionId, AlertActivity alertActivity |
| `void` | `DeleteActivityResources` | string sessionId, JobActivityIdentity jobActivityIdentity, ResourceIdentityCollection resourceIdentityCollection |
| `ActivityList` | `GetActivities2` | string sessionId, JobActivityFilter3 jobActivityFilter |
| `object` | `GetActivitiesAggregateWithQuery` | string sessionId, QueryIdentity queryIdentity, JobActivityQueryFilter jobActivityFilter, short aggregateType, short aggregateStandardField, string aggregateMetadataField |
| `object` | `GetActivitiesAggregateWithQueryAndMergedFilter` | string sessionId, QueryIdentity queryIdentity, short aggregateType, short aggregateStandardField, string aggregateMetadataField, JobActivityFilterOverride activityFilterOverride |
| `int` | `GetActivitiesCountWithQuery` | string sessionId, QueryIdentity queryIdentity, JobActivityQueryFilter jobActivityFilter |
| `int` | `GetActivitiesCountWithQueryAndMergedFilter` | string sessionId, QueryIdentity queryIdentity, JobActivityFilterOverride activityFilterOverride |
| `JobActivityInfoCollection` | `GetActivitiesInJobWithStatus` | string sessionId, JobIdentity jobIdentity, short liveActivityStatus |
| `JobActivitiesSummaryCollection` | `GetActivitiesSummary` | string sessionId, JobActivitySummaryFilter activitySummaryFilter |
| `ActivitiesSummaryResults` | `GetActivitiesSummaryWithQuery` | string sessionId, QueryIdentity queryIdentity, ActivityField groupByField |
| `ActivitiesSummaryResults` | `GetActivitiesSummaryWithQueryAndMergedFilter` | string sessionId, QueryIdentity queryIdentity, ActivityField groupByField, JobActivityFilterOverride activityFilterOverride |
| `ActivityQueryResult2` | `GetActivitiesWithQuery2` | string sessionId, bool useDefaultQuery, QueryIdentity queryIdentity, JobActivityQueryFilter jobActivityFilter |
| `ActivityQueryResult2` | `GetActivitiesWithQueryAndFilter` | string sessionId, QueryIdentity queryIdentity, ActivityFieldValue activityFieldValue |
| `ActivityQueryResult2` | `GetActivitiesWithQueryAndMergedFilter` | string sessionId, QueryIdentity queryIdentity, JobActivityFilterOverride activityFilterOverride |
| `ActivityNotification` | `GetActivityEmailSettings` | string sessionId, ProcessIdentity processIdentity, NodeIdentity nodeIdentity, JobIdentity jobIdentity |
| `ResourceIdentityCollection` | `GetActivityUsableResources` | string sessionId, JobActivityIdentity jobActivityIdentity |
| `JobActivityInfoCollection` | `GetAllTakenActivities` | string sessionId |
| `int` | `GetAssignedActivityCountForResource` | string sessionId, ResourceIdentity resourceIdentity, ActivityCountFilter activityCountFilter |
| `ActivitySettings` | `GetCaptureActivitySettings` | string sessionId, ProcessActivityIdentity activityIdentity |
| `JobHistoryCollection` | `GetCompletedActivitiesForResource` | string sessionId, ResourceIdentity resourceIdentity, CompletedActivitiesFilter activitiesFilter |
| `TimePeriod` | `GetExpectedDurationForActivities` | string sessionId, JobActivityIdentityCollection jobActivityIdentityCollection |
| `JobActivityInfo4` | `GetJobActivityInfo4` | string sessionId, JobActivityIdentity2 jobActivityIdentity |
| `string` | `GetLiveUsableResourceEmailAddresses` | string sessionId, JobActivityIdentity jobActivityIdentity, short sendTo |
| `int` | `GetNumberOfActivities` | string sessionId, JobActivityCountFilter jobActivityCountFilter |
| `JobActivityInfoCollection` | `GetTakenActivitiesForResource` | string sessionId, ResourceIdentity resourceIdentity |
| `WorkQueue2` | `GetWorkQueue2` | string sessionId, JobActivityFilter3 jobActivityFilter |
| `int` | `GetWorkQueueCountWithQuery` | string sessionId, QueryIdentity queryIdentity, JobActivityQueryFilter jobActivityFilter |
| `WorkQueueOverview` | `GetWorkQueueOverview` | string sessionId, ResourceIdentity resource, WorkQueueOverviewFilter activityFilter |
| `WorkQueueQueryResult2` | `GetWorkQueueWithQuery2` | string sessionId, bool useDefaultQuery, QueryIdentity queryIdentity, JobActivityQueryFilter jobActivityFilter |
| `WorkSummary` | `GetWorkSummary2` | string sessionId, WorkSummaryFilter2 filter |
| `void` | `PerformAutoWorkAllocation` | string sessionId, AutoWorkAllocationOptions filter |
| `void` | `PerformAutoWorkAllocation2` | string sessionId, AutoWorkAllocationOptions2 filter |
| `void` | `ReassignActivities` | string sessionId, ResourceIdentity originalResource, ResourceIdentity newResource, JobActivityIdentityCollection jobActivityIdentities |
| `void` | `ReassignActivity` | string sessionId, ResourceIdentity originalResource, ResourceIdentity newResource, JobActivityIdentity jobActivityIdentity |
| `void` | `ReassignAllActivities` | string sessionId, ResourceIdentity originalResource, ResourceIdentity newResource |
| `void` | `ResetTakenActivities` | string sessionId, JobActivityIdentityCollection activitiesToReset |
| `void` | `ResetTakenActivitiesForResource` | string sessionId, ResourceIdentity resource |
| `void` | `SaveActivity` | string sessionId, JobActivityIdentity jobActivityIdentity, JobActivityOutput jobActivityOutput |
| `JobActivity` | `TakeActivity` | string sessionId, JobActivityIdentity jobActivityIdentity |
| `JobActivity` | `TakeActivityFromJob` | string sessionId, JobIdentity jobIdentity |
| `JobActivity` | `TakeAnyActivity` | string sessionId |
| `NextActivity` | `TakeNextActivity2` | string sessionId, TakeNextActivityFilter filter |
| `void` | `UpdateActivityDueDate` | string sessionId, JobActivityIdentity jobActivityIdentity, DateTime dueDate, bool resetException |
| `void` | `UpdateActivityPriority` | string sessionId, JobActivityIdentity jobActivityIdentity, short activityPriority |
| `void` | `UpdateActivityResources` | string sessionId, JobActivityIdentity jobActivityIdentity, ResourceIdentityCollection resourceIdentityCollection |
