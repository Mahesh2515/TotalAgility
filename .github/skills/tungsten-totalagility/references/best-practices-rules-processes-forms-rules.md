# Best practices rules: Processes forms rules

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Ch. 7 Building processes: principles, Case versus process, Fragment versus process
- Ch. 7 Building processes: General practices, Process design guidelines
- Ch. 7 Building processes: Process performance guidelines
- Ch. 7 Building processes: Process testing, Set functional access
- Ch. 7 Building forms: Suitability, Design guidelines, Combine capture with non-capture
- Ch. 7 Building forms: Form regeneration, Reuse, Security, Maintainability
- Ch. 7 Building forms: Form loading events and Javascript/.NET actions
- Ch. 7 Building forms: Test forms; Prevent skipping validation activity from the work queue
- Ch. 7 Business rules (maintainability and testing)
- Ch. 7 Handle import events; Job Upgrader; Data management; Distributed upgradability

## Ch. 7 Building processes: principles, Case versus process, Fragment versus process
| Rule | Why (as stated) | Applies to |
|---|---|---|
| A process orchestrates activities and is not a system of record: store in process variables only what is needed for decisions, searching or passing to nodes | Design principle | Process variables |
| Multiple process versions run at once; a job finishes on the version it started on | Versioning | Processes |
| Be careful updating processes used as subjobs or embedded processes: parent jobs use the latest version of the subjob/embedded process. If live parents must not change, copy the process and use the copy | Live-job impact | Sub-processes |
| Group processes in logical categories (e.g. Invoice approval, PO processing, HR processing, Shared); nest categories for one overall solution category | Organization | Naming/structure |
| Use a process when the full path and order of steps is known; use a case when steps are decided at runtime | Process = repeatable straight-through; case = unpredictable path, case manager or logic decides, consolidated chronological history | Design choice |
| If unsure, use a process | A process can be upgraded to a case or fragment, but not the reverse | Design choice |
| Use a fragment for direct access to case data, milestones, states, events at design and run time; fragments cannot be reused by other processes or cases | Fragment depends on its case | Cases |
| Align fragments with the correct case version; an updated fragment used by older case versions must use only artifacts present in the oldest version | Otherwise unexpected behaviour or job suspension | Cases |
| New fragments are by default compatible only with the latest case version and there are no automatic checks on base-version artifacts (especially fragments used as sub-processes) | Gotcha | Cases |
| Use a process when it must run independently of a case; pass data in or fetch it in real time (e.g. send email via customer's preferred channel but record it on the case) | No direct case data access | Cases |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Building processes: General practices, Process design guidelines
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Use work types for logical grouping and metadata searching; set the **Scope** property on metadata to Yes if it should differ across fragments within a case | More informative work queues/job lists | Work types |
| Use supporting information when a queue holds many types (especially for mobile) and on general work queue or job list forms | Show job info without drilling in | Work queues |
| Create a query for the work type (e.g. loan application showing customer name and account number, filterable in the query editor) | Display and filter job data | Work queues |
| Use SLAs at both process and activity level | Visual at-risk indicator in queues | SLAs |
| Make processes self-administer with exceptions and triggers: trigger before due to reassign, exception after due | Act before overdue, at low cost | SLAs |
| For quick response, consider synchronous processing, complete-and-progress, create-job-and-progress | Responsiveness | Process design |
| Give variables clear display names reflecting use and purpose | Maintainability (stated twice) | Naming |
| Use subjobs and embedded processes for logical groups; keep flow easy to follow; use the rearrange option for a linear layout | Maintainability | Process design |
| Color-code activities (e.g. manual hold-ups, integration points, embedded process); use annotations | Clarity | Process design |
| Put reusable logic in an embedded process (example: guarantor processing reused in banking processes) | Changes isolated, less testing | Reuse |
| After a work type is in production, do not delete a field and re-add one with another type | Job data is stored as strings by position and converted on use; e.g. deleting Name (string, pos 1) before Age (numeric, pos 2) breaks conversion of existing jobs | Work types |
| Use different Start/End node types as visual aids; not all end nodes end the job | Clarity; end a path while others continue | Process design |
| For non-dependent parallel paths use non-completing end nodes; avoid needless synchronization points or dependents on the End node | Readability (guide's Figure 1 vs Figure 2) | Process design |
| Avoid naming a case fragment variable the same as a case variable | Deletion may think it is used in the fragment; map shows no indicator; at runtime the process variable always wins by scoping rules | Naming |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Building processes: Process performance guidelines
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Use process events for internal and external inter-process communication (e.g. loan continues only once agreement is signed) | Performance | Process design |
| Use activity triggers and preconditions to pause a job only for very short waits when calling external systems | Performance | Process design |
| Do not use Sleep nodes in synchronous processes or business rules; Sleep is fine in asynchronous processes | Sync processes and rules are performance-oriented; Sleep hurts system performance there | Process design |
| TotalAgility cancels long-running activities that go beyond the defined timeout period. Set an appropriate timeout on each long-running activity (e.g. RPA robot) before deploying; do not just raise the system setting | Over-long system timeout lets activities hog resources | Activities |
| Clear **Record history** (Process properties > History, reporting and execution tab) if job history is not needed for audit | DB size, performance | Process design |
| Beware loops repeating nodes with conditions and dependents; e.g. if Activity 3 is a dependent of Activity 4, Activity 4 may never become pending | Map can stall | Loops |
| Do not use Synchronization nodes unnecessarily; use dependents if all paths must finish before the Synchronization node completes | They add load and slow DB performance | Process design |
| Prefer a single DataObject process variable with multiple fields over many related simple variables read or written when taking/completing an activity | Performance | Process variables |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Building processes: Process testing, Set functional access
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Test all process paths before production | Quality | Testing |
| Use out-of-the-box forms first to prove the process before building UI | Early validation | Testing |
| Use restart in the job viewer at the changed node (e.g. a business rule node) instead of a new job; some changes still need a new job or job upgrade | Faster testing | Testing |
| Scope your testing; a small change does not always mean retesting the whole map | Efficiency | Testing |
| Subprocesses/embedded processes always use the latest version: make them runnable and testable in isolation; to pin a version, copy it, or use cases and fragments | Changed initialization data can break consumers | Sub-processes |
| Use the built-in business rule testing feature with varied inputs | Quality | Business rules |
| Functional access on live jobs: by default everyone can create, suspend, terminate, restart, hold, view details, change scan/VRS profiles and separation profiles; nobody can create a customized process version for a live job. Assign each function to specific resources by skill and role | Prevent misuse of terminate/restart | Security |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Building forms: Suitability, Design guidelines, Combine capture with non-capture
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Form Designer is not a Visual Studio replacement; keep forms simple and use its strengths (auto-generated Create new job/case, Work queues, activity forms) | Know limitations | Forms |
| Use out-of-the-box forms for core capture activities | Big development time saving | Capture forms |
| Lay out with cells and columns, not margins and hidden controls | Readable, maintainable by newcomers | Forms |
| Give controls and actions clear display names; names cannot be changed after creation | Maintainability | Naming |
| No event should fire more than 10-20 actions; avoid heavy conditional logic in events; minimize control count | Maintenance cost | Forms |
| Update or remove the default menu and header where not needed: default header shows unread resource notes and makes an API call | Avoid wasted calls | Forms |
| Remove menus from activity-based forms (especially capture, which retains document locks) and from logon/logoff forms | Users leave without cancelling; logon/logoff forms might expose data without a valid session | Forms security |
| Do not put desktop, phone and tablet versions in one form; decide structure early and pick the design factor | Navigation and flow differ | Forms |
| Use multi-view activity forms to see other systems/data needed to finish an activity | Usability | Forms |
| Use the current view in phone forms | Avoids reloading Extjs libraries; much faster redirects (less gain on other mobile devices) | Phone forms |
| TotalAgility has no built-in compensating transactions; build them in the project if needed | Gotcha | Integrations |
| Keep non-capture data on activity or initialization screens | Mandatory fields on hidden tabs may be invisible | Capture forms |
| Define fields needed against a document on the document, not only on a form | A mandatory non-capture field on a capture form is not validated at folder validation because the document form is not loaded | Capture forms |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Building forms: Form regeneration, Reuse, Security, Maintainability
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Use form regeneration to support different process and form versions | Multiple process versions run at once | Versioning |
| Create a new form version (not overwrite) when live jobs need the current form | Live jobs keep working | Versioning |
| Release (not just save) a regenerated form only when the process is released, the form needs no more changes, and new jobs can use it | Release discipline | Versioning |
| Do not always generate a form for activities, documents or folders with few fields; the system builds UI at runtime | Fewer forms to maintain | Forms |
| Do not assume Workspace navigation; design solution-specific navigation | Workspace exposes admin features | Navigation |
| Remove navigation menu from Take Activity forms | Prevents activities left in a taken state | Forms |
| Build shared forms once (work queues, admin pages) and share across solutions, styling via the site theme | Reuse | Forms |
| Forms and navigation menu items allow everyone by default; restrict access per resource. For per-control/cell security use **Security tokens** (visible only to roles holding the token) | Security | Forms security |
| Security tokens add rendering overhead | Extra calls to get the user's roles | Performance |
| Reuse one form across activities with identical contract (number, names, types of inputs/outputs) via **Job creation form** (Process properties > Access tab) and **Associated file path** (Activity properties > Configuration tab) | Fewer forms | Forms |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Building forms: Form loading events and Javascript/.NET actions
Event order: 1 `Loaded`, 2 `BeforeRender`, 3 `AfterRender`.

| Rule | Why (as stated) | Applies to |
|---|---|---|
| Put initializing actions (Same Page, .NET, DB Query) in Loaded; never Javascript actions that touch the DOM | Controls not yet in DOM | Form events |
| BeforeRender suits injecting CSS into the head; no DOM-access Javascript | Controls not yet available | Form events |
| Use AfterRender (or control events like TextChanged/Clicked) for Javascript that reads DOM, e.g. reading a textbox value with document.getElementsByName, or adds EventListeners | Form fully rendered | Javascript actions |
| Capture activity forms render differently: the ThinClient control needs onLoad actions to finish first, so BeforeRender/AfterRender firing does not mean the form is fully rendered | Gotcha | Capture forms |
| Non-Javascript actions (Same Page, .NET) work in any of the three events | No direct DOM access | Form actions |
| Server-side actions in one event run synchronously in order, but sets for different events run asynchronously from the client; do not rely on Loaded actions finishing before BeforeRender/AfterRender actions | Completion order not guaranteed | .NET actions |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Building forms: Test forms; Prevent skipping validation activity from the work queue
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Use **Restart at** to minimize jobs created | Faster testing | Testing |
| Test business rules and integration items in isolation before wiring into forms | Isolate faults | Testing |
| Deactivate/activate actions to locate a fault | Isolation | Debugging |
| Repeatedly releasing a form for tests raises its final version number (no release/development form versions) | Version noise | Versioning |
| In the Work queue form, Work queue control > Configuration tab > Actions, clear **Allow auto complete** | Otherwise "Complete Activity" in the Actions column completes Validation even with invalid documents | Capture work queues |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Business rules (maintainability and testing)
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Use business rules for complex logic without custom code that determines a result from inputs (e.g. loan interest rate) | Purpose | Business rules |
| Business rules cannot contain manual activities and must not update systems of record; use a synchronous process for that | Intended for straight-through processing | Business rules |
| Follow process design guidelines; avoid unnecessary inputs/outputs; use subrules | Maintainability | Business rules |
| Never change a rule's contract (inputs/outputs) after production; if needed, ensure it is unused or copy it into a new rule, then delete the old one if unused | Rule breaks where it is used | Versioning |
| Test with the rule's built-in test feature; trace by updating an output variable via expression nodes | Debugging | Testing |
| Adding tracing requires releasing the rule, increasing its version number | Version noise | Versioning |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf

## Ch. 7 Handle import events; Job Upgrader; Data management; Distributed upgradability
| Rule | Why (as stated) | Applies to |
|---|---|---|
| Branch process maps on import events to avoid duplicate imports: `IMPORTRUN` = the confirm/delete request at the source succeeded. `IMPORTDUPLICATE` covers two scenarios that may cause a duplicate import: (a) the source did not receive the confirm/delete request (e.g. network failure) and no event arrived within the configured timeout (default 30 minutes), so the process moves to the next node; (b) the source says the message is already confirmed, i.e. another import source imported it. Error text goes in the `ErrorMessage` variable | Storage or direct mode messages not deleted at source can be re-imported | Capture import |
| Use the sample Import Connector Event Handler Package.zip (default C:\Program Files\Tungsten\TotalAgility\Sample Processes); import it and embed the `ImportConnectorEventHandler` map | Ready-made handler | Capture import |
| Use Job Upgrader only when a design change must apply at once to new and live jobs (e.g. legislation changes an SLA) | May cause unexpected behaviour: new variables in new activities get only default values; removing referenced document type metadata fields | Live jobs |
| Treat job upgrades as software upgrades: back up DB, regression test on a backup of live DB with the real jobs to be upgraded | Safety | Live jobs |
| Entities suit lightweight data (company, customer, address) for non-technical users | Simple | Data |
| Do not use Entities for complex data needing integrity (multi-table views, foreign keys, intensive search); instance data cannot be moved between systems; only basic search, no reporting | Less scalable and secure than a real database model | Data |
| For solutions distributed to many customers, split every package into Core (protected, customer cannot change) and Custom (customer may change); new customers import both | Ship upgrades (v2, v3, v4) cleanly | Packaging |
| Customers should always take new Custom items; modified items are their choice; customization must never change the contract (initialization data) between core and custom items, including Create New Job and Activity forms | Upgradability | Packaging |
| Design processes with customization points | Upgradability | Process design |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf
