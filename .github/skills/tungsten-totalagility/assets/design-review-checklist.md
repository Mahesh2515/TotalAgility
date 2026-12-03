<!--
Template: design review checklist built from the Tungsten TotalAgility Best Practices Guide (2026.4).
Every line below is copied word for word from the checked note
  findings/pdf-best-practices.md
(one line per table row of that note: 296 rows, plus the rules the note writes as prose,
listed at the end). Each line starts with its guide chapter in brackets, and the heading of
each group is the guide chapter and section, so the passage can be found in the guide. "Why (as stated)" is the guide's own reason.
How to use: tick a line when the design meets it, write "n/a" with a reason when it does not
apply (for example, infrastructure lines on a cloud tenant), and write "open" with an owner
when it is not met. The note itself was sample-checked by a critic, not line by line.
-->

# Design review checklist (Best Practices Guide)

Solution: <name>   Reviewer: <name>   Date: <date>   Deployment type: <from tenant-profile.local.md>

Mark each line: [x] met, n/a (why), open (owner).

## Ch. 1 Deployment topologies (incl. High availability and scaling)

- [ ] [Ch. 1] Install the Transformation Designer and the Reporting Server on their own dedicated servers (Why (as stated): Both do highly CPU-intensive work; dedicated servers perform better. All topologies assume this; Applies to: Infrastructure)
- [ ] [Ch. 1] Install Message Connector and Core Worker service on the same computer (Why (as stated): Stated as a requirement (note box); Applies to: Windows services)
- [ ] [Ch. 1] TotalAgility Windows services = Core Worker service, (Import) Message Connector, Export Worker, Streaming service (Why (as stated): Definition used by all topologies; Applies to: Infrastructure)
- [ ] [Ch. 1] Topology 1, Combined Web App + Windows services on one server: acceptable only when the volume of non-capture automatic activities is low (Why (as stated): Pro: SDK-to-Core calls in memory (fastest). Con: web server talks directly to DB; less secure than split; web server also runs background tasks; Applies to: Small deployments)
- [ ] [Ch. 1] Topology 2, Separate tiers for Web and App (Web tier = SDK services only; App tier = Core web services + Windows services) (Why (as stated): Pro: web tier never touches the DB, so extra security layers on App server. Con: SDK calls are slower (cross-machine call to Core); Applies to: Security-sensitive)
- [ ] [Ch. 1] Topology 3, Combined Web App (services disabled) with separate App Servers running the Windows services (Why (as stated): Frees web server from Windows-service CPU load; SDK calls still in memory; SDK requests perform better than topology 2. Con: web server talks directly to DB; Applies to: Performance)
- [ ] [Ch. 1] Topology 4, Separate tiers for Web, Core services App and Windows Services App (Why (as stated): Pro: web server never touches DB; dedicated Core App server for web requests; dedicated App server for background tasks. Con: SDK calls cross-machine; Applies to: Security + scale)
- [ ] [Ch. 1] High availability: spread Windows services across multiple servers (horizontal scale); not all services need to run on one server, disable some and run them on other App servers (Why (as stated): Load distribution and resiliency; Applies to: HA)
- [ ] [Ch. 1] High availability: install the Reporting and Transformation servers on their dedicated servers (the chapter introduction words this as the Transformation Designer and the Reporting Server) (Why (as stated): Listed among the high availability recommendations; Applies to: HA)
- [ ] [Ch. 1] Load balance multiple web servers in a web farm (Why (as stated): Neither web tier nor load balancer is a single point of failure; Applies to: HA)
- [ ] [Ch. 1] Where Web/App are split, load balance the App servers (balancer between web and app servers) (Why (as stated): HA; Applies to: HA)
- [ ] [Ch. 1] Use clustering, mirroring or replication of the database (Why (as stated): Prevent single point of failure; Applies to: HA)
- [ ] [Ch. 1] Use a backup license server (Why (as stated): Protect against failures; Applies to: HA)
- [ ] [Ch. 1] Scale vertically (more memory/cores) and/or horizontally (same software on multiple app servers; load-balanced web servers) (Why (as stated): Meet increasing load; Applies to: Scaling)

## Ch. 2 Performance: Database

- [ ] [Ch. 2] Move finished jobs to archive tables or purge them on completion or periodically (Why (as stated): Keeps live table size minimal so they do not grow continually; Applies to: Jobs / DB)
- [ ] [Ch. 2] Switch the audit log off if not required (Why (as stated): Improves performance and reduces DB size; Applies to: System settings)
- [ ] [Ch. 2] Define retention policies at both system and process level from the outset (Why (as stated): Manage DB growth from the start; Applies to: Processes, system)
- [ ] [Ch. 2] Online index maintenance is your choice, but weigh its costs: more memory/disk IO (second index copy); clustered index rebuild duplicates index and data, hurting concurrent activity; transaction logs grow (REDO); more locking; final Sch-M lock blocks all access to the table (Why (as stated): Performance impact on TotalAgility; Applies to: SQL Server DBA)
- [ ] [Ch. 2] With SQL Server parallelism: Properties > Advanced > Parallelism, **Cost Threshold for Parallelism** = 35 (Why (as stated): Stated setting; Applies to: SQL Server)
- [ ] [Ch. 2] SQL Server 2016: per TotalAgility DB, Properties > Options > Automatic, **Auto Update Statistics Asynchronously** = True (Why (as stated): Stated setting; Applies to: SQL Server 2016)
- [ ] [Ch. 2] Set MAXDOP for the server or each TotalAgility DB per Microsoft's recommendation for the DB server's core count (Why (as stated): Stated; Applies to: SQL Server)

## Ch. 2 Performance: Form, Process, System monitoring, Capture Client, plural APIs

- [ ] [Ch. 2] Decide whether to use form cache and what size; default size is already set appropriately (Why (as stated): Trade-off between speed of often-used forms and client memory; Applies to: Forms)
- [ ] [Ch. 2] Do not make large work queue calls or job searches; queries returning more than 50 rows hurt performance (Why (as stated): Performance; Applies to: Forms, SDK queries)
- [ ] [Ch. 2] Do not search with process variables (Why (as stated): Outdated; kept in APIs only for backward compatibility; Applies to: Job search)
- [ ] [Ch. 2] When all steps are automatic, use synchronous processes (Why (as stated): System converts them to .NET code, greatly reducing server load; Applies to: Process design)
- [ ] [Ch. 2] Expect latency in asynchronous maps even at low volume: at least 1 second (default core worker polling interval) between automatic activities, so a 20-activity async map takes over 20 seconds (Why (as stated): Demo/low-volume performance surprise; Applies to: Process design)
- [ ] [Ch. 2] Automatic capture activities: the Transformation Server sleeps 30 seconds after inactivity, slowing map progress (Why (as stated): Demo/low-volume performance surprise; Applies to: Capture processes)
- [ ] [Ch. 2] Use Tungsten Monitor for service-level metrics, history and real-time status (Why (as stated): Operational health; Applies to: Operations)
- [ ] [Ch. 2] For large jobs in Capture Client, use Chrome (Why (as stated): Best UI responsiveness, especially with large jobs or undocked image viewer / web capture control; Applies to: Capture users)
- [ ] [Ch. 2] For remote sites, deploy Scan Agent Service (Why (as stated): Enables asynchronous job uploads, better scan throughput; Applies to: Remote scanning)
- [ ] [Ch. 2] Each SDK call is a DB round trip; when accessing many objects use plural APIs that take collections of IDs or indexes (Why (as stated): Much less DB communication than repeated singular calls; Applies to: Custom code / SDK)

## Ch. 3 Transformation Server instances

- [ ] [Ch. 3] Set `EnableSynchronousCalls` to false on servers that should not process push activities (Why (as stated): Restrict which servers take push work; Applies to: Transformation Server config)
- [ ] [Ch. 3] Set `SynchronousOnlyProcessing` to true on servers that should only process push activities (Why (as stated): Dedicated push servers; Applies to: Transformation Server config)
- [ ] [Ch. 3] On servers doing both normal and push activities, set `ReservedSlotsNumber` to 1 or 2 (Why (as stated): Stops the occasional push activity getting stuck in the queue; Applies to: Transformation Server config)

## Ch. 4 Security: data at rest, data in transit, privileges, internal vs external users

