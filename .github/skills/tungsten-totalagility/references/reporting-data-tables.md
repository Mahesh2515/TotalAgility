# Reporting data: Tables

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- TotalAgility (main database) tables for Tungsten Analytics: scope and conventions
- Categories and resources: CATEGORY, AW_RESOURCE
- Logons and audit: AW_LOGGEDON_USER, AUDIT_LOG
- Process definitions: BUSINESS_PROCESS
- Live activities (work queue items): LIVE_ACTIVITY, LIVE_ACTIVITY_RESOURCE
- SLA (RAG) status columns on activities and jobs
- Live jobs: JOB
- Activity history, milestones and states (live jobs): JOB_HISTORY, JOB_MILESTONES, JOB_STATE_HISTORY
- Finished jobs: FINISHED_JOB, FINISHED_JOB_HISTORY, FINISHED_JOB_MILESTONES, FINISHED_JOB_STATE_HISTORY
- Work types and their field values: Work_QUEUE_DEFINITION, Work_QUEUE_DEFINITION_FIELD, LIVE_Work_QUEUE_DEFINITION, FINISHED_JOB_META_DATA

## TotalAgility (main database) tables for Tungsten Analytics: scope and conventions
The Tables guide describes the TotalAgility database tables and fields that Tungsten Analytics for TotalAgility uses: categories, resources, logons, audit log, process definitions, live activities, live and finished jobs, job history, milestones, states and work types.
| Item | Stated rule |
|---|---|
| Time zone | all date and time values are in the application server's time zone |
| Constraints | the TotalAgility database contains no foreign key constraints; the guide states no join rules (matching on shared ID columns such as `JOB_ID`, `PROCESS_ID` + `VERSION`, `RESOURCE_ID` is an inference) |
| Deployment | the tables are for TotalAgility on-premise use only; no database access in the TotalAgility Azure environment |
| ID columns | IDs are Binary(16) values (for example `JOB_ID`, `PROCESS_ID`, `RESOURCE_ID`, `CATEGORY_ID`) |
| BIT columns | SQL Server packs up to eight BIT columns into one byte (7 or 8 BIT columns = 1 byte, 9 = 2 bytes) |
| Copying code | if you copy code from the guide, adjust the line breaks |
Live vs finished data: `JOB` holds live jobs, and also finished jobs if archiving is not enabled. If archiving is enabled and the process's history-recording setting is on, a completed or terminated job moves to `FINISHED_JOB`. History, milestones, state history and work-type values of finished jobs are in the matching FINISHED_JOB_ tables; the guide states the move condition only for `FINISHED_JOB`. With archiving on, live and finished jobs therefore sit in separate tables.
**Gotchas:** the guide's chapter list also names a database schema diagram (chapter 2); see the Gaps section for what survived the conversion.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## Categories and resources: CATEGORY, AW_RESOURCE
| Table | One row is | Key columns |
|---|---|---|
| `CATEGORY` | a category defined in TotalAgility | `CATEGORY_ID` (key), `NAME`, `DESCRIPTION`, parent category ID (NULL if no parent), last modifier resource and date |
| `AW_RESOURCE` | a user, group or role | `RESOURCE_ID` (key), `CATEGORY_ID`, `RESOURCE_NAME`, `RESOURCE_TYPE`, `EMAIL_ADDRESS`, `SUPERVISOR_ID`, `SECURITY_LEVEL`, skill level min/max, managerial level, cost columns (`UNIT_TYPE`, fixed and unit charge rates), `START_DATE`, `END_DATE`, `PERSONA_ID`, `PHONE_NUMBER`, `IS_LOCKED_OUT`, `PASSCODE` |

`RESOURCE_TYPE` values: Internal User = 0, Group = 3, Role = 6, Floating Role = 8, External User = 32.
Level scales: `SECURITY_LEVEL` and skill levels 1 to 10, 1 highest; managerial level 1 to 99, 1 highest, 99 = not a supervisor. `UNIT_TYPE`: Days = 0, Hours = 1, Minutes = 2, Seconds = 3.
**Gotchas:** `AW_RESOURCE` also holds `PASSWORD` (for internal use), `PASSCODE`, `SECURITY_KEY` (used by Capture Client) and lockout data (the guide marks password and security key as internal use).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## Logons and audit: AW_LOGGEDON_USER, AUDIT_LOG
| Table | One row is | Key columns |
|---|---|---|
| `AW_LOGGEDON_USER` | a current logon session (concurrent users count) | `SESSION_ID`, `RESOURCE_ID`, logon protocol, logon time, last access time, authentication provider ID (only relevant with Federated Security), `STATE`, `RESET_TOKEN` |
| `AUDIT_LOG` | an audit entry (the guide: all-day logon details of each user) | `AUDIT_ID`, `AUDIT_TIME`, `AUDIT_TYPE` (possible types are in the `AUDIT_TYPE` table), `RESOURCE_ID`, resource name, description, target process ID and target resource ID (only for specific audit types), `SOURCE_IP` |

