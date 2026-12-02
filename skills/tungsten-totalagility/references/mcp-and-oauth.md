# MCP and OAuth

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- OAuth servers (outbound OAuth: TotalAgility as the client)
- TotalAgility OAuth clients (inbound OAuth: external apps calling the REST SDK)
- MCP server connections (external MCP servers)
- TotalAgility MCP server (built in)
- MCP user consent
- MCP tool approvals
- Ch. 17 Integrate with other systems: OAuth servers and grant types (outbound)
- Ch. 17 Integrate with other systems: TotalAgility Rest API, SDK JSON payload, TotalAgility OAuth clients (inbound)
- Ch. 17 Integrate with other systems: MCP servers and MCP user consent

## OAuth servers (outbound OAuth: TotalAgility as the client)
An OAuth server entry holds a grant configuration so TotalAgility can get access tokens to call third-party RESTful services. Used by the "OAuth" option of a Web service reference, and referenced elsewhere in this lane by Azure Storage (Entra token), Azure AI Document Intelligence recognition provider, SharePoint Online, Exchange Online, MCP server connections, and (per the auth methods page) POP3/IMAP/MS graph import sources.
**Where:** **Integration** > **OAuth servers** > **New** (dialog **New OAuth server configuration**, tabs General / Additional properties / Headers)

Supported grants:
- **Authorization code** with refresh token (tokens generated at design time; a system task refreshes the access token automatically).
- **Client credentials** (no refresh token).
- **Resource owner password** with refresh token (TotalAgility never stores the username/password; tokens generated at design time).

When each grant fits (grant types page): authorization code is optimized for confidential clients; client credentials is for access to resources or functions not related to a specific resource owner; resource owner password is for a resource owner with a trust relationship with the client (such as a device operating system or a highly privileged application), and for migrating clients that used direct authentication to OAuth.

Not supported: authorization code without refresh token, implicit grant, SOAP web services. Less common features (e.g. JWT assertion with RS512/RS384) can be done with the **Custom** authentication method.

General tab:

| Property | Grants | Notes |
|---|---|---|
| **Name** | all | Globally unique, max 50 characters; cannot be changed later |
| **Category** | all | Defaults to working category |
| **Grant type** | all | **Authorization code**, **Client credentials**, **Resource owner password** |
| **Authentication method** | all | **Secret in post body**, **Secret using basic authentication**, **Shared secret key JWT**, **Private key JWT**, **Custom** |
| **Credentials** | ROPC | **Local** (**Resource owner name**, **Resource owner password**) or **External** (secret names) |
| **Client ID** | all | Alphanumeric |
| **Client secret** | all | **Local** or **External** |
| **Access token URL** | all | |
| **Scope** | all | Space-delimited, case-sensitive |
| **Authorization code URL** | auth code | Also where you paste the full redirect URL when using a custom redirect URI |
| **Redirect URI** / **Use custom redirect URI** | auth code | Preset TotalAgility redirect URI (read-only, code auto-extracted) or a custom one (copy whole address bar URL into **Authorization code URL**) |
| **Use state** | auth code | Default: Selected |
| **Use PKCE** | auth code | Use if the server supports PKCE |
| **Supports refresh token** | auth code (read-only, always selected), ROPC (Default: Selected) | |
| **Refresh token validity duration** | auth code, ROPC | Default: 0 = never expires |
| **Disabled reason** | all | Shown only when the server was disabled after repeated refresh failures; list Status shows Error or OK |

Additional properties tab:

| Property | Default |
|---|---|
| **Access token request**: **Include scope** (all) / **Include redirect URI** (auth code only) | selected |
| **Maximum retry attempts** | 2 |
| **Maximum wait duration** | 1 minute |
| **Custom retry HTTP status codes** | comma list; if empty retries HTTP 408, 429 and all 5XX |
| **Query parameters**, **Post parameters** | Name/Value pairs added to the token request |

Headers tab: add standard (Authorization, Content-Type, Accept, User-Agent) or custom (X-...) headers as Name/Value for token requests; not available with the **Custom** authentication method.

Authorization code flow: configure tabs > **Authorize** (login page opens in a new browser; button disabled until the code is extracted) > **Save** (code exchanged for access + refresh tokens). Client credentials and ROPC: just **Save**.

