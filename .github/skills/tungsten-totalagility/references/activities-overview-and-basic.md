# Activities: Overview and basic

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Activity: add and change type
- Activity properties tabs
- Partial completion (automatic capture activities)
- Activity Execution tab
- Activity Inputs/outputs tab
- Work queue automation tab
- Activity Advanced tab (on becoming pending) and states
- Activity After processing tab and business events
- Activity Info tab (appearance)
- Activity types catalogue and safe scripting
- Ordinary activity
- Embedded process activity
- .NET activity
- Web service activity (SOAP / SOAP WCF)
- Business rule activity
- Create subjob activity
- Synchronization activity
- Expression activity
- Create new job activity
- Loop activity
- Email activity
- Set activity input and output variables
- Chapter 3: Activity types - manual vs automatic, safe scripting (multi-tenant)
- Chapter 3: Activity types - Common activities
- Chapter 3: Email activity - SMTP configuration
- Chapter 3: Activity input and output

## Activity: add and change type
An activity is one step (service) in a process: a script/form for a user, a call to a third-party component, or an ordinary activity that passes variables. Double-clicking an activity configured with a business rule, create new job or custom service opens that item in a new tab.
Add: select Start node > Satellite Activity icon > drag to map (auto-linked). Default name like Activity 1. Default type is ordinary.
Change type: select activity > Properties **Type** list > configure > Save. Previously configured settings carry over.
**Gotchas:** Changing to an automatic activity removes assigned resources. Decision, Start and End node types cannot be changed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activity.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actadd.html

## Activity properties tabs
Tabs: **Configuration** (depends on activity type), **Resource assignment**, **Execution**, **Inputs/outputs**, **Work queue automation**, **Time and cost**, **Dependents**, **Advanced**, **After processing**, **Info**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actconfig.html

## Partial completion (automatic capture activities)
Sends individual documents on to a new job/case as they are processed, before the whole group finishes.
Supported only on automatic capture nodes: Composite, Extraction, Classification, PDF generation. Not supported on manual capture nodes (Scan, Validation, Verification, Document review) or other nodes.
Actions per partial step: Create new job (select process), Create new case (plus Case reference variable), Create job in case (by Case ref or Case ID, plus Case identifier variable).
Steps: add automatic capture activity > set Input document/folder variable > select **Enable** for **Partial completion** > choose job type > pick process/case > map main-map variables to the target map's initialization parameters (types must match) > release.
**Gotchas:**
- Only initialization parameters pass to the child map; outputs cannot return to the main map.
- The current activity does not progress until fully completed; actions run in defined order.
- PDF generation: the Folder input must be the node's Input folder; the output Document variable must be mapped to a Document-type initialization variable of the target process. Folder type is not supported in partial completion (runtime error).
- To wait for all children: add a parallel node with a precondition; each child raises an event against the parent, the last satisfies the precondition.
- History/audit entries are recorded per partial completion; runtime shows count.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actconfigpartialcompletion.html

## Activity Execution tab
| Setting | Details |
|---|---|
| **Thread pool** | Defaults: Default Thread Pool (non-capture), Default Transformation Server Thread Pool (capture), Knowledge Base Thread Pool (Add to knowledge base). List comes from System settings thread pools. Not available for Synchronization, Export and manual activities (Ordinary, Scan, Document review, Validation, Verification) |
| **Track changes** | Records variable values before/after. Automatic activities only (capture and non-capture), not Synchronization |
| **Override server reset limit** | Overrides "Auto activity reset limit" (System > System settings > System > General); exceeding it suspends the job and adds a job note |
| **Timeout action** | **Retry** (default, resets activity) or **Suspend**. Timeout interval = target duration if set, else `CoreWorkerActivityTimeoutIntervalInMinutes` (for capture activities set in the Transformation Server config file). Automatic activities only |
| **Suspend reason** | Variable or inline value, max 50 characters; defaults to activity name; automatic activities only |
**Gotchas:** Processes imported from versions below 2026.1 with an Add to knowledge base activity do not get the Knowledge Base Thread Pool by default.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actexecution.html