- [ ] [Ch. 4] Use secure server variables for sensitive values (Why (as stated): Protects sensitive data stored in server variables; Applies to: Solution design)
- [ ] [Ch. 4] Encrypt with SQL Server TDE only the DBs holding sensitive data (main TotalAgility DB and Documents DB) (Why (as stated): Encryption costs performance; Applies to: DB)
- [ ] [Ch. 4] Encrypt configuration files with the .NET utility (Installation Guide, "Encrypt and decrypt the TotalAgility configuration files") (Why (as stated): They hold connection strings and other secrets; Applies to: Install)
- [ ] [Ch. 4] Use secure global variables in forms (Why (as stated): Global variables in forms are visible and editable in the browser; Applies to: Forms)
- [ ] [Ch. 4] Use HTTPS, especially for public-facing sites (needs a valid certificate) (Why (as stated): Protect data in transit; Applies to: Web tier)
- [ ] [Ch. 4] Public-facing: web server in a DMZ behind a firewall; HTTPS on the application tier too if web-to-app traffic must be secure; add a firewall between web and app tiers (Why (as stated): Extra security; Applies to: Topology)
- [ ] [Ch. 4] Optionally use SQL Server connection encryption (Why (as stated): Secures data to/from DB; Applies to: DB)
- [ ] [Ch. 4] Apply the Principles of Least Privilege (Why (as stated): Increase security; Applies to: Resources, accounts)
- [ ] [Ch. 4] Configure separate websites for internal (LAN) and external (internet) users; use different web servers for different security requirements (Why (as stated): Intranet and public sites have different restrictions; Applies to: Web tier)

## Ch. 4 Security: malicious uploads, server hardening, whitelist

- [ ] [Ch. 4] Cross-site scripting protection (response header at the TotalAgility web-app level) (Setting as stated: `X-Xss-Protection=1; mode=block`; Why: Browser blocks response on detected attack)
- [ ] [Ch. 4] URL Scan Module (Setting as stated: Install; filter query strings and headers; Why: Blocks harmful requests, mitigates SQL injection)
- [ ] [Ch. 4] MIME type risk (header at the TotalAgility web-app level) (Setting as stated: `X-Content-Type-Options=nosniff`; Why: Drive-by downloads)
- [ ] [Ch. 4] Disable client cache (at the IIS Server level) (Setting as stated: Run as admin: appcmd set config /section:staticContent /clientCache.cacheControlMode:DisableCache. Also, at the IIS level, add response headers Cache-Control=no-cache; no-store; must-revalidate, Pragma=no-cache, Expires=0; Why: Stated)
- [ ] [Ch. 4] HSTS (Setting as stated: web.config rewrite rule redirecting HTTP to HTTPS and outbound rule adding Strict-Transport-Security `max-age=31536000`; needs IIS URL rewrite module; Why: Protocol downgrade, cookie hijack)
- [ ] [Ch. 4] Content security policy (response header at the IIS level) (Setting as stated: `Content-Security-Policy=default-src https: data: blob: 'unsafe-inline' 'unsafe-eval'`; Why: Counter XSS)
- [ ] [Ch. 4] Anti-clickjacking (Setting as stated: `X-Frame-Options=SAMEORIGIN`; Why: Clickjacking)
- [ ] [Ch. 4] Disable OPTIONS verb (Setting as stated: Request Filtering -> HTTP Verbs -> Deny Verbs; Why: Hides attack info)
- [ ] [Ch. 4] Remove unnecessary headers (e.g. X-Powered) (Setting as stated: IIS HTTP Response Headers module; Why: Reconnaissance)
- [ ] [Ch. 4] In System settings Whitelist configuration (Advanced Studio), clear **Allow All** and list every DB connection string and web service URL the solution needs (Why (as stated): Protects against malicious database connections and web service URLs; Applies to: Web services, DB connections)

## Ch. 5 Database (Sizing, Deployment, Memory, Maintenance, Resiliency)

- [ ] [Ch. 5] Size the DB server to throughput (jobs, documents) and solution design; many long-running cases may need larger DBs (Why (as stated): Sizing; Applies to: DB)
- [ ] [Ch. 5] Use retention policies; switch auditing off if not required (Why (as stated): Manage growth; Applies to: DB)
- [ ] [Ch. 5] Reporting database on a separate DB server from core TotalAgility DBs (Why (as stated): Reduce load on core DB server; Applies to: DB)
- [ ] [Ch. 5] Documents database on its own physical disk (Why (as stated): Limit disk IO contention; Applies to: DB)
- [ ] [Ch. 5] DB data and transaction logs on different (preferably physical) drives; sample layout: install E:, data D:, index I:, logs L:, TempDB T:, backups F: (Why (as stated): IO distribution; volume sizes/IOPS depend on load; Applies to: DB)
- [ ] [Ch. 5] Format disks holding MSSQL files with 64K block size (Why (as stated): Stated; Applies to: DB)
- [ ] [Ch. 5] File growth as fixed values, not percentages: 256 MB for data, index and log files (Why (as stated): Stated; Applies to: DB)
- [ ] [Ch. 5] Service account for all SQL Server services; install only the SQL Server Engine (no Analysis/Reporting/Integration services) (Why (as stated): Stated; Applies to: DB)
- [ ] [Ch. 5] Apply service packs/CUs; non-production must be on the same updates as production (Why (as stated): Parity; Applies to: DB)
- [ ] [Ch. 5] Enable TCP/IP; enable mixed mode authentication (Why (as stated): Stated; Applies to: DB)
- [ ] [Ch. 5] TempDB: move off the install drive, consider multiple data files, pre-grow manually to final size, do not enable autogrowth (Why (as stated): Avoid contention; Applies to: DB)
- [ ] [Ch. 5] Max SQL Server memory = physical memory minus OS and other instances/usage (Why (as stated): Stated; Applies to: DB)
- [ ] [Ch. 5] Antivirus allowed on SQL servers but exclude Microsoft-listed files (Why (as stated): Avoid scan bottlenecks; Applies to: DB)
- [ ] [Ch. 5] Schedule maintenance for index fragmentation, statistics, backups, archiving; transaction log backups every 15 minutes are typically appropriate (Why (as stated): Log growth vs performance; Applies to: DB)
- [ ] [Ch. 5] Watch fast-fragmenting tables (LIVE_ACTIVITY, LIVE_ACTIVITY_RESOURCE, EMBEDDED_PROCESS, WORKER_TASK, JOB, JOB_HISTORY, JOB_VARIABLE_HISTORY, LIVE_WORKQUEUE_DEFINITION): reorganize indexes often, rebuild less often (Why (as stated): Throughput-dependent fragmentation; Applies to: DB)
- [ ] [Ch. 5] This row and the next two apply when the current SQL DMV or STATS indicate an index issue and sufficient SQL resources exist. Consistently fragmented index: initial fill factor 80% on rebuild, then reduce gradually (Why (as stated): Fewer page splits and less IO; Applies to: DB)
- [ ] [Ch. 5] Index over one million pages: evaluate Large Page Allocations (8KB to 2MB) if memory allows (Why (as stated): Performance; Applies to: DB)
- [ ] [Ch. 5] High-throughput sequential GUID/identifier PK index: rebuild with `OPTIMIZE_FOR_SEQUENTIAL_KEY = ON` (Why (as stated): Latch control, throughput, memory pressure; Applies to: DB)
- [ ] [Ch. 5] Use SQL Server clustering, replication or mirroring (Why (as stated): Resiliency; Applies to: DB)

## Ch. 6 Generative AI provider configuration

- [ ] [Ch. 6] Azure OpenAI: you can skip the model name (Why (as stated): The endpoint already contains the model name; Applies to: GenAI provider)
- [ ] [Ch. 6] Plan model testing and switch models before provider deprecation dates (Why (as stated): Avoid production impact; Applies to: GenAI provider)
- [ ] [Ch. 6] Copilot for extraction: do not change temperature (Why (as stated): System ignores it and always uses 0 for deterministic, repeatable extraction; Applies to: Extraction)
- [ ] [Ch. 6] Copilot for extraction: do not specify an imaging model (Why (as stated): Only text is sent to the LLM; imaging model ignored; Applies to: Extraction)
- [ ] [Ch. 6] Do not use the Seed setting in production (may help demos) (Why (as stated): Seed gives repeatable results for OpenAI models; production does not reprocess the same document; Applies to: Extraction)
- [ ] [Ch. 6] Use Tungsten AI (default), Azure OpenAI or an OpenAI-compatible provider with tested models (Why (as stated): Other providers risk accuracy (inconsistent, wrong structure) and performance (latency, rate limits, outages, cost); Applies to: Extraction)
- [ ] [Ch. 6] Treat highlighting as guidance only (Why (as stated): Highlights can be larger than the text; inferred data may highlight inconsistently or as a small rectangle top left; may be impossible with text-based LLMs; Applies to: Validation UX)