Authentication methods:
- **Secret in post body**: client ID/secret in the body. Recommended for POP3, IMAP or MS graph import sources.
- **Secret using basic authentication**: encoded in the header.
- **Shared secret key JWT**: HS256 built in. Read-only claims **Issuer** and **Subject** (client ID), **Audience** (token endpoint URL), **JWT ID**; **Expiration time** (Default: 60 minutes); **Additional claims** (name/value).
- **Private key JWT**: RS256 built in. Same claims plus **Certificate** + **Certificate password**; **Key ID** (`kid` header; empty = Base64 hash of the certificate); **Use URL safe Base64 encoding**; optional **Client certificate** + password. Certificates and passwords are not shown when settings are reopened.
- **Custom**: your own token logic in a synchronous business process (pick in **Process** or **Create new process**). With authorization code grant the custom process must refresh/renew tokens itself.

Custom process contract (variable IDs exact):

| Initialization variable | Type | AuthCode | ROPC | ClientCred |
|---|---|---|---|---|
| `CLIENT_ID`, `CLIENT_SECRET`, `SCOPE` | string | yes | yes | yes |
| `ACCESS_TOKEN_URL` | string (without "/token") | yes | yes | yes |
| `AUTHORIZATION_CODE`, `REDIRECT_URI`, `CODE_VERIFIER` | string | yes | no | no |
| `POST_PARAMETERS`, `QUERY_PARAMETERS` | Dynamic Complex variable | yes | yes | yes |
| `REFRESH_TOKEN` | string (if passed, token from refresh token) | yes | yes | no |
| `USER_NAME`, `PASSWORD` | string (never saved; available only during authorization/save) | no | yes | no |

| Output variable | Type | AuthCode | ROPC | ClientCred |
|---|---|---|---|---|
| `ACCESS_TOKEN` | string | yes | yes | yes |
| `ACCESS_TOKEN_EXPIRY_IN_SECONDS` | long | yes | yes | yes |
| `REFRESH_TOKEN` | string | yes | yes | no |