Logon protocol values: 5 Ide, 7 Internet, 8 TransformationIde, 10 Device.
`STATE` values: 0 LoggedOn, 1 AwaitingSecurityAnswersForForgottenPassword, 2 AwaitingChangePassword, 3 AwaitingChangeForgottenPassword, 4 AwaitingSecurityAnswersDefinition, 5 AwaitingSecurityAnswers, 6 AwaitingPasscode, 7 LockedOut.
**Gotchas:** the `AUDIT_TYPE` lookup table itself is not described in the guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## Process definitions: BUSINESS_PROCESS
One row per process map version (key `PROCESS_ID` + `VERSION`). Jobs and activities carry the same process ID and version columns (joining on them is an inference; the docs state no relationships).
| Column group | Columns and values |
|---|---|
| Identity | `PROCESS_ID`, `VERSION`, `PROCESS_NAME`, `CATEGORY_ID`, `DESCRIPTION`, `CREATOR`, `CREATION_DATE`, `CHANGE_DATE`, `LATEST_VERSION` (bit), `LOCKED_BY` |
| Type | `PROCESS_TYPE`: BusinessProcess = 0, CaseDefinition = 1, CaseFragment = 2, BusinessRule = 5 |
| Status | `STATUS`: Saved = 0, Deleted = 1, Released = 2, Awaiting = 3, New = 4 |
| Work allocation | allocation algorithm (name rebuilt from a line-wrapped PDF, verify in the database: ALLOCATION_ALGORITHM): First Found = 0, Cost = 1, Skill = 2, Speed = 3; `PRIORITY` 1 (highest) to 10 |
| Archiving / reporting | archive-finished-jobs bit (name rebuilt from a line-wrapped PDF, verify in the database: ARCHIVE_FINISHED_JOBS; move job to the Finished database on completion); ARCHIVE_TO_PI bit (use the job for reporting); is-capture-process flag (name rebuilt from a line-wrapped PDF, verify in the database: IS_CAPTURE_PROCESS; lets Tungsten Analytics for TotalAgility reports filter on capture processes); reporting tag ID (lets Tungsten Analytics for TotalAgility apply a custom filter) |
| SLA and cost | target duration in seconds; SLA status threshold seconds for thresholds 2 to 5; `EXPECTED_COST`; `BUDGET`; dynamic budget variable; `MILESTONE` and milestone scope (0 process or case fragment, 1 case definition and its fragments) |
| Case | action when case completes (name rebuilt from a line-wrapped PDF, verify in the database: ACTION_WHEN_CASE_COMPLETES): Leave Jobs = 0, Terminate Jobs = 1; associated case process ID; completion event map ID |
| Other | straight-through (synchronous) flag (name rebuilt from a line-wrapped PDF, verify in the database: STRAIGHT_THROUGH), capture-enabled flag (initializes from scan), document container flag, `POOLID` (thread pool), `DEFINITION_ID` (work type), notification email subject/content/URL text and variable IDs, design-time settings XML (name rebuilt from a line-wrapped PDF, verify in the database: DESIGN_TIME_SETTINGS; annotations, attachments, pools, layout, zoom), folder structure XML (name rebuilt from a line-wrapped PDF, verify in the database: FOLDER_STRUCTURE; virtual folders and index data fields), `SCORE_RULE` (predictive model XML), `SETTINGS_XML` (capture and retention policy settings), `VALID_FROM`, `VALID_TO`, `CNJ_FORM_NAME`, `CNJ_FORM_ID` (Create new job form) |
| Notifications and triggers | `SEND_EMAIL` (email usable resources when an activity becomes pending), `EMAIL_TO` (Group Address = 0, Group Member Address = 1), flag to append the associated file to notifications; bit flags for configured budget, duration and milestone triggers, floating roles and milestones (`HAS_MILESTONES` and others whose names are split in the PDF) |
| Other bits | process owner resource ID, flag that the process can be a skin template, help text, variable-ID prefix flag, store-variable-history flag (description garbled, see Gaps), finish-time variable ID (expected duration from a variable when not using milestone or time settings) |
**Gotchas:** `FORM` and `FORM_SECTIONS` are redundant; `TRANSACTIONAL` is not currently used.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## Live activities (work queue items): LIVE_ACTIVITY, LIVE_ACTIVITY_RESOURCE
| Table | One row is | Key |
|---|---|---|
| `LIVE_ACTIVITY` | an activity (manual or automatic) waiting to be or being performed | `JOB_ID` + `EMBEDDED_PROCESS_COUNT` (process level; 0 = parent process) + `NODE_ID` (activity within the process) + `SUB_NODE_ID` (controls concurrent access) |
| `LIVE_ACTIVITY_RESOURCE` | a resource that can perform an activity (same four-part key + `RESOURCE_ID`) | `STATUS` says whether the resource is excluded; assigned resource ID helps retrieve work for floating roles |