## Ch. 7 Solution building: general approach and System settings (session ID, timeouts, passwords, logons)

- [ ] [Ch. 7] System session ID: unique per install, allows any secure SDK call. Regenerate after a breach; or set it (e.g. same ID in dev and prod) (Why (as stated): Security / environment moves; Applies to: System settings)
- [ ] [Ch. 7] If you change the system session ID, update the Web.config files (Why (as stated): Stated note; Applies to: Deployment)
- [ ] [Ch. 7] Session timeout default 1 hour from last activity; set appropriately or disable the **Process Session Timeouts** system task (Why (as stated): Balance security and usability; Applies to: System settings)
- [ ] [Ch. 7] Batch session timeout default 30 minutes for Scanning, Validation, Verification, Document Review; set per user workload or disable the **Process Capture Timeouts** system task (Why (as stated): Capture work intensity; Applies to: Capture)
- [ ] [Ch. 7] Batch timeout runs independently and should be lower than session timeout (Why (as stated): Stated; Applies to: Capture)
- [ ] [Ch. 7] Password format is a regex controlling length and complexity; default length 10 characters; recommend at least eight characters with mixed character sets (Why (as stated): Security; Applies to: Accounts)
- [ ] [Ch. 7] Use the preconfigured Scrypt hashing algorithm, not SHA-1 (Why (as stated): SHA-1 has known weaknesses; Scrypt is stronger; Applies to: Accounts)
- [ ] [Ch. 7] Enable **Disable logon without password** after checking impact (Why (as stated): Otherwise anyone with SDK knowledge can get a session with just a username; when on, session-acquiring APIs need a valid password and passwordless logon calls fail; Applies to: Security, integrations)
- [ ] [Ch. 7] Reset password notification process: set the system process; users need valid emails and an SMTP server must be configured (Why (as stated): Manual password authentication; Applies to: Accounts)
- [ ] [Ch. 7] **Allow multiple user logon**: default is one active session per user (new logon ends the first). Enable only if needed (Why (as stated): Each extra session uses a concurrent user license; disallowing reduces attack risk; closed browsers hold a license until timeout; Applies to: Licensing, security)
- [ ] [Ch. 7] Account lockout policy: use system defaults (Why (as stated): Stated recommendation; Applies to: Accounts)
- [ ] [Ch. 7] **Maximum number of logon attempts**: keep above 4 and below 10 (default 5) (Why (as stated): Balance user error against malicious attacks; depends on organization risk; Applies to: Accounts)
- [ ] [Ch. 7] **Account lockout duration**: default 30 minutes; 0 means never auto-unlock, which the guide discourages (Why (as stated): 0 raises admin unlock requests for accidental lockouts; Applies to: Accounts)

## Ch. 7 Solution building: System settings (calendar, emails, audit, archive, reporting, form cache, refresh, skill level)

- [ ] [Ch. 7] Enable the business calendar if the app depends on dates or SLAs (off by default). When on, job durations and due dates are computed against working hours; resources can have personal calendars derived from the global one (Why (as stated): Correct SLA date maths; Applies to: SLAs)
- [ ] [Ch. 7] Business calendars only consider data for the past five years or next five years (Why (as stated): Stated limit; Applies to: SLAs)
- [ ] [Ch. 7] Duplicate email addresses across resources are fine in dev/UAT and for shared distribution addresses; disallow them if external users log in with email (Why (as stated): Login identity; Applies to: Resources)
- [ ] [Ch. 7] **Write to audit log** is on by default; clear it to shrink DB and speed up, or keep it and configure its retention policy to delete old entries (Why (as stated): Audit data grows DB significantly; Applies to: System settings)
- [ ] [Ch. 7] **Archive finished jobs** is selected by default: the **Archive jobs** system task moves completed jobs to archive tables; keep archived jobs in a separate database (Why (as stated): Keep live job tables small; Applies to: Jobs)
- [ ] [Ch. 7] If job history is not needed, clear **Record history** in Process properties > History, reporting and execution tab (Why (as stated): DB size and performance; Applies to: Process design)
- [ ] [Ch. 7] For Insight analytics, select **Include in analytics** per process (Why (as stated): Data picked up by Insight; Applies to: Reporting)
- [ ] [Ch. 7] Capture data lives in the Reporting database; set the **Reporting warehouse ETL agent** interval, ideally restricted to nightly hours (Why (as stated): Avoid daytime performance impact; Applies to: Reporting)
- [ ] [Ch. 7] Form cache (desktop forms only, on by default): keep on when users reuse forms. Default sizes Form 20, Document 6, Folder 10 (number of most recently used forms). Least recently accessed form is evicted when full (Why (as stated): Faster loads; defaults balance performance and client storage; Applies to: Forms)
- [ ] [Ch. 7] **Image refresh duration** and **Custom page refresh duration** both default to 120 minutes; set larger in production (Why (as stated): Updated images/custom pages do not show until cache refresh; Applies to: Forms)
- [ ] [Ch. 7] Skill level: server-based skill level is the default (System > System settings > Process > SLA and work assignment). Process-based skills need more maintenance and load the DB more. Not using skill level simplifies DB access and can increase performance (Why (as stated): Performance vs control; Applies to: Work assignment)

## Ch. 7 Solution building: Exception handling, document conversion exceptions, Retention policies

- [ ] [Ch. 7] By default the system does not handle exceptions: on error the job is suspended and no notification is sent (Why (as stated): Default behaviour to know; Applies to: Error handling)
- [ ] [Ch. 7] Configure exception handling at system level (any source) or per process for high-value, time-critical or no-downtime use cases (e.g. what else should happen when a web service call fails) (Why (as stated): Monitoring and remediation; Applies to: Error handling)
- [ ] [Ch. 7] The exception handling process can simply notify, or use the initialization data passed to the map to customize remedial action per exception type (Why (as stated): Avoid a notification on every suspension; Applies to: Error handling)
- [ ] [Ch. 7] Handle document conversion exceptions: (1) enable the **Reject documents on exceptions** system setting; (2) add a decision after the Document conversion activity testing `FolderVariable.HasRejections`/`FolderVariable.Rejected` is true; (3) on true, add an Email node sending the rejected documents as attachments (optionally with the failure reason) (Why (as stated): Unsupported formats are moved from Message Connector but never appear in TotalAgility, risking data loss; Applies to: Capture import)
- [ ] [Ch. 7] No retention policies exist by default; all artifacts are kept forever unless removed. Define retention periods (Why (as stated): Manage DB growth and performance; Applies to: System, processes)

## Ch. 7 Solution building: Developing a cloud-based solution (Azure / on-premise multi-tenant portability)

- [ ] [Ch. 7] Some integration nodes/connectors (e.g. Dynamics CRM, SharePoint, Exchange) are disabled in Advanced Studio; configure them through an on-premises Integration Server (On-premise (single tenant): Full support for all integration nodes)
- [ ] [Ch. 7] Thread pools are fixed (On-premise (single tenant): Extra thread pools can be created)
- [ ] [Ch. 7] .NET assemblies, user scripts and form actions are sandboxed; .NET assemblies must be added to the TotalAgility Store and fully merged with no external dependencies (On-premise (single tenant): Local and store-based .NET assemblies; no sandbox restrictions on assemblies, user scripts, form actions)
- [ ] [Ch. 7] The TotalAgility SDK cannot be invoked from custom code in activities or form actions (On-premise (single tenant): Not stated in the docs)
- [ ] [Ch. 7] Less control over system settings (On-premise (single tenant): More granular control of settings such as loop counts and activity timeouts)

## Ch. 7 Solution building: Configuration management for team-based deployment