Samples: package `OAuth Sample Processes.zip` (under `\\Program Files\Tungsten\TotalAgility\Sample Processes\OAuth Sample Processes\`; on-premise multi-tenant under the OnPremiseMultitenancyInstall Sample Processes folder) gives processes **OAuth Authorization Grant Sample** (Facebook long-lived page token), **OAuth Client Credential Grant Sample** (OTA client token via certificate), **OAuth ResourceOwnerPassword Grant Sample** (Azure AD token); imported into the System category. `OAuth Sample .Net Code.zip` holds `OAuthCustomMapSamples.sln` (folders AuthGrant, ClientCredentialGrant, ROPC) that builds `OAuthSamples.dll`; needs Visual Studio 2017+ and .NET Framework 4.8; unsupported by Tungsten.

Maintain (**Integration** > **OAuth servers**): select to edit (**Edit OAuth server configuration**; name not editable), context menu **Copy** (creates `CopyOf_<OAuth server name>`), **Delete** (confirm **Yes**; blocked if a Web service reference uses it), **Associations** (business processes, case definitions, fragments, business rules, web service references, forms).

**Gotchas:**
- Editing an already-authorized server requires authorizing again.
- Failed token generation shows an error but the configuration is still saved.
- For auth code and ROPC a system task keeps the refresh token alive; if the system is offline the token expires and you must save the OAuth server again, or web service calls fail.
- Repeated refresh failures disable the server, which stops dependent import sources and web service activities.
- All token requests (success or failure) are audit-logged (date, type, description, resource name).
- Custom token processes: clear "Record history" so the token is not saved with the job.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_oauthserver.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_oauthgranttypes.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_oauthauthenticationmthds.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_oauthservernew.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_oauthgrantconfigauthorizationcode.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_oauthgrantconfigresourceowner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_oauthgrantconfigclientcredential.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_oauthmaintain.html

## TotalAgility OAuth clients (inbound OAuth: external apps calling the REST SDK)
Represents an external application that calls TotalAgility RESTful SDK APIs using OAuth authorization. The app obtains an access token (from TotalAgility, by passing in its client ID and client secret; or from a third-party identity provider) and sends it as the authorization header on each REST SDK call. The token has the same access rights as the TotalAgility system session ID; whose access control applies is set by **Resource** (or, for external providers, a **Custom process**). The app must fetch a new token before expiry.
**Where:** **Integration** > **TotalAgility OAuth clients** > **New** (dialog **New client**): **Name** (unique), **Description**, **Provider** = **Internal** or **External**, **Save**.

Internal provider (TotalAgility is the authorization server, defines the client, issues and validates tokens):

| Setting | Notes |
|---|---|
| **Client ID** | System-generated, read-only alphanumeric |
| **Authentication method** = **Client secret** | **Generate** creates the secret; keep a copy |
| **Authentication method** = **Client assertion** | General tab read-only **Issuer** and **Subject** (both display the client ID), **Audience** (authenticating server address). **Signature** tab > **Signature verification method**: **Shared secret** (**Local** or **External** secret) or **Public key** (**Certificates**: up to 3 public keys, Certificate 1 mandatory; or **JSON web keys**) |
| **Access token validity duration** | Default 60 Minutes, Minimum 5 Minutes |
| **Resource** | Resource whose access control settings apply to REST SDK calls made with the token |
| **Certificate** tab > **Certificate thumbprint 1** (up to 3) | Optional mTLS: tokens issued and REST calls accepted only when the client certificate matches a thumbprint |

External provider (third party issues tokens; TotalAgility validates issuer, client address/audience and signature):

| Setting | Notes |
|---|---|
| **Active** | Accept tokens only from active providers |
| **Issuer** | Provider URL as it appears in the JWT |
| **Audience** | Client address as it appears in the JWT |
| **Access token validity duration** | Default 0 Minutes = valid until the token's own expiry. Uses the `iat` claim, which must be present; Microsoft libraries add 5 minutes clock skew (iat 12:00 + 10 min = valid to 12:15) |
| **Access control** | **Resource** (fixed resource) or **Custom process** (synchronous process returning the resource ID whose access control applies; **Create new process** available) |
| **Signature** tab > **Signature verification method** | **Shared secret** (Local/External) or **Public key** (**Certificates** up to 3, or **JSON web keys**) |

Delete: context menu **Delete** > **OK**; existing tokens for that client are invalidated.

**Gotchas:** The pages do not state the token endpoint URL, the request format for obtaining a token, or the header scheme (only "authorization header"). The external-provider custom process links to the OAuth server "Create a new synchronous map" contract, but its required input/output variables for this use are not stated. Not stated whether OAuth clients cover non-REST (SOAP) SDK calls.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_oauthclient.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_oauthclient.html

## MCP server connections (external MCP servers)
Connect TotalAgility to Model Context Protocol servers so the Generative AI chat control and the MCP activity in processes can call their tools (e.g. save to or import from Google Drive). Multiple connections allowed; keys can live in a key vault.
**Where:** **Integration** > **MCP servers** > **New** (dialog **New MCP server**)

| Setting | Notes |
|---|---|
| **ID** | Not editable after save |
| **Display name** | e.g. MyMCPserver |
| **Category** | Defaults to working category |
| **URL** | MCP server URL; host must be whitelisted unless "Allow all" is enabled |
| **Authentication type** = **OAuth (default)** | Pick an OAuth server (the doc ties this to federated security configured with the OpenID Connect endpoint type) |
| **Authentication type** = **API key** | **API key header name** (optional), **API key** |
| **Authentication type** = **API key (external)** | **API key header name**, **API key secret** |
| **Authentication type** = **None** | No authentication |
| **Allow all tools** | Default selected (all tools usable). Clear to pick tools from an alphabetical list; **Search tools** box (case-insensitive) and filter **All** (default) / **Allowed** |

Maintain: select to edit (**Edit MCP server**; ID not editable; saves are audit-logged), context menu **Delete**, **Associations** (business processes, case definitions, fragments, business rules, forms).

**Gotchas:** Disabling a tool only hides it from configuration; MCP activities already configured with it keep running. With **Allow all tools** cleared, new tools appearing on the server stay disabled until an administrator enables them. Removed or renamed tools are flagged when the integration is opened; reselect tools. The delete section contradicts itself ("You cannot delete the MCP server connection"); likely means the TotalAgility MCP server only.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/c_mcp.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpconfiguration.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpmaintain.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpservertotalagility.html

## TotalAgility MCP server (built in)
Out-of-the-box MCP server listed under **Integration** > **MCP servers** whose tools can be used inside TotalAgility by a chat control or an MCP activity. Ships with tools to create a new job or case, take an activity, get a work queue and more; you add custom tools that expose a synchronous process, an agent or a custom service.
**Where:** **Integration** > **MCP servers** > TotalAgility MCP server (dialog **Edit MCP server**)

Before use you must set the **URL** to the relevant web server (whitelisted unless "Allow all") and add tools. **ID** and **Display name** are read-only; **Category** selectable.

Custom tools: add button > **Add tool** dialog > **Process** (synchronous process, agent or custom service) > **Tool name** (defaults to process name without spaces; no spaces allowed; editable later) > **Add**. Table shows tool name, tool type, process name, description (taken from the process variable descriptions). Edit via **Edit tool**; remove with confirmation. Each tool needs a unique process/agent/custom service.

Runtime behaviour:
- In a chat or MCP activity you select the TotalAgility MCP Server and can narrow its tools further.
- The LLM picks tools by name and description; initialization and output variable descriptions of the process are passed to the LLM.
- A synchronous job is created automatically for a process tool.
- Same user-consent rules as any MCP server; every tool execution is audit-logged; tool rename/remove is audit-logged (old/new name, resource).
- If the logged-on user lacks permission on the tool's process, an error is returned.

**Gotchas:**
- The page states it is not available for third-party applications; the only documented consumers are TotalAgility's own chat control and MCP activity. What this means for external MCP clients is Not stated in the docs.
- No "Allow All": synchronous processes are added one at a time on purpose to avoid accidental exposure.
- The selected process must support documents (stated for custom tools).
- Cannot be deleted; associations can be viewed.
- Removing a tool still used by a form or activity causes an error when it is invoked.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpservertotalagility.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpmaintain.html

## MCP user consent
Permission layer for the Generative AI chat control's MCP tool calls: each user must be explicitly authorized before a tool runs on their behalf.
- Users approve once, for the session, or always.
- Users manage their tool permissions in their profile settings.
- Administrators can monitor and revoke permissions for all users.
- All consent decisions and tool executions are logged for audit.

**Gotchas:** this page gives no menu paths or setting names for the profile or admin screens; Not stated in the docs here.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/Integration/t_mcpuserconsent.html

## MCP tool approvals
Per-user permission for an AI assistant to call a specific tool exposed by an MCP server; admins view and revoke.
**Where:** **System** > **System settings** > **Utilities** > **MCP tool approvals**. Filter by MCP server drop-down and **Search user**; revoke all approvals under a server, all for one tool, or one user for one tool (confirmation shown); **Close**.
Consent flow (runtime):
1. Configure MCP servers in the **Integration** menu and add tools; allow all or select tools.
2. Configure the Generative AI chat control to use the MCP servers.
3. At runtime a chat prompt needing a tool shows **Tool Permission Required** with **Approve** (this request only), **Approve for Session**, **Approve Always** (persistent per user and tool), **Deny**.
- Exposing a tool does not mean users have approved it; only explicitly approved tools run.
- Users revoke Approve Always approvals in their Workspace user profile; admins on this page.
- Example names in the doc: TotalAgility MCP server with tool LoanapplicationprocessMCP.
**Gotchas:** What the TotalAgility MCP server itself exposes is Not stated in the docs on this page.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_mcptoolapprovals.html

## Ch. 17 Integrate with other systems: OAuth servers and grant types (outbound)
Define OAuth grants to call RESTful web services; select them in the **OAuth** option of a Web service reference. Roles explained: resource owner, resource server, client (for example TotalAgility requesting access to a user's Microsoft account), authorization server.
| Grant | Support |
|---|---|
| Authorization code with refresh token | Supported. Generate access and refresh tokens at design time; TotalAgility refreshes the access token through a system task without user intervention. |
| Client credentials (without refresh token) | Supported; client gets a token with its own credentials. |
| Resource owner password | Supported only with a refresh token: TotalAgility does not save the username and password; generate tokens at design time, refresh token regenerates the access token. |
| Authorization Code without refresh token | Not supported (needs manual login). |
| Implicit grant | Not supported. |
| Advanced features (for example assertion-based JWT authentication with RS512, RS384) | Not directly supported; usable through the **Custom** option. |
**Gotchas:** TotalAgility does not support SOAP web services for OAuth. See the system tasks topic in part 2 for the token refresh task.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 17 Integrate with other systems: TotalAgility Rest API, SDK JSON payload, TotalAgility OAuth clients (inbound)
- TotalAgility Rest API: documented with Swagger. **Where:** **Integration** > **TotalAgility Rest API**.
- TotalAgility SDK JSON payload utility: generates the JSON payload for TotalAgility SDK methods so they can be called with JSON via a RESTful service.
- TotalAgility OAuth clients: represent an external application calling TotalAgility REST APIs. TotalAgility is the authorization server. The application passes client ID and client secret to get an access token, then sends it as an authorization header on each TotalAgility RESTful SDK API call. The access token has the same access rights as the TotalAgility system session ID. Token validity is set in TotalAgility; the application must request a new token with client ID and secret before expiry.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 17 Integrate with other systems: MCP servers and MCP user consent
Connect TotalAgility to MCP servers so AI systems can use external data sources without custom connectors; use them in the chat control (and within the process), for example to save a file to or import from Google Drive. TotalAgility also provides an out-of-the-box MCP server (what it exposes is Not stated in the docs here).
MCP user consent: the Generative AI chat control uses MCP tools on a user's behalf; each user must be explicitly authorized before a tool runs. The consent layer gives users control (approve once, for the session, or always), lets users manage tool permissions in their profile settings, lets administrators monitor and revoke permissions across users (see MCP tool approvals in part 2), and logs all consent decisions and tool executions for audit.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
