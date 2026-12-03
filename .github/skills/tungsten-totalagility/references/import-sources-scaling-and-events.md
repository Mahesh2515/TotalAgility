# Import sources: Scaling and events

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Example: importing Tungsten Automation XML files (FILE import source)
- Vertical scaling of import sources (ingestion threads)
- Vertical scaling of import sources (ingest threads)

## Example: importing Tungsten Automation XML files (FILE import source)
Worked example: drop standard Tungsten Automation XML files (with referenced multi-page TIFF) in a watched folder and import them, mapping XML fields to TotalAgility fields while tolerating mismatches.

XML structure (root ImportSession > Batches > Batch > BatchFields, Folders > Folder > IndexFields, Documents > Document > IndexFields, Pages > Page with ImportFileName) and how each tag maps:

| XML tag | Maps to in TotalAgility |
|---|---|
| `<Batch BatchClassName="Institutional">` | Process to start. If present it overrides the import source's process; if absent the process set on the import source is used. You may create a process with the same name as the BatchClassName. |
| BatchField elements (Name/Value) | Process initialization variables |
| `<Folder FolderClassName="Institutional_Folder">` | The process's folder initialization variable; FolderClassName = folder name; nested folders = subfolders |
| Folder IndexField elements | Folder fields |
| `<Page ImportFileName="Tran_2_Env_Page_1.tif"/>` | Each page tag becomes either a page or a document |

Document element: FormTypeName holds classification group and document type separated by a pipe (example Institutional_CG and Institutional_DT); its IndexField elements map to document fields.

Capture-side setup (mirror the XML):
1. **Workflow** > **Business processes**: create process "Institutional".
2. **Capture** > **Extraction groups**: new group (contains default `RootDocumentType`); under it create document type "Institutional_DT"; add a field group with document fields FormName, FormNumber, WorkSubType, WorkType, Amount; save and release.
3. **Capture** > **Classification groups**: create "Institutional_CG"; enter it in the **Extraction groups** box; save and release.
4. Create folder "Institutional_Folder" with subfolder "Inst_WorkItem"; add a folder field group with the folder IndexFields (AccountNumbers, AdvisorCodes, ... ServiceTeam); save and release.

Import source (**Integration** > **Import settings**, minimum config, Type FILE):

| Group | Setting | Value in example |
|---|---|---|
| General | **Type** | FILE |
| General | **Display name**, **Active** | set; must be active |
| General | **File detection mode** | how files in the folder are picked up |
| General | **User name** / **Password** | account with modify or full control on the watched folder; check with **Test file import** |
| XML processing | **Tungsten XML import mode** | **Map XML fields to TotalAgility fields and allow fields mismatch** |
| XML processing | **Tungsten XML page tag processing level** | **Document** |
| XML processing | **Create document from XML content** | Default: Clear. When set, the XML rendering feature of the Document conversion activity can be used (page size, orientation, XSLT) |
| Associated actions | **Job type** | **Create new job** |
| Associated actions | **Process** | "Institutional"; if empty, BatchClassName from the XML is used |

