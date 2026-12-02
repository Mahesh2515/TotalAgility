# XOR with two true paths, and sub-process versions under live jobs

**Short answers**

1. **XOR, both paths true:** only one path runs. It is the path whose destination activity name comes first in alphabetical order. Do not rely on this by accident. Make the conditions mutually exclusive, or name the activities so the order is what you want.
2. **Live parent jobs on version 3:** the parent jobs stay on version 3, but the sub-process they call runs its **latest** version. So your new sub-process version is used by those live jobs. A subjob is not pinned to the version that was current when the parent started.

I assume TotalAgility 2026.4, the documented baseline of these notes. You did not give a version or a deployment type (cloud on Azure, on-premise multi-tenant, or on-premise). Nothing in the notes I checked says either answer differs by release or deployment type. I did not check this in a tenant.

---

## 1. XOR branching rules, several paths true

**What the documentation says**

- With **XOR (exclusive)**, "only one path" is taken. If several conditions are true, "the first by alphabetical order of activity name is taken". If none is true, the default path runs.
- With **OR (inclusive)**, one, several or all true paths are taken. The default path runs if none is true.
- If no rules are set on the outgoing paths, all paths execute.
- XOR is "required in synchronous processes".

**Where to set it in Studio**

Open the activity's Properties > **After processing** > **Configure** for **Branching rules**. There you set the **Default path** and tick **Use exclusive OR (XOR)**. Enter the condition text on each destination's tab, then click **Validate** and OK.

**What to do about it**

1. Write the conditions so that at most one can be true at once.
2. If overlap is possible, decide which path should win. Check that its destination activity name sorts first alphabetically among the true paths. Renaming an activity changes which path wins.
3. Always set a **Default path**, so the job cannot stall when no condition is true.
4. If you need more than one path to run, use OR. Do not use XOR.
5. Add a test-plan case where both conditions are true, and check which activity starts.

**Not stated in the TotalAgility 2026.4 documentation:** how the alphabetical comparison treats case, spaces or numbers in names. For example, it does not say whether "Step 10" sorts before "Step 2". Test this if your names could be ambiguous.

**Sources**
- Features Guide (Process paths: Decision and Branching rules): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
- Branching rules: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_branchingrules.html
- Configure branching rules: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/t_actafterprocessbranchrule.html

---

## 2. New sub-process version while parent jobs are live on version 3

**What the documentation says**

- The Best Practices Guide says: "parent jobs use the latest version of the subjob/embedded process". It tells you to be careful when updating a process used as a subjob or embedded process.
- Its advice is: "If live parents must not change, copy the process and use the copy." It also says to pin a version by copying it, or by using cases and fragments.
- The same guide says "a job finishes on the version it started on". That applies to the parent job, which stays on version 3. It does not hold the sub-process at the old version.

**What this means for you**

- Parent jobs on version 3 keep running version 3 of the parent map.
- When they reach the Create subjob (or Embedded process) activity, the sub-process they run is its latest version, including your new release.
- If the new sub-process version changes its initialization variables, outputs or behaviour, the live parents are affected. The guide warns that changed initialization data can break consumers.

**What to do before you release**

1. List every process that calls this sub-process, and check which of them have live jobs. The Associations tab on a process or profile shows the latest version of the processes that use it (documented for conversion, scan and separation profiles).
2. Choose one of these:
   - **Keep it compatible.** Do not change initialization variable names or types, or output variables. Test the new version in isolation, as the guide advises, then release.
   - **Pin by copy.** Copy the sub-process and point the version 3 parent at the copy. The copy keeps the old behaviour for the parent. Pointing the parent at the copy means releasing a new parent version. The jobs already live on version 3 would not pick that up unless you upgrade them (see below).
   - **Use a case or fragment** instead, as the guide suggests, if you need version pinning by design.
3. Keep the sub-process runnable and testable on its own, and keep its initialization data stable.
4. After release, watch the live jobs. Remember that by default a job that errors is only suspended and nobody is told, unless you have designed exception handling.

**Do not confuse this with the Job Upgrader.** The Workspace tool Administration > **Job Upgrader** moves live jobs to the latest released version of a process without restarting them. That concerns the parent map's own version, not which sub-process version is called. Pending activities are not upgraded by it.

**Not stated in the TotalAgility 2026.4 documentation**

- The exact moment the latest version is resolved. This could be when the Create subjob activity starts, or when the parent job starts. The wording suggests it is when the sub-process is called.
- What happens to a subjob that is already running when you release a new version. The wording suggests it finishes on the version it started on, but the notes do not say.
- Whether a saved but unreleased sub-process version counts as "latest". The notes only call a released version a major version, such as 1.0, and a saved one a minor version, such as 0.1.

If any of these matter to you, test them on a non-production tenant before you release.

**Sources**
- Best Practices Guide (Building processes: versioning, live-job impact, sub-processes): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf
- Create subjob activity: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitycsj.html
- Upgrade live jobs (Job Upgrader): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/Workspace/TotalAgility_workspace_help/t_upgradinglivejobs.html