## Activity Inputs/outputs tab
- Input/output variables: process or server variables; document set properties (Valid, Comment, Count) as inputs when the document set is on.
- Scan, Verification, Validation, Document review take exactly one Document or Folder variable as input on the Configuration tab.
- Other activities: any number of additional inputs/outputs of any type except Document or Folder (fields of Document/Folder variables are allowed).
- Track variable changes: before/after tracking.
- User interface: **Associated file path** (form or URL for the activity), **Help text** (Plain text or URL), **Mobile friendly** (default clear).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actinputoutput.html

## Work queue automation tab
Associates a work queue automation rule with an activity to complete or reassign the activity for users based on rule logic.
**Where:** activity Properties > **Work queue automation** tab > choose existing rule (list shows only work queue automation rules) or **Create a new process** link (default name "Activity Name rule"; inputs/outputs pre-mapped to process variables). Only simple data types supported.
**Gotchas:** If advanced workflow rules exist on the activity: "Work queue automation cannot update resources assigned to an activity when AWR is configured." Associations do not apply to earlier process versions or live jobs; reverting the process removes the association but not the rule; changing the rule affects only new jobs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actdigassistant.html

## Activity Advanced tab (on becoming pending) and states
| Setting | Effect when the activity becomes pending |
|---|---|
| **Fire event** | Records a process event |
| **Set milestone** | Records milestone achieved. All nodes can have completed milestones except decision and End nodes, which can only have pending milestones |
| **Evaluate score** | Calculates the score |
| **State** | Default state recorded for the job |
| **State origins** | State per incoming path (origin); default state used if none defined for the origin |
Set the default **State** before origin-specific states, otherwise a message appears. Example: Write Code activity shows Reworking or Releasing depending on which Rework decision path led to it, avoiding an extra activity.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actadvancedprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actadvancestate.html

## Activity After processing tab and business events
Not available for a Condition activity. When activity completes: **Fire event**, **Set milestone**, **Evaluate score**, **Business events**, plus Branching rules.
Associate a business event: **After processing** > add for **Business events** > **Fire business event** dialog > **Event** list > optional **State event** with a process/server variable (state identifier holds the task ID across state changes, reporting only the latest; all fired events are stored) > map variables to event fields > **Add**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actafterprocessingprop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actbusinessevent.html

## Activity Info tab (appearance)
**Description**; **ID** (read-only node ID). Appearance: **Use system color** (clear it to pick a colour + Apply), **Height** (default 60), **Width** (default 90).
**Gotchas:** Custom node colours apply at design time only; at runtime nodes are always the default blue.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actgenprop.html

## Activity types catalogue and safe scripting
A manual activity is not capture-related and is performed by a person; data can be passed to and from it, and resources range from static to rule-populated variables. Categories: Common, Capture, Tungsten, Microsoft, CMIS, OpenText, Script, Other, Custom service, Generative AI, AI Knowledge Base.
Common activities: manual = Ordinary activity (default type of a new activity); automatic = Embedded process, .NET, Web service, Create new job, Create subjob, Data access, Synchronization, Loop, Expression, Business rule, Email, Generative AI, AI Knowledge Base, Condition (only in a decision tree), MCP.
**Gotchas:** (multi-tenant) C# scripts, VB .NET scripts, Expressions, .NET assemblies and .NET Form actions on a multi-tenant environment are restricted from e.g. file system, memory or cross-tenant database access; such an activity fails and the job is suspended (form action returns an error). To allow, configure the Safe Scripting option in the configuration file (see On-Premise Multi-Tenant Installation Guide).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitytypes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitygrpcommon.html

## Ordinary activity
Manual activity that passes input/output variables to the rest of the process; default type for a new activity.
**Where:** activity > **Configuration** tab.
| Setting | Notes |
|---|---|
| **Name** | |
| **Input variables** / **Output variables** (**Add**) | Any number, any type including Document/Folder; System properties selectable; inline variable creation |
| **Track variable changes** | Records before/after values |
| **Associated file path** | Form shown when the activity is taken; filled automatically when an Activity or Multiview activity form is generated; blank = generic Activity form. Ordinary activities only |
| **Help text** | Plain text (default) or URL |
| **Mobile friendly** | Ordinary activities only; marks activities workable from a phone |
| **MFP ready** (default No) | No / MFP friendly / MFP only / MFP only - no password required (HP and MFP Emulator devices) |
Variable rules: the same variable cannot be added twice as input (or twice as output) but can be both input and output. Entity variables: set the whole entity or one attribute. Classification, Extraction and Composite activities accept process/server variables as input only (not output), simple types only (not Document, Folder, Entity, Checklist, XML, XML expression, Complex); the Composite Scan profile name String input is not available. Capture activity inputs are readable in Transformation Designer script, e.g. `pXDoc.Fields(1).Text = pXDoc.ParentFolder.XValues.ItemByName(KTA.InputVariable.test).Value`.
**Gotchas:** Types of Embedded process activity, Decision, Start and End nodes cannot be changed. Switching to automatic drops resources.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityordinary.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actconfig.html

