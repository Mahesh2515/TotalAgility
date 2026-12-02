# Custom .NET assembly that calls the SDK (JobService) on an Azure tenant

## Answer

Yes, there is a problem. The design as described is documented as **not supported** on a Tungsten-hosted Azure tenant. Custom assemblies called from a .NET activity run in a non-trusted sandbox, and calling the TotalAgility SDK from inside such an assembly is not supported. Do not build the "assembly calls JobService internally" part. Keep the shared business logic in the assembly, and make the SDK call from the process itself.

Assumptions: Azure-hosted tenant (stated by you). Your TotalAgility version and licence tier were not given. I checked against the 2026.4 notes. The restriction is listed for Azure and on-premise multi-tenant, so it applies on your tenant.

## What the documentation says

- SDK index page: calling the SDK from inside custom .NET assemblies run through .NET activities or .NET form actions is NOT supported on On-premise Multi-Tenancy and Azure, because the assemblies run in a non-trusted sandbox. You can call the SDK directly from the .NET activity or action itself, meaning you point the activity or action at the SDK method instead of at your own DLL that calls the SDK.
- Best Practices Guide, Ch. 7: "The TotalAgility SDK cannot be invoked from custom code in activities or form actions" on Azure and multi-tenant. It also says assemblies must be added to the TotalAgility Store and fully merged, with no external dependencies.
- Documentation conflict: the "Custom dll" SDK sample page shows an assembly that calls the SDK, and its own note says this is exactly what the index page says is unsupported. The pages disagree. Treat the sample as not valid for Azure. It does not make your design supported.
- Not stated in the 2026.4 documentation: any way to enable SDK calls from a sandboxed assembly on Azure, or any exception for JobService specifically.

## What to do instead

1. Split the work. The assembly holds pure logic only: rules, calculations, validation, mapping. It takes inputs and returns outputs. It does not call JobService or any other SDK service.
2. In the process, put the JobService call in its own step. Call the SDK method directly from the .NET activity (point the activity at the SDK method), as the SDK index page describes. Find the exact method and parameter names in the JobService API reference before you wire it. Do not guess them. Map the results to process variables.
3. Chain the steps: a .NET activity calls your assembly and writes outputs to variables, then the next step calls the SDK method using those variables. Your logic stays in one place, and the SDK call stays outside the sandbox.
4. Upload the assembly correctly for Azure. Use Integration > .Net Assemblies > **Upload .Net assemblies (Store)**. On Azure you cannot add new local assemblies, only existing local and Store ones. A single DLL or a ZIP with the primary assembly and its dependencies can go in the Store (the ZIP option is documented from 2026.3, which matters if your tenant is older). Merge dependencies into one DLL (ILMerge is the documented route) if your release does not take the ZIP.
5. Avoid file system access, other-tenant data and similar in the assembly. The sandbox restricts them. A script that tries to access the file system makes the activity fail and the job suspend.
6. Design exception handling on purpose. A job whose activity errors is only suspended and nobody is told, unless you design the error path.

## Possible workaround, not documented

The notes say sandboxed code may call web services over HTTP. Having the assembly call the TotalAgility REST API over HTTP might therefore work. This is my inference. It is not documented as a supported way around the SDK restriction, and it would need session or auth handling inside the assembly. Do not rely on it without testing on your tenant first, and do not pass credentials into the assembly casually. The supported route is step 2 above.

## Sources

- SDK index (scope, support rule, sandbox): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/index.html
- Custom dll sample (conflicts with the index page): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/customdll.html
- Best Practices Guide: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf
- .NET activity: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_activitynet.html
- .NET assemblies (Local and Store): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_dotnetassemblies.html
- 2026.3 release notes, .NET assemblies: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_generalnetassemblies.html
