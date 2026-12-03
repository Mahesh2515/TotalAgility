# API model classes: case_processes

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `CaseIdentity` [case_processes]: CaseId (string); CaseReference (string)
- `CaseInitialization` [case_processes]: InputVariables (InputVariableCollection); StartDate (DateTime)
- `CaseNoteFilter` [case_processes]: AssociatedJobs (bool); NoteTypeId (string); Resource (ResourceIdentity); ResourceFilter (short)
- `CaseSummary` [case_processes]: NumberOfActivities (int); NumberOfCaseNotes (int); NumberOfDocuments (int); NumberOfLinkedCases (int); NumberOfMilestones (int); OpenFor (TimePeriod); ProcessIdentity (ProcessIdentity); SLAStatus (RuntimeSlaStatus); State (string); Status (JobStatus); TimeSpent (TimePeriod)
- `CaseWithDocumentsInitialization` [case_processes]: Documents (RuntimeDocumentCollection); InputVariables (InputVariableCollection); StartDate (DateTime)
- `LinkedCase` [case_processes]: LinkDescription (string); LinkedBy (ResourceIdentity); LinkedDate (DateTime); SourceCase (CaseIdentity); TargetCase (CaseIdentity)
- `LinkedCaseCollection` [case_processes]: no properties listed
