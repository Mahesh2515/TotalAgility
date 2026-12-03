# API index: ResourceService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (99 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_resource_service.html

| Returns | Method | Parameters |
|---|---|---|
| `ResourceIdentity` | `AddCaseParticipant4` | string sessionId, CaseParticipant2 resource |
| `void` | `AddExternalWorkerGroupResource` | string sessionId, WorkerGroupResource groupResource |
| `string` | `AddNote` | string sessionId, ResourceIdentity ownerId, string subject, string noteText |
| `ResourceIdentity` | `AddWorkerGroupResource` | string sessionId, WorkerGroupResource resource |
| `void` | `AddWorkerGroupResourceMember` | string sessionId, ResourceIdentity groupResource, ResourceIdentity memberResource |
| `ResourceIdentity` | `AddWorkerResource3` | string sessionId, WorkerResource2 resource |
| `ResourceIdentity` | `AddWorkerResource4` | string sessionId, WorkerResource2 resource, ResourceIdentityCollection addToGroups |
| `DateTime` | `ApplySkillLevelToResourceAndProcess` | string sessionId, ResourceIdentity resourceIdentity, ProcessIdentity processId, SkillLevel skillLevel, string comments, bool overwrite |
| `void` | `AssignWorkAllocationRuleToGroup` | string sessionId, ResourceIdentity groupIdentity, WorkAllocationRuleIdentity ruleIdentity |
| `void` | `DelegateFromTo` | string sessionId, ResourceIdentity delegator, ResourceIdentity delegatee, DelegationOptions options |
| `void` | `DeleteResource` | string sessionId, ResourceIdentity resourceIdentity, bool checkMaps, bool overrideSupervisorCheck |
| `bool` | `DoesResourceExist` | string sessionId, ResourceIdentity resourceIdentity |
| `bool` | `DoesResourceHaveADelegatee` | string sessionId, ResourceIdentity delegator |
| `bool` | `DoesResourceHaveDelegators` | string sessionId, ResourceIdentity delegatee |
| `void` | `ExcludeFromManualWorkAllocation` | string sessionId, ResourceIdentity resourceIdentity |
| `ResourceSummaryCollection` | `GetAssociatedGroups` | string sessionId, ResourceIdentity resourceIdentity |
| `ProcessIdentityCollection` | `GetAssociatedProcesses` | string sessionId, ResourceIdentity resourceIdentity |
| `AvailableResources` | `GetAvailableResourcesWithSkillLevelForActivities2` | string sessionId, JobActivityIdentityCollection activities, DateTime startDate, DateTime endDate |
| `ResourceAvailabilityCollection` | `GetAvailableResourcesWithSkillLevelForProcess` | string sessionId, ResourceIdentity onLoanGroupResourceIdentity, ProcessIdentity processIdentity, short skillLevel, DateTime startDate, DateTime endDate |
| `CaseParticipant2` | `GetCaseParticipant` | string sessionId, ResourceIdentity resource |
| `CategoryIdentity` | `GetCategoryForResource` | string sessionId, ResourceIdentity resourceIdentity |
| `Model.Resources.Delegate` | `GetDelegation` | string sessionId, ResourceIdentity delegatorResource |
| `DelegateInfoCollection` | `GetDelegations` | string sessionId |
| `LdapResourceCollection` | `GetFailedToSynchLdapResourcesFromXml` | string sessionId, string errorsXml |
| `DateTime` | `GetFutureDateUsingWorkingDaysForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int days |
| `DateTime` | `GetFutureDateUsingWorkingHoursForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int hours |
| `DateTime` | `GetFutureDateUsingWorkingMinutesForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int minutes |
| `DateTime` | `GetFutureDateUsingWorkingSecondsForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int seconds |
| `DateTime` | `GetFutureDateUsingWorkingTimeForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int days, int hours, int minutes, int seconds |
| `ResourceSummaryCollection` | `GetGroupResourceMembers` | string sessionId, ResourceIdentity resourceIdentity |
| `int` | `GetLoanedSecondsForResourceBetweenDates` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, DateTime toDate, ResourceIdentity onLoanGroupIdentity |
| `TimePeriod` | `GetLoanedTimeForResourceBetweenDates` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, DateTime toDate, ResourceIdentity onLoanGroupIdentity |
| `NetTimeForResource` | `GetLoanedTimeForResourcesBetweenDates` | string sessionId, ResourceIdentity resourceIdentity, int workloadInSeconds, DateTime fromDate, DateTime toDate, ResourceIdentity onLoanGroup |
| `ResourceSummaryCollection` | `GetMembersOfGroup` | string sessionId, ResourceIdentity groupResourceId, bool useManualWorkAllocationExclusion |
| `NetTimeForResource` | `GetNetTimeBetweenDatesForResource` | string sessionId, ResourceIdentity resourceIdentity, int workloadInSeconds, DateTime fromDate, DateTime toDate, ResourceIdentity onLoanGroupIdentity |
| `NoteCollection` | `GetNotes` | string sessionId, ResourceIdentity ownerId, NoteFilter noteFilter |
| `long` | `GetNumberOfActivitiesAssignedToResource` | string sessionId, ResourceActivityFilter resourceActivityFilter |
| `DateTime` | `GetPastDateUsingWorkingDaysForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int days |
| `DateTime` | `GetPastDateUsingWorkingHoursForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int hours |
| `DateTime` | `GetPastDateUsingWorkingMinutesForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int minutes |
| `DateTime` | `GetPastDateUsingWorkingSecondsForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int seconds |
| `DateTime` | `GetPastDateUsingWorkingTimeForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, int days, int hours, int minutes, int seconds |
| `ResourceProcessSkillLevelCollection` | `GetProcessSkillLevelsForResource` | string sessionId, ResourceIdentity resourceIdentity |
| `string` | `GetResourceEmailAddress` | string sessionId, ResourceIdentity resourceIdentity |
| `ResourceIdentity` | `GetResourceIdFromResourceIdentity2` | string sessionId, ResourceIdentity2 resourceIdentity |
| `string` | `GetResourceName` | string sessionId, ResourceIdentity resourceIdentity |
| `int` | `GetResourceNoteCount` | string sessionId, ResourceIdentity ownerId, short status |
| `ResourceSummaryCollection` | `GetResources` | string sessionId, ResourceFilter resourceFilter, ResourceIconSettings resourceIconSettings |
| `ResourceSummaryCollection` | `GetResources2` | string sessionId, ResourceFilter2 resourceFilter, ResourceIconSettings resourceIconSettings |
| `ResourcesResult` | `GetResources3` | string sessionId, ResourceFilter2 resourceFilter, ResourceIconSettings resourceIconSettings, int pageIndex, bool initialFetch |
| `ResourceIdentity2Collection` | `GetResourcesEmailAddresses` | string sessionId, ResourceIdentityCollection resources |
| `ResourceProcessSkillLevelCollection` | `GetResourceSkillLevelsForProcess` | string sessionId, ProcessIdentity processIdentity |
| `ResourceOnLoanCollection` | `GetResourcesOnLoanBetweenDates` | string sessionId, DateTime fromDate, DateTime toDate, ResourceIdentity onLoanGroup |
| `ResourceSummary` | `GetResourceSummary` | string sessionId, ResourceIdentity resourceIdentity |
| `ResourceIdentity` | `GetResourceSupervisor` | string sessionId, ResourceIdentity resourceIdentity |
| `ResourceSummaryCollection` | `GetResourcesUsingSearchCriteria` | string sessionId, ResourceSearchFilter resourceSearchFilter |
| `ResourceIdentity` | `GetResourceWorkingGroup` | string sessionId, ResourceIdentity resourceIdentity |
| `ResourceIdentityCollection` | `GetRoleMembers` | string sessionId, ResourceIdentity roleIdentity |
| `SkillLevelHistoryCollection` | `GetSkillLevelHistory` | string sessionId, ResourceIdentity resourceIdentity, ProcessIdentity processIdentity |
| `SkillLevel` | `GetSkillLevelOfResourceForProcess` | string sessionId, ResourceIdentity resourceIdentity, ProcessIdentity processIdentity |
| `SubordinateCollection` | `GetSubordinateGroups` | string sessionId, ResourceIdentity groupResource, bool recursiveGroups |
| `SubordinateCollection` | `GetSubordinates2` | string sessionId, ResourceIdentity resource, SubordinateFilter2 subordinateFilter |
| `SubordinateCollection` | `GetSupervisors` | string sessionId, SupervisorFilter supervisorFilter |
| `SupervisorCollection` | `GetSupervisors2` | string sessionId, SupervisorFilter supervisorFilter |
| `WorkAllocationRule` | `GetWorkAllocationRuleForGroup` | string sessionId, ResourceIdentity groupIdentity |
| `WorkerGroupResource` | `GetWorkerGroupResource` | string sessionId, ResourceIdentity resourceIdentity |
| `WorkerGroupResource3` | `GetWorkerGroupResource2` | string sessionId, ResourceIdentity resourceIdentity |
| `WorkerResource2` | `GetWorkerResource2` | string sessionId, ResourceIdentity resource |
| `WorkerResource3` | `GetWorkerResource3` | string sessionId, ResourceIdentity resource |
| `CategoryIdentity` | `GetWorkingCategory` | string sessionId, ResourceIdentity resourceIdentity |
| `int` | `GetWorkingDaysBetweenDatesForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, DateTime toDate, bool useOnLoanGroupResourceId, ResourceIdentity onLoanGroupResourceIdentity |
| `int` | `GetWorkingHoursBetweenDatesForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, DateTime toDate, bool useOnLoanGroupResourceId, ResourceIdentity onLoanGroupResourceIdentity |
| `TimePeriod` | `GetWorkingHoursBreakdownForResource` | string sessionId, ResourceIdentity resourceIdentity, int hours |
| `int` | `GetWorkingMinutesBetweenDatesForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, DateTime toDate, bool useOnLoanGroupResourceId, ResourceIdentity onLoanGroupResourceIdentity |
| `TimePeriod` | `GetWorkingMinutesBreakdownForResource` | string sessionId, ResourceIdentity resourceIdentity, int minutes |
| `int` | `GetWorkingSecondsBetweenDatesForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime fromDate, DateTime toDate, bool useOnLoanGroupResourceId, ResourceIdentity onLoanGroupResourceIdentity |
| `TimePeriod` | `GetWorkingSecondsBreakdownForResource` | string sessionId, ResourceIdentity resourceIdentity, int seconds |
| `TimePeriod` | `GetWorkingTimeBetweenDatesForResource` | string sessionId, ResourceTimeFilter resourceTimeFilter |
| `bool` | `IsExcludedFromManualWorkAllocation` | string sessionId, ResourceIdentity resourceIdentity |
| `bool` | `IsResourceInGroup` | string sessionId, ResourceIdentity resourceIdentity, ResourceIdentity groupIdentity |
| `bool` | `IsWorkingDateTimeForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime dateToCheck |
| `bool` | `IsWorkingDayForResource` | string sessionId, ResourceIdentity resourceIdentity, DateTime dateToCheck |
| `LdapSynchonizationErrors` | `ProcessLdapSynchronizationErrors` | string sessionId, LdapSynchronizationData synchronizationData |
| `void` | `RemoveExclusionFromManualWorkAllocation` | string sessionId, ResourceIdentity resourceIdentity |
| `void` | `RemoveResourceFromGroup` | string sessionId, ResourceIdentity resourceIdentity, ResourceIdentity groupIdentity |
| `bool` | `RemoveSkillLevelForResourceAndProcess` | string sessionId, ResourceIdentity resourceIdentity, ProcessIdentity processIdentity, string comments |
| `void` | `RemoveSubordinatesExclusionFromManualWorkAllocation` | string sessionId, ResourceIdentity resourceIdentity |
| `void` | `RemoveWorkAllocationRuleFromGroup` | string sessionId, ResourceIdentity groupIdentity, WorkAllocationRuleIdentity ruleIdentity |
| `LdapSynchronizationResult` | `SynchronizeWithLdap` | string sessionId, LdapSynchronizationSettings settings |
| `void` | `UnDelegate` | string sessionId, ResourceIdentity delegator |
| `void` | `UpdateCaseParticipant2` | string sessionId, UpdatedCaseParticipant resource, bool overwrite |
| `void` | `UpdateDelegation` | string sessionId, DelegateInfo delegateInfo, bool overwrite |
| `void` | `UpdateNotesStatus` | string sessionId, NoteIdentityCollection noteIdCollection, short status |
| `void` | `UpdateResourceSupervisor` | string sessionId, ResourceIdentity resourceIdentity, ResourceIdentity supervisorIdentity |
| `void` | `UpdateResourceWorkingGroup` | string sessionId, ResourceIdentity resourceIdentity, ResourceIdentity workingGroup |
| `void` | `UpdateWorkerGroupResource2` | string sessionId, WorkerGroupResource2 resource, bool overwrite |
| `void` | `UpdateWorkerGroupResource3` | string sessionId, WorkerGroupResource2 resource, ResourceIdentityCollection addMembers, ResourceIdentityCollection removeMembers, bool overwrite |
| `void` | `UpdateWorkerResource2` | string sessionId, WorkerResource2 resource, bool overwrite |
| `void` | `UpdateWorkerResource3` | string sessionId, WorkerResource2 resource, ResourceIdentityCollection addToGroups, ResourceIdentityCollection removeFromGroups, bool overwrite |
