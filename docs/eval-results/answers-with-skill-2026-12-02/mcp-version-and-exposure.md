# Letting an LLM start 'Customer Lookup' as a tool: 2026.3 today, 2026.4 after the upgrade

## The answer first

- **Today on 2026.3, the supported route is the REST SDK, not MCP.** Your own code or agent runtime calls `CreateJob` (or a synchronous variant) on the 'Customer Lookup' process. It authenticates with a TotalAgility OAuth client or a session ID. The LLM then calls your wrapper as a function or tool.
- **On 2026.3 the documented MCP features do not expose a process to an LLM.** The notes say a 2026.3 tenant has no TotalAgility MCP Server and no consent layer. 2026.3 only lets TotalAgility act as an MCP client: an external MCP server's tools can be called from a chat control or the MCP activity.
- **2026.4 adds the first documented way to expose a process as an MCP tool.** The built-in TotalAgility MCP server lets you add 'Customer Lookup' as a tool, if it is a synchronous process. The LLM picks it by name and description. Users must consent to each tool.
- **One restriction decides whether 2026.4 solves your case.** The 2026.4 page says the TotalAgility MCP server "is not available for third-party applications". The only documented consumers are TotalAgility's own Generative AI chat control and MCP activity. Whether an outside LLM or MCP client (a coding agent, Claude Desktop, another agent platform) can connect to it is **not stated in the TotalAgility 2026.4 documentation**. It has not been tested on a tenant.
- **So:** if the LLM runs inside TotalAgility (chat control, or Generative AI and Knowledge Discovery Agent activities in 2026.4), plan on the built-in MCP server in 2026.4. If the LLM runs outside TotalAgility, keep using the REST SDK before and after the upgrade.

I assume a 2026.3 tenant and that you have not said whether it is Azure cloud, on-premise multi-tenant or on-premise. This matters for the URL shape and for custom code (see Limits).

## What is possible today (2026.3)

### Route A: outside LLM calls the REST SDK (works now, documented)

1. Make sure 'Customer Lookup' can return its answer fast. For a lookup, make it a synchronous process or use a create-job-and-progress call. The vendor's design rule recommends synchronous processing, complete-and-progress, or create-job-and-progress for quick response. Return the results in output variables.
2. Create a TotalAgility OAuth client: **Integration** > **TotalAgility OAuth clients** > **New**. Set **Provider** to **Internal**, choose **Authentication method** **Client secret** and use **Generate**, then keep a copy of the secret. Set **Resource** to a resource whose access control gives only the rights needed to start this process.
3. Your wrapper obtains a token and sends it as the authorization header on each REST SDK call. The 2026.4 pages do not state the token endpoint or the header scheme. A 2026.3.2 tenant's Swagger page says the token comes from `<TotalAgility>/oauth/token` with the client credentials grant (observed on a 2026.3 tenant, not in the 2026.4 documentation). Check this on your tenant before you rely on it.
4. Call the job method. Method names from the API reference:
   - `JobService.CreateJob` takes `sessionId`, `processIdentity`, `jobInitialization`.
   - `CreateJobWithDocuments`, `CreateJobWithDocumentsAndProgress2` and `CreateJobSyncWithDocuments` exist if documents are involved.
   - On the 2026.3.2 tenant, Swagger lists `POST /services/sdk/v1/jobs` and `POST /services/sdk/v1/jobs/sync` (observed on a 2026.3 tenant, not in the 2026.4 documentation). Request bodies were not read. Confirm the exact shape in your tenant's Swagger page.
5. Describe this call to the LLM as one function: name `customer_lookup`, input fields matching the process initialization variables, output fields matching the process output variables. Do not hand the LLM a session ID or secret; keep those in the wrapper.
6. Put your own guards in the wrapper: validate arguments, log each call, and keep the OAuth client's resource rights narrow. On 2026.3 there is no per-tool user consent layer, so these checks are yours to build.

URL shape differs by deployment. Azure instances do not have `/TotalAgility/` in the URL; on-premise ones do.

### Route B: the LLM is inside TotalAgility (2026.3)

- The Generative AI chat control and the Generative AI, AI Knowledge Base and Copilot features can use **Use MCP servers** to call tools on external MCP servers. 2026.3 adds **Allow all tools**, **Override tools**, **Show tool progress** and **Audit conversation**.
- The **MCP activity** (since 2026.2) calls a tool on a configured MCP server from a process.
- None of this makes 'Customer Lookup' itself a tool. For 'Customer Lookup' to be a tool on 2026.3 you would need your own MCP server in front of the REST SDK (Route A as the back end) and then register it in TotalAgility: **Integration** > **MCP servers** > **New**. You choose the authentication type: OAuth (default), API key, API key (external), or None.
- Do not build on `/mcp` yet. A 2026.3.2 tenant's Swagger page lists `GET /mcp` (SSE) and `POST /mcp` (MCP requests), which does not agree with the version notes saying there is no TotalAgility MCP Server on 2026.3. This was seen once, on one tenant, and is not in the 2026.4 documentation. Whether it accepts an external client is **not verified**. Treat it as unsupported on 2026.3.

## What changes in 2026.4

New or changed, per the 2026.4 release notes and help:

1. **TotalAgility MCP server** (built in), under **Integration** > **MCP servers**. It ships with tools to create a new job or case, take an activity, get a work queue and more. You add your own tools: processes, agents and custom services are exposed as tools. Before use you must set its **URL** to the relevant web server (whitelisted unless "Allow all") and add tools.
2. **Exposing 'Customer Lookup'.** In the TotalAgility MCP server dialog (**Edit MCP server**), use the add button > **Add tool**. In the **Add tool** dialog choose **Process**, then set **Tool name**, then **Add**.
   - The process must be a synchronous process (or an agent or custom service).
   - The tool name defaults to the process name without spaces. Spaces are not allowed, so 'Customer Lookup' becomes `CustomerLookup`; you can edit it later.
   - The process must support documents (stated for custom tools).
   - Each tool needs its own unique process, agent or custom service.
   - There is no "Allow all". Processes are added one at a time on purpose, to avoid accidental exposure.
3. **How the LLM chooses.** It picks tools by name and description. The tool description comes from the process variable descriptions, and the initialization and output variable descriptions are passed to the LLM. Write clear descriptions for every input and output variable of 'Customer Lookup' before you add it.
4. **What runs.** A synchronous job is created automatically for a process tool. If the logged-on user lacks permission on the tool's process, an error is returned.
5. **User consent.** At run time the user sees **Tool Permission Required** with **Approve** (this request only), **Approve for Session**, **Approve Always** and **Deny**. A tool being exposed does not mean it is approved. Users revoke "Approve Always" in their Workspace profile. Administrators view and revoke under **System** > **System settings** > **Utilities** > **MCP tool approvals**. The Features Guide words the options as once, session, or always; the help page lists the four buttons. The docs do not give the profile screen's path.
6. **Audit.** Every tool execution is audit-logged. Tool rename and removal are audit-logged too.
7. **MCP in more activities.** MCP is added to the Generative AI activity and the Knowledge Discovery Agent activity, so a process can have an LLM call 'Customer Lookup' as a tool. AI Agent and Custom LLM providers do not receive MCP servers.
8. **Other 2026.4 AI changes that touch your design.** Provider and model override without republishing, a **Search tools** box when overriding tools, and the OpenAI integration renamed "OpenAI Compatible".

Not changed by 2026.4, as far as the notes say:

- The REST SDK route (Route A) keeps working. Use it for any LLM that is outside TotalAgility.
- The TotalAgility MCP server cannot be deleted, and removing a tool that a form or activity still uses causes an error when it is invoked.
- The docs describe the built-in MCP server as a run-time server only. It cannot build or change processes.

## Steps for the upgrade

1. Before upgrade, whichever route you use: write variable descriptions for 'Customer Lookup' (inputs and outputs), confirm it can run as a synchronous process, and note which resource and user rights should apply.
2. After upgrade, if the LLM is inside TotalAgility: open **Integration** > **MCP servers** > TotalAgility MCP server, set **URL**, and add the **Process** tool as above. Then select the server in the chat control's or activity's **Use MCP servers**, with **Override tools** to narrow the list to only `CustomerLookup`.
3. After upgrade, if the LLM is outside TotalAgility: do not assume the MCP server can be reached. Ask Tungsten support or run a read-only test against a non-production tenant first (OAuth client, then a call to `/mcp`). The docs say it is not available to third-party applications; that is the documented position.
4. Test with a consent walk-through: first call shows **Tool Permission Required**; check **MCP tool approvals** shows the approval; check the audit log entry.
5. Cloud tenant on Azure: confirm with your tenant admin that the upgrade is scheduled, because the notes do not say when a hosted tenant moves to 2026.4.

## Limits that apply

- **Version and deployment.** I assume 2026.3 now and 2026.4 after upgrade. I do not know your deployment type or licence tier. Check the cloud and licence limits for your case before you commit.
- **Custom code.** On Azure and on-premise multi-tenant, custom assemblies run in a sandbox and may not call the SDK from inside the assembly. A .NET activity or form action can call the SDK directly. Keep this in mind if your wrapper is built as a TotalAgility .NET step.
- **Documentation conflicts.**
  - The 2026.4 help says the built-in MCP server is "not available for third-party applications"; it documents no externally reachable MCP endpoint.
  - The Swagger page of a 2026.3.2 tenant shows `/mcp` routes, which conflicts with "no TotalAgility MCP Server in 2026.3".
  - The consent wording differs between pages (the Features Guide says once, for the session, or always; the help page lists four buttons).
  - The MCP maintain page says both that a connection can be deleted and "You cannot delete the MCP server connection".
- **Not stated in the TotalAgility 2026.4 documentation:** the token endpoint and header scheme for the REST SDK with an OAuth client, how an external MCP client would authenticate to the built-in server, and which MCP server tools exist beyond "create a new job or case, take an activity, get a work queue and more".
- **Security.** Enabling an MCP server in an activity is consent for it to run at run time. Keep the exposed process narrow: a customer lookup returns personal data, so check which fields the output variables return and who may approve the tool.

## Sources

- Release notes 2026.4, improved agentic infrastructure: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/ReleaseNotes/TotalAgility_releasenotes/c_improvedagenticinfrastructure.html
- Release notes 2026.3, improved agentic infrastructure: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.3-xw9na1myhb/help/ReleaseNotes/TotalAgility_releasenotes/c_improvedagenticinfrastructure.html
- Release notes 2026.2, enhanced agent and workflow (MCP activity): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.2-ru7bs8vbsd/help/ReleaseNotes/TotalAgility_releasenotes/c_enhancedagentandworkflow.html
- Configure TotalAgility MCP server: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpservertotalagility.html
- Maintain MCP server connection: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpmaintain.html
- Configure MCP server connection: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpconfiguration.html
- MCP servers: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_mcp.html
- MCP user consent: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpuserconsent.html
- MCP tool approvals: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_mcptoolapprovals.html
- MCP activity: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Workflow/c_mcp.html
- TotalAgility OAuth clients: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_oauthclient.html and https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_oauthclient.html
- Features Guide (MCP servers and user consent): https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
