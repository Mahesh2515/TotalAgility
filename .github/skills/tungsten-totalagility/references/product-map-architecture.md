# Product map: Architecture

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Architecture overview: tiers and components
- Real Time Transformation Service (RTTS)
- Core Worker Service: system tasks and thread pools
- Integration Server (from the Architecture Guide)
- Transformation Server internals
- Ports and protocols (internal components)
- Custom forms (custom HTML/JS pages)
- Scaling, resiliency and deployment options
- Docker container deployment
- Business continuity and disaster recovery
- Safe scripting (code access security) in multi-tenancy and Azure
- Cookies used by TotalAgility
- Preface and guide scope

## Architecture overview: tiers and components
The Architecture Guide covers on-premise, on-premise multi-tenancy and Azure deployments.

| Component | What it does |
|---|---|
| Web tier (SDK Services) | Fully documented API set. No business logic; every call is forwarded to Core Services. |
| App tier (Core Services) | Connects to the database and holds the business logic. Combined Web/App: Core Services sit on the web server and SDK-to-Core calls are in memory. Split Web/App: Core Services on a separate Application server. |
| CoreWorker Service | Runs background system tasks (Perform Auto Activities, Evaluate Jobs, and so on). Runs on the Application server. |
| Transformation Service | Polls the database for automatic capture activities: image processing, separation, classification, extraction, PDF generation. CPU intensive; must run on a dedicated server unless in Real Time Transformation Service mode. |
| Reporting Service | ETL: Reporting Staging database to Reporting Main database. CPU intensive; dedicated server recommended. Installed by default with Application server services. |
| License Service | Decrements user and volume license counts. |
| Streaming Service | Import/export of packages in Advanced Studio. A Windows service because IIS caps a stream at 2 GB. Runs on the web server; in split web/app on both tiers. |
| (Import) Message Connector | Imports documents through configured import connectors. Installed as part of the Application server. |
| Export Service | Exports documents to the customer's store; afterwards the documents can be removed from the main database. Export activities run in the Export service, not Core Worker. |
| Tungsten Web Capture Service (client side) | Image processing, bar code and patch code detection, file import from disk, image normalization. |

- Database: SQL Server is the supported database. On-premise and on-premise multi-tenancy support SQL Server authentication (separate users per tenant database; separate Live, Dev and Reporting schemas per tenant database; recommended for higher security in multi-tenancy) or Windows authentication (one Windows service account for all tenant databases; separate Live, Dev and Reporting databases per tenant).
- Databases used: Main and Archive, Document Repository, Reporting Staging, Reporting Main (Tungsten Analytics databases extra).
- Collation: case-sensitive or accent-insensitive server default collation is not supported; use case-insensitive, accent-sensitive, for example `SQL_Latin1_General_CP1_CI_AS`.
- Architecture: suite of stateless WCF.NET services; state lives in the relational database, so any node in a farm can service a request.
**Gotchas:** Which components a cloud tenant runs is not stated in this guide beyond the Azure notes recorded in other topics; the cloud tenant does not administer servers.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Real Time Transformation Service (RTTS)
A special install mode giving synchronous classification and extraction with documents held in memory (data can be persisted to the document repository afterwards). Aimed at mobile/capture APIs.
- Transformation Server in this mode does not poll for pending capture activities; it is used only for synchronous processing.
- Can preload specific Transformation projects.
- Bypasses folder and document structure validation rules.
**Gotchas:** RTTS APIs only work when TotalAgility is installed in RTTS mode; they fail on a normal installation.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Core Worker Service: system tasks and thread pools
Core Worker runs non-capture system (worker) tasks at intervals set in System Settings in Advanced Studio. Each due task is queued on a thread pool; automatic activities run asynchronously in the Auto Activities thread pool.

In-memory (cached) system tasks can run concurrently on several Core Worker servers: Perform Auto Activities, Evaluate Jobs, Archive/Delete Items, Ingest, Create Exceptions, Create Jobs, Process Activities, Process State Actions. Non-cached tasks (polled from the database, for example Monitoring and Job scheduling) cannot run concurrently across servers.