**Gotchas:** with page tag processing level "Page" on a multi-page TIFF, only the first page of the TIFF is imported. Full FILE options are on the File import source page (other lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Examples/c_importxmlfile.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Examples/t_configurationincapture.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Examples/t_configimportsources.html

## Vertical scaling of import sources (ingestion threads)
Lets large tenants on a multi-tenant Import Connector raise ingestion throughput without scaling out the Core Worker service, while small tenants keep their throughput.

Knobs:
- Tenant Management System: **Maximum Ingest threads** (max concurrent polls allowed for an import source for the tenant) and **Override Maximum Ingest threads**.
- Advanced Studio: **Max concurrent polls** (**Integration** > **Import Settings** > Connection > Import Source > **General**).

Two local import connection modes:
- Storage mode: Message Connector pulls documents into its internal storage; TotalAgility fetches via the Message Connector web service. Recommended for larger jobs.
- Direct mode: used for local import connections in direct mode and for shared connectors.

Storage mode values:

| Value | Meaning | Default | Where |
|---|---|---|---|
| `PrefetchSize` | Messages prefetched by Message Connector from passive inputs; input halts when reached | 1 | Message Connector - Configuration > General > Prefetched messages |
| `IngestTaskInterval` | Interval of the Ingest system task (keep default; runs every minute by default) | 1 min | **System** > **System settings** > System > System tasks > Ingest Local Connectors / Ingest Shared Connectors |
| `MaximumNumberofMessagesToImport` | Max messages imported per Ingest task call | 50 | `Agility.Server.Core.WorkerService.exe.config` |
| `IngestSystemTaskThreadPoolSize` | Thread pool for the Ingest system task (shared with other tasks) | 4 | `Agility.Server.Core.WorkerService.exe.config` |

Direct mode values:

| Value | Meaning | Default | Where |
|---|---|---|---|
| `MaximumDirectIngestThreads` | Max direct import threads per tenant and core worker | 1 | In order of preference: tenant **Override Maximum Ingest Threads** (TMS), service profile on the data center (TMS), `Agility.Server.Core.WorkerService.exe.config` |
| `DirectIngestBurstDurationInSeconds` | How long a worker thread keeps importing continuously | 600 s | `Agility.Server.Core.WorkerService.exe.config` |
| `IngestSystemTaskThreadPoolSize` | As above | 4 | same config |
| `MaxConcurrentPolls` | Max concurrent threads for one input per Core Worker | Not stated | Import source **General** > **Max concurrent polls** |
| `IngestTaskInterval` | As above | | System tasks |

Direct mode behaviour: one worker thread normally polls all inputs; if it cannot finish within the system-task interval one more thread is added each minute. An input continuously available 50/100/150 s qualifies for a 2nd/3rd/4th thread when MaxConcurrentPolls allows. Effective limits: per input = MaxConcurrentPolls; per tenant = MaximumDirectIngestThreads; all tenants = IngestSystemTaskThreadPoolSize.

**Gotchas:**
- Storage mode: all inputs pause when Message Connector storage is 80% full of active messages. Higher PrefetchSize / MaximumNumberofMessagesToImport can lose more messages if the storage file is lost.
- Do not exceed 5 for IngestSystemTaskThreadPoolSize when many imports include document conversion; Message Connectors on one machine typically run only 3 conversions concurrently, the rest queue.
- With multiple core workers, the Ingest task locks messages on a random worker; per-interval import is still capped by MaximumNumberofMessagesToImport, and starting extra direct threads on a given worker gets slower as worker count grows.
- Keep DirectIngestBurstDurationInSeconds at default except in exceptional cases (raising it reduces fairness between tenants).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_perfortuning.html

## Vertical scaling of import sources (ingest threads)
Lets large tenants raise import throughput for a multi-tenant Import Connector without scaling out the Core Worker service, while small tenants keep their throughput.
**Where:** TMS tenant setting **Override Maximum Ingest Threads** / **Maximum Ingest Threads** (see Create a tenant); Advanced Studio import source setting **Max concurrent polls**.
Local import connection modes:
- Storage mode: Message Connector stores documents internally; TotalAgility retrieves them through the Message Connector web service. Recommended for larger jobs.
- Direct mode: used when a local import connection is in direct mode, and with shared connectors.

Storage mode values:

| Value | Default | Where |
|---|---|---|
| `PrefetchSize` (messages prefetched from passive inputs; input halts when reached) | 1 | Message Connector **Configuration > General > Prefetched messages** |
| `IngestTaskInterval` (Ingest system task interval; docs recommend default) | every minute | Advanced Studio **System > System settings > System > System tasks > Ingest Local Connectors** (or **Ingest Shared Connectors**) |
| `MaximumNumberofMessagesToImport` | 50 | `Agility.Server.Core.WorkerService.exe.config` |
| `IngestSystemTaskThreadPoolSize` (shared with other tasks) | 4 | `Agility.Server.Core.WorkerService.exe.config` |

How storage mode works: one Message Connector thread per passive input fills storage, paused when due messages reach `PrefetchSize`; active inputs (SMTP, FoIP Web Service) are not limited by it; all inputs pause when storage is 80% full by active messages. The Ingest task polls all active Message Connectors, locks messages up to `MaximumNumberofMessagesToImport`, imports with up to `IngestSystemTaskThreadPoolSize` threads.
Hints (storage): keep `PrefetchSize` as low as possible (higher values risk more lost messages if the storage file is lost; same trade-off for `MaximumNumberofMessagesToImport`); thread pool above 5 is not recommended when many messages use document conversion; concurrent document conversions per machine across Message Connectors are typically limited to three. With several core workers the ingest task locks messages on any worker randomly, so per-interval import is still capped by `MaximumNumberofMessagesToImport`; higher values may reduce load distribution.

Direct mode values:

| Value | Default | Where (decreasing preference) |
|---|---|---|
| `MaximumDirectIngestThreads` (per tenant and core worker) | 1 | tenant **Override Maximum Ingest Threads** setting; else the service profile; else `Agility.Server.Core.WorkerService.exe.config` |
| `DirectIngestBurstDurationInSeconds` | 600 | config file |
| `IngestSystemTaskThreadPoolSize` | 4 | config file |
| `MaxConcurrentPolls` (threads per input per Core Worker) | Not stated in the docs | Advanced Studio **Integration > Import Settings > Connection > Import Source > General > Max concurrent polls** |
| `IngestTaskInterval` | every minute | as above |

How direct mode works: the ingest task queues a new worker thread when an input is due (with `MaxConcurrentPolls` above 1, an input continuously available for 50/100/150 s counts as due for a 2nd/3rd/4th thread), the tenant is under `MaximumDirectIngestThreads`, and all tenants are under the pool size. A thread imports until no unlocked messages remain or the burst duration is reached. Usually one thread polls all inputs; if it cannot finish within the interval, one thread is added per minute up to the limits.
**Gotchas:** Limits nest: per input `MaxConcurrentPolls`, per tenant `MaximumDirectIngestThreads`, all tenants `IngestSystemTaskThreadPoolSize`. Increase threads carefully on multi-tenant systems or with document conversion. Keep the default burst duration except in very exceptional cases (higher can reduce resource sharing between tenants). With several core workers, starting extra threads for an input takes longer as worker count grows.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/All_Shared/Integration/c_perfortuning.html
