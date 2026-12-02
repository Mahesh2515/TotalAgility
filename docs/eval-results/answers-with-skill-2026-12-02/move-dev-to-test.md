# Moving a TotalAgility solution from dev to test to production

## Answer

Use **Packages**. The Best Practices Guide says to "move dev to test to production with the Packages functionality". A package is a saved, versioned definition of your solution items. You export it as a ZIP and import it on the next environment. Alternatively you deploy it straight to a registered **deployment server**.

Most of the pipeline can be automated, but not all of it:

- **Can be automated:** export, import, deploy, rollback, scheduled deployment, test-plan gating and notification.
- **Needs a person:** building the package contents, the per-environment values, OAuth re-authorization, certificates and access resets.
- **Not automated:** how the package ZIP is built. Its internal format is not documented and part of it is encrypted, so you cannot generate or edit a package by hand.

Assumptions: I don't know your version or deployment type, and there is no tenant profile. This answer is based on the 2026.4 documentation. Tell me whether you are on a cloud (Azure) tenant, on-premise multi-tenant, or on-premise, and which release. That changes some rows below.

## The supported route, step by step (all in Advanced Studio)

1. **Build the package in dev.** Go to **Packages** > **Packages** > **New**. Add items.
   - Turn on **Include items associated with processes** and **Include items associated with forms** where you need them.
   - Do not move single exported processes or forms. Individually exported items do not carry local assemblies. Use a package.
   - Compare the package with what is on the system to catch missing items.
   - Assign access permissions on each package.
   - Packages can hold other packages. A separate package can hold items changed in a later release.
2. **Set per-environment values.** Open the package, go to the **Deployment configuration** tab and click **New**. Make one configuration per target (test, production).
   - It overrides server and global variables, web service URLs and credentials, device settings, transformation settings and export connector values.
   - The default configuration at deploy time is **Base**.
3. **Export.** Choose the export options and the deployment configuration.
   - Select **Test plan** if tests should travel.
   - Select **Capture project data** if classification and extraction groups should travel.
   - If you select no deployment configuration, all of them are exported and the base values are kept.
4. **Import on the target, by hand.**
   - Use **Import** > **Browse**, or drag the ZIP into **File to import**.
   - Pick your import options (see the table below).
   - Set the **Allow solution rollback** system setting first if you want a failed import to roll back. Its default is not stated in the documentation.
5. **Or deploy without moving files.** First register the target at **System** > **Deployment servers** > **New**: **Name**, **URL**, **Windows authentication**, **Credential storage** (**Local** or **External**).
   - Then go to **Packages** > **Packages** > context menu > **Deploy package**. Or use **Compare and deploy** to see new (green) and different (red) artifacts first.
   - **Execute test plans** is on by default. The deployment only succeeds if every test case passes.
6. **Schedule it (continuous deployment).** Use **System** > **Deployment schedules** > **New**.
   - It deploys a package to one or more deployment servers on a schedule.
   - A notification process receives `STATUS` (PASS or FAIL) and `SCHEDULE`. A failure always creates a job. **Notify on success** is off by default.
   - If one server fails, the run is logged and continues with the next server. With rollback on, the failed deployment is rolled back.
7. **After import, do the manual follow-up** (see traps below), then smoke test with your test plan or test suite.

### Import and deploy options to decide on purpose

| Option | Notes |
|---|---|
| Deployment (type) | If you do not select one, values for global variables, server variables, web services, device settings and export connector settings are not overwritten. |
| **Do not import associations** | Warns of unexpected behavior on the target. |
| **Security tokens**, **Security roles**, **Security role members** | Each clear by default when deploying. |
| **Overwrite all**, or individually Role members, Server variables, Global variables, Web service references, Devices, Device profiles, Device settings | Complex and XML Expression variables cannot be updated. |
| **Connector mappings** (Capture) | Clear by default when deploying. |
| **Overwrite** (Non-versioned items) | Default No. Covers lookups, work types, themes, navigations, sites, .NET references, OAuth servers and more. |

