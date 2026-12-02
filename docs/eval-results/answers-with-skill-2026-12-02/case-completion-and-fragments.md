# Appeals case: completion behaviour, passing the case job, reusing a fragment

**Short answers**
1. Set both on the case's properties, General tab: **Completion process** and **Associated jobs** = **Leave**. The documentation says all associated jobs must be completed before the case completion event runs, so the closing process waits for them. Terminating the case always terminates its associated jobs, so they do not keep running in that case.
2. Give the closing process two String variables, `CaseRef` and `JobID`, both set to **Initialization**. `JobID` carries the case job. Take care over the order: two official pages disagree (see the limits section).
3. No. A fragment cannot be reused by other cases or processes. The nearest options are below, and none of them is a documented way to share the fragment.

Assumptions: TotalAgility 2026.4, on-premise, Advanced Studio. You did not give a licence tier. Nothing here is restricted by deployment type. These are documentation facts and I have not verified them on a tenant.

## 1. Case completion: leave jobs running, run a closing process

**Where:** open the Appeals case definition (Workflow > Case definitions), then its case properties, **General** tab. There are two settings:
- **Completion process** list.
- **Associated jobs** option, with the values **Leave** and **Terminate**.

Steps:
1. Build and release the closing process first, so it appears in the list. In the Case Management tutorial it is an ordinary business process created under **Workflow** > **Business processes** > **New**. Its **Variables** tab holds `CaseRef` and `JobID`, both String, both **Initialization**.
2. In the Appeals case properties, **General** tab, choose that process in **Completion process**.
3. Set **Associated jobs** to **Leave**.
4. Save and release the case.

The completion process is optional on a case definition.

**Leave:** associated jobs keep running with the status **Awaiting Case Completion**. If the case completes first, their status becomes **Awaiting Completion**. The glossary describes "Awaiting associated case completion" as an associated job that is complete and waits for the case, and the tutorial shows completed associated jobs in that state. The status wording for Leave is therefore loose. Check what your running jobs show.

**Does the closing process wait for the associated jobs?** Yes. The documentation states: "All associated jobs must be completed before the case completion event runs." The Features Guide repeats it. Plan for this. With Leave, the case does not finish its completion event until every associated job has completed. Not stated in the TotalAgility 2026.4 documentation: whether anything happens to jobs that never complete. Add your own timeout or monitoring for stuck associated jobs.

**If a supervisor terminates the case:** the associated jobs do not keep running. The documentation says terminating a case always terminates its associated jobs, whatever the Leave setting says. The **Leave** setting applies to a case that completes, not to one that is terminated.

Not stated in the TotalAgility 2026.4 documentation: whether the closing process also starts when the case is terminated rather than completed. Test this on your tenant before you depend on it. A separate property, **Process completion** on process and fragment maps, says a job starts the completion process when a job, case or fragment completes or is terminated. That text is about the completion process set on the associated job's own process, not the one set on the case.

Related behaviour: if a case completes with associated jobs set to **Terminate**, the completion process configured on each associated job's own process runs for each of those jobs.

## 2. Telling the closing process which case job triggered it

Add two initialization variables to the closing process. On the process's **Variables** tab:
- `CaseRef`, String, **Initialization**
- `JobID`, String, **Initialization**

The case passes them in when it starts the process. The case job's ID arrives in `JobID`, and `CaseRef` carries the case reference. The tutorial says the closing process "uses them to interrogate the case".

**Order conflict.** The Advanced Studio help says to create a Case Ref and then JobID as initialization parameters, in that order. The Case Management tutorial sets **Initialization order** with JobID above CaseRef. The two official sources disagree.
- The tutorial's own process only has to receive the two values, so the mix-up shows up only if the order matters.
- Not stated in the TotalAgility 2026.4 documentation: which order the case actually uses.
- Test it with a throwaway case. Complete the case and read the two values in the closing process, for example in a script activity or in the job's variables in Workspace. Then fix the **Initialization order** to match what you see.

Inside the closing process, `SPP_CASE_ID` is the case job ID when the map has a case. The notes say it holds the job ID if the map has no case. I did not find a statement that a closing process run by the case sees `SPP_CASE_ID`, so use `JobID` as the documented route.

## 3. Reusing the 'Request Medical Records' fragment in Complaints

**No, not directly.** The documentation says a fragment cannot be reused by other processes or cases. It is a sub-process used only within its case, with direct access to that case's variables, milestones and roles. The Best Practices Guide says the same. On top of that, a fragment map has an **Associated case** property: a **Case definition**, plus **Compatible all versions**. Associating makes that case's milestones, variables and roles available to the fragment.

Options:
1. **Build the fragment again in Complaints.** Open the Complaints case map, then the case modeling bar **Fragments** > **New**. Rebuild the activities by hand. This is the safe, documented route.
2. **Copy the fragment and change its associated case.** The documentation says fragments can be worked with (open, modify, copy, delete, versions, unlock) as cases are, and copy names the new item "Copy 1 of". Not stated in the TotalAgility 2026.4 documentation: whether a copy can be pointed at another case definition, or what happens to variables and milestones that the fragment used from the Appeals case. Try it in a development environment and expect to fix the case variable and milestone references. The guide warns that a fragment variable named like a case variable is resolved to the process variable at run time.
3. **Make the shared logic a normal process.** Normal processes associated with a case get access to case data, including milestones, roles and variables. A shared process fits this better than a fragment. The guide says "A process can be upgraded to a case or fragment, but not the reverse", so plan this at design time. Not stated in the TotalAgility 2026.4 documentation: whether an existing fragment can be converted to a normal process.

If both cases need the same steps, option 3 (a normal process called from each case) is the way the documentation supports reuse.

## Limits that apply
- Version and deployment: 2026.4, on-premise. Nothing in these topics is restricted by deployment type.
- Documentation conflict: the order of `CaseRef` and `JobID`, described above.
- Not documented: whether the closing process runs when a case is terminated, and whether a copied fragment can be re-associated to another case.
- Related guidance from the Best Practices Guide: align fragments with the right case version. A fragment updated for older case versions must use only artifacts present in the oldest version.

## Sources
- Case completion: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_bppropgeneralcasecompletion.html
- Features Guide, Chapter 3: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
- Process properties (General tab: Associated case, Process completion): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_bppropgeneral.html
- Case definitions and fragments: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_case.html
- Design a case and create a fragment: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_case.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_casefragment.html
- Case Management tutorial, create a completion process: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialCaseManagement/TotalAgility_Tutorial_CaseManagement/t_initialsetup_completionprocess.html
- Best Practices Guide, Chapter 7 (fragment versus process, fragments not reusable): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/ (Best Practices Guide PDF; use the exact link from the documentation index)