## Embedded process activity
Inlines another process into the parent: its activities and attributes (variables, roles, states, milestones) join the running job. Use to split large maps or reuse maps. All parent/child variables are visible to the whole job; declare the same variable names in child as parent.
**Where:** **Type** > **Common** > **Embedded process**; **Process** list; optional **Override** (default clear) with **ID** or **Name** from a String process/server variable.
**Gotchas:**
- Cannot assign resources to a map once embedded.
- Document-set-enabled process/case cannot be embedded.
- Synchronous child allowed in asynchronous parent, not the reverse; synchronous parent runs it synchronously; asynchronous parent runs any child asynchronously.
- Override: empty variable = selected process used; wrong ID/name = no job created.
- Activity type of an embedded process activity cannot be changed.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityembedded.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityembedded.html

## .NET activity
Calls a method in a .NET assembly (integration, data manipulation). TotalAgility lists the classes, methods and parameters; map them to process variables. Assemblies live on disk or in the TotalAgility store.
**Where:** **Type** > **Common** > **.Net** > **Configure** for **Parameters** > **Configure .Net activity** dialog.
| Setting | Notes |
|---|---|
| **Assembly file path** | **Local** (default) or **Store**; Store can take a packaged ZIP |
| **Class** / **Method** | Populated from the assembly; .NET Core assemblies show version (e.g. Version .Net 6) |
| **Load assembly using full name** | Loads from GAC by display name; local assemblies only |
Mapping rules:
- The mapping page says "You can only provide static values for an input variable" while the procedure says map using dynamic or static values (ambiguous, see Gaps). `Boolean?`-style types are nullable.
- Dynamic Complex variables: max two levels of mapping; always passed as `object` (use an object parameter and convert, not string[][]).
- Data object list fields map to arrays; nested object fields up to nine levels.
- DataSet parameters not supported. Static .NET classes not supported.
- Asset binary: map String variable holding asset ID to byte[].
- Document binary: map document variable to binary stream or byte array plus mime type; or to a String with **Data as Base64 string** (mime type required) or **Instance id** (default); a mime type not available in the document gives a runtime error. Output to a document variable pointing at an existing capture document creates a new document. XLT mime type not applicable.
- Classes within classes: all levels shown; recursive classes: three levels; arrays within arrays: all levels.
- Complex return values: map each column to the returned class properties inside the method configuration, otherwise column order may be wrong.
**Gotchas:** ZIP must be named after its primary DLL (MyLibrary.zip contains MyLibrary.dll), else upload error; size/file count limited by **Package Zip Max Size (MB)** and **Package Max Files** (Configuration Utility, Streaming tab). On-premise multi-tenant and Azure: cannot add new local assemblies, only existing local and Store ones. Editing a .NET Core-based activity without .NET 8 or higher installed gives an error. Multi-tenant safe scripting applies.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitynet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitynet.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitynetparameters.html