| System task | What it does |
|---|---|
| Job Scheduling | Creates jobs for active schedules at due date; deletes schedules past end date or job count; reactivates jobs on hold. |
| Archive/Delete Items | Queues `ArchiveJobTask` (archive jobs), `DeleteItemTask` (delete items such as jobs, documents, processes) and `TerminateJobTask` (completely terminate jobs) to the custom thread pool. |
| Create Exceptions / Create Jobs | Queue `CreateExceptionTask` / `CreateJobTask`. |
| Monitoring | Overrun activities, job cost and duration, overdue activities, underutilized resources, document storage limits in Azure. Raises EXP0001 Resource Inactive, EXP0013 Activity Due, EXP0006 Activity Overrun, EXP0004 Job Cost Overrun, EXP0005 Job Duration Overrun; Storage Limit (Database and Capture Documents; Azure only, no code defined). |
| Perform Auto Activities | Locks a set number of non-capture automatic activities, queues them, resets timed-out ones. |
| Process Activities | Queues a `ProcessActivityTask` per manual activity (SignDoc, TCM Compose/Distribute, notifications, resource exceptions, work allocation). |
| Process Session Timeouts | Logs users off after the system session timeout. |
| Process State Actions | Queues `ProcessStateActionTask` (state action of type job creates jobs; of type event runs the business event and any alert task). |
| KM and Xerox FtpFetch | Fetches MFP files. |
| Ingest | Queues `IngestSystemTask` to import messages from connectors. |
| Capture Data Clean Up | Deletes capture documents/folders marked for removal. |
| Process Capture Timeouts | Queues `CaptureBatchTask` (uploads timed-out batches). |
| Device Management Cleanup | KFS clean-up on non-integration-server deployments. |
| Evaluate Jobs | Queues `EvaluateJobTask` (evaluates new jobs, retries failed evaluation). |
| Retention Policy | Queues delete tasks per retention policy (deletes Job, Form, Process, Skin, Business Rule, Classification Group, Extraction Group, internal/external user, Audit log, Document, TCM Pack). |
| License Monitoring | Checks usage per license type; raises EXP0035 on over-usage. |
| Upgrade Job | Queues `UpgradeJobsTask` to upgrade jobs to the latest process version. |

- `ArchiveJobTask` moves completed/terminated jobs from live to archive database when server setting `ArchiveFinishedJob` is on.
- Lock order: default is activity due date then priority; change with app key `CoreWorkerActivityOrder` in the CoreWorker config. If ordering by job priority then expected finish time, add index `IDX_JOB_PRIORITY` on JOB (PRIORITY, EXPECTED_FINISH_TIME) INCLUDE (JOB_ID). Same config settings apply to Transformation Server.

Tuning settings (keep defaults unless needed; settings are coupled):

| Setting | Meaning | Default |
|---|---|---|
| Thread pool size for automatic activities | Max concurrent automatic activities. On-premise: Advanced Studio **System settings** > Thread pools > **Automatic Activity**. Multi-tenant and Azure: `AutoActivitiesThreadPoolSize` in `Agility.Server.Core.WorkerService.exe.config` (not tenant-configurable). | Not stated |
| `CoreWorkerMaxAutoActivityThreadPoolSize` | Max automatic activities queued for the thread pool | queue limit 100 |
| System task interval for Perform Auto Activities | How often the Core Worker polls the database for automatic activities | Not stated |
| `MaximumNumberOfActivitiesToLock` | Activities locked per Auto Activities run | 16 |
| `CoreWorkerIntervalInseconds` | Poll interval for in-memory system tasks | Not stated |
| `CoreWorkerDBIntervalInSeconds` | Poll interval for database system tasks | Not stated |
| `CoreWorkerWorkQueueSize` | System tasks fetched per database poll | Not stated |
| `NoAutoActivitiesFoundIntervalInSeconds` | Integration Server wait when no auto activities found | 10 seconds |