- [ ] [Ch. 7] Shared deployment environment (Description: One central dev server; developers use built-in locking on forms, processes, business rules; Pros / cons as stated: Fewer environments. But a broken activity delays everyone; only one version of custom .NET code can run, so testing affects others; all tied to one server's availability; needs strong discipline)
- [ ] [Ch. 7] Standalone deployment environment (recommended) (Description: Each developer installs TotalAgility locally (unlimited machines); Pros / cons as stated: More flexibility to change and test)

## Ch. 7 Solution building: Promote new releases to new environments (Packages)

- [ ] [Ch. 7] Move dev to test to production with the Packages functionality (Why (as stated): Quickly exports everything; ensures no item is overlooked; Applies to: Releases)
- [ ] [Ch. 7] Use auto-include of items associated with a process, a form, or a category (Why (as stated): Completeness; Applies to: Packages)
- [ ] [Ch. 7] Include packages in packages; a separate package can hold items changed in a later release (Why (as stated): Incremental releases; Applies to: Packages)
- [ ] [Ch. 7] Compare the package with items on the system; search for recently modified items (Why (as stated): Completeness; Applies to: Packages)
- [ ] [Ch. 7] On import to the target, update global and server variable values (e.g. connection strings) for that environment (Why (as stated): Environment-specific config; Applies to: Deployment)
- [ ] [Ch. 7] Assign access permissions on each package (Why (as stated): Prevent unnecessary changes by others; Applies to: Packages)

## Ch. 7 Solution building: Resources (Access permissions, Activity allocation, Export resources)

- [ ] [Ch. 7] Restrict access to Advanced Studio areas via system settings; the guide warns that allowing access to "everyone" could result in incorrect changes. Default: only Administrators group has access (Why (as stated): Prevents incorrect changes to processes, forms, system settings; Applies to: Security)
- [ ] [Ch. 7] Protect sensitive processes with the process's maintenance access; since only one resource can hold maintenance access, assign a group (Why (as stated): Changes released only after test and approval; Applies to: Process security)
- [ ] [Ch. 7] Prefer automatic work allocation (Why (as stated): No manual intervention; work reaches the right resource when pending; Applies to: Work allocation)
- [ ] [Ch. 7] Manual allocation: select the **Allocate** property on the activity; activity is not pending until a supervisor allocates it (Why (as stated): Supervisor-controlled work; Applies to: Work allocation)
- [ ] [Ch. 7] Scheduled allocation: schedule the **SYSTEM Perform Auto Work Allocation** map (System category) with the Job Scheduler; it can be modified (Why (as stated): Automate allocation at intervals; Applies to: Work allocation)
- [ ] [Ch. 7] Use static assignment when the group/person is known in advance (e.g. HR group for hiring), otherwise dynamic (Why (as stated): Fit; Applies to: Resource assignment)
- [ ] [Ch. 7] Assign to groups or roles (fixed or floating) rather than individuals; use rules for complex assignment (Why (as stated): Runtime control and flexibility; Applies to: Resource assignment)
- [ ] [Ch. 7] Use roles when the performer is unknown or changes often; roles can change per job whereas groups are system-wide; changing role properties needs no process re-release (version does not increase) (Why (as stated): Flexibility; Applies to: Resource assignment)
- [ ] [Ch. 7] External participants (e.g. a loan applicant): external resources with floating roles; limited Workspace and no Advanced Studio access. For creating jobs/cases or viewing progress, use the limited user session with the limited user license (Why (as stated): Restricted, managed access; Applies to: External users)
- [ ] [Ch. 7] Export groups only, not individuals; include members only where individuals must be exported (Why (as stated): Resources differ between Dev, Test and Production; Applies to: Packages)

## Ch. 7 Building processes: principles, Case versus process, Fragment versus process

- [ ] [Ch. 7] A process orchestrates activities and is not a system of record: store in process variables only what is needed for decisions, searching or passing to nodes (Why (as stated): Design principle; Applies to: Process variables)
- [ ] [Ch. 7] Multiple process versions run at once; a job finishes on the version it started on (Why (as stated): Versioning; Applies to: Processes)
- [ ] [Ch. 7] Be careful updating processes used as subjobs or embedded processes: parent jobs use the latest version of the subjob/embedded process. If live parents must not change, copy the process and use the copy (Why (as stated): Live-job impact; Applies to: Sub-processes)
- [ ] [Ch. 7] Group processes in logical categories (e.g. Invoice approval, PO processing, HR processing, Shared); nest categories for one overall solution category (Why (as stated): Organization; Applies to: Naming/structure)
- [ ] [Ch. 7] Use a process when the full path and order of steps is known; use a case when steps are decided at runtime (Why (as stated): Process = repeatable straight-through; case = unpredictable path, case manager or logic decides, consolidated chronological history; Applies to: Design choice)
- [ ] [Ch. 7] If unsure, use a process (Why (as stated): A process can be upgraded to a case or fragment, but not the reverse; Applies to: Design choice)
- [ ] [Ch. 7] Use a fragment for direct access to case data, milestones, states, events at design and run time; fragments cannot be reused by other processes or cases (Why (as stated): Fragment depends on its case; Applies to: Cases)
- [ ] [Ch. 7] Align fragments with the correct case version; an updated fragment used by older case versions must use only artifacts present in the oldest version (Why (as stated): Otherwise unexpected behaviour or job suspension; Applies to: Cases)
- [ ] [Ch. 7] New fragments are by default compatible only with the latest case version and there are no automatic checks on base-version artifacts (especially fragments used as sub-processes) (Why (as stated): Gotcha; Applies to: Cases)
- [ ] [Ch. 7] Use a process when it must run independently of a case; pass data in or fetch it in real time (e.g. send email via customer's preferred channel but record it on the case) (Why (as stated): No direct case data access; Applies to: Cases)

## Ch. 7 Building processes: General practices, Process design guidelines

- [ ] [Ch. 7] Use work types for logical grouping and metadata searching; set the **Scope** property on metadata to Yes if it should differ across fragments within a case (Why (as stated): More informative work queues/job lists; Applies to: Work types)
- [ ] [Ch. 7] Use supporting information when a queue holds many types (especially for mobile) and on general work queue or job list forms (Why (as stated): Show job info without drilling in; Applies to: Work queues)
- [ ] [Ch. 7] Create a query for the work type (e.g. loan application showing customer name and account number, filterable in the query editor) (Why (as stated): Display and filter job data; Applies to: Work queues)
- [ ] [Ch. 7] Use SLAs at both process and activity level (Why (as stated): Visual at-risk indicator in queues; Applies to: SLAs)
- [ ] [Ch. 7] Make processes self-administer with exceptions and triggers: trigger before due to reassign, exception after due (Why (as stated): Act before overdue, at low cost; Applies to: SLAs)
- [ ] [Ch. 7] For quick response, consider synchronous processing, complete-and-progress, create-job-and-progress (Why (as stated): Responsiveness; Applies to: Process design)
- [ ] [Ch. 7] Give variables clear display names reflecting use and purpose (Why (as stated): Maintainability (stated twice); Applies to: Naming)
- [ ] [Ch. 7] Use subjobs and embedded processes for logical groups; keep flow easy to follow; use the rearrange option for a linear layout (Why (as stated): Maintainability; Applies to: Process design)
- [ ] [Ch. 7] Color-code activities (e.g. manual hold-ups, integration points, embedded process); use annotations (Why (as stated): Clarity; Applies to: Process design)
- [ ] [Ch. 7] Put reusable logic in an embedded process (example: guarantor processing reused in banking processes) (Why (as stated): Changes isolated, less testing; Applies to: Reuse)
- [ ] [Ch. 7] After a work type is in production, do not delete a field and re-add one with another type (Why (as stated): Job data is stored as strings by position and converted on use; e.g. deleting Name (string, pos 1) before Age (numeric, pos 2) breaks conversion of existing jobs; Applies to: Work types)
- [ ] [Ch. 7] Use different Start/End node types as visual aids; not all end nodes end the job (Why (as stated): Clarity; end a path while others continue; Applies to: Process design)
- [ ] [Ch. 7] For non-dependent parallel paths use non-completing end nodes; avoid needless synchronization points or dependents on the End node (Why (as stated): Readability (guide's Figure 1 vs Figure 2); Applies to: Process design)
- [ ] [Ch. 7] Avoid naming a case fragment variable the same as a case variable (Why (as stated): Deletion may think it is used in the fragment; map shows no indicator; at runtime the process variable always wins by scoping rules; Applies to: Naming)

## Ch. 7 Building processes: Process performance guidelines

- [ ] [Ch. 7] Use process events for internal and external inter-process communication (e.g. loan continues only once agreement is signed) (Why (as stated): Performance; Applies to: Process design)
- [ ] [Ch. 7] Use activity triggers and preconditions to pause a job only for very short waits when calling external systems (Why (as stated): Performance; Applies to: Process design)
- [ ] [Ch. 7] Do not use Sleep nodes in synchronous processes or business rules; Sleep is fine in asynchronous processes (Why (as stated): Sync processes and rules are performance-oriented; Sleep hurts system performance there; Applies to: Process design)
- [ ] [Ch. 7] TotalAgility cancels long-running activities that go beyond the defined timeout period. Set an appropriate timeout on each long-running activity (e.g. RPA robot) before deploying; do not just raise the system setting (Why (as stated): Over-long system timeout lets activities hog resources; Applies to: Activities)
- [ ] [Ch. 7] Clear **Record history** (Process properties > History, reporting and execution tab) if job history is not needed for audit (Why (as stated): DB size, performance; Applies to: Process design)
- [ ] [Ch. 7] Beware loops repeating nodes with conditions and dependents; e.g. if Activity 3 is a dependent of Activity 4, Activity 4 may never become pending (Why (as stated): Map can stall; Applies to: Loops)
- [ ] [Ch. 7] Do not use Synchronization nodes unnecessarily; use dependents if all paths must finish before the Synchronization node completes (Why (as stated): They add load and slow DB performance; Applies to: Process design)
- [ ] [Ch. 7] Prefer a single DataObject process variable with multiple fields over many related simple variables read or written when taking/completing an activity (Why (as stated): Performance; Applies to: Process variables)

## Ch. 7 Building processes: Process testing, Set functional access

- [ ] [Ch. 7] Test all process paths before production (Why (as stated): Quality; Applies to: Testing)
- [ ] [Ch. 7] Use out-of-the-box forms first to prove the process before building UI (Why (as stated): Early validation; Applies to: Testing)
- [ ] [Ch. 7] Use restart in the job viewer at the changed node (e.g. a business rule node) instead of a new job; some changes still need a new job or job upgrade (Why (as stated): Faster testing; Applies to: Testing)
- [ ] [Ch. 7] Scope your testing; a small change does not always mean retesting the whole map (Why (as stated): Efficiency; Applies to: Testing)
- [ ] [Ch. 7] Subprocesses/embedded processes always use the latest version: make them runnable and testable in isolation; to pin a version, copy it, or use cases and fragments (Why (as stated): Changed initialization data can break consumers; Applies to: Sub-processes)
- [ ] [Ch. 7] Use the built-in business rule testing feature with varied inputs (Why (as stated): Quality; Applies to: Business rules)
- [ ] [Ch. 7] Functional access on live jobs: by default everyone can create, suspend, terminate, restart, hold, view details, change scan/VRS profiles and separation profiles; nobody can create a customized process version for a live job. Assign each function to specific resources by skill and role (Why (as stated): Prevent misuse of terminate/restart; Applies to: Security)

## Ch. 7 Building forms: Suitability, Design guidelines, Combine capture with non-capture

- [ ] [Ch. 7] Form Designer is not a Visual Studio replacement; keep forms simple and use its strengths (auto-generated Create new job/case, Work queues, activity forms) (Why (as stated): Know limitations; Applies to: Forms)
- [ ] [Ch. 7] Use out-of-the-box forms for core capture activities (Why (as stated): Big development time saving; Applies to: Capture forms)
- [ ] [Ch. 7] Lay out with cells and columns, not margins and hidden controls (Why (as stated): Readable, maintainable by newcomers; Applies to: Forms)
- [ ] [Ch. 7] Give controls and actions clear display names; names cannot be changed after creation (Why (as stated): Maintainability; Applies to: Naming)
- [ ] [Ch. 7] No event should fire more than 10-20 actions; avoid heavy conditional logic in events; minimize control count (Why (as stated): Maintenance cost; Applies to: Forms)
- [ ] [Ch. 7] Update or remove the default menu and header where not needed: default header shows unread resource notes and makes an API call (Why (as stated): Avoid wasted calls; Applies to: Forms)
- [ ] [Ch. 7] Remove menus from activity-based forms (especially capture, which retains document locks) and from logon/logoff forms (Why (as stated): Users leave without cancelling; logon/logoff forms might expose data without a valid session; Applies to: Forms security)
- [ ] [Ch. 7] Do not put desktop, phone and tablet versions in one form; decide structure early and pick the design factor (Why (as stated): Navigation and flow differ; Applies to: Forms)
- [ ] [Ch. 7] Use multi-view activity forms to see other systems/data needed to finish an activity (Why (as stated): Usability; Applies to: Forms)
- [ ] [Ch. 7] Use the current view in phone forms (Why (as stated): Avoids reloading Extjs libraries; much faster redirects (less gain on other mobile devices); Applies to: Phone forms)
- [ ] [Ch. 7] TotalAgility has no built-in compensating transactions; build them in the project if needed (Why (as stated): Gotcha; Applies to: Integrations)
- [ ] [Ch. 7] Keep non-capture data on activity or initialization screens (Why (as stated): Mandatory fields on hidden tabs may be invisible; Applies to: Capture forms)
- [ ] [Ch. 7] Define fields needed against a document on the document, not only on a form (Why (as stated): A mandatory non-capture field on a capture form is not validated at folder validation because the document form is not loaded; Applies to: Capture forms)

## Ch. 7 Building forms: Form regeneration, Reuse, Security, Maintainability

- [ ] [Ch. 7] Use form regeneration to support different process and form versions (Why (as stated): Multiple process versions run at once; Applies to: Versioning)
- [ ] [Ch. 7] Create a new form version (not overwrite) when live jobs need the current form (Why (as stated): Live jobs keep working; Applies to: Versioning)
- [ ] [Ch. 7] Release (not just save) a regenerated form only when the process is released, the form needs no more changes, and new jobs can use it (Why (as stated): Release discipline; Applies to: Versioning)
- [ ] [Ch. 7] Do not always generate a form for activities, documents or folders with few fields; the system builds UI at runtime (Why (as stated): Fewer forms to maintain; Applies to: Forms)
- [ ] [Ch. 7] Do not assume Workspace navigation; design solution-specific navigation (Why (as stated): Workspace exposes admin features; Applies to: Navigation)
- [ ] [Ch. 7] Remove navigation menu from Take Activity forms (Why (as stated): Prevents activities left in a taken state; Applies to: Forms)
- [ ] [Ch. 7] Build shared forms once (work queues, admin pages) and share across solutions, styling via the site theme (Why (as stated): Reuse; Applies to: Forms)
- [ ] [Ch. 7] Forms and navigation menu items allow everyone by default; restrict access per resource. For per-control/cell security use **Security tokens** (visible only to roles holding the token) (Why (as stated): Security; Applies to: Forms security)
- [ ] [Ch. 7] Security tokens add rendering overhead (Why (as stated): Extra calls to get the user's roles; Applies to: Performance)
- [ ] [Ch. 7] Reuse one form across activities with identical contract (number, names, types of inputs/outputs) via **Job creation form** (Process properties > Access tab) and **Associated file path** (Activity properties > Configuration tab) (Why (as stated): Fewer forms; Applies to: Forms)

## Ch. 7 Building forms: Form loading events and Javascript/.NET actions

- [ ] [Ch. 7] Put initializing actions (Same Page, .NET, DB Query) in Loaded; never Javascript actions that touch the DOM (Why (as stated): Controls not yet in DOM; Applies to: Form events)
- [ ] [Ch. 7] BeforeRender suits injecting CSS into the head; no DOM-access Javascript (Why (as stated): Controls not yet available; Applies to: Form events)
- [ ] [Ch. 7] Use AfterRender (or control events like TextChanged/Clicked) for Javascript that reads DOM, e.g. reading a textbox value with document.getElementsByName, or adds EventListeners (Why (as stated): Form fully rendered; Applies to: Javascript actions)
- [ ] [Ch. 7] Capture activity forms render differently: the ThinClient control needs onLoad actions to finish first, so BeforeRender/AfterRender firing does not mean the form is fully rendered (Why (as stated): Gotcha; Applies to: Capture forms)
- [ ] [Ch. 7] Non-Javascript actions (Same Page, .NET) work in any of the three events (Why (as stated): No direct DOM access; Applies to: Form actions)
- [ ] [Ch. 7] Server-side actions in one event run synchronously in order, but sets for different events run asynchronously from the client; do not rely on Loaded actions finishing before BeforeRender/AfterRender actions (Why (as stated): Completion order not guaranteed; Applies to: .NET actions)

## Ch. 7 Building forms: Test forms; Prevent skipping validation activity from the work queue

- [ ] [Ch. 7] Use **Restart at** to minimize jobs created (Why (as stated): Faster testing; Applies to: Testing)
- [ ] [Ch. 7] Test business rules and integration items in isolation before wiring into forms (Why (as stated): Isolate faults; Applies to: Testing)
- [ ] [Ch. 7] Deactivate/activate actions to locate a fault (Why (as stated): Isolation; Applies to: Debugging)
- [ ] [Ch. 7] Repeatedly releasing a form for tests raises its final version number (no release/development form versions) (Why (as stated): Version noise; Applies to: Versioning)
- [ ] [Ch. 7] In the Work queue form, Work queue control > Configuration tab > Actions, clear **Allow auto complete** (Why (as stated): Otherwise "Complete Activity" in the Actions column completes Validation even with invalid documents; Applies to: Capture work queues)

## Ch. 7 Business rules (maintainability and testing)

- [ ] [Ch. 7] Use business rules for complex logic without custom code that determines a result from inputs (e.g. loan interest rate) (Why (as stated): Purpose; Applies to: Business rules)
- [ ] [Ch. 7] Business rules cannot contain manual activities and must not update systems of record; use a synchronous process for that (Why (as stated): Intended for straight-through processing; Applies to: Business rules)
- [ ] [Ch. 7] Follow process design guidelines; avoid unnecessary inputs/outputs; use subrules (Why (as stated): Maintainability; Applies to: Business rules)
- [ ] [Ch. 7] Never change a rule's contract (inputs/outputs) after production; if needed, ensure it is unused or copy it into a new rule, then delete the old one if unused (Why (as stated): Rule breaks where it is used; Applies to: Versioning)
- [ ] [Ch. 7] Test with the rule's built-in test feature; trace by updating an output variable via expression nodes (Why (as stated): Debugging; Applies to: Testing)
- [ ] [Ch. 7] Adding tracing requires releasing the rule, increasing its version number (Why (as stated): Version noise; Applies to: Versioning)

## Ch. 7 Handle import events; Job Upgrader; Data management; Distributed upgradability

- [ ] [Ch. 7] Branch process maps on import events to avoid duplicate imports: `IMPORTRUN` = the confirm/delete request at the source succeeded. `IMPORTDUPLICATE` covers two scenarios that may cause a duplicate import: (a) the source did not receive the confirm/delete request (e.g. network failure) and no event arrived within the configured timeout (default 30 minutes), so the process moves to the next node; (b) the source says the message is already confirmed, i.e. another import source imported it. Error text goes in the `ErrorMessage` variable (Why (as stated): Storage or direct mode messages not deleted at source can be re-imported; Applies to: Capture import)
- [ ] [Ch. 7] Use the sample Import Connector Event Handler Package.zip (default C:\Program Files\Tungsten\TotalAgility\Sample Processes); import it and embed the `ImportConnectorEventHandler` map (Why (as stated): Ready-made handler; Applies to: Capture import)
- [ ] [Ch. 7] Use Job Upgrader only when a design change must apply at once to new and live jobs (e.g. legislation changes an SLA) (Why (as stated): May cause unexpected behaviour: new variables in new activities get only default values; removing referenced document type metadata fields; Applies to: Live jobs)
- [ ] [Ch. 7] Treat job upgrades as software upgrades: back up DB, regression test on a backup of live DB with the real jobs to be upgraded (Why (as stated): Safety; Applies to: Live jobs)
- [ ] [Ch. 7] Entities suit lightweight data (company, customer, address) for non-technical users (Why (as stated): Simple; Applies to: Data)
- [ ] [Ch. 7] Do not use Entities for complex data needing integrity (multi-table views, foreign keys, intensive search); instance data cannot be moved between systems; only basic search, no reporting (Why (as stated): Less scalable and secure than a real database model; Applies to: Data)
- [ ] [Ch. 7] For solutions distributed to many customers, split every package into Core (protected, customer cannot change) and Custom (customer may change); new customers import both (Why (as stated): Ship upgrades (v2, v3, v4) cleanly; Applies to: Packaging)
- [ ] [Ch. 7] Customers should always take new Custom items; modified items are their choice; customization must never change the contract (initialization data) between core and custom items, including Create New Job and Activity forms (Why (as stated): Upgradability; Applies to: Packaging)
- [ ] [Ch. 7] Design processes with customization points (Why (as stated): Upgradability; Applies to: Process design)

## Ch. 8 Troubleshooting: Business process management (Forms, Processes, Business rules, Performance, General)

- [ ] [Ch. 8] Form displays wrongly (What to do (as stated): Use "preview", or deploy and test in the deployed environment)
- [ ] [Ch. 8] Form action/control misbehaves (What to do (as stated): Disable all unrelated actions to isolate)
- [ ] [Ch. 8] Need to see hidden data (form variables) (What to do (as stated): Temporary debug panel filled by Same Page actions; remove afterwards)
- [ ] [Ch. 8] Building a synchronous process (What to do (as stated): Build it asynchronous first to prove behaviour)
- [ ] [Ch. 8] Debug synchronous process (What to do (as stated): Check event log; turn Record history on to see path and final variable values in job viewer; add XOR decisions/branching rules with end nodes as breakpoints; copy isolated node into a test process)
- [ ] [Ch. 8] Debug asynchronous process (What to do (as stated): Check job notes; turn Record history on; add manual activities as breakpoints to inspect and set variables; "Restart at" to jump to the breakpoint)
- [ ] [Ch. 8] Work missing from work queue (What to do (as stated): Use Job Viewer to find job location and assignee; check: activity not removed on a non-dependent path (watch loops); group/role members correct; no blocking preconditions; no blocking dependents (each dependent path in a loop must run the same number of times); not already taken (Reset Taken Activity screen); you are not an excluded resource; exit rules not met)
- [ ] [Ch. 8] Business rule wrong (What to do (as stated): Test in Advanced Studio with sample input/output; then follow synchronous debugging)
- [ ] [Ch. 8] Slow process (What to do (as stated): Read durations in process history; use **Time Pending (in secs)** in Job History DB data to see whether polling leaves activities pending too long)
- [ ] [Ch. 8] System tasks (job evaluation, retention, archiving, monitoring) not running (What to do (as stated): Check execution interval and that the core worker service is started)
- [ ] [Ch. 8] Automatic activities not running though core worker runs and no log errors (What to do (as stated): Check for looping activities taking precedence over other scheduled activities)

## Ch. 8 Troubleshooting: Capture and Transformation Server

- [ ] [Ch. 8] Classification/extraction differs between Transformation Designer and runtime (What to do (as stated): Usually the runtime image differs. Add a temporary dummy activity before classification/extraction, find the document in Repository Browser, export it via context menu, load it in Transformation Designer and compare)
- [ ] [Ch. 8] Transformation Server not picking up activities (What to do (as stated): Check: server running; service account has "run as a service" in Windows local policy; `EnableSynchronousCalls` set to false in its config if you expect non-push activities (as worded); no unmet precondition on capture activities; polling idle interval can be shortened with `PollingTimeout` in the config file)
- [ ] [Ch. 8] PollingTimeout (What to do (as stated): Not supported on production systems)

## Ch. 8 Troubleshooting: VRS

- [ ] [Ch. 8] After importing a process or package containing a Scan/VRS profile, scanning a new job fails with "The selected VRS Profiles(s) could not be found" (action ScanControlLoadBatchAction) (What to do (as stated): Restart IIS so the imported Scan/VRS profile settings reach the client)

## Ch. 9 PDF handling

- [ ] [Ch. 9] Convert files to TIFF with the Document conversion activity (Why (as stated): Uses newer libraries; more efficient; Applies to: Capture processes)
- [ ] [Ch. 9] Use the PDF generation activity to turn image files (GIF, JPEG, PNG, HEIF, HEIC, BMP, JFIF) into PDF; also to recreate a PDF if the business process needs one (Why (as stated): Stated; Applies to: Capture processes)
- [ ] [Ch. 9] Image processing is legacy; if used on PDFs, disable algorithms that change page dimensions (auto crop, auto rotate, deskew, etc.) (Why (as stated): Matters when PDF text layers are used for extraction or dimensions would differ from PDFs in Transformation Designer; Applies to: Capture processes)
- [ ] [Ch. 9] Place Image processing as early as possible, before Transformation and Validation activities (Why (as stated): Online learning must run on the same image as Transformation and Validation; Applies to: Capture processes)

## Ch. 10 Extraction and Classification Group design

- [ ] [Ch. 10] Create classification and extraction groups initially in Advanced Studio; then edit partly in Transformation Designer, partly in Advanced Studio (Why (as stated): Stated workflow; Applies to: Capture projects)
- [ ] [Ch. 10] Create extraction groups first (Why (as stated): A classification group needs at least one extraction group before it can be saved or released; Applies to: Capture projects)
- [ ] [Ch. 10] A new Transformation Designer project (or a Transformation project imported from the file system) is a shared project: classification and extraction in one project, no separate groups (Why (as stated): Definition; Applies to: Capture projects)
- [ ] [Ch. 10] Rearrange project structure (shared project, classification group or extraction group) only in Advanced Studio (Why (as stated): Stated; Applies to: Capture projects)
- [ ] [Ch. 10] Prefer groups when several designers must work in parallel (e.g. CG with EG_AB for types A and B and EG_C for type C lets three designers work at once) (Why (as stated): Main advantage of groups; Applies to: Team capture work)
- [ ] [Ch. 10] With groups, changing CG structure means changing each linked EG structure too, one at a time (edit CG, close, open EG; move classes with the class Parent property); WinWrap scripts may need duplicating across groups (Why (as stated): Disadvantage of groups; Applies to: Capture projects)
- [ ] [Ch. 10] Formatting, validation configuration and validation form design are always configured in Advanced Studio (Why (as stated): Either project model; Applies to: Capture projects)
- [ ] [Ch. 10] Use strong descriptive field names, e.g. PatientTelephoneNumber and InsuranceTelephoneNumber, not PatTelNum and InsTelNum (Why (as stated): Field names become WinWrap script variable names; helps hand-over and mapping to formatting/validation rules (see "Name conventions" in Advanced Studio Help); Applies to: Naming)
- [ ] [Ch. 10] Plan each class's fields and their order (including auxiliary/dummy fields) completely before first save/release (Why (as stated): After save, new fields go into a new field group (e.g. Field1a added between Field1 and Field2 lands in FieldGroup2 and reappears after Field2); fields cannot be moved between field groups in Advanced Studio; Applies to: Capture fields)
- [ ] [Ch. 10] When adding/removing document type fields, regenerate and re-release the document form: overwrite if no active documents; create a new form if active documents exist (new form for new docs, old form for existing) (Why (as stated): Live documents keep working; Applies to: Versioning)

## Ch. 11 Validation and formatter implementation: Formatting and Field formatters

- [ ] [Ch. 11] Define field formatting in Advanced Studio; formatting methods exist in Transformation Designer because some locators (e.g. Invoice Group) use them (Why (as stated): Stated; Applies to: Capture fields)
- [ ] [Ch. 11] Use the Transformation Designer date formatter for dates like "January 13, 2016" (e.g. invoices) (Why (as stated): The TotalAgility extraction group date formatter lacks the month replacement dictionary and fails on such dates; Applies to: Capture fields)
- [ ] [Ch. 11] Optionally clean extracted values with a Transformation Designer formatting rule before TotalAgility formatting/validation (Why (as stated): Stated advantage; Applies to: Capture fields)
- [ ] [Ch. 11] Test extraction without formatting/validation to improve extraction; with them for benchmarking golden files (Why (as stated): Golden files are usually formatted and validated; Applies to: Testing)
- [ ] [Ch. 11] Field formatters (Capture > Field formatters): standard Date, Amount, Percentage; non-standard Business rule (Why (as stated): Options; Applies to: Capture fields)
- [ ] [Ch. 11] A formatting business rule needs case-sensitive variables in this order: input `FieldText` (string); outputs `IsValid` (boolean), `ErrorMessage` (string), `FormattedText` (string), `FormattedValue` (string) (Why (as stated): Rule will not work otherwise; Applies to: Business rules)
- [ ] [Ch. 11] Use the Expression activity for formatting with set variables such as Uppercase, Lowercase, Trim, Left, Mid, Right, Replace (Why (as stated): Simple formatting; Applies to: Business rules)

## Ch. 11 Validation and formatter implementation: C# activity, Visual Studio editor, Validation, Capture table input

- [ ] [Ch. 11] C# activity gives better testing and overview than a business rule; needs basic Visual Studio C# knowledge (Why (as stated): Stated; Applies to: Custom code)
- [ ] [Ch. 11] Write, edit and test C# in Visual Studio, then paste into the C# activity Configuration tab, validate, test, then save and release the rule (Why (as stated): The in-product code box is small, no syntax highlighting, IntelliSense or testing; Applies to: Custom code)
- [ ] [Ch. 11] In Visual Studio reference Agility.Server.Scripting.dll (default C:\Program Files\Tungsten\TotalAgility\CoreWorkerService) and use the skeleton's `ScriptParameters` parameter; mark the entry method with `StartMethodAttribute` (the IBAN example writes it as [StartMethod]); read inputs from `InputVariables` by name (e.g. `FieldText`; the IBAN validator reads its field by the field's own name, Iban) and write outputs to `OutputVariables` with bracketed names (e.g. [FormattedText], [IsValid], [ErrorMessage]) (Why (as stated): Pattern from the guide's SSN formatter (ddd-dd-dddd) and IBAN validator examples; Applies to: Custom code)
- [ ] [Ch. 11] Standard class-level validation methods in an extraction group: Date, Regular Expression, Standard (single-field only). Business rule is non-standard, for single- or more commonly multi-field rules (Why (as stated): Options; Applies to: Validation)
- [ ] [Ch. 11] A validation business rule: inputs are the fields used (string each, one if single field); outputs case-sensitive in order `IsValid` (boolean), `ErrorMessage` (string) (Why (as stated): Rule will not work otherwise; Applies to: Validation)
- [ ] [Ch. 11] Simple rule that fits one screen without scrolling (e.g. Amount1 + Amount = Total: one decision, two expressions): use the C# activity Configuration tab. Complex rule needing scrolling: use the Visual Studio C# editor. Very complex logic: build a custom DLL and use it via the TotalAgility store in a .NET activity (example: IBAN validation) (Why (as stated): Readability and maintenance; Applies to: Custom code)
- [ ] [Ch. 11] You can validate a whole table, not just cells (e.g. mark an empty table invalid to block Validation completion); a validation rule accepts a table column or a whole table field (Why (as stated): Capability; Applies to: Capture tables)
- [ ] [Ch. 11] If rules cover both the table field and its columns, put all logic in one multi-field validation business rule; do not mix single-field column rules with a separate multi-field rule taking the same table (Why (as stated): A multi-field rule setting the table valid/invalid marks all rows so, overriding cell results; Applies to: Capture tables)
- [ ] [Ch. 11] The above does not apply if the multi-field rule has no table input or no single-field rule is on any column (Why (as stated): Exception; Applies to: Capture tables)

## Ch. 12 Folder and document locks (Deleting objects, input variables, Web Capture control)

- [ ] [Ch. 12] Folder exclusive lock: change anything in the folder hierarchy (propagates down). Document exclusive lock: update only; delete, split or move needs the containing folder's lock (Why (as stated): Lock semantics; Applies to: Capture design)
- [ ] [Ch. 12] Scan Create New Job (SCNJ) creates and locks a folder when the form loads; attended and unattended capture activities also need locks (Why (as stated): Know where locks come from; Applies to: Capture design)
- [ ] [Ch. 12] Deleting an object needs an exclusive lock on the folder directly above it (to delete folder C you need a lock on folder B) (Why (as stated): Lock semantics; Applies to: Capture design)
- [ ] [Ch. 12] Parallel sub-processes on sub-folders with a Delete activity: put Delete in a thread pool of size one (serial deletes), or delete the parent folder from the parent process after all sub-processes finish (Why (as stated): Delete locks the parent of the deleted sub-folder; Applies to: Sub-processes)
- [ ] [Ch. 12] Document-as-input (e.g. Partial Completion creating a job per classified document) needs an exclusive document lock; folder-locked vs document-locked collisions give errors ("The Document cannot be locked since one of its parent folders is already locked", action DocumentReviewControlLoadBatchAction; "The Folder cannot be locked since its hierarchy contains already locked objects", action ValidationControlLoadbatchAction) (Why (as stated): Lock collisions; Applies to: Capture design)
- [ ] [Ch. 12] Loops or any design acting on documents directly can collide too; use preconditions to wait for conflicting jobs/activities (Why (as stated): Avoid locking collisions; Applies to: Loops)
- [ ] [Ch. 12] Web Capture control locks the folder on scan/upload and releases it on the toolbar Save button; if Save is hidden, call the control's Save action before users touch folder content outside the control and before later capture activities (Why (as stated): Release locks; Applies to: Ad hoc capture forms)

## Ch. 13 Handle document retention (Reporting database)

- [ ] [Ch. 13] Frequency (Detail (as stated): Reporting Service purges once a day, tracked in `retention_stamp`; each ETL cycle checks whether a day has passed)
- [ ] [Ch. 13] Purge conditions (Detail (as stated): Document deleted (explicitly, by merge, or by documents DB retention: `is_deleted`) or completed (`is_processing_completed`); AND either in a range Tungsten Analytics for TotalAgility marked processed (`etl_job` table, `etl_status` = -1) or `dt_last_proc_datetime` older than the policy days)
- [ ] [Ch. 13] Order (Detail (as stated): Retention runs before all ETL and blocks ETL until done; schedule the Reporting service outside peak hours so the first purge does not overload the system)
- [ ] [Ch. 13] Failure (Detail (as stated): Warning written, ETL continues, retry next day)
- [ ] [Ch. 13] Default / recommendation (Detail (as stated): Default 3650 days (10 years); recommended lower, e.g. 30 days; lower still under heavy load once data is surely loaded and not needed)
- [ ] [Ch. 13] Lower bound (Detail (as stated): Not lower than the lag shown by the latest dt_end_datetime / dt_last_sess / dt_action_time (ETL from wsa_messages can lag))
- [ ] [Ch. 13] Too high (Detail (as stated): Heaviest tables (doc_sess_snapshot_fact, field_accum_fact, object_audit_fact, field_changes_fact) overload; ETL cycles slow or time out)
- [ ] [Ch. 13] Unprocessed Incomplete Messages policy (Detail (as stated): Controls how long orphaned incomplete wsa_messages remain (after abnormal termination or network issues); keep default 30 days)

## Ch. 14 Image quality in the Capture Client image viewer

- [ ] [Ch. 14] If image display quality matters, use Chrome (Why (as stated): The viewer uses each browser's own scaling algorithm, so quality varies and is outside TotalAgility's control; Chrome downscales better; Applies to: Capture Client users)

## Ch. 15 Online learning (administration, system task, classification, extraction, intervals)

- [ ] [Ch. 15] Delete unused accumulated training samples from the Production database, but not directly in Production: download New Samples to Test/UAT via Transformation Designer (Document Sets > **Download New Samples**, then **Import** into the Extraction training set), resolve conflicts, delete unused, train, test, export package, import into Production (Why (as stated): Samples grow the Production DB; Applies to: Environments)
- [ ] [Ch. 15] On importing the updated package, the system discards the previous Dynamic Specific Knowledge Base (SKB) state and uses the new one (Why (as stated): Gotcha; Applies to: Deployment)
- [ ] [Ch. 15] Run the **Online Learning** system task at most once per hour; once a day is usually enough (especially invoices); never every minute (Why (as stated): Each run makes a new knowledge base file; benefit only shows when a similar new document arrives; Applies to: System tasks)
- [ ] [Ch. 15] Ensure enough space on the install drive (typically C:) if running it more than once a day (Why (as stated): Knowledge base files are stored there and old ones are kept while jobs may need them; Applies to: Infrastructure)
- [ ] [Ch. 15] Classification Online Learning is configured in Transformation Designer **Advanced Online Learning Options** and needs a Classification Group; with separation enabled it becomes Separation & Classification online learning (Why (as stated): Prerequisite; Applies to: Capture)
- [ ] [Ch. 15] Use dynamic classifiers; import training documents and retrain classification at set intervals (Why (as stated): Without Dynamic Classifiers, collected docs help only after import and retrain; Applies to: Capture)
- [ ] [Ch. 15] Extraction Online Learning works only for trainable locators. Recommended: use dynamic knowledge bases, enable **Automatic training after validation**, set each trainable field to **Show in training dialog** and **Monitor for automatic learning**, use only clean documents with all trainable fields, import and retrain regularly (Why (as stated): Quality; Applies to: Capture)
- [ ] [Ch. 15] If the scheduled task runs after the next scan, that new activity does not benefit from documents since the last run (Why (as stated): Timing gotcha; Applies to: Capture)
- [ ] [Ch. 15] Retrain regularly: Dynamic Extraction Knowledge Base is used only when other methods fail, and a growing dynamic KB (and growing dynamic classifiers) slows the project / Transformation Server (Why (as stated): Performance; Applies to: Capture)
- [ ] [Ch. 15] Example import intervals: 1, 2, 3, 4 weeks, 2, 3, 6 months, 1 year; adjust to volume; after one year retrain about every six months (Why (as stated): Most training docs arrive early in production; Applies to: Capture)

## Ch. 16 Automated export and import of packages (SDK)

> Warning from the note: "The guide names the import APIs with "Export" in them (and reuses `ExportPackageToFile()` for import); this looks like a documentation error. Verify the real import method names in the SDK reference before coding."

- [ ] [Ch. 16] Export, recommended (API (as written in the guide): PackageService `ExportPackageToBytes()`; Note: Byte array returned from server to caller)
- [ ] [Ch. 16] Export (API (as written in the guide): PackageService `ExportPackageToFile()`; Note: File must be accessible from the server)
- [ ] [Ch. 16] Import, recommended (API (as written in the guide): PackageService `ExportPackageFromBytes()`; Note: Byte array passed from caller to server)
- [ ] [Ch. 16] Import (API (as written in the guide): PackageService `ExportPackageToFile()`; Note: File must be accessible to the server)

## Ch. 17 Monitor TotalAgility operating performance; Ch. 18 Monitor linked servers

- [ ] [Ch. 17] Track TotalAgility Windows Performance Counters with Tungsten Monitor and alert on out-of-range values (Why (as stated): Measure key indicators of critical services; Applies to: Operations)
- [ ] [Ch. 17] For linked servers, use Tungsten Monitor's Distributed Server feature with a remote monitor at each location (Why (as stated): Proactive monitoring at every linked location, viewed centrally; Applies to: Operations)

## Rules the note writes as prose

- [ ] Ch. 7 Solution building, general approach: "Build non-UI parts (documents, processes, rules) first; TotalAgility can present data without forms, so flow can be played back and system-tested early, avoiding UX rework."
- [ ] Ch. 7 Solution building, general approach: "Review all installed system defaults before production (see "System settings" in Advanced Studio Help)."
- [ ] Ch. 7 Configuration management: "TotalAgility has no direct integration with configuration management tools. Two approaches; the guide recommends standalone (most productive, least downtime from check-in conflicts)."
- [ ] Ch. 7 Configuration management, standalone change-tracking process: "Use product Export to create a separate ZIP file per item"; "Store ZIPs in a configuration management tool"; "Appoint a Build Master"; "Developers send the Build Master an exported ZIP with only changed elements plus a note of what changed"; "Daily at minimum the Build Master imports latest ZIPs, updates and exports the package, and alerts developers and QA that a working package is available."
- [ ] Ch. 4 Security, uploads: "apply Microsoft IIS security best practices before installation"; "limit file sizes in the web server after understanding expected sizes; use a server virus scanner, a firewall appliance or a WAF with virus scanning." (on-premise)
- [ ] Ch. 2 Performance, plural APIs: "Plural API examples given: document methods `MergeDocuments`, `RejectDocuments`, `UnRejectDocuments`, `UpdateDocumentsProcessingCompleted`, `DeleteDocuments`; page and field methods `RejectPages`, `UpdatePages`, `UpdateWords`, `ValidateDocumentFields`, `ValidateFolderFields`."
- [ ] Ch. 13 Document retention: "schedule the Reporting service outside peak hours so the first purge does not overload the system" (from the table above; repeated because it is easy to miss).
- [ ] Ch. 16 Automated export and import of packages: "The guide names the import APIs with "Export" in them (and reuses `ExportPackageToFile()` for import); this looks like a documentation error. Verify the real import method names in the SDK reference before coding."
- [ ] Ch. 17 Monitoring: "TotalAgility exposes Windows Performance Counters (see Administrator's Guide "Performance Counter usage"); Tungsten Monitor can track them and alert on out-of-range values." (on-premise)

## Gaps the note records (the guide is silent here; do not invent a rule)

- "No naming convention for processes, forms, variables or packages beyond "clear display names" and descriptive capture field names; no version numbering scheme. Not stated in the docs." Use the naming rules in `tenant-profile.local.md`.
- "No numeric limits on activities or variables per process, loop counts or timeouts ... Not stated in the docs."
- "No web service-specific guidance beyond the whitelist and exception handling for failed calls; nothing on retries or timeouts per web service."
