# Web services and .NET assemblies

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Web service references: concept and supported types
- Create a RESTful web service reference
- Create a RESTful Open API web service reference
- Create a SOAP and SOAP WCF web service reference
- Custom headers on web service references
- Maintain a web service reference
- Use a web service (and calling the SDK SOAP service from SOAP UI)
- .NET assemblies (Local and Store)
- Preparing a Store .NET assembly (merge, strong name, versioning)
- Maintain a .NET assembly
- Custom service groups
- Ch. 17 Integrate with other systems: Web service references, .NET assemblies, Custom service groups

## Web service references: concept and supported types
A web service reference stores a third-party service (URL, auth, headers) centrally so process activities, form actions and custom services can call it.
**Where:** Integration > **Web service references**
| Type | What it is | Notes from docs |
|---|---|---|
| **SOAP** | XML-based RPC (.asmx or .svc base address) | Endpoint URL override possible |
| **SOAP WCF** | WCF service with .svc extension; WCF can be invoked over HTTP, TCP etc. | Endpoint URL override possible |
| **RESTful** | HTTP + REST; base URI, media type, HTTP methods GET, PUT, POST, PATCH, DELETE | Only XML and JSON supported; API must be hypertext-driven; only simple types are supported, do not use RESTful services with complex data structures |
| **RESTful Open API** | REST API described by an OpenAPI definition (JSON or YAML) | Methods and parameters become visible in process/rule/custom service; regenerates proxy stub DLL on save |
- Web service proxies are created dynamically at runtime; existing proxies and proxy file names can be reused across processes, forms and packages.
- If the proxy cannot be created when importing a process map, the reference is still imported; you must regenerate the client proxy to create the proxy DLL.
- WCF JSON endpoint: bind the endpoint to `webHttpBinding` in web.config and add an endpoint behavior with `<enableWebScript/>` and `<jsonErrorHandler/>`; the service is then reachable at a URI like `http://localhost/service1.svc/json/{method}` (example uses `Agility.Sdk.Services.JobService`).
**Gotchas:** The docs say OpenAPI definitions may be written in JSON or YAML and recommend YAML for readability, but the reference dialog default **Definition type** is JSON.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_webserviceref.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_webservicesupported.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webservicenew.html

## Create a RESTful web service reference
**Where:** Integration > **Web service references** > **New** > **Service type** = **RESTful**
| Setting | Meaning / default |
|---|---|
| **Name** | Reference name |
| **Category** | Defaults to your working category; categories restrict access to users |
| URL | URL that maps GET, PUT, POST, PATCH, DELETE. Must be whitelisted if the **"Allow all"** system setting is disabled, else connection denied |
| **Remove Expect 100-Continue header** | Off by default: the "Expect: 100-continue" header is sent on POST calls; select to drop it |
| **Authentication** | **Basic** (User name, Password); **OAuth** (pick from **OAuth server** list); **Certificate** (upload cert + **Certificate password**; **View certificate** > **Get details** shows Issued to/by, validity); **OAuth and certificate** (cert + OAuth server); **Basic (external)** (secret name for user/password in configured external storage); **Default (Default)** (Windows credentials of the TotalAgility service account are passed) |
| **Server certificate validation** | Optional; up to three server certificate thumbprints (**Certificate thumbprint 1** ...) checked during TLS handshake |
| **Custom header** | Name/value pairs |
On **Save**, if the service is valid, a proxy stub DLL is generated.
**Gotchas:** With OAuth, expired access tokens are refreshed automatically when the service runs from a process map or form (not for OAuth servers that do not generate access tokens). Exporting/importing a process map or form with a RESTful service can also carry the associated OAuth servers. An invalid certificate gives an error at runtime.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webservice_restful.html

## Create a RESTful Open API web service reference
**Where:** Integration > **Web service references** > **New** > **Service type** = **RESTful Open API**
| Setting | Meaning / default |
|---|---|
| **Name**, **Category** | As RESTful |
| Open API URL | A valid OpenAPI URL describing the API; whitelisting rule applies |
| **Definition type** | JSON or YAML (Default: JSON) |
| **Method names** | **Use Operation ID** or **Use HTTP verb** (Default: **Use Operation ID**) |
| **Remove Expect 100-Continue header** | As RESTful |
| **Authentication** | **Basic**, **OAuth**, **Certificate**, **OAuth and certificate**, **Basic (external)**, **Default (Default)** (same meanings as RESTful) |
| **Custom header** | Optional |
**Gotchas:** No server certificate thumbprint section is documented for Open API (only for plain RESTful). Modifying and saving an Open API reference regenerates the proxy stub DLL.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webservice_restfulppenapi.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webserviceref_maintain.html

