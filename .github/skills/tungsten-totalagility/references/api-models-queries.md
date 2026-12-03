# API model classes: queries

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `ActivityQueryResult` [queries]: Activities (JobActivitySummaryCollection); ActivityCount (int); Columns (StringCollection); Jobs (JobIdentityCollection); Workload (TimePeriod); WorkQueueFields (WorkQueueDefinitionFieldSummaryCollection)
- `ActivityQueryResult2` [queries]: Activities (JobActivitySummaryCollection); ActivityCount (int); Columns (StringCollection); Jobs (JobIdentityCollection); TotalActivityCount (int); UseActivitySLABadgeImage (bool); UseActivitySLABarImage (bool); UseJobSLABadgeImage (bool); UseJobSLABarImage (bool); Workload (TimePeriod); WorkQueueFields (WorkQueueDefinitionFieldSummaryCollection)
- `ActivitySortOptions` [queries]: ActivityField (ActivityField); SortOrder (short)
- `ActivitySortOptionsCollection` [queries]: no properties listed
- `JobQueryResult` [queries]: Columns (StringCollection); JobCount (int); Jobs (JobSummaryCollection); WorkQueueFields (WorkQueueDefinitionFieldIdentityCollection)
- `JobQueryResult2` [queries]: Columns (StringCollection); JobCount (int); Jobs (JobSummaryCollection); TotalJobCount (int); UseJobSLABadgeImage (bool); UseJobSLABarImage (bool); WorkQueueFields (WorkQueueDefinitionFieldIdentityCollection)
- `JobSortOptions` [queries]: JobField (JobField); SortOrder (short)
- `JobSortOptionsCollection` [queries]: no properties listed
- `QueryIdentity` [queries]: Id (string); Name (string); QueryType (short)
- `WorkQueueQueryResult` [queries]: Columns (StringCollection); FirstDueDate (DateTime); FirstPendingTime (DateTime); FirstPriority (int); JobActivitySummaryCollection (new JobActivitySummary2Collection); JobIdentityCollection (JobIdentityCollection); LastDueDate (DateTime); LastPendingTime (DateTime); LastPriority (int); NumberOfActivitiesObtained (int); WorkQueueFields (WorkQueueDefinitionFieldSummaryCollection)
- `WorkQueueQueryResult2` [queries]: Columns (StringCollection); FirstDueDate (DateTime); FirstPendingTime (DateTime); FirstPriority (int); JobActivitySummaryCollection (new JobActivitySummary2Collection); JobIdentityCollection (JobIdentityCollection); LastDueDate (DateTime); LastPendingTime (DateTime); LastPriority (int); NumberOfActivitiesObtained (int); TotalActivityCount (int); WorkQueueFields (WorkQueueDefinitionFieldSummaryCollection)