## How much can be automated

| Part | Automatable? | How |
|---|---|---|
| Export a package | Yes | SDK `PackageService`: `ExportPackageToBytes` (recommended), `ExportPackageToBytes2` (with a deployment identity), `ExportPackageToFile` |
| Import a package | Yes | `PackageService`: `ImportPackageFromBytes` (recommended), `ImportPackageFromFile`. The older `ServerService.ImportPackage3` also exists. |
| Deploy to a deployment server | Yes | `PackageService.DeployPackage` |
| Roll back | Yes | `PackageService.RollbackPackage`. The import result carries a `RollbackLog`. |
| Scheduled, test-gated deployment | Yes, built in | Deployment schedules (above). This is the product's own pipeline. |
| Run tests as a gate | Yes | **Execute test plans** on deploy. The helper tool `ta.py` also has `test plan` and `test suite`. |
| Command-line wrapper | Partly | `ta.py package export`, `package import` and `package deploy` call the methods above. These are documented methods only: they have never been run on a tenant. Changing commands only print the request unless you add `--send`. |
| Source control | Partly | Built-in GitHub integration: **Add to GitHub**, **Check out**, **Get latest**, **Check in**, and **System** > **GitHub file manager**. It is a design-time check-in and check-out tool, not a release pipeline. |
| Choosing items, deployment configurations, import options, access permissions | Manual | Done in Studio by a person, once per release. |
| OAuth client secrets and authorization | Manual | See the traps. |
| Certificates (2026.4) | Manual | See the traps. |
| Building or editing the package ZIP itself | No | The ZIP format is not documented. Always export from a source environment. |

Notes on the automation:

- On the SDK route, the Best Practices Guide table lists import with `ExportPackageFromBytes()` and `ExportPackageToFile()`. Those names look like a documentation error. Use the real method names from the SDK reference (`ImportPackageFromBytes`, `ImportPackageFromFile`).
- Automation has no documented command-line tool. The documentation says nothing about a CLI for packages. Nothing in the documentation shows a CI/CD recipe either. You would write the calls yourself, or run the deployment schedules.
- The custom DLL sample for package import and export is exactly the pattern that is unsupported on Azure and on-premise multi-tenant. Custom code on those deployments cannot call the SDK, so run your automation from outside TotalAgility (a script or pipeline runner), not from a .NET activity or form action in a process. The sample also looks buggy: it passes a second `memstream.ToArray()` to `ImportPackage3`, so the file bytes may not reach the call. Do not copy it unchecked.
- Logon: the SDK needs a session. Do not put passwords or secrets in scripts. Use a secret store, and log on with a service account.
- The documentation does not state which account type or logon method the remote deployment server must accept for the stored credentials.

## Traps