## Create a SOAP and SOAP WCF web service reference
**Where:** Integration > **Web service references** > **New** > **Service type** = **SOAP** or **SOAP WCF**
| Setting | Meaning / default |
|---|---|
| **Name**, **Category** | As above |
| URL | Base address: .asmx or .svc for SOAP; .svc for SOAP WCF; whitelisting applies |
| **Endpoint URL** | Yes/No (Default: No). When Yes, enter an endpoint that changes the execution location (for example Test to Production) without regenerating proxy DLLs. Must point to the web service, not the WSDL link |
| **Authentication** | **Basic**, **Certificate**, **None** |
| **Custom header** | Optional |
**Gotchas:** SOAP types offer no OAuth option. Endpoint URL is for SOAP and WCF only; it does not support RESTful (stated on the custom service group page).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webservice_soap.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webservice_soapwcf.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_custservwebref.html

## Custom headers on web service references
Name/value pair (for example `Host: localhost`) passed to the third-party service whenever the corresponding Web service or RESTful node runs. Supported on RESTful, RESTful Open API, SOAP and SOAP WCF.
**Where:** **Web service references** > select reference > **Edit web service reference** > add icon for **Custom header** > **Name**, **Value** > **Add**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webservice_customheader.html

## Maintain a web service reference
- Modify: select the reference > **Edit web service reference** > **Save** (Open API references regenerate the proxy stub DLL).
- Delete: context menu > **Delete**; only possible when the reference is not in use.
- Associations: context menu > **Associations** opens **Integration associations - <web service reference name>** listing processes and forms using it, as links that open in a new tab.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webserviceref_maintain.html

## Use a web service (and calling the SDK SOAP service from SOAP UI)
Prerequisite: Microsoft .NET Framework installed on the TotalAgility server.
1. Create a web service reference.
2. Use it from a web service activity (process) or web service action (form). Any service with a public class and public methods can be called; assign a variable to every parameter of the method.
SOAP UI testing of the TotalAgility SDK WCF service: when a parameter or return type is `Object`, .NET cannot convert untyped SOAP values, so edit the request XML. Example with `CreateCase2` (`sessionId`, `processIdentity` with `Id`/`Version`/`Name`, `caseReference`, `caseInitialization` with `InputVariables`/`InputVariable` `Id`+`Value`, `StartDate`): add `xmlns:i="http://www.w3.org/2001/XMLSchema-instance"` on `caseInitialization`, type each value as `i:type="a:string" xmlns:a="http://www.w3.org/2001/XMLSchema"`, and send nulls as `<sdk:StartDate i:nil="true"></sdk:StartDate>`. The SDK namespace is `http://www.tungstenautomation.com/agility/services/sdk`. Response returns the new case `Id` in `CreateCase2Result`.
**Gotchas:** XML editing is needed only when the input is of `Object` data type.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_webserviceuse.html

## .NET assemblies (Local and Store)
External assemblies used by .NET activities, .NET form actions, business rules and script activities (as process references). Both legacy .NET Framework and .NET Core assemblies are supported. Several assembly paths ship out of the box under the TotalAgility SDK.
**Where:** Integration > **.Net assemblies** > **New** > **Local** or **Store**
Local (**Add .Net assemblies (Local)**):
| Setting | Meaning / default |
|---|---|
| **Category** | Working category by default |
| **Reference path** | File path of the assembly; for .NET Core shows version (e.g. "Version .Net 6") |
| **Description** | Optional, max 255 characters |
| **Load assembly using full name** | Load from GAC at runtime; the full file path is still needed at design time to get the full name (Default: Clear) |
Store (**Upload .Net assemblies (Store)**): upload a single DLL or a ZIP with the primary assembly plus dependencies.
| Setting | Meaning / default |
|---|---|
| **Category** | Working category by default |
| **Reference path** | Browse to DLL or ZIP |
| **Overwrite existing files** | Replace existing assembly |
| **Description** | Optional, max 255 characters |
Then **Save**, watch progress, **Finish**. List can be filtered by assembly type and category.
**Gotchas:**
- On-premise multi-tenant and Azure: only existing local assemblies are usable; you cannot add new local assemblies, but you can add Store assemblies. Multi-tenant needs access permission to the folder holding .NET Core assemblies.
- Adding a .NET Core assembly errors if .NET 8 or higher is not installed.
- ZIP name must match the primary DLL (MyLibrary.zip must contain MyLibrary.dll) or upload fails.
- ZIP size and file count are limited by **Package Zip Max Size (MB)** and **Package Max Files** on the Streaming tab of the Configuration Utility (values not stated here).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_dotnetassemblies.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dotnetassembliesnew.html

