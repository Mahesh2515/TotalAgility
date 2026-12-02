# Opening a DocAI Studio invoice solution in Advanced Studio (2026.4 cloud, Standard tier)

## Answer

**No, not as you describe it, for two separate reasons.**

1. **The Standard licence does not allow it.** Editing a DocAI solution in Advanced Studio "needs a published solution and a TotalAgility Advanced or Enterprise license". The Standard tier also has no .NET activity: its activity set is limited (no .NET, SharePoint, web services, RPA and a few others), and it can add variables but not modify or delete them. A Standard licence therefore cannot host the ERP step in Advanced Studio. The licence has to be upgraded to Advanced (or Enterprise) first.
2. **Even with the right licence, you cannot go back.** Saving the process in Advanced Studio **removes the DocAI associations**, and the solution "can no longer be edited in DocAI Studio (one-way)". The plan to keep tuning extraction fields in DocAI Studio afterwards will not work on that same solution.

So the plan is not viable on a Standard licence. On Advanced or Enterprise it is viable only if you accept that extraction tuning moves out of DocAI Studio for good.

## What to do before trying

1. **Confirm the licence tier with your tenant administrator.** You said Standard. If it is Standard, stop here: the Advanced Studio edit path is not available.
2. **Do all DocAI Studio tuning first.** Finish fields, classification, validation, steps and training, then **Publish**. The edit path needs a published solution, and export takes only the latest published version (unpublished saved changes are excluded).
3. **Work on a copy, not on production.**
   - In DocAI Studio use the solution's context menu **Export** > **Yes**, and download the ZIP. This is your rollback point.
   - Import the ZIP as a second solution under a different name (DocAI solutions toolbar **Import**), and do the Advanced Studio edit on that copy. Names must be unique, and import is refused if the same name exists with a different ID.
   - Keep the original DocAI solution as the one you keep tuning, and treat the Advanced Studio copy as a frozen fork.
4. **Open it in Advanced Studio:** **Workflow** > **Business processes** > select the solution > edit > **Save** > confirm. The save is the point of no return for that solution.
5. **Add the ERP step.** See the cloud limits below.
6. **Decide how later extraction changes reach the fork.** The documentation does not describe merging changes between a DocAI solution and its Advanced Studio edit. Not stated in the TotalAgility 2026.4 documentation. Plan on re-doing the ERP edit on a fresh copy, or on moving the ERP call into a separate item, see "Keeping the ERP code out of the DocAI solution" below.

## Cloud tenant limits on the .NET activity

Your tenant is Azure cloud, so custom code runs in the non-trusted sandbox:

- .NET assemblies must be added to the **TotalAgility Store** and must be fully merged, with no external dependencies. You cannot add new local assemblies on Azure, only existing local and Store ones. Custom DLLs must target .NET Framework 4.8 or above.
- Custom code may not call the TotalAgility SDK from inside the assembly. The .NET activity itself has to make any SDK call. (The documentation contradicts itself here: the custom DLL sample topic shows the pattern the index page says is unsupported. Treat it as unsupported.)
- The allowed list includes calling web services over HTTP, which is the natural route to an ERP. Check with your ERP's API before assuming this covers its authentication.
- A job that errors is only suspended and nobody is told. Design the exception path on purpose, especially for a step that posts invoices (a retry that double-posts is a real risk; build idempotency on the ERP side or a posted-flag variable).
- If the process is later moved by package, export it in a package so that local assemblies travel. Individually exported processes do not carry them, and import into a tenant gives a warning.

## Alternatives that keep DocAI Studio editable

These are options to evaluate, not confirmed to fit your solution:

- **Use a DocAI Studio export channel instead of custom code.** The **Export** step offers Download, Azure Blob storage, REST API and Local Drive / Share (the last is new in 2026.4). If your ERP can take a file drop or a REST call, this may need no Advanced Studio at all and stays on Standard. Whether the REST API channel can reach your ERP's contract is not stated in the references I checked; confirm on the Export step page.
- **Keep the ERP code out of the DocAI solution.** DocAI import packages can carry business processes (sub-process activities), business rules and custom services. So the ERP posting can live in a separate process or custom service built in Advanced Studio, and be brought into the DocAI solution as a sub-process or custom-service activity through the workflow customisation. Not stated in the TotalAgility 2026.4 documentation: the exact steps for wiring one into the DocAI workflow. The related help page is "Customize a solution workflow".
- **Customising the DocAI workflow has its own cost.** Once the generated workflow is customised, the **Steps** menu is hidden and the steps can no longer be configured. Field and classification tuning stays available, but test this on a copy before relying on it.

For contrast, the Workflow app (TotalAgility Studio) does support a round trip with Advanced Studio. The DocAI Studio edit path does not.

## Limits this answer assumes

- Version 2026.4, Azure cloud tenant, Standard tier (no tenant profile was provided, so I took these from your question).
- A 2026.4 Standard-tier change you may meet: inline rules for validation and formatting are the Standard user's only rule-authoring option. Reusable rules stay in Advanced Studio.
- I could not check what your tenant actually shows. The tier restrictions are from the documentation, not verified on a tenant.

## Sources

- Edit a DocAI solution in Advanced Studio: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_EditSolutionInTADesigner.html
- Export and import of DocAI solutions: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ExportASolution.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_ImportAPackage.html
- DocAI licence tiers: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/c_LicenseTiers.html
- Licensing tiers (Advanced Studio): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/GetStarted/c_tieredlicensing.html
- Customize a solution workflow: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/DocAI/t_CustomizeSolutionWorkflow.html
- Round trip in the Workflow app (contrast): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TotalAgilityStudio/TotalAgility_studio_help/Workflow/t_wfmodifysol.html
- .NET assemblies and sandbox on Azure: Tungsten TotalAgility Features Guide (2026.4) print edition, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
