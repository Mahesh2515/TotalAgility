<!--
Template: process design sheet. The agent fills it in with the engineer before anything is
built in Studio, then keeps it next to the solution.
Product facts below are quoted from these checked notes (audit findings):
  findings/as-workflow-1.md       "Activity types catalogue and safe scripting", "Branching rules (multi-path routing)"
  findings/as-workflow-4.md       "Variable types overview"
  findings/pdf-best-practices.md  "Ch. 7 Building processes: ..." and "Ch. 7 Solution building: Exception handling ..."
Anything you write here that is not from the references is a design decision, not a product fact.
-->

# Process design sheet: <process name>

| Field | Value |
|---|---|
| Process name | <name> |
| Category | <category> |
| Owner | <person or team> |
| Process or case? | <process / case / case fragment> (see note 1) |
| Synchronous or asynchronous? | <sync / async> (see note 2) |
| TotalAgility version and deployment type | <from tenant-profile.local.md> |
| Sheet version and date | <x.y, date> |

Note 1. "Use a process when the full path and order of steps is known; use a case when steps are decided at runtime." "If unsure, use a process": "A process can be upgraded to a case or fragment, but not the reverse". (pdf-best-practices.md, Ch. 7)

Note 2. "When all steps are automatic, use synchronous processes". In asynchronous maps expect "at least 1 second (default core worker polling interval) between automatic activities". "Do not use Sleep nodes in synchronous processes or business rules". (pdf-best-practices.md, Ch. 2 and Ch. 7)

## 1. Purpose

<Two or three sentences: what the process achieves, for whom, and what "done" means.>

## 2. Start trigger

| Trigger | Detail |
|---|---|
| How a job starts | <form submit / API call / job schedule / import source / parent process> |
| Initialization variables | <names passed in at start> |
| Who may start it | <role or group> |

## 3. Roles and resources

"Assign to groups or roles (fixed or floating) rather than individuals"; "Use roles when the performer is unknown or changes often". (pdf-best-practices.md, Ch. 7)

| Role | Fixed or floating | Members (group, not person) | Does which activities |
|---|---|---|---|
| <role> | <fixed / floating> | <group> | <activities> |

## 4. Variables

Types listed in the notes (as-workflow-4.md): Bool, Byte, Currency, Decimal, Double, Float, Long, Short, Text, String, Nullable string, Date, Nullable date; special types Checklist, Complex, Dynamic complex, Data object, Data backbone, Document, Folder, JSON expression, System, XML, XML expression.
"A process orchestrates activities and is not a system of record: store in process variables only what is needed for decisions, searching or passing to nodes." "Prefer a single DataObject process variable with multiple fields over many related simple variables". "Give variables clear display names". (pdf-best-practices.md, Ch. 7)

| Name (display name) | Type | Scope (process / server) | Initialization? | Used by | Notes |
|---|---|---|---|---|---|
| <name> | <type> | <process> | <yes / no> | <activities> | |

## 5. Activities

Common activity types (as-workflow-1.md): manual = Ordinary activity; automatic = Embedded process, .NET, Web service, Create new job, Create subjob, Data access, Synchronization, Loop, Expression, Business rule, Email, Generative AI, AI Knowledge Base, Condition (only in a decision tree), MCP. Other categories: Capture, Tungsten, Microsoft, CMIS, OpenText, Script, Other, Custom service. Check `references/` for which types are not supported on your deployment type.

| # | Activity name | Type | Performer (role or automatic) | Inputs | Outputs | Exception path | Timeout / SLA |
|---|---|---|---|---|---|---|---|
| 1 | <name> | <type> | <role> | <variables> | <variables> | <what happens on error> | <value> |

"Set an appropriate timeout on each long-running activity (e.g. RPA robot) before deploying; do not just raise the system setting" (pdf-best-practices.md, Ch. 7).

## 6. Decisions

"XOR (exclusive): one path; if several are true, the first by alphabetical order of activity name; default if none. Required in synchronous processes." "OR (inclusive): any/all paths whose condition is true; default if none." A default path "prevents stalling". (as-workflow-1.md)

| After activity | Kind (decision / branching OR / branching XOR) | Condition | Goes to | Default path |
|---|---|---|---|---|
| <activity> | <kind> | <condition> | <activity> | <activity> |

- [ ] Every XOR has a default path.
- [ ] No two XOR conditions can be true at once, or the alphabetical winner is the intended one.

## 7. Sub-processes

"Parent jobs use the latest version of the subjob/embedded process. If live parents must not change, copy the process and use the copy." (pdf-best-practices.md, Ch. 7)

| Called process | How (embedded / create subjob / create new job) | Inputs | Outputs | Pin version needed? |
|---|---|---|---|---|
| <process> | <how> | <variables> | <variables> | <yes: copy it / no> |

## 8. Events and milestones

| Event, milestone or SLA | Raised or set by | Effect |
|---|---|---|
| <name> | <activity or process event> | <what waits for it or what it marks> |

"Use process events for internal and external inter-process communication" (pdf-best-practices.md, Ch. 7).

## 9. Exception handling

"By default the system does not handle exceptions: on error the job is suspended and no notification is sent." "Configure exception handling at system level (any source) or per process for high-value, time-critical or no-downtime use cases". (pdf-best-practices.md, Ch. 7)

| Failure | Where | Handling (exception process / retry / notify) | Who is told |
|---|---|---|---|
| <web service call fails> | <activity> | <handling> | <role> |

## 10. Test plan cases

"Test all process paths before production" (pdf-best-practices.md, Ch. 7). One case per path; build them in the test plan (see `assets/test-plan-checklist.md`).

| Case | Path through the map | Initialization data | Expected end state / assertions |
|---|---|---|---|
| T1 | <activities in order> | <values> | <activity pending / variable value / state> |

## 11. Deployment notes

| Item | Value |
|---|---|
| Package name | <name> |
| Per-environment values (server and global variables, web service URLs) | <list> |
| Items that need a person after import (OAuth servers, certificates) | <list> |
| Checklist | `assets/deployment-checklist.md` |
