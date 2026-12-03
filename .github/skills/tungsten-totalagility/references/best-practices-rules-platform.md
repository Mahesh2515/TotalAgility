# Best practices rules: Platform

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Ch. 1 Deployment topologies (incl. High availability and scaling)
- Ch. 2 Performance: Database
- Ch. 2 Performance: Form, Process, System monitoring, Capture Client, plural APIs
- Ch. 3 Transformation Server instances
- Ch. 4 Security: data at rest, data in transit, privileges, internal vs external users
- Ch. 4 Security: malicious uploads, server hardening, whitelist
- Ch. 5 Database (Sizing, Deployment, Memory, Maintenance, Resiliency)
- Ch. 6 Generative AI provider configuration

## Ch. 1 Deployment topologies (incl. High availability and scaling)
Deployment choice is driven by requirements: performance, low cost, ease of maintenance, no single point of failure / high availability, adequate security.

| Rule | Why (as stated) | Applies to |
|---|---|---|
| Install the Transformation Designer and the Reporting Server on their own dedicated servers | Both do highly CPU-intensive work; dedicated servers perform better. All topologies assume this | Infrastructure |
| Install Message Connector and Core Worker service on the same computer | Stated as a requirement (note box) | Windows services |
| TotalAgility Windows services = Core Worker service, (Import) Message Connector, Export Worker, Streaming service | Definition used by all topologies | Infrastructure |
| Topology 1, Combined Web App + Windows services on one server: acceptable only when the volume of non-capture automatic activities is low | Pro: SDK-to-Core calls in memory (fastest). Con: web server talks directly to DB; less secure than split; web server also runs background tasks | Small deployments |
| Topology 2, Separate tiers for Web and App (Web tier = SDK services only; App tier = Core web services + Windows services) | Pro: web tier never touches the DB, so extra security layers on App server. Con: SDK calls are slower (cross-machine call to Core) | Security-sensitive |
| Topology 3, Combined Web App (services disabled) with separate App Servers running the Windows services | Frees web server from Windows-service CPU load; SDK calls still in memory; SDK requests perform better than topology 2. Con: web server talks directly to DB | Performance |
| Topology 4, Separate tiers for Web, Core services App and Windows Services App | Pro: web server never touches DB; dedicated Core App server for web requests; dedicated App server for background tasks. Con: SDK calls cross-machine | Security + scale |
| High availability: spread Windows services across multiple servers (horizontal scale); not all services need to run on one server, disable some and run them on other App servers | Load distribution and resiliency | HA |
| High availability: install the Reporting and Transformation servers on their dedicated servers (the chapter introduction words this as the Transformation Designer and the Reporting Server) | Listed among the high availability recommendations | HA |
| Load balance multiple web servers in a web farm | Neither web tier nor load balancer is a single point of failure | HA |
| Where Web/App are split, load balance the App servers (balancer between web and app servers) | HA | HA |
| Use clustering, mirroring or replication of the database | Prevent single point of failure | HA |
| Use a backup license server | Protect against failures | HA |
| Scale vertically (more memory/cores) and/or horizontally (same software on multiple app servers; load-balanced web servers) | Meet increasing load | Scaling |

**Gotchas:** The guide points to the "Scaling and Resiliency" section of the Architecture Guide for more; that guide is not in this lane.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 2 Performance: Database
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Move finished jobs to archive tables or purge them on completion or periodically | Keeps live table size minimal so they do not grow continually | Jobs / DB |
| Switch the audit log off if not required | Improves performance and reduces DB size | System settings |
| Define retention policies at both system and process level from the outset | Manage DB growth from the start | Processes, system |
| Online index maintenance is your choice, but weigh its costs: more memory/disk IO (second index copy); clustered index rebuild duplicates index and data, hurting concurrent activity; transaction logs grow (REDO); more locking; final Sch-M lock blocks all access to the table | Performance impact on TotalAgility | SQL Server DBA |
| With SQL Server parallelism: Properties > Advanced > Parallelism, **Cost Threshold for Parallelism** = 35 | Stated setting | SQL Server |
| SQL Server 2016: per TotalAgility DB, Properties > Options > Automatic, **Auto Update Statistics Asynchronously** = True | Stated setting | SQL Server 2016 |
| Set MAXDOP for the server or each TotalAgility DB per Microsoft's recommendation for the DB server's core count | Stated | SQL Server |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 2 Performance: Form, Process, System monitoring, Capture Client, plural APIs
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Decide whether to use form cache and what size; default size is already set appropriately | Trade-off between speed of often-used forms and client memory | Forms |
| Do not make large work queue calls or job searches; queries returning more than 50 rows hurt performance | Performance | Forms, SDK queries |
| Do not search with process variables | Outdated; kept in APIs only for backward compatibility | Job search |
| When all steps are automatic, use synchronous processes | System converts them to .NET code, greatly reducing server load | Process design |
| Expect latency in asynchronous maps even at low volume: at least 1 second (default core worker polling interval) between automatic activities, so a 20-activity async map takes over 20 seconds | Demo/low-volume performance surprise | Process design |
| Automatic capture activities: the Transformation Server sleeps 30 seconds after inactivity, slowing map progress | Demo/low-volume performance surprise | Capture processes |
| Use Tungsten Monitor for service-level metrics, history and real-time status | Operational health | Operations |
| For large jobs in Capture Client, use Chrome | Best UI responsiveness, especially with large jobs or undocked image viewer / web capture control | Capture users |
| For remote sites, deploy Scan Agent Service | Enables asynchronous job uploads, better scan throughput | Remote scanning |
| Each SDK call is a DB round trip; when accessing many objects use plural APIs that take collections of IDs or indexes | Much less DB communication than repeated singular calls | Custom code / SDK |

Plural API examples given: document methods `MergeDocuments`, `RejectDocuments`, `UnRejectDocuments`, `UpdateDocumentsProcessingCompleted`, `DeleteDocuments`; page and field methods `RejectPages`, `UpdatePages`, `UpdateWords`, `ValidateDocumentFields`, `ValidateFolderFields`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 3 Transformation Server instances
Push activities: when a process runs multiple automatic steps and returns the next activity to the user in the same job, classification, extraction, image processing and similar are pushed to the Transformation Server instead of the server polling for work. Any allowed instance can process a push activity.

| Rule | Why (as stated) | Applies to |
|---|---|---|
| Set `EnableSynchronousCalls` to false on servers that should not process push activities | Restrict which servers take push work | Transformation Server config |
| Set `SynchronousOnlyProcessing` to true on servers that should only process push activities | Dedicated push servers | Transformation Server config |
| On servers doing both normal and push activities, set `ReservedSlotsNumber` to 1 or 2 | Stops the occasional push activity getting stuck in the queue | Transformation Server config |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 4 Security: data at rest, data in transit, privileges, internal vs external users
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Use secure server variables for sensitive values | Protects sensitive data stored in server variables | Solution design |
| Encrypt with SQL Server TDE only the DBs holding sensitive data (main TotalAgility DB and Documents DB) | Encryption costs performance | DB |
| Encrypt configuration files with the .NET utility (Installation Guide, "Encrypt and decrypt the TotalAgility configuration files") | They hold connection strings and other secrets | Install |
| Use secure global variables in forms | Global variables in forms are visible and editable in the browser | Forms |
| Use HTTPS, especially for public-facing sites (needs a valid certificate) | Protect data in transit | Web tier |
| Public-facing: web server in a DMZ behind a firewall; HTTPS on the application tier too if web-to-app traffic must be secure; add a firewall between web and app tiers | Extra security | Topology |
| Optionally use SQL Server connection encryption | Secures data to/from DB | DB |
| Apply the Principles of Least Privilege | Increase security | Resources, accounts |
| Configure separate websites for internal (LAN) and external (internet) users; use different web servers for different security requirements | Intranet and public sites have different restrictions | Web tier |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 4 Security: malicious uploads, server hardening, whitelist
Uploads (OWASP-based): apply Microsoft IIS security best practices before installation (Configure Web Server Security, Configuring Security, IIS Operations Guide, Understanding Built-In User and Group Accounts, IIS Security Checklist); limit file sizes in the web server after understanding expected sizes; use a server virus scanner, a firewall appliance or a WAF with virus scanning.

| Hardening measure (IIS; apply some or all depending on your setup; level as the guide states it) | Setting as stated | Why |
|---|---|---|
| Cross-site scripting protection (response header at the TotalAgility web-app level) | `X-Xss-Protection=1; mode=block` | Browser blocks response on detected attack |
| URL Scan Module | Install; filter query strings and headers | Blocks harmful requests, mitigates SQL injection |
| MIME type risk (header at the TotalAgility web-app level) | `X-Content-Type-Options=nosniff` | Drive-by downloads |
| Disable client cache (at the IIS Server level) | Run as admin: appcmd set config /section:staticContent /clientCache.cacheControlMode:DisableCache. Also, at the IIS level, add response headers Cache-Control=no-cache; no-store; must-revalidate, Pragma=no-cache, Expires=0 | Stated |
| HSTS | web.config rewrite rule redirecting HTTP to HTTPS and outbound rule adding Strict-Transport-Security `max-age=31536000`; needs IIS URL rewrite module | Protocol downgrade, cookie hijack |
| Content security policy (response header at the IIS level) | `Content-Security-Policy=default-src https: data: blob: 'unsafe-inline' 'unsafe-eval'` | Counter XSS |
| Anti-clickjacking | `X-Frame-Options=SAMEORIGIN` | Clickjacking |
| Disable OPTIONS verb | Request Filtering -> HTTP Verbs -> Deny Verbs | Hides attack info |
| Remove unnecessary headers (e.g. X-Powered) | IIS HTTP Response Headers module | Reconnaissance |