1. **Single-item exports.** Individually exported processes and forms omit local assemblies. Use a package. Importing forms or processes that use a local assembly into a tenant (on-premise multi-tenant or Azure) gives a warning. .NET DLLs go in a package only if you add them manually.
2. **Same name, different ID blocks the whole import.** This applies to saved Capture control layout, regular expression, import connection, import source, job schedule, work allocation rule, event, target, alert, category (and its items), process, site, theme, navigation, note type, page rendition, reporting tag, checklist data, lookup, thread pool and persona. The usual cause is recreating an item in test instead of moving it from dev. Never rebuild by hand in a later environment.
3. **Version rule, and the docs disagree.** One page says a whole package imports only if its version is greater than the target's. Another says the same package at the same version imports without error or warning and differing artifacts are imported. Test your own behavior and treat both as possible. With rollback on, the previous copy is restored.
4. **Per-environment values are not automatic.** If you do not select a deployment type, global variables, server variables, web services, device settings and export connector settings are not overwritten on the target. After import, check connection strings and URLs in each environment.
5. **Endpoint URL.** The deployment-configuration **Endpoint URL** must be the service location, not the WSDL link, and it works only for SOAP and WCF, not RESTful services. An export connector setting without a connector name does not override as expected.
6. **Package access resets.** Importing a package or upgrading TotalAgility resets package maintenance access to Everyone with Full control on several item types. Reset it afterwards.
7. **OAuth.** Client IDs and secrets are entered again at import (select the servers in **Artifacts**, **Update**). After import, edit each OAuth server and authorize it to get valid tokens. A person must do this. This blocks a fully hands-off pipeline.
8. **Certificates (2026.4 only).** Packages carry only certificate names. Upload the certificates to the target before import.
9. **Job schedules** in a package do not carry their process and server variables. Re-link them.
10. **Things that do not travel in a package** include external resources, security roles, currency codes and server variables in the definition of capture items. Check the "can include" list and what the target already has.
11. **Test plans.** On import the plans come in, but the setting reverts to off on the target. **Execute test plans** at deploy time fails the whole deployment if one case fails, so a flaky test blocks a release.
12. **Rollback needs the setting.** **Allow solution rollback** must be on before the import or deployment. Rollback removes new items, removes imported versioned items (the original stays latest) and restores updated non-versioned items. Any category in the solution is deleted on the target.
13. **Import sources** without an import connection need a connection added before import.
14. **Resources.** Export groups only, not individuals, unless you need individuals. Only members absent on the target are imported.
15. **Capture size limits.** Extraction and classification group import is limited to 500 MB on Azure and on-premise multi-tenant (configurable with `MaxCaptureProjectSize` in the Web.config on Azure), 2 GB on-premise.
16. **Deploy needs reach.** The deployment server URL must be reachable from the source server. Comparing against a removed server gives an error.
17. **Cloud-only restrictions.** On Azure and on-premise multi-tenant, custom assemblies run in a sandbox and cannot call the SDK. Check the Export activity (not supported in Azure) before promoting a capture solution. Look at the deployment-limits notes for your type.
18. **GitHub is not a release path.** It needs a GitHub App (not an OAuth App and not a personal access token), maximum check-in size 100 MB, packages check out as the definition only, and each user authorizes with their own token. Changing OAuth server details clears everyone's tokens.
19. **Versions of subjobs.** A subjob or embedded process always runs its latest version, even under live parent jobs. After a deploy, running jobs can pick up the new child.
20. **Do not delete a process version casually in a target.** Deleting a version also deletes all earlier versions.

## Suggested workflow for today

1. Confirm release and deployment type.
2. Fill in the deployment checklist (build, per-environment values, options, import, after-import, record).
3. First run by hand: export from dev, import in test, with rollback on. Record every manual step you had to do.
4. Register test and production as deployment servers. Use **Compare and deploy** with **Execute test plans** on.
5. Only when the hand route is repeatable, automate export and import with `PackageService` calls from a pipeline runner outside TotalAgility, or use a deployment schedule.
6. Keep OAuth authorization, certificates and access resets as a documented manual checklist.

## Limits of this answer

- Based on the Tungsten TotalAgility 2026.4 documentation. Behavior in other releases may differ. Check the version notes for your release.
- The defaults of **Allow solution rollback** are not stated in the documentation.
- Method behavior (`PackageService`, `ta.py package`) is documented but not verified on a tenant by this skill.

## Sources

- Packages: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/c_packages.html
- Deploy to a deployment server: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packagedeploytodepserver.html
- Compare and deploy: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packcompareandeploy.html
- Deployment configurations: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Packages/t_packdeployment.html
- Import a package: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_importpackage.html
- Additional import rules: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/t_additionalinfoimport.html
- Solution rollback: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Import/c_importsolutionrollback.html
- Deployment servers: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_deployservers.html
- Deployment schedules: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysdeploymentschedules.html
- Best Practices Guide (promote releases; automated export and import): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityBestPracticesGuide_EN.pdf
- PackageService class reference: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_package_service.html
- GitHub integration: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysgitrep.html