- Custom job thread pools: add entries (attributes Id, Size, WorkerTasks as a comma-separated list) to a JobThreadPools element under the CoreWorker element in `Agility.Server.Core.WorkerService.exe.config`. IDs unique; a worker task may be in only one pool, and every worker task must be in some pool, otherwise Core Worker logs an error and refuses to start. Clean install default pool has 4 threads. On upgrade the thread count is taken from the job thread pool size that was set in the designer, and custom pools set earlier (manually or with the configuration utility) are kept.
- Performance counters exist for KPIs (see Administrator's and Installation guides).
**Gotchas:** In multi-tenant and Azure, thread pools are not tenant-specific and cannot be set in Advanced Studio. Raising `MaximumNumberOfActivitiesToLock` alone only fills the queue; raise thread pool size and queue size together.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Integration Server (from the Architecture Guide)
- TotalAgility Integration Server executes only the Perform Auto Activities and Ingest system tasks, in memory, for its assigned tenant on an On-Premise Multi-Tenant or Azure server; it does not update due dates for those tasks on the server.
- When it finds no activities it waits `NoAutoActivitiesFoundIntervalInSeconds` (default 10 seconds, set in the Configuration Utility) before trying again.
- Device Management Cleanup (KFS clean-up) runs only on non-integration-server deployments.
**Gotchas:** Install, networking and connectivity details of Integration Server are not in this guide.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Transformation Server internals
| Part | Role |
|---|---|
| Task Retriever | Gets capture work from the database, or by WCF push from Core Worker (push activities are high priority, go to head of queue; resources can be reserved for them). |
| Task Dispatcher | Uses all server resources unless limited to a number of concurrent documents. |
| Activity Processing Logic | Image processing, separation, classification, extraction, validation, PDF generation. |
| Transformation Process Pool | Separation, classification, extraction, PDF generation using the Tungsten Automation Transformation core modules. |
| Image Processing Process Pool | eVRS, AtalaSoft and other libraries: conversion, scaling, bar code and patch sheet detection/separation. |

Sizing factors: hardware, number of extraction groups and document types, documents per hour, document complexity, synchronous Transformation Server activity or fuzzy search, Online Learning, Trainable Document Separation, layout vs content classification (content needs OCR). Install on its own computer; scale by adding instances on separate computers; compute throughput per pool.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Ports and protocols (internal components)
| From | To | Protocol | Port |
|---|---|---|---|
| User | Web Tier | HTTP / HTTPS | 80 / 443 |
| Web Tier | App Tier | HTTP / HTTPS | 80 / 443 |
| Core Services, Worker, Transformation, Reporting, Analytics | Database | Named Pipes / TCP | 1433 |
| Core Services, Worker, Transformation, Reporting | License Server | HTTP / HTTPS | 3581 |
| License Proxy | License Server | HTTP / HTTPS | 80 / 443 |
| Core Services / Worker | Transformation Server | TCP | 9001 |
| App Tier | Open Text / SharePoint / Dynamics CRM | HTTP / HTTPS | 80 / 443 |
| App Tier | Microsoft Exchange | TCP | 25 |

**Gotchas:** Open both outgoing and incoming firewall rules. Filestream needs its own default ports (see Microsoft docs).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Custom forms (custom HTML/JS pages)
Two options when the Form Designer cannot do the job:
1. Recommended: upload custom HTML/JS and image files with the Custom Pages and Images features in Advanced Studio; usable in any forms site and kept on upgrade.
2. Copy files to `<TotalAgility Installation>\TotalAgility\Forms\<sitename>` (subfolder named after the site). Must be backed up and restored around every upgrade.
**Gotchas:** Option 2 needs server file access, which a cloud tenant does not have (inference; not stated). Create custom forms only when the designer cannot achieve the need or the logic becomes too complex.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Scaling, resiliency and deployment options
- Install modes: Combined Web and Application Server; Web Server only (Advanced Studio pages, Workspace forms, SDK services); Application Server only (Core services). Separate boxes are more secure against web attacks; combined may perform better.
- Scale Web, App and Transformation horizontally; web via NLB/WLBS/ARR; with split web/app also load-balance web-to-app traffic. Each App server runs its own Core Worker instance sharing background tasks.
- Clustering: web in NLB clusters (all nodes active); app with WSFC (Windows Server 2022 and higher), one active node, up to sixteen nodes per WSFC.
- Add capacity when average CPU stays above 70% (web/app and Import Message Connector servers).
- License Server: one primary plus one backup (each with its own activation code); automatic failover to backup until its volume runs out. Serial and product code are locked to the computer. A License Server can be shared by several TotalAgility environments if its version matches the highest TotalAgility version (example: 2026.1 License Server for 2026.1 and 8.1.0).
- Import Message Connector: dedicated servers recommended in production; scale by adding Application servers.
- Reporting: on-premise, the Reporting system task runs on one server at a time (extra servers only for redundancy); on-premise multi-tenant, each Reporting server can handle different tenants (horizontal scaling). Reporting and Document Repository databases can sit on separate SQL servers.
- Database scaling: Always-On, Active-Active, Active-Passive, more hardware.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Docker container deployment
- TotalAgility can run as Docker Windows containers; installer runs during image build; settings including connection strings come from a Docker environment variables file at runtime.
- Multiple container types per host; orchestrate with Docker Compose, Docker Swarm or Kubernetes.
**Gotchas:** The Export service cannot run in a container (export connector dependencies); run it on a host server.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Business continuity and disaster recovery
- DR = recovery from total system failure, not node failover. Options: Hot (automated), Warm (partly manual), Manual. Test DR regularly.
- SQL options: AlwaysOn Failover Cluster Instances, AlwaysOn Availability Groups, Database Mirroring (being dropped by future SQL Server).
**Gotchas:** License Server database cannot be mirrored or load balanced; License Server cannot be load balanced or scaled, so a backup license server is required. Availability Groups do not support cross-database transactions on the same instance, so scaled databases (Live, Archive, Audit, documents) must be in different groups.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Safe scripting (code access security) in multi-tenancy and Azure
TotalAgility isolates tenant data and protects itself from tenant scripts and assemblies with .NET Code Access Security (CAS).

Script types: VB script (legacy, COM), C# Script (compiled to a .NET assembly), VB.NET script (compiled), and .NET assembly called through the .NET activity in a process map or .NET form actions.

| Allowed | Not allowed |
|---|---|
| Execute .NET managed code | VB script in multi-tenant deployments (CAS restricts non-CLR code) |
| Read/write the current tenant folder and subfolders | Access another tenant's memory, file system or database; access the system folder or any other folder |
| Call web services over HTTP (internet access) | Terminate or affect process execution; terminate Coreworker exe/role or IIS |
| Access a public database if you have credentials | Modify the operating system, read/write the registry, reboot |
| Call security safe methods in third-party .NET DLLs | Call security critical methods in third-party libraries |
| Use the .NET node / .NET form action to bypass security for the TotalAgility SDK DLL (as printed) | Call TotalAgility SDK APIs using custom code; script activities cannot call the SDK |

- SDK tension as printed: the guide says the .NET node and .NET form action can be used to bypass security for the TotalAgility SDK DLL, yet also lists calling the TotalAgility SDK APIs using custom code as not allowed and says such calls fail with "Attempt to access security critical method". Not resolved in the docs.
- Merge dependent DLLs into the custom DLL with ILMerge. Script activities cannot reference third-party DLLs.
- Custom DLLs must target .NET Framework 4.8 or above; lower versions on a .NET activity or .NET action fail with `Assembly does not allow partially trusted callers.`
- Errors: file access outside tenant folder fails with a `System.Security.Permissions.FileIOPermission` exception; registry access fails with `RegistryPermission`; `Environment.FailFast` and SDK/security-critical calls fail with "Attempt to access security critical method".
- Stack overflow: Coreworker/IIS keeps running and other tenants are unaffected; the offending tenant is hit. Failed .NET action: other .NET actions must be rerun. In a synchronous job, the job must be rerun. In an asynchronous job, Core Worker re-executes the activity.

`SafeScripting` application setting (on-premise multi-tenant only, default secured; set it to false in the files below to switch security off):

| File | Affects |
|---|---|
| `Agility.Server.Web\Web.Config` | form actions, sync jobs, business rules in test mode |
| `CoreWorkerService\Agility.Server.Core.WorkerService.exe.config` | .NET script, business rule activity, .NET activity, expressions in async jobs |
| `Transformation.ServiceHost.exe.config` | business rules triggered from capture activities (not the capture activity itself) |

**Gotchas:** Safe Scripting cannot be turned off in TotalAgility Azure, so every cloud build must live with these restrictions. Not recommended to turn off where tenants write their own scripts.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Cookies used by TotalAgility
Session ID and relay state for federated security; Advanced Studio session ID; multi-factor authentication passcode; anti-CSRF token; Cordova version and settings on MFP devices. All are session cookies, removed when the browser closes, HTTPOnly (not readable from JavaScript).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityArchitectureGuide_EN.pdf

## Preface and guide scope
Audience is the administrator who configures and maintains the installation. The guide covers server-side services (Transformation Server, Reporting, Message Connector, Document Converter), permissions, recovery mode, and appendices on security, Active Directory sync, region URLs, lock activity performance, CORS, logging, performance counters and file formats. Help resources: Tungsten Automation Knowledge Portal, Community, Customer Portal, Partner Portal, Learning Cloud training.
**Gotchas:** much of it is Windows-server administration (config files, services, registry) that a Tungsten-hosted cloud tenant user presumably cannot touch, while the run-time behaviour it explains still applies to cloud solutions (both points are inference; the guide itself only marks the Azure limits of Document Converter and of the third-party conversion tools).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityAdministratorsGuide_EN.pdf