`ACTIVITY_STATUS` values: Pending = 0, Taken = 1, Suspended = 3, Locked = 4, OnHold = 7, AwaitingEvent = 8, AwaitingAllocation = 9, Saved = 10. The previous status column uses the same values.
Other useful `LIVE_ACTIVITY` columns: `NODE_NAME`, `PROCESS_ID`, `PROCESS_NAME`, `VERSION`, `AUTOMATIC`, `DELEGATED` (activity appears in the work queues of both resources), `DUE_DATE`, `PENDING_TIME`, `TAKEN_TIME`, `PRIORITY` (1 highest to 10), `SKILL`, `SECURITY`, performing resource ID, `EXPECTED_COST`, `FIXED_COST`, `POOLID`, `MACHINE_ID` (name in `MACHINE_NAMES`), `UNIQUE_ID`, `SAVED_ACTIVITY` (saved data when the activity is assigned to more than one user), `ASSOCIATED_FILE` (form name of a generated Take Activity or Multiview Activity form), data process ID (for a subjob activity, the subjob's process ID), expected duration in seconds, monitoring due date (next check whether the activity is overdue), advanced-workflow-rules flag (for example concurrent activity assignment). `LIBRARY` and the offered resource / `OFFERED_TIME` columns are redundant.

Activity type codes (runtime `TYPE`; design-time type uses the same capture and core codes plus custom node codes):
| Group | Codes |
|---|---|
| Capture | Extraction = 131085, Classification = 131086, PDF Generation = 131088, Scan = 131089, Validation = 131090, Verification = 131091, Document Review = 131092, Image Processing = 131093, Composite = 131094 |
| Core | Manual = 1, VB Script = 32, Create New Job = 128, .NET = 4096, Web Service = 8192, XML = 131072, C Sharp = 131074, VB.NET = 131076, Data Access = 131077, Synchronization = 131079, Sleep = 131080, Job Owner = 131081, Job Variables = 131082, Resource Info = 131084, ManualSignDocActivity = 131095 (runtime list only) |
| Custom nodes (design-time type) | Loop Activity = 32, Expression Activity = 33, SharePoint Create Site = 34, Sharepoint Create Folder = 35, SharePoint AddItem = 36, SharePoint UpLoader = 38, SharePoint MoveItem = 39, SharePoint GetDocument = 40, Business Rule = 101, Email Activity = 102, RESTful web service = 104, Doc Generation = 105, Dynamics CRM = 106, Ready For Review = 107, CMIS Get Document = 110, Content Manager Create Folder = 111, Content Manager Add Document = 112, CMIS Add Document = 113, CMIS Update Document = 114, Content Manager Get Document = 115, CMIS Create Folder = 116, CMIS Check In Document = 117, CMIS Cancel Checkout Document = 118, CMIS Find Document = 119, Exchange Server Get Attachments = 120, Capture Delete = 121, Capture Export = 122, RPA = 125, Transfer Activity = 126, Document State = 127, Document Received = 128, Accept Document = 129, Add Document Type = 130, SignDoc = 131 |
**Gotchas:** at runtime every activity implemented as a custom node has `TYPE` 4096. The design-time type list assigns 32 to both VB Script and Loop Activity, and 128 to both Create New Job and Document Received; how to tell these apart is Not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## SLA (RAG) status columns on activities and jobs
`LIVE_ACTIVITY`, `JOB` and `FINISHED_JOB` carry `SLA_STATUS2_DATE` to `SLA_STATUS5_DATE`; `BUSINESS_PROCESS` carries the threshold offsets in seconds.
| Comparison (live: current date/time; finished job: finish date/time) | Status |
|---|---|
| before `SLA_STATUS2_DATE` | Green |
| between `SLA_STATUS2_DATE` and `SLA_STATUS3_DATE` | Amber |
| between `SLA_STATUS3_DATE` and `SLA_STATUS4_DATE` | Red |
| between `SLA_STATUS4_DATE` and `SLA_STATUS5_DATE` | Black |
The default colours can be overridden in **System Settings**, **Process** tab, process node colours setting, so check there before hard-coding colours. `START_TIME` is the time SLA calculations are measured from and defaults to `CREATION_TIME`.
**Gotchas:** the activity table header names five statuses (Green / Amber / Red / Black / Purple), but no column for Purple is described.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## Live jobs: JOB
One row per live job (and per finished job when archiving is not enabled). Key `JOB_ID`.
| Column group | Columns and values |
|---|---|
| Identity and lineage | `PROCESS_ID`, `PROCESS_NAME` (or skin name), `VERSION`, `CATEGORY_ID`, `ROOT_JOB_ID` (parent job ID for both parent and subjob), associated case ID (case fragment: the case's job ID; normal job: its own ID), owner process ID, `SKIN_ID`, work type ID (name rebuilt from a line-wrapped PDF, verify in the database: WORK_QUEUE_DEFINITION_ID) |
| `TYPE` | Normal = 0, Case = 1, Associated Job = 2, Subjob = 3 |
| `JOB_STATUS` | Active = 0, Completed = 1, Terminated = 2, Suspended = 3, Pending Completion = 4, Locked = 5, Ready For Evaluation = 6, On Hold = 7, Awaiting Completion = 8, Awaiting Case Completion = 9, Awaiting Completion Terminated = 10, Awaiting Case Completion Terminated = 11 |
| `RAISED_BY` (how the job was created) | Normal Job, None = 0, Server Exception = 1, Process Exception = 2, Trigger = 3, Alert = 4, Document Set = 5 |
| Times | `CREATION_TIME`, `START_TIME`, `FINISH_TIME`, expected finish time, `HOLD_TIME`, activation time (reactivated), last modified date (name rebuilt from a line-wrapped PDF, verify in the database: LAST_MODIFIED_DATE) |
| People | `CREATOR`, `JOB_OWNER_ID` (both resource IDs in `AW_RESOURCE`), checked resource ID |
| Cost and SLA | `EXPECTED_COST`, `BUDGET`, `SPEND_SO_FAR`, cost and duration overrun flags (set by the monitor), SLA status dates, `SCORE` (predictive score, for example used in a decision node) |
| Business data | `STATE` (blank or one of the states defined in the process; a job has a single state), `JOB_SOURCE` (custom value such as Email, Fax, Phone, typically set as the first step), `CUST_DATA`, `LANGUAGE` (multi-site; NULL with one site), reason for hold, exception code |
| Quality control | assessed for / selected for checking and sampling flags |
| Other | `PRIORITY` (the job's priority), `EMBEDDED_PROCESS_COUNT` (level of embedding of the process), origin server ID, archive flag (move the job from `JOB` to `FINISHED_JOB` on completion; name rebuilt from a line-wrapped PDF, verify in the database: ARCHIVE_FINISHED_JOB), `MACHINE_ID` (not currently used) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## Activity history, milestones and states (live jobs): JOB_HISTORY, JOB_MILESTONES, JOB_STATE_HISTORY
| Table | One row is | Key columns and measures |
|---|---|---|
| `JOB_HISTORY` | one completed (or cancelled / suspended) activity | `JOB_ID`, embedded process count, `NODE_ID`, `NODE_NAME`, `ACTIVITY_TYPE` (codes as the `TYPE` column of `LIVE_ACTIVITY`), `SET_TIME` (+ milliseconds), `RESOURCE_ID`, `PERFORMED` (Completed = 1, Terminated = 2, Final Node complete = 3), `COST`, `EXPECTED_COST`, target time in seconds, time pending on the work queue in seconds, time spent in seconds, working time spent, `DUE_DATE`, `OVERRUN`, `OVERDUE`, destination node after decision, subjob IDs, `PROCESS_ID`, `PROCESS_NAME`, `VERSION` |
| `JOB_MILESTONES` | one milestone of a job | `JOB_ID` + `MILESTONE`; target finish time, actual date time achieved, last updated |
| `JOB_STATE_HISTORY` | one state reached by a job | `JOB_ID`, `PERFORMED_TIME`, `RESOURCE_ID` (who caused the change), `STATE` |
`OVERDUE` is a computed bit: 0 when `DUE_DATE` is NULL or not before `SET_TIME`, 1 when `DUE_DATE` is before `SET_TIME`.
**Gotchas:** for a row that represents a subjob, the working-time-spent column is described as the total cost of all items within the subjob. `MACHINE_ID` is not currently used here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## Finished jobs: FINISHED_JOB, FINISHED_JOB_HISTORY, FINISHED_JOB_MILESTONES, FINISHED_JOB_STATE_HISTORY
Archive copies of the live tables with a few extra denormalised columns. The guide says a job moves to `FINISHED_JOB` when it is completed or terminated, if archiving is enabled and the process's history-recording setting is on; for the other three tables it says only that they hold the completed activities, milestones and state of a finished job.
| Table | Differences from the live table |
|---|---|
| `FINISHED_JOB` | `JOB_STATUS` only Completed = 1 or Terminated = 2; adds `JOB_PERCENT` (progress percentage defined per state, value of the state at completion), `SPEND`, working duration in days (business calendar), `OWNER_NAME`, resource name of the creator, origin server name; SLA dates are a copy of the job SLA dates compared with the finish time |
| `FINISHED_JOB_HISTORY` | adds `RESOURCE_NAME`, `MACHINE_NAME` and `FORM` (XML of the form associated with the activity); its `ACTIVITY_TYPE` list gives only the capture and core codes (no custom-node codes, no ManualSignDocActivity), and it does not list the internal-use, dependency, performing-resource and advanced-workflow-rules columns of `JOB_HISTORY` |
| `FINISHED_JOB_MILESTONES` | same columns as `JOB_MILESTONES` |
| `FINISHED_JOB_STATE_HISTORY` | adds `RESOURCE_NAME` |
**Gotchas:** for a finished job the predictive `SCORE` can only be evaluated once the job is restarted and moved back to live jobs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf

## Work types and their field values: Work_QUEUE_DEFINITION, Work_QUEUE_DEFINITION_FIELD, LIVE_Work_QUEUE_DEFINITION, FINISHED_JOB_META_DATA
Work types store up to 30 fields per job in fixed columns `FIELD1VALUE` to `FIELD30VALUE`; the field definition table tells you which column holds which field.
| Table | One row is | Key columns |
|---|---|---|
| `Work_QUEUE_DEFINITION` | a work type | `DEFINITION_ID`, `CATEGORY_ID`, `CHANGE_DATE`, work type name, `META_DATA` (internal) |
| `Work_QUEUE_DEFINITION_FIELD` | one field of a work type | `DEFINITION_ID`, `FIELD_POSITION` (1 to 30; position N means the runtime value is in column FIELDNVALUE), `FIELD_NAME`, `FIELD_SCOPE`, `FIELD_TYPE`, default value (defined in TotalAgility Advanced Studio), display name |
| `LIVE_Work_QUEUE_DEFINITION` | the work type values of one live job | `JOBID`, `DEFINITION_ID`, work type name, `UPDATE_ID`, `FIELD1VALUE` to `FIELD30VALUE` (NVarchar(100)) |
| `FINISHED_JOB_META_DATA` | the work type values of one finished job | `JOB_ID`, work type name (no `DEFINITION_ID` column is listed), `UPDATE_ID`, `FIELD1VALUE` to `FIELD30VALUE` (NVarchar(100)) |

`FIELD_SCOPE`: 0 = one value shared by the case definition and its fragments; 1 = each case fragment has its own value. `UPDATE_ID` holds the case fragment job ID for scope 0, the case job ID for scope 1, and (finished table) the job ID when cases are not used.
`FIELD_TYPE` values: System = 1, Short = 2, Long = 3, Float = 4, Double = 5, Currency = 6, Date = 7, String = 8, Dispatch = 9, Bool = 11, Variant = 12, Decimal = 14, Byte = 17, Array = 2000, Complex = 8204, Xml = 32767, XmlExpression = 32766, Text = 32765, Checklist = 32764, NullableDate = 32763, NullableString = 32762, Entity = 32761, Document = 32760, Folder = 32759.
To report on a work type field: find its `FIELD_POSITION` in `Work_QUEUE_DEFINITION_FIELD` by `DEFINITION_ID` and `FIELD_NAME`; position N means the runtime value is in column FIELDNVALUE of the live work type table row for that `DEFINITION_ID` and job (stated in the docs). Reading the same column from `FINISHED_JOB_META_DATA` (on `JOB_ID`) for finished jobs follows from its column descriptions; because that table has no `DEFINITION_ID`, getting the definition for a finished job (through the work type name, or the work type ID on `FINISHED_JOB`) is Not stated in the docs.
**Gotchas:** a work type can contain a maximum of 30 fields. All values are stored as NVarchar(100) strings whatever the field type. The job key column is `JOBID` in the live table and `JOB_ID` in the finished table. The `DEFINITION_ID` column of `BUSINESS_PROCESS` and the work type ID on `JOB` link processes and jobs to a work type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityTables_EN.pdf