## Preparing a Store .NET assembly (merge, strong name, versioning)
- Referenced assemblies must be merged into the store assembly. For .NET Framework 4.8 use ILRepack, e.g. as a Visual Studio Post Build Event producing `Merged\TADotNetAssemblyM.dll` with `/keyfile`, `/wildcards`, `/targetplatform` pointing at the .NET Framework v4.8 reference assemblies.
- `TotalAgility.SDK.DLL` need not be merged; TotalAgility picks it up at runtime.
- The store assembly must have a strong name and a different assembly version every time it is updated in the store. Create a key with `sn -k <name of the key file>.snk`, then project **Properties** > **Signing** > **Sign the assembly** > **Choose a strong name key file**.
- Auto-increment: **Properties** > **Application** > **Assembly Information** > **Assembly version** `1.0.*` (or in assemblyinfo.cs).
**Gotchas:** This page still says referenced assemblies must be merged, while the Add page allows uploading a ZIP with dependent assemblies; the docs do not reconcile the two (see Gaps).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dotnetassemblyuse.html

## Maintain a .NET assembly
**Where:** Integration > **.Net assemblies**
- List defaults to local assemblies in your working category; switch **Assembly type** to **Store**, filter by **Category**.
- Modify: open the assembly, upload a new DLL or ZIP (overwrites previous version; same ZIP naming and size rules), **Save**.
- Delete: context menu > **Delete**; for ZIP assemblies the ZIP and associated records are removed too.
- **Associations**: lists business processes, case definitions, fragments, business rules and forms using the assembly.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_dotnetmaintain.html

## Custom service groups
Groups of web service references and server variables used inside custom services.
**Where:** Integration > **Custom service groups** > **New**
- **Name**: unique, max 40 characters. Saving auto-creates a category of the same name (if not existing) and associates the group, its web references and its server variables with it; change via **Category** when editing.
- After the first save, add web service references and server variables from inside the group.
- Delete via context menu; not possible while the group is used in a custom service. **Associations** lists the custom services using it.
Web service reference inside a group (**New web service reference**):
| Setting | Meaning / default |
|---|---|
| **Service type** | **SOAP** (Default; URL to the WSDL, e.g. `http://localhost/PlatformManagerWs/PlatformManagerWs.asmx?WSDL`), **SOAP WCF** (.svc), **RESTful** (GET, PUT, POST, DELETE) |
| **Name**, **Category** | Category defaults to the group's; choosing another category hides it from this group's list |
| **Endpoint URL** | Yes/No (Default: No); SOAP and WCF only |
| **User credentials** | Yes/No (Default: No); then endpoint **User name**, **Password** |
| **Custom header** | **Name**, **Value**, **Add** |
Server variable inside a group (**New server variable**):
| Setting | Meaning / default |
|---|---|
| **Name** | Unique, max 50 characters, no spaces; becomes the ID by default |
| **Category** | Group's category by default |
| **ID** | Unique, editable |
| **Type** | Default String. Options: Bool, Byte, Currency, Date, Decimal, Double, Dynamic complex, Float, JSON expression, Long, Nullable date, Nullable string, Short, String, XML, XML expression |
| **Value** | Leave empty to supply a value dynamically at runtime |
| **Secure** | Only for String / Nullable string; stores encrypted, decrypted at runtime in automatic activities |
**Gotchas:** Group web references offer only SOAP, SOAP WCF and RESTful (no RESTful Open API) and only user credentials auth. In Email, C#, VBNET and Decision nodes, plain text matching a variable name gets replaced at design time (typing VOID with variable ID becomes VO[ID]); runtime values are correct. Secure values are hidden after reload; clearing **Secure** clears the value. Do not use a secure server variable as input or output to a manual activity.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_customservicegrps.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_customservicegrp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_custservwebref.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_custservervar.html

## Ch. 17 Integrate with other systems: Web service references, .NET assemblies, Custom service groups
- Web service references: connect to third-party applications. Supported: SOAP, SOAP WCF, RESTful, RESTful Open API; a RESTful service with an OpenAPI definition can be used in a process, rule or custom service. Custom headers can be specified. Existing proxies and proxy file names are reusable; proxies are created dynamically at runtime. If a proxy cannot be created, the reference is still imported with the process map; you must regenerate the client proxy to create the proxy DLL.
- .NET assemblies: external assemblies in a .NET activity or action; both legacy .NET Framework and .NET Core assemblies are supported. Several assembly paths are provided under the TotalAgility SDK; custom assemblies may reference other assemblies. In a multi-tenant environment you need access permission to the folder that has .NET Core assemblies.
- Custom service groups: used within custom services; add web service references and server variables in a group and save it to a category.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
