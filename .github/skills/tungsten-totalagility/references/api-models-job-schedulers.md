# API model classes: job_schedulers

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `JobSchedule` [job_schedulers]: Category (CategoryIdentity); DaysOfWeek (short); EndByDate (DateTime); Identity (JobScheduleIdentity); InitParameters (VariableMappingCollection); LastModifiedDate (DateTime); LockedBy (ResourceIdentity); Monthly (short); NextDueDate (DateTime); NoOfJobsToCreate (short); NoOfOccurs (short); NoOfOccursProcessed (short); OneActiveAtTime (bool); Process (ProcessIdentity); ScheduleActive (bool); ScheduleSettings (ScheduleSettings); SetTime (DateTime); StartByDate (DateTime); TimeSpanInMinutes (long); UseBusinessCalendar (bool); UseEndByDate (bool); UseStartByDate (bool); UseWeekdays (bool)
- `JobScheduleIdentity` [job_schedulers]: Id (int); Name (string); ScheduleId (string); ScheduleType (short)
- `JobSchedules` [job_schedulers]: JobScheduleCollection (JobScheduleCollection); LastJobSchedule (JobScheduleIdentity)
- `ScheduleIdentity` [job_schedulers]: Id (string); Name (string); ScheduleType (short)
- `UpdatedSchedule` [job_schedulers]: BusinessProcessId (string); Category (CategoryIdentity); DaysOfWeek (short); EndByDate (DateTime); Identity (ScheduleIdentity); InitParameters (VariableMappingCollection); Monthly (short); NoOfJobsToCreate (short); NoOfOccurs (short); OneActiveAtTime (bool); ScheduleActive (bool); ScheduleSettings (ScheduleSettings); StartByDate (DateTime); TimeSpanInMinutes (long); UseBusinessCalendar (bool); UseEndByDate (bool); UseStartByDate (bool); UseWeekdays (bool)
