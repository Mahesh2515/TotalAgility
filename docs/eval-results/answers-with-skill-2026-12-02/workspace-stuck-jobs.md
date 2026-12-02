# Getting two stuck jobs moving again from Workspace

**Answer:** Use **Recover** on Job A and **Re-evaluate Pre-conditions** on Job B. Neither needs a terminate and recreate. The error Job A hit is most likely in the job's **Notes** and in the Windows Event log on the server. Fix the bad data in Job A before you recover it, or it will fail at the same place again.

Assumed: TotalAgility 2026.4, on-premise. No tenant profile was available, so I could not confirm your exact build or licence tier. Nothing below is marked cloud-only or limited by deployment type in the notes I checked.

## Job A: failed at an automatic activity, "Ready For Evaluation"

1. In Workspace go to **Jobs** > **Find** and open Job A. Check what the dynamic resource variable holds.
   - The job properties page has a **Variables** tab. Its **Update Value** > **Update Variable Value** > **OK** edits a job variable.
   - The documentation does not say whether you can edit variables while a job is in Ready For Evaluation. It documents editing for live, suspended and on-hold jobs. If **Update Value** is unavailable, ask whoever owns the process to fix the source data or the variable mapping.
   - Do this first. Recover restarts evaluation "from the failure point", so invalid data left in place is evaluated again.
2. Still in **Jobs** > **Find**, use the **Actions** column on Job A's row and choose **Recover** (icon name grey4). To recover several jobs, tick them (or the header checkbox) and use **Actions** on the Action bar.
3. Success sets the job to **Active**. If it fails again, it stays in Ready For Evaluation. Read the error (below) and correct the data again.
4. The same operation exists in the API as `JobService.RecoverJob` (sessionId, jobIdentity) and `RecoverJobs`, if you want to script it.

Do not use **Suspend** and **Activate** as a workaround. The documentation says jobs in failed evaluation cannot be suspended.

## Job B: manual activity in "Awaiting Events", on nobody's work queue

Awaiting Events means the activity has a precondition (a process event rule) that has not been satisfied. It is like Pending, but the activity is on no work queue and no notification is sent. The documentation names your case, a database connection issue during precondition evaluation, as a reason to use **Re-evaluate Pre-conditions**.

1. Go to **Jobs** > **Find** and open Job B.
2. Trigger **Re-evaluate Pre-conditions** (icon reeval_precondition) for the affected activity. The documentation lists it among the job actions.
   - The exact click path (Actions column, job properties, or Job Viewer) is not stated in the TotalAgility 2026.4 documentation I checked.
   - If you cannot see it, look in the Actions column and on the job properties page. It is shown depending on job state, and on custom forms it is a configurable item of the **Job action button** control that can be unticked.
3. The precondition is evaluated again. Because the database is back, it should pass, and the activity should become **Pending** and land on the work queue of its assigned resource. If it fails again, it stays in Awaiting Events.
4. Check that the activity is allocated to a resource. A manual activity set to manual allocation sits in **Awaiting Allocation** (after Awaiting Events if preconditions exist), then Pending once a resource is assigned. If Job B moves to Awaiting Allocation, allocate it through manual work allocation.

To find other activities stuck the same way, create or run a **System query** (**Queries** > **System queries**) with **Activity status** = **Awaiting events**. The Management Console **Activity Overview** dashboard also shows an "awaiting events" slice.

Do not recreate the job, and do not use Restart here or Restart next. Those are for moving a job's position. The documented fix is Re-evaluate Pre-conditions.

## Where to see the error Job A hit

- **Job properties > Notes tab**: this holds "exception messages from failed actions on the job" plus user notes. Look here first. The documentation does not say outright that the dynamic-resource evaluation error is always written here, so treat this as the first place to check, not a guarantee.
- **Windows Event log** on the server: TotalAgility writes errors to it, including service errors and errors during SDK web service calls. Look for source "Total Agility". The exception policy "Agility Exception Policy" logs exceptions with eventId 100 and severity Error. Unity logging, which can also write to a log file, is commented out in the config files by default.
- **Job Viewer** (**View Job**): shows the job history, the failed activity and its Information (node ID, status, node type). Use it to see which activity the job reached.
- **Job History** in the job properties **History** section shows the nodes the job went through, with status and date.

## Limits and notes

- The status name differs between pages. **Jobs** > **Find** lists **Ready For Evaluation** in its Status filter. Other pages also list **Job Evaluation Failed** or **Evaluation failed**. I did not find which of these a job with an invalid dynamic resource variable shows, but the documentation's example for **Recover** is exactly this case.
- Job B's precondition can only pass if the data it reads is correct now. If the precondition depends on an event raised from outside, that event still has to arrive.
- Privileges: the documentation says modifying live jobs needs the correct access privileges. The specific privilege names are not stated in what I checked.
- By default a job that errors is only suspended and nobody is told. If this will happen again, design exception handling on purpose in the process.

## Sources

- Job lifecycle actions (Recover, Activate): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_recoveringajob.html
- Re-evaluate preconditions: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_reevaluatingpreconditions.html
- Find jobs and statuses: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_findingaJob.html
- Job properties, Notes and History tabs: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_viewingthepropertiesofajobandcasejob.html
- Modify live job properties and Job Viewer: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_modifyinglivejobproperties.html
- Icon reference: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/c_commonlyusedbuttonsandicons.html
- Features Guide, Chapter 5 Workspace (manage work): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
- Appendix G: Logging, Event log and exception policy: see the TotalAgility 2026.4 documentation index for the Logging appendix.
- Preconditions and Awaiting Events (process design): see the Process design chapter, "Preconditions (process events)".
- System queries (Activity status = Awaiting events): Advanced Studio help, Queries > System queries.