| Rule | Why (as stated) | Applies to |
|---|---|---|
| In System settings Whitelist configuration (Advanced Studio), clear **Allow All** and list every DB connection string and web service URL the solution needs | Protects against malicious database connections and web service URLs | Web services, DB connections |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 5 Database (Sizing, Deployment, Memory, Maintenance, Resiliency)
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Size the DB server to throughput (jobs, documents) and solution design; many long-running cases may need larger DBs | Sizing | DB |
| Use retention policies; switch auditing off if not required | Manage growth | DB |
| Reporting database on a separate DB server from core TotalAgility DBs | Reduce load on core DB server | DB |
| Documents database on its own physical disk | Limit disk IO contention | DB |
| DB data and transaction logs on different (preferably physical) drives; sample layout: install E:, data D:, index I:, logs L:, TempDB T:, backups F: | IO distribution; volume sizes/IOPS depend on load | DB |
| Format disks holding MSSQL files with 64K block size | Stated | DB |
| File growth as fixed values, not percentages: 256 MB for data, index and log files | Stated | DB |
| Service account for all SQL Server services; install only the SQL Server Engine (no Analysis/Reporting/Integration services) | Stated | DB |
| Apply service packs/CUs; non-production must be on the same updates as production | Parity | DB |
| Enable TCP/IP; enable mixed mode authentication | Stated | DB |
| TempDB: move off the install drive, consider multiple data files, pre-grow manually to final size, do not enable autogrowth | Avoid contention | DB |
| Max SQL Server memory = physical memory minus OS and other instances/usage | Stated | DB |
| Antivirus allowed on SQL servers but exclude Microsoft-listed files | Avoid scan bottlenecks | DB |
| Schedule maintenance for index fragmentation, statistics, backups, archiving; transaction log backups every 15 minutes are typically appropriate | Log growth vs performance | DB |
| Watch fast-fragmenting tables (LIVE_ACTIVITY, LIVE_ACTIVITY_RESOURCE, EMBEDDED_PROCESS, WORKER_TASK, JOB, JOB_HISTORY, JOB_VARIABLE_HISTORY, LIVE_WORKQUEUE_DEFINITION): reorganize indexes often, rebuild less often | Throughput-dependent fragmentation | DB |
| This row and the next two apply when the current SQL DMV or STATS indicate an index issue and sufficient SQL resources exist. Consistently fragmented index: initial fill factor 80% on rebuild, then reduce gradually | Fewer page splits and less IO | DB |
| Index over one million pages: evaluate Large Page Allocations (8KB to 2MB) if memory allows | Performance | DB |
| High-throughput sequential GUID/identifier PK index: rebuild with `OPTIMIZE_FOR_SEQUENTIAL_KEY = ON` | Latch control, throughput, memory pressure | DB |
| Use SQL Server clustering, replication or mirroring | Resiliency | DB |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 6 Generative AI provider configuration
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Azure OpenAI: you can skip the model name | The endpoint already contains the model name | GenAI provider |
| Plan model testing and switch models before provider deprecation dates | Avoid production impact | GenAI provider |
| Copilot for extraction: do not change temperature | System ignores it and always uses 0 for deterministic, repeatable extraction | Extraction |
| Copilot for extraction: do not specify an imaging model | Only text is sent to the LLM; imaging model ignored | Extraction |
| Do not use the Seed setting in production (may help demos) | Seed gives repeatable results for OpenAI models; production does not reprocess the same document | Extraction |
| Use Tungsten AI (default), Azure OpenAI or an OpenAI-compatible provider with tested models | Other providers risk accuracy (inconsistent, wrong structure) and performance (latency, rate limits, outages, cost) | Extraction |
| Treat highlighting as guidance only | Highlights can be larger than the text; inferred data may highlight inconsistently or as a small rectangle top left; may be impossible with text-based LLMs | Validation UX |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf
