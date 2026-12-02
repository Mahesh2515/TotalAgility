# Calling the API: Enumerations

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Logon Protocol enumeration
- Enumerations: security, access, resources
- Enumerations: assets, packages, forms, signatures
- Enumerations: variables
- Enumerations: audit log
- Enumerations: SPA packages
- Enumerations: variable types and time periods

## Logon Protocol enumeration
Protocol the user used to log on (the `logOnProtocol` / `LogOnProtocol` parameter).

| Value | Name |
|---|---|
| 5 | Ide |
| 7 | Internet |
| 8 | TransformationIde |
| 10 | Device |

All samples use 7 (the sample app page calls it a web logon).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/logonprotocol.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/sampleapp.html

## Enumerations: security, access, resources
AccessType (resource access to a category): 0 MaintenanceAccess, 1 CreationAccess, 2 SuspendAccess, 3 ActivateAccess, 4 TerminateAccess, 5 RestartAccess, 6 HoldAccess, 7 ReactivateAccess, 8 CustomizeAccess, 9 ViewAccess, 10 ScanVrsProfileAccess, 11 SeparationProfileAccess.
PermissionType: 0 FullControl, 1 ReadWrite, 2 ReadOnly, 3 NoAccess, 4 HasAccess.
Resource Type: 0 Worker (standard user; added via TotalAgility Resources > New > Resource), 3 GroupOfWorkers (resource group; added via Resources > New > Group), 6 Role (an alternative to assigning a task to a specific individual; created in the "Process Modular" (the page's wording) by clicking 'Roles'; either a fixed or a floating role), 7 RoleFixed (specifies a fixed role), 8 RoleFloating (specifies a floating role), 32 ExternalUser (e.g. contract worker; can be a floating role member; added via Resources > New > External Resource).
ResourceToIncludeType: 0 Individual resources only, 1 Group resources only, 2 All resources.
CategoryLevel (search): 0 Root, 1 Child, 2 All.
Allocation Algorithm (automatic work allocation): 0 FirstFound, 1 Cost, 2 Skill, 3 Speed.
Security Level: 1 highest, 10 lowest.
Skill Level: 1 highest, 10 lowest; page examples: SkillLevelMax 7 gives 7-10, SkillLevelMin 5 gives 1-5, Max 3 + Min 6 gives 3-6.
NoteStatus: 0 All notes, 1 Unread notes only, 2 Read notes only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/accesstype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/permissiontype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/resourceType.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/resourcetoincludetype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/categorylevel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/allocalgo.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/securitylevel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/skilllevel.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/notestatus.html

## Enumerations: assets, packages, forms, signatures
AssetType: 0 Template, 1 Image, 2 StyleSheet, 3 DotNetAssembly, 4 CustomPage, 5 MiscellaneousFile, 6 DocumentPack.
PackageImportType: 0 All, 1 Process, 2 Form, 3 LegacyPac, 4 BusinessAlert, 5 BusinessTarget, 6 BusinessEvent, 7 WorkAllocationRule, 8 LocalisationStrings, 9 Report, 10 Dashboard.
ImportResultType: 0 Info, 1 Warning, 2 Error.
FormStatus: 0 Saved, 1 Released.
DigitalSignatureAlgorithm: 0 Rsa-Sha256, 1 Rsa-Sha1, 2 Rsa-Sha384, 3 Rsa-Sha512, 4 Dsa-Sha1, 5 Dsa-Sha256, 6 ECDsa-Sha1, 7 ECDsa-Sha256, 8 ECDsa-Sha384, 9 ECDsa-Sha512.

FormType (value: name) with FormTypeIdentity id:

| Value | Name | Id |
|---|---|---|
| 1 | Logon | C28ED9ADA21141B2AFC823B49DEFC8 |
| 2 | Work Queue | 2A81AD3C019C4FB896BC46D064C1BD |
| 4 | Take Activity | B2072CA724D44BD98D7A6074F5BBCD |
| 5 | Create New Job | E9AD122886DC4A96855F6CEB08F889 |
| 6 | Blank | 5A906A8B45244C20BAC1742D00A1FC |
| 7 | Header | 9A24D85476D04E57AB6A868BECEC39 |
| 8 | Take Activity Workspace | D783CF16D09D49E1A32071208BEF40 |
| 9 | Relative | 7D13DD774D7243F0BB1B8E24381693 |
| 10 | Multi-View | 137C067263A743B6A7B3DE5C3ACCFF |
| 11 | Entity | 2C387F4552594482913DF8829E4389 |
| 12 | Capture Scan CNJ | E345CF4552594482913DF8829E486E |
| 13 | Capture Document Scan | E7741A4552594482913DF8829E486E |
| 14 | Capture Folder Scan | E7932EBE2594482913DF8829E486EE |
| 16 | Capture Validation Activity | E7932EBE2594482913DF8829E486EE (same as Folder Scan as printed) |
| 17 | Capture Document Validation | 80486D4C5E35413D9D2174825D155A |
| 18 | Capture Document Verification | 610BCD734000444BB592DB3158DF04 |
| 19 | Capture Folder Validation | C617D16CC77446A2B560B13C693ACD |
| 20 | Capture Folder Verification | B4A662ADCD0448558176C17ACB2998 |
| 21 | Capture Verification Activity | 2145819B6CFC47B7813B930889D655 |
| 22 | Capture Document Review Activity | FB5E38B62F864978AABD62FD721872 |
| 23 | Capture Scan Activity | ACBE695D701047E590D2CCAC4FE07D |
| 26 | KFS Capture Scan CNJ | FF68332AA97041F9A3DE2CB5F3132E |
| 27 | ScanActivity Multi-View | F0F1A36CDD41491E984DC1AFEBFD4A |
| 28 | ValidationActivity Multi-View | EEB66DF9C7D9489794FA90D8FF9EC1 |
| 29 | DocumentReviewActivity Multi-View | 5B69809757564044BAE3E59CFDF205 |
| 30 | VerificationActivity Multi-View | CB7801033A9547D2A3A0FD33F0E3E3 |
| 31 | Folder Document Review | 7ADD48B94DF64380AAB5A8105D4226 |
| 32 | Document Document Review | 5BD04627E9E64DEFB9B46C157D8EA3 |
| 33 | Blank MFP | 2EAA108F2604F74D91577ED5B3D556 |
| 35 | MFP Scan CNJ | EE294291D4C0054C94D71E1B4A12D0 |

**Gotchas:** the FormTypeIdentity ids are printed with 30 hex characters, not the usual 32; they may be truncated in the docs. Verify against a live system before hard-coding.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/asset_type.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/packimport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/import_result_type.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/form_status.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/digital_signature_algorithm.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/form_type.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/form_type_identity.html

## Enumerations: variables
SimpleVariableType: 0 InvalidVariableType, 1 System, 2 Short, 3 Long, 4 Float, 5 Double, 6 Currency, 7 Date, 8 String, 9 ObjectInstance, 11 Bool, 14 Decimal, 16 DynamicComplex, 17 Byte, 8204 Complex, 32759 Folder, 32760 Document, 32761 Entity, 32762 NullableString, 32763 NullableDate, 32764 Checklist, 32766 XmlExpression, 32767 Xml.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/simplevariabletype.html

## Enumerations: audit log
AuditEntryCategory: 0 All, 1 Activity, 2 Capture, 3 Form, 4 Job, 5 JobScheduler, 6 Process, 7 ResourceManagement, 8 Security, 9 Package.
AuditEntryLevel: 0 All, 1 Info, 2 Warn, 3 Error.
AuditEntryType (value: name), values not contiguous:
-1 None; 0 LogOn; 1 LogOnFail; 2 CreateJob; 3 CreateJobFail; 4 LogOff; 6 GetActivity; 8 CancelActivity; 9 CancelActivityFail; 10 NewResource; 11 NewResourceFail; 12 ResourceModify; 13 ResourceModifyFail; 14 ProcessSave; 15 ProcessSaveFail; 16 ActivityComplete; 17 ActivityCompleteFail; 20 TerminateJob; 21 SuspendJob; 22 Reactivate; 42 JobComplete; 49 ResourceDeleted; 50 ProcessDelete; 52 OverdueActivity; 54 ScriptActivityFailed; 55 JobRecoverySucceeded; 56 JobRecoveryFailed; 88 AddedScheduleEntry; 89 DeletedScheduleEntry; 90 MapResourcesUpdated; 93 ModifiedScheduleEntry; 94 RetrieveScheduleEntry; 97 XmlRetrieveMap; 98 XmlSaveMap; 99 STNodeFailed; 102 ReassignActivityToResource; 106 BPRevertToPrevious; 107 DotNetObjectFailed; 108 WebServiceFailed; 109 ReassignLiveActivityToResource; 111 DelegationNew; 112 DelegationModified; 113 DelegationDeleted; 114 JobRestarted; 115 XmlObjectFailed; 118 DataAccessActivityFailed; 122 SynchActivityFailed; 123 SleepActivityFailed; 124 NodesActivityFailed; 125 HoldJob; 126 RollbackJob; 128 ResourceSkillUpdated; 129 ResourceSkillForProcessRemoved; 130 ResourceSkillRemoved; 131 AutomaticActivityAssign; 132 ActivityAllocated; 133 ActivitySaved; 134 SaveActivityFail; 135 JobUpgraded; 136 BusinessRuleReleased; 137 ProcessPropertyUpdated; 138 ActivityPropertyUpdated; 139 JobPropertyUpdated; 143 DeleteJob; 144 DeleteClassificationGroup; 145 DeleteExtractionGroup; 146 DeleteForm; 147 DeleteBusinessRule; 148 DeleteSkin; 149 DeleteDocument; 150 JobsUpgrade; 151 JobUpgradeFailed; 152 ArchiveJobFailed; 153 CaseReferenceUpdated; 154 PackageSaved; 155 PackageDeleted; 156 PurgeJobs; 157 ActivitiesReset; 158 ProcessRevertFail; 159 FormRevertFail; 160 CaptureSolutionSaved; 161 CaptureSolutionPublished; 162 CaptureSolutionDeleted; 163 FormSave; 164 FormSaveFailed; 165 FormDeleteFailed; 166 FormTemplateSave; 167 FormTemplateSaveFailed; 168 FormTemplateDelete; 169 FormTemplateDeleteFailed; 170 CustomServiceRelease; 171 CustomServiceDelete; 172 DeleteFolder; 173 QuickAppSaved; 174 QuickAppPublished; 175 QuickAppDeleted; 176 BusinessDataUpdated; 177 DeploymentServerAdded; 178 DeploymentServerUpdated; 179 DeploymentServerDeleted; 180 PackageDeployment; 181 PackageImport; 182 BusinessRuleSave; 183 ProcessRelease; 184 BusinessRuleSaveFail; 185 ProcessReleaseFail; 186 BusinessRuleReleaseFail; 187 PackageRollback; 188 PackageRollbackFail; 191 RetentionPolicyForms; 192 RetentionPolicyProcesses; 193 RetentionPolicyBusinessRules; 194 RetentionPolicyClassificationGroups; 195 RetentionPolicyExtractionGroups; 196 RetentionPolicyInternalUsers; 197 RetentionPolicyExternalUsers; 198 RetentionPolicyAuditLogEntries; 199 RetentionPolicyKCMPacks; 200 RetentionPolicyRetainDocuments; 201 RetentionPolicyRetentionChunkSize; 202 RetentionPolicyMaximumJobs; 214 RemoveFinishedJobs; 215 AuditEntriesRemoved; 216 DeleteQuery; 217 DeploymentScheduleDeleted; 218 DeploymentScheduleUpdated; 219 DeploymentScheduleAdded; 222 DeploymentScheduleExecuted; 223 AIGenerateItem; 224 AIExecutePrompt; 225 LocatorExecuted; 226 DeploymentScheduleExecutionFailed; 227 PredefinedDocumentTypeLocatorExecuted; 228 AccessCheckFailed; 229 GroupModified; 230 AclUpdated; 231 AIChatControl; 232 AddImportConnection; 233 UpdateImportConnection; 234 DeleteImportConnection; 235 AddMessageConnector; 236 UpdateMessageConnector; 237 DeleteMessageConnector; 238 AddImportSource; 239 UpdateImportSource; 240 DeleteImportSource; 241 QuickRPASaved; 242 QuickRPAPublished; 243 QuickRPADeleted; 244 QuickAIAgentSaved; 245 QuickAIAgentPublished; 246 QuickAIAgentDeleted.
(The docs list 125 HoldJob out of order, after 131; reordered here.)
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/audit_entry_category.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/audit_entry_level.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/audit_entry_type.html

## Enumerations: SPA packages
SpaPackageArtifactType: 0 Alert, 1 Asset, 2 BusinessRule, 3 Category, 4 ChecklistItem, 5 ChecklistTemplate, 6 ClassificationGroup, 7 Entity, 8 Event, 9 ExtractionGroup, 10 Folder, 11 Formatter, 12 Form, 13 GlobalVariable, 14 JobSchedule, 15 LocalisationString, 16 Lookup, 17 Navigation, 18 NoteType, 19 Package, 20 PdfGenerationProfile, 21 Persona, 22 Process, 23 Query, 24 RegularExpression, 25 Resource, 26 ScanVrsProfile, 27 SeparationProfile, 28 ServerVariable, 29 Site, 30 Skin, 31 Target, 32 Theme, 33 ThreadPool, 34 Variant, 35 WebService, 36 WorkAllocationRule, 37 WorkType, 38 HotKey, 39 DeviceSettings, 43 DocumentConversionProfiles, 45 CaptureControlLayouts, 47 CustomServices, 50 ImportConnection, 51 ImportSource, 52 OAuthServer, 53 DataModel. (No values 40-42, 44, 46, 48, 49.)

SpaPackageImportType:

| Value | Name | Behaviour |
|---|---|---|
| 0 | All Items And Package Definition | Imports the package definition and all items; item selections are ignored. If a same or higher version package definition already exists, neither the definition nor any of its items is imported |
| 1 | Items Only | Imports only the items, not the definition; item selections (where the API supports them) are applied |

**Gotchas:** with value 0, when the system already holds the same or a higher version of the package definition, neither the definition nor any of its items is imported; whether an error or warning is returned is not stated in the docs. Value 1 imports the items without the definition; the docs do not say whether that is the intended route when the definition already exists.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/spa_package_artifact_type.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/spa_package_import_type.html

## Enumerations: variable types and time periods
VariableBaseType: 0 Simple, 1 Complex, 2 XmlExpression.
VariableType: 0 Empty, 1 System, 2 Short, 3 Long, 4 Float, 5 Double, 6 Currency, 7 Date, 8 String, 9 ObjectInstance, 11 Bool, 14 Decimal, 16 DynamicComplex, 17 Byte, 2000 Array, 8204 Complex, 32759 Folder, 32760 Document, 32761 Entity, 32762 NullableString, 32763 NullableDate, 32764 Checklist, 32765 Text, 32766 XmlExpression, 32767 Xml. (Differs from SimpleVariableType: 0 is Empty not InvalidVariableType; adds 2000 Array and 32765 Text.)
Time period type (page vcperiodtype, titled "Resource Type" in the docs): 0 Days, 1 Hours, 2 Minutes, 3 Seconds.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/variablebasetype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/variabletype.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/vcperiodtype.html
