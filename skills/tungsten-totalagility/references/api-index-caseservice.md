# API index: CaseService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (39 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_case_service.html

| Returns | Method | Parameters |
|---|---|---|
| `void` | `ActivateCase` | string sessionId, CaseIdentity caseIdentity, bool activateAllAssociatedJobs |
| `void` | `AddCaseNote` | string sessionId, CaseIdentity caseIdentity, NoteInfo noteInfo |
| `void` | `AddCaseRoleMember` | string sessionId, CaseIdentity caseIdentity, RoleIdentity roleIdentity, ResourceIdentity resourceIdentity |
| `void` | `AddLinkedCase` | string sessionId, CaseIdentity sourceCase, CaseIdentity targetCase, string linkDescription |
| `void` | `AddRoleMember` | string sessionId, CaseIdentity caseIdentity, RoleIdentity roleIdentity, ResourceIdentity resourceIdentity |
| `void` | `ChangeCaseState` | string sessionId, CaseIdentity caseIdentity, string jobState |
| `void` | `CloseCase` | string sessionId, CaseIdentity caseIdentity |
| `JobIdentity` | `CreateCase2` | string sessionId, ProcessIdentity processIdentity, string caseReference, CaseInitialization caseInitialization |
| `JobProgressOutput` | `CreateCaseAndProgress` | string sessionId, ProcessIdentity processIdentity, string caseReference, CaseInitialization caseInitialization |
| `JobIdentity` | `CreateCaseWithDocuments` | string sessionId, ProcessIdentity processIdentity, string caseReference, CaseWithDocumentsInitialization caseWithDocumentsInitialization |
| `JobWithDocumentsProgressOutput2` | `CreateCaseWithDocumentsAndProgress2` | string sessionId, ProcessIdentity processIdentity, string caseReference, CaseWithDocumentsInitialization caseWithDocumentsInitialization, VariableIdentityCollection variablesToReturn |
| `void` | `DeleteLinkedCase` | string sessionId, CaseIdentity sourceCase, CaseIdentity targetCase |
| `void` | `DeleteRoleMember` | string sessionId, CaseIdentity caseIdentity, RoleIdentity roleIdentity, ResourceIdentity resourceIdentity |
| `bool` | `DoesCaseExist` | string sessionId, CaseIdentity caseIdentity |
| `JobEventCollection` | `GetCaseEvents` | string sessionId, CaseIdentity caseIdentity |
| `JobHistoryCollection` | `GetCaseHistory` | string sessionId, CaseIdentity caseIdentity, bool associatedJobs |
| `JobIdentity` | `GetCaseId` | string sessionId, CaseIdentity caseIdentity |
| `CaseIdentity` | `GetCaseIdentity` | string sessionId, CaseIdentity caseIdentity |
| `JobProperties` | `GetCaseJobProperties` | string sessionId, CaseIdentity caseIdentity, JobHistoryFilter filter |
| `JobMilestoneCollection` | `GetCaseMilestones` | string sessionId, CaseIdentity caseIdentity |
| `JobNoteCollection` | `GetCaseNotes` | string sessionId, CaseIdentity caseIdentity, CaseNoteFilter caseNoteFilter |
| `JobRole2` | `GetCaseRole2` | string sessionId, CaseIdentity caseIdentity, RoleIdentity roleIdentity |
| `JobRole2Collection` | `GetCaseRoles2` | string sessionId, CaseIdentity caseIdentity |
| `StateCollection` | `GetCaseStates` | string sessionId, ProcessIdentity processIdentity |
| `CaseSummary` | `GetCaseSummary` | string sessionId, CaseIdentity caseIdentity |
| `VariableValueCollection` | `GetCaseVariablesValues` | string sessionId, CaseIdentity caseIdentity, VariableIdentityCollection variableIdentityCollection |
| `JobInfoCollection` | `GetJobsAssociatedWithCase` | string sessionId, CaseIdentity caseIdentity |
| `LinkedCaseCollection` | `GetLinkedCasesForCase` | string sessionId, CaseIdentity caseIdentity |
| `ProcessIdentityCollection` | `GetProcessesForCase` | string sessionId, CategoryIdentity category, CaseIdentity caseIdentity |
| `void` | `PutCaseOnHold` | string sessionId, CaseIdentity caseIdentity, OnHoldOptions onHoldOptions |
| `void` | `RaiseEvent` | string sessionId, CaseIdentity caseIdentity, string eventName, string eventSource, InputVariableCollection updatedVariables |
| `void` | `ReplaceRoleMembers` | string sessionId, CaseIdentity caseIdentity, RoleIdentity roleIdentity, ResourceIdentityCollection resourceIdentityCollection |
| `void` | `SuspendCase` | string sessionId, CaseIdentity caseIdentity, bool suspendAllAssociatedJobs |
| `void` | `TakeCaseOffHold` | string sessionId, CaseIdentity caseIdentity, bool takeOffHoldAllAssociatedJobs |
| `void` | `UpdateCaseMilestoneActualDate` | string sessionId, CaseIdentity caseIdentity, JobMilestone jobMilestone, ResourceIdentity resourceIdentity |
| `void` | `UpdateCaseMilestoneTargetDate` | string sessionId, CaseIdentity caseIdentity, JobMilestone jobMilestone |
| `void` | `UpdateCaseReference` | string sessionId, CaseIdentity caseIdentity, string newCaseReference |
| `void` | `UpdateCaseSpend` | string sessionId, CaseIdentity caseIdentity, double newSpendValue |
| `void` | `UpdateLinkedCase` | string sessionId, CaseIdentity sourceCase, CaseIdentity oldTargetCase, CaseIdentity newTargetCase, string linkDescription |
