<!--
Template: deployment checklist for moving a solution between environments with a package.
Product facts below are quoted from these checked notes (audit findings):
  findings/as-deploy-system-1.md  "Packages: concept, contents and exclusions", "Create a package and configure properties",
                                  "Add items to a package", "Deployment configurations (per-environment values)",
                                  "Package export options", "Export a package", "Import a package",
                                  "Additional package import rules (conflicts, what is carried)", "Solution rollback",
                                  "Deploy a package to a deployment server", "Compare and deploy a package",
                                  "Deployment servers", "Deployment schedules (continuous deployment)", "Job schedules",
                                  "Import a process (standalone process ZIP)", "Export a process", "Export a form"
  findings/pdf-best-practices.md  "Ch. 7 Solution building: Promote new releases to new environments (Packages)",
                                  "Ch. 7 Solution building: Resources ..."
  findings/00-version-deltas.md   2026.4 "Centralized certificate management"
Fill in the angle brackets. Steps in Studio are done by a person.
-->

# Deployment checklist: <package name> <version>

From: <environment>   To: <environment>   Deployment type of target: <from tenant-profile.local.md>
Owner: <name>   Date: <date>

## 1. Build the package

- [ ] Use a package, not single-item exports: "Move dev to test to production with the Packages functionality" (pdf-best-practices.md Ch. 7). "Individually exported processes/forms omit local assemblies; use a package." (as-deploy-system-1.md)
- [ ] Where: "**Packages** > **Packages** > **New**" (as-deploy-system-1.md).
- [ ] Items added; associations pulled in with "Include items associated with processes" / "Include items associated with forms" where needed (as-deploy-system-1.md, Export a package).
- [ ] "No duplicate items in a package." (as-deploy-system-1.md)
- [ ] Checked against what cannot go in a package: for example external resources, security roles, currency codes, server variables in the definition of capture items; job schedules do not carry "their process and server variables" (as-deploy-system-1.md, Packages: concept and Job schedules).
- [ ] .NET DLLs: "only if added to the package manually" (as-deploy-system-1.md, Export a package).
- [ ] Resources: "Export groups only, not individuals; include members only where individuals must be exported" (pdf-best-practices.md Ch. 7).
- [ ] Protection decided: protectable types are "Processes, Forms, Form templates, Business rules, Classification groups, Extraction groups, Folders" (as-deploy-system-1.md).
- [ ] Compared with the system to catch missing items: "Compare the package with items on the system; search for recently modified items" (pdf-best-practices.md Ch. 7).

## 2. Per-environment values

- [ ] A deployment configuration per target: "open package > **Deployment configuration** tab > **New**" (as-deploy-system-1.md).
- [ ] Server and global variables, web service URLs and credentials, device settings, transformation settings, export connector values set for the target (as-deploy-system-1.md).
- [ ] "Endpoint URL must be the service location, not the WSDL link, and only works for SOAP and WCF, not RESTful." (as-deploy-system-1.md)
- [ ] Export: "default none selected = all deployment configurations exported, base values kept" (as-deploy-system-1.md, Export a package).

## 3. Export options

- [ ] **Test plan** selected if tests must travel ("On import, plans come in but the setting reverts to off on the target") (as-deploy-system-1.md).
- [ ] **Capture project data** on if classification and extraction groups must travel (as-deploy-system-1.md).
- [ ] **Global variables** (forms) on by default; security tokens and roles as needed (as-deploy-system-1.md).

## 4. Before import on the target

- [ ] Version: "Only imported if package version is greater than the existing package version on target" for a whole-package import; a same version imports differing artifacts without error (as-deploy-system-1.md, Import a package and Additional rules).
- [ ] Name clashes checked. "Same name, different ID conflict blocks the whole import with an error for: saved Capture control layout, regular expression, import connection, import source, job schedule, work allocation rule, event, target, alert, category (and its items), process, site, theme, navigation, note type, page rendition, reporting tag, checklist data, lookup, thread pool, persona." (as-deploy-system-1.md)
- [ ] Local assemblies: "importing forms/processes using a local assembly into a tenant (On-premise multi-tenant or Azure) gives a warning" (as-deploy-system-1.md).
- [ ] Import sources: "an import source without an import connection needs one added before import" (as-deploy-system-1.md).
- [ ] **Allow solution rollback** system setting is on if a failed import must roll back (as-deploy-system-1.md, Solution rollback).
- [ ] Certificates (2026.4 only): "Exported packages carry only certificate names: upload certificates to the target before importing." "Certificates do not travel in packages." (00-version-deltas.md)

## 5. Import options (Import page, or Import options tab when deploying)

| Option | Chosen | Note from as-deploy-system-1.md |
|---|---|---|
| Deployment (type) | <name / none> | Selected: values overridden for that type. Not selected: "values for global variables, server variables, web services, device settings and export connector settings are not overwritten" |
| **Do not import associations** | <yes/no> | selected items only; warns of "unexpected behavior on the target system" |
| **Security tokens**, **Security roles**, **Security role members** | <yes/no> | Form import options |
| **Overwrite all** / Role members / **Global variables** / **Server variables** / **Web service references** | <yes/no each> | "Complex and XML Expression variables cannot be updated" |
| **Devices**, **Device profiles**, **Device settings** | <yes/no> | |
| **Connector mappings** | <yes/no> | Capture |
| **Transformation settings** | <yes/no> | applies with a deployment type |
| **Overwrite** (Non-versioned items) | <yes/no> | "Default No". Covers lookups, work types, themes, navigations, sites, .NET references, OAuth servers associated with processes or forms, and more |

## 6. Import or deploy

- [ ] Manual import: "**Import** > **Browse** or drag package zip into **File to import**" (as-deploy-system-1.md).
- [ ] Or deployment server: "**Packages** > **Packages** > context menu > **Deploy package**" or **Compare and deploy** (as-deploy-system-1.md).
- [ ] The deployment server is registered: "**System** > **Deployment servers** > **New**" with **Name**, **URL**, **Windows authentication**, **Credential storage** (**Local** or **External**) (as-deploy-system-1.md). Credentials are entered there by a person, never in this checklist.
- [ ] "**Execute test plans** (default selected): deployment only succeeds if all test cases pass; on failure deployment stops and **Results** shows map name, status, reason." (as-deploy-system-1.md)
- [ ] Scheduled deployment, if used: "**System** > **Deployment schedules** > **New**"; "Notify on success" is clear by default and "failure always creates a job" (as-deploy-system-1.md).
- [ ] OAuth servers: "select them in **Artifacts**, **Update**, enter **Client ID** and **Client secret**. After import, edit each OAuth server and authorize it to get valid access tokens." (as-deploy-system-1.md) Done by a person.

## 7. After import

- [ ] Environment values updated: "On import to the target, update global and server variable values (e.g. connection strings) for that environment" (pdf-best-practices.md Ch. 7).
- [ ] Package access: "Importing a package or upgrading TotalAgility resets package maintenance access to Everyone / Full control." Reset it. "Assign access permissions on each package" (as-deploy-system-1.md; pdf-best-practices.md Ch. 7).
- [ ] Each OAuth server authorized again (section 6).
- [ ] Job schedules re-linked to their process and server variables if they came in a package (as-deploy-system-1.md, Job schedules).
- [ ] Results and audit log read; on error with rollback on, **Rollback solution** used if needed (as-deploy-system-1.md).
- [ ] Smoke test on the target: <test plan or test suite name>.

## 8. Record

| Item | Value |
|---|---|
| Package version deployed | <version> |
| Deployment configuration used | <name> |
| Test result | <passed / failed> |
| Manual steps done and by whom | <list> |