## Web service activity (SOAP / SOAP WCF)
Calls a SOAP or SOAP WCF web service; TotalAgility builds a client proxy from the WSDL and lists classes, methods, parameters. Prerequisite: a Web service reference.
**Where:** **Type** > **Common** > **Web service** > **Configure** for **Parameters** > **Configure web service activity** > **Web service** list > Class/Method > map variables (dynamic or static) > OK.
Mapping: String with asset ID to byte[]; document variable to stream/byte array with mime type, or to String as **Data as Base64 string** / **Instance id** (default) (applies to SOAP, SOAP WCF, RESTful and RESTful OpenAPI); base64 needs a mime type, and a mime type not available in the document gives a runtime error; output to an existing capture document creates a new document; XLT not applicable; nested data object list fields up to nine levels; nested classes all levels, recursive three levels.
Whitelist: if **Allow all** (System > System settings > Whitelist) is clear, only whitelisted web service references can be used.
Timeout: target duration 0 = system default (100 seconds); greater than 0 = times out after it. A timeout fails the activity and follows error handling; recorded in history and logs. Applies to web service and RESTful service activities.
Error handling: proxy generation can fail when an array of a complex type contains an element that is itself an array of a complex type with only one element ("Unable to generate a temporary class (result=1)", CS0029, CS0030). Fixes: add a second optional dummy element to the WSDL type, or move minOccurs/maxOccurs from the element to the complex type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitywebservice.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitywebservice.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitywebserviceparameters.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitywebserviceerrorhandling.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_timeoutbehavior.html

## Business rule activity
Invokes a TotalAgility business rule. When the map is released, rule changes are applied automatically.
**Where:** **Type** > **Common** > **Business rule** > **Business rule** list > map **Input** (variable or static) and **Output** parameters (or create variables inline) > save.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitybr.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitybr.html

## Create subjob activity
Starts a self-contained process as a subjob; the parent path waits until it returns, so outputs come back (unlike Create new job). Unlike embedded processes, nothing (variables, milestones...) is inherited. Not shown on any work queue. Not supported in a business rule. A subjob cannot be searched or viewed independently from the parent job (stated on the embedded process page).
Prerequisites: build the subjob map, add variables, mark them as initialization variables.
**Where:** **Type** > **Common** > **Create subjob** > **Process** list.
| Setting | Notes |
|---|---|
| **Process** | Ordinary process -> ordinary processes; case -> case fragments of the same case and case processes; case fragment -> fragments of the same case. Document-set-enabled not allowed |
| Output variables list | Shows variables marked as outputs in defined order; **Show all variables** / **Show output variables** links |
| **Override** (**ID** / **Name**) | Runtime replacement process; must have same inputs/outputs; none given = base process; wrong = no subjob |
| **Advanced workflow rules** | One subjob per resource assigned |
| Initialization variables | Map variables or inline values; types must match |
| Output variables | Map to process/server variables; works even if subjob map is not synchronous |
Synchronous rules as for embedded processes (async subjob not allowed in sync parent).
With advanced workflow rules: subjob map must not be synchronous and must have `AWF_USABLE_RESOURCE` system variable as an initialization parameter (passes the resource to each subjob for dynamic allocation). Only concurrent or sequential access (no single); sequential disallows expanding group resources. Activity completes when all subjobs finish or the AWR conditions are met. Without rules only one subjob is created.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityembedded.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycsj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycsj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycsjworkflowrules.html

## Synchronization activity
Automatic activity to converge and diverge multiple paths. If merging paths must complete first, configure Dependents on it. No configuration beyond **Type** > **Common** > **Synchronization** and the standard properties. Thread pool and Track changes are not available for it. A trigger process created via "Create new process" contains a synchronization node.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitysync.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitysync.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_actexecution.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_acttrigger.html

