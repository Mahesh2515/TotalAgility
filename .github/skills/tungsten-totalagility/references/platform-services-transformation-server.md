# Platform services: Transformation server

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Chapter 1: About Transformation Server processes
- Chapter 1: Transformation Server pools
- Chapter 1: Partially completed activities
- Chapter 1: Stopping the Tungsten Transformation Server service
- Appendix D and E: Lock activity performance and CoreWorkerActivityOrder setting
- Appendix H: Performance counter usage (Core Worker and Export Worker background tasks)

## Chapter 1: About Transformation Server processes
Transformation Server (TS) runs the CPU-heavy automatic capture activities: Composite, Extraction, Classification, PDF Generation and Image Processing. It is a separate component so app and web servers stay responsive. Connects to TotalAgility by direct database access (SQL Server ADO.NET driver).
- Polling model: each TS periodically polls TotalAgility for new jobs (pull, not push).
- High-priority work: create the job with the `CreateJobAndProgress` API. It runs synchronously, executes all capture activities through TS as fast as possible, and stops at the first manual activity (for example Validation).
- TS uses all available slots for these pushed calls; reserved slots can be added to improve responsiveness, but they only guarantee immediate start. If every slot (including reserved) is busy, the call waits.
- Multiple TS instances can run; add or remove instances without reconfiguring TS or TotalAgility.
**Gotchas:** TS cannot process password-encrypted PDFs; decrypt them before they reach TS.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 1: Transformation Server pools
Use pools when activities differ widely in processing time, so small urgent jobs are not queued behind large batches (guide example: mail-room scans of 200-500 pages vs portal/mobile single claims).
- Design separate processes for urgent and long-running intake, then specify a Transformation Server pool on each TS-supported activity (for example PDF Generation, Composite).
- Example layout: Pool A (urgent portal/mobile), Pool B (mail room), Default Pool (processes activities regardless of the assigned pool).
- A TS instance belongs to only one pool; instances not assigned to a pool execute all activities regardless of pool.
**Gotchas:** pool choice is a design-time property of the activity, so solution design and server topology must agree. Whether a hosted cloud tenant can request pools is not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 1: Partially completed activities
With partial completion enabled on a TS activity (Composite, Extraction, Classification, PDF Generation), TS tells TotalAgility as soon as one document in a folder is fully processed, so it can move on before the rest of the folder is done.
**Gotchas:** for an activity using the "Partial completion" property, TS does not run folder structure validation logic. Property details are in the Advanced Studio Help.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Chapter 1: Stopping the Tungsten Transformation Server service
Normal stop: stops taking new work from the Core Worker, finishes running activities for a limited time (usually under two minutes), then interrupts and suspends anything unfinished, then stops. Activities interrupted this way end up suspended.
| Command | Effect |
|---|---|
| sc start TungstenTransformationServerService | Standard start |
| sc stop TungstenTransformationServerService | Standard stop (limited grace time) |
| `sc control TungstenTransformationServerService 186` | Custom stop: takes no new work, finishes all current work for an indefinite time, then stops |
| sc pause TungstenTransformationServerService | Pause: finishes current activities, takes no new ones, goes idle but does not exit |
| sc continue TungstenTransformationServerService | Resume taking new activities |
**Gotchas:** with command 186 the service may never end if a background process hangs; 24-hour timeouts are likely to end non-responsive processes, otherwise use the standard stop. The guide's table misspells the service name in one row (`TungstenTransformationServerSerive`). Diagnosing suspended capture activities after a maintenance stop: check whether TS was stopped normally.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix D and E: Lock activity performance and CoreWorkerActivityOrder setting
The Core Worker (and Transformation Server, which reads the same setting from its own config) picks up and locks automatic activities in an order set by the appSetting `CoreWorkerActivityOrder`:
| Value | Order |
|---|---|
| 0 `ActivityPriority` | Activity priority |
| 1 `ActivityDueDate` | Activity due date |
| 2 `ActivityPriorityDueDate` | Activity priority, then due date |
| 3 `ActivityDueDatePriority` | Activity due date, then priority (default) |
| 4 `JobPriority` | Job priority |
| 5 `JobDueDate` | Job due date |
| 6 `JobPriorityDueDate` | Job priority, then due date |
| 7 `JobDueDatePriority` | Job due date, then priority |
Change it in the Configuration Utility (**Core Worker settings** tab; the utility is on the installation media and must be copied to the server) or the config file.
Performance: for 5 or 7 run `Create_Job_Expected_Finish_Time_Index.sql` (installed but not executed, in the TotalAgility DatabaseScripts\SQL Server folder) to index `LIVE_ACTIVITY`. For job priority plus expected finish time, add index `IDX_JOB_PRIORITY` on the JOB table (`PRIORITY`, `EXPECTED_FINISH_TIME`, include `JOB_ID`).
**Gotchas:** activity and job priority and due dates set in process design only drive automatic-activity throughput according to this server setting. It is changed on the server (Configuration Utility or config file); whether and how it can be changed for a hosted cloud tenant, and what the cloud uses beyond the default, is not stated in the docs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf

## Appendix H: Performance counter usage (Core Worker and Export Worker background tasks)
Windows performance counters measure KPIs of the Core Worker and Export Worker; read them live in Windows Performance Monitor. They install automatically with the CoreWorker Service and Export Service and uninstall when the Tungsten TotalAgility Core Worker / Export Worker services are stopped. Treat them as indicative, together with logging and monitoring. Background reading: Features Guide (**System** > **System settings** > **System** > **Thread pools**) and Architecture Guide.
| Counter | Meaning | Services | Action on bad readings |
|---|---|---|---|
| Locked automatic activities | Automatic activities taken from the database to execute; equals `MaximumNumberOfActivitiesToLock` in the CoreWorker config (factory value 32); should sit at max under load, dips suggest contention, overload or network issues | Core Worker, Export Worker | If queues are slow, lower `MaximumNumberOfActivitiesToLock` and/or raise thread pool size |
| Worker tasks taken | Job-related worker tasks due, per type, run in the job and process-activities thread pools (sizes in System settings) | Core Worker | Consistently high: try larger thread pool (experiment) |
| Active threads/Thread pools | Active threads per Core Worker thread pool | Core Worker | Consistently high: scale horizontally or vertically |
| Items/Thread pool queue | Items queued waiting for a thread | Core Worker, Export Worker | Consistently high: scale |
Worker task types (the Core Worker's background jobs): Archive Jobs Worker, Create Exceptions Worker, Create Jobs Worker, Evaluate Jobs Worker, Process Activity Worker, Process Capture Timeouts Worker, Process State Actions Worker. Some, such as the Archive Jobs Worker, run on a configurable schedule; their counter should follow that schedule. The guide does not explain each worker's function or where the schedule is set.
Performance logging: in `Agility.Server.Core.WorkerService.exe.config` and `Agility.Server.Core.ExportService.exe.config` set `<add key="PerformanceLoggingEnabled" value="false"/>` to true and uncomment the `<system.diagnostics>` trace listener (example `TALog`, `c:\temp\TALog.txt`). Performance Monitor samples every second; the log gives more detail. Turn it off afterwards because the log grows.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