## Expression activity
Performs data operations (arithmetic, string functions like Trim/Uppercase, date functions) and assigns the result to a target variable; reduces need for .NET code. Example: `Left(FirstName,1) + Left(Surname,1)`.
**Where:** **Type** > **Common** > **Expression** > add for **Configuration** > **Expression** dialog.
1. **Target variable** (process or server).
2. Optional **Description**.
3. Right-click the rule editor to insert variables and functions (Math, Text, Date, Formatting Functions) and predicates. **Error codes** tab lists predefined function return codes.
4. **Validate**; optional **Test** > **Test expression** dialog > **Execute test** (edit values and retest).
5. **Add**; several expressions per activity allowed; copy/paste between activities.
Variable types listed on the page: Bool (Boolean), Byte, Checklist, Complex, Currency, Data backbone, Data object, Date, Decimal, Document, Double, Dynamic complex, Float, Folder, JSON expression, Long, Nullable date, Nullable string, Short, String, System, XML, XML expression (the page's table headings for supported vs not supported are lost in conversion).
**Gotchas:**
- A literal with a decimal point (123.45) is a double; assigning it to a Decimal fails compilation. Store decimals in a Decimal variable first.
- Using a document, folder, data object or data backbone variable (or a Capture/data model/data backbone field) as target in one expression and as input in a later expression in the same activity raises an error.
- **Test** is not available in on-premise multi-tenant and Azure environments.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityexpression.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityexpression.html

## Create new job activity
Automatic; starts a job (job, case, or job in case) that runs independently of, and parallel to, the creating job (e.g. cross-selling), with potentially no inter-job communication. By contrast the Create subjob page says only a subjob makes the parent path wait for its return. Target map must have the needed initialization parameters.
**Where:** **Type** > **Common** > **Create new job** > **Job type**.
| Job type | Configuration |
|---|---|
| **Create new job** | **Static**: **Process** list (recommended for backward compatibility on upgrade). **Dynamic**: **Base process** + **Override process** by **ID** or **Name** at runtime (same inputs/outputs required; none = base; wrong = nothing created) |
| **Create new case** | Plus **Case reference** variable |
| **Create job in case** | **Case ref** or **Case ID**, plus **Case identifier** variable |
Map initialization variables (variables or inline values; types must match). If a synchronous process is chosen its output variables list appears (**Show all variables**). **Created job** returns the new job ID to a variable.
**Gotchas:** The page says output parameters cannot be passed back to the main map, yet also shows an output variables list for synchronous processes (contradiction, see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycsj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycnj.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activitycnj.html

## Loop activity
Iterates rows of an array/complex variable one at a time through the process (loop back for the next row), e.g. email every resource returned by a DB query.
**Where:** **Type** > **Common** > **Loop**.
| Setting | Notes |
|---|---|
| **Complex variable** | Process or server variable; also a data object list field |
| **Current index** | Row index to read; usually same variable as Updated index |
| **Updated index** | Receives row+1 |
| **Row found** | Variable set when a row exists |
| **Return** | **Top level** (list field as a whole) or **Child level** (its columns; names follow list fields) |
| **Mappings** / **Variable members** | Map columns to variables |
Row found: mapped variables get that row's column values. Row not found: variables keep prior values. Accessing a missing column suspends the job. For nested lists see "Access data in a nested list" (outside this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityloop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityloop.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityloopuse.html

## Email activity
Sends email to TotalAgility resources or external addresses.
Prerequisite: email server (System > System settings > System > Email server (SMTP)) or server variable `SPP_SMTP_SERVER` (default "localhost"; name or IP, optional port e.g. localhost: 60; default port per page is 30). After changing `SPP_SMTP_SERVER` restart the TotalAgility Core Worker services. If system SMTP settings exist they take precedence over the variable. External recipients need relay permission on the SMTP server (off by default).
**Where:** **Type** > **Common** > **Email**.
| Field | Options |
|---|---|
| **From** | Individual/group/role, variable with address, or static address |
| **To** (right-click) | Resources, variable (dynamic complex for many), or static; separate multiple with ; |
| CC / BCC | Lists |
| **Subject** | Variable, static, or text+variable inline template |
| **Attachments** | Single: String or Document variable or static path; multiple: complex variable or folder variable. Document filename comes from the extraction group document type name template plus auto extension (e.g. .pdf) |
| **Importance** | **High**, **Normal** (default), **Low**; dynamic via String or XML expression variable, values case-sensitive |
| **Format** | **Text** (default), **HTML**, **Dynamic** (String variable with Text or HTML) |
| **Body** | Text, variable or inline template |
| **Custom headers** | Key-value pairs (**Name**, **Value** static or variable) |
Inline template: text with variables in brackets, e.g. Subject "Confirmation: [ORDER_NUMBER]", Body "Dear [CUSTOMER_NAME], ...". Defined entirely in the map, no external template.
**Gotchas:** At design time plain text matching a variable name is shown replaced (variable ID, text VOID shows VO[ID]); runtime is correct.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityemail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_activityemail.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activityemailinlinetemp.html

## Set activity input and output variables
Declares which process variables an activity reads and writes.
**Where:** activity properties panel > **Inputs/outputs** tab > **Activity input** (and the output section) > **Add** for **Variables**, select variables (also **System properties**), **Done**, **Save**
**Gotchas:**
- Scan, Verification, Validation and Document Review activities can take only one Document or Folder variable as input, set on the **Configuration** tab. On the inputs/outputs tab they accept any number of extra variables of any type except Document or Folder (fields of a Document or Folder variable are allowed).
- All other activities accept any number of inputs and outputs of any type, Document and Folder included.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actinputoutputconfigure.html

## Chapter 3: Activity types - manual vs automatic, safe scripting (multi-tenant)
- Manual activities are non-capture work for people; resources range from static to rule-driven variables.
- On a multi-tenant environment, C# scripts, VB .NET scripts, Expressions, .NET assemblies and .NET Form
  actions are restricted (e.g. reading memory, file system or database of other tenants). A script that
  tries to access the file system makes the activity fail and the job suspend (form action: returns an
  error). To allow these scenarios you must configure the **Safe Scripting** option in the configuration
  file (see On-Premise Multi-Tenant Installation Guide).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Activity types - Common activities
Manual: Ordinary activity (default type for any new activity). Automatic: Embedded process, .NET, Web
service, Create new job, Create subjob, Data access, Synchronization, Loop, Expression, Business rule,
Email, Generative AI, AI Knowledge Base, Condition (only when configuring a decision tree), MCP.
| Activity | Facts |
|---|---|
| Embedded process | Adds another map's activities and attributes (variables, roles, states, milestones) into the parent; for large maps or reuse. Child must declare the same variable names as the parent; all variables in parent or child are visible to the whole job |
| .NET | Calls a .NET assembly; TotalAgility interrogates it to list classes, then methods and parameters; map data to/from process variables. Assemblies held as a disk reference or in the TotalAgility store |
| Web service | SOAP or SOAP WCF; WSDL used to generate a client proxy; requires a web service reference first |
| Business rule | Invokes a TotalAgility business rule; when the map is released, rule changes are applied automatically |
| Create subjob | Self-contained process; parent path waits for return so data can be passed back. Nothing (variables, milestones...) inherited from the parent. Not supported in a business rule |
| Data access (DAS) | Tables, views, stored procedures; build queries in the designer; get/add/update/delete records without code |
| Synchronization | Converges/diverges paths; configure dependents if merging paths must complete first |
| Expression | Arithmetic, string (Trim, Uppercase), date functions (add months, today); can validate and test |
| Create new job | Independent job of type case, job or associated job; map data in. You must add required initialization parameters to the target map |
| Loop | Iterates rows of an array through the process (e.g. email each resource from a query) |
| Email | See Email activity topic |
| Generative AI | Sends text, an image/file (Attachment icon) or document text to the AI provider; usable in all process types, flow rules and decision tree |
| Condition | Branching rules in a business rule decision tree only |
| MCP | Invokes tools defined in MCP servers from a process |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Email activity - SMTP configuration
- Sends to internal worker resources or external addresses. External addresses need relay permission on
  the SMTP server (not enabled by default); otherwise only addresses listed on the SMTP server.
- Configure first either an email server or the `SPP_SMTP_SERVER` server variable (default value
  "localhost"; SMTP name or IP). After changing it, restart the TotalAgility Core Worker services.
- Port: default used by the email node is 30 (as stated); set e.g. `localhost: 60` style value.
- If the variable is set and no **Email server (SMTP)** settings exist under System > System settings >
  System, the variable is used; if system email settings exist they take preference.
- Subject, attachments and body can be built dynamically.
**Gotchas:** design-time quirk: plain text matching a variable name is shown replaced (variable ID turns
text VOID into VO[ID]); at runtime values appear correctly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Chapter 3: Activity input and output
- A variable can be both input and output, but not added more than once as input or output. Entity
  variables: whole entity or a single attribute.
- Classification, Extraction and Composite activities accept process and server variables as input (not
  output) for the Transformation Designer (KTD) script; only simple types (not Document, Folder, Checklist,
  XML, XML Expression, Complex). The String input for Scan profile name on Composite is not available.
- Access in Transformation Designer script, for an input variable "test":
  `pXDoc.ParentFolder.XValues.ItemByName("KTA.InputVariable.test").Value`
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
