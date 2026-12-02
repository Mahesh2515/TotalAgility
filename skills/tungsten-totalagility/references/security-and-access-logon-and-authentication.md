# Security and access: Logon and authentication

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Password and logon settings
- Multifactor authentication
- Resource extensions
- Whitelist
- Secure secret storage and external storage
- Security key
- System security prompt
- Sample custom storage processes (Azure Key Vault, AWS Secrets Manager)
- Access settings and access control list
- Logon and authentication: federated security
- Ch. 11 System: Logon and authentication card (Password and logon, MFA, Resource extensions)
- Ch. 11 System: Secure secret storage, Security key, Tungsten AI
- Ch. 11 System: Access settings, Access control list

## Password and logon settings
**Where:** **System** > **System settings** > **Logon and authentication** (Passwords and logon, Multifactor authentication, Resource extensions, User sessions).
| Setting | Default / notes |
|---|---|
| **Password format** | Regular expression or inline value. Docs give example regular expressions, e.g. 8+ characters with at least one upper, one lower and one digit |
| **Password hashing algorithm** | SHA-1 (default on upgrades) or Scrypt (default on clean install). Changing it invalidates all passwords: set **Default password** and **Update password** (**All users**: forced change at next login; **Current users only**: others must be changed manually) |
| **Disable logon without password** | On-premise only (not multi-tenant or Azure); relates to Logon SDK methods acquiring a session ID |
| **Reset password notification process** | SYSTEM Reset Password |
| **Security breach** | Forces all users to change password at next login |
| **Allow multiple user logons** | Each extra session consumes a license; off = one session per user per logon protocol |
| **Store workspace session ID as cookie** | Selected; shares session across Workspace tabs; do not use `SESSION_ID` global variable when on |
| **Logon state forms** | Form per logon state (e.g. "AwaitingChangePassword" uses "ChangePassword.form") |
| **Maximum number of logon attempts** | 5 (0-999; 0 = never lock) |
| **Account lockout duration** | 30 Minutes (0-99,999; 0 = until admin unlocks) |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syscardlogon.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syspasswordlogon.html

## Multifactor authentication
Email passcode plus cookie; separately for internal and external resources.
| Setting | Default |
|---|---|
| **Enable** | Default not stated (per internal/external) |
| **Passcode active interval** | 30 Minutes |
| **Cookie expiry interval** | 30 Days, 0 Hours, 0 Minutes |
| **Expiry mode** | **Absolute** (expiry calculated from the initial passcode activation; later logins do not extend it; the page adds "Default: 30 Days" here) or **Sliding** (each later successful login adds the cookie expiry duration). Which mode is selected by default is Not stated in the docs |
| **Group** | Everyone (internal only) |
| **Notification process** | SYSTEM Passcode Notification process (email with random passcode) |
Internal users outside the configured group log on normally. Without a valid cookie the **Verify Passcode** page appears.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysmfa.html

## Resource extensions
System-level extra fields on every worker and group.
**Where:** **System** > **System settings** > **Logon and authentication** > **Resource extensions** > add: **Name** (default Extension1; spaces allowed), **Data type** (default Boolean; String, Numeric, Boolean, Date only), **Value** > **Add** > **Save**. **Remove all defined extensions** deletes all fields and stored values (useful before importing different extensions). Unlimited count.
Related: exported with processes via **Resource extensions** option; on package import, imported extensions are added to existing ones.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysresext.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysresextension.html

## Whitelist
Restricts which web service / integration URLs and database connection strings TotalAgility may use.
**Where:** **System** > **System settings** > **System** > **Whitelist**.
- **Allow all** is on by default (anything is allowed). Clear it to enforce the list.
- **Public host URL** (e.g. http://hostname/TotalAgility) is used by "Forgot user password" to validate the URL emailed to the user.
- Add entries under **Web service and Integration URLs** and **Connection strings**, then **Save**.
**Gotchas:** Non-whitelisted URL: warning and no web service proxy assembly generated (also in RESTful service activity). Non-whitelisted connection string: connection denied; Data access activity and DB query action cannot be configured. Integrations (SharePoint, Dynamics CRM, Exchange, etc.) also refuse non-whitelisted server URLs.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syswhitelist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syswhiltelist.html

## Secure secret storage and external storage
Keep encryption keys, integration credentials and connection strings in an external vault (Azure Key Vault, AWS Secrets Manager) and fetch them through your own synchronous retrieval processes. Available on-premise, on-premise multi-tenant and Azure.
**Where:** **System** > **System settings** > **System** > **Secure secret storage**.

| Retrieval process | Required signature |
|---|---|
| Retrieval process (single value) | 1 initialization variable (connection secret), 1 output variable (connection). E.g. DB connection string |
| Retrieval process (two values) | 2 initialization variables (username secret, password secret), 2 output variables (username, password). E.g. integration credentials |

**Create new process** builds a process with the correct variables (appears in Business process list). Secrets are entered when configuring the action or integration node and resolved in real time at execution.
Credential storage can be used for: Import settings, Insight, Deployment Server, Dynamics CRM, Exchange, SharePoint, Web Service references, RPA, Linked Server, CMIS, database connection strings for processes and forms, OAuth servers.
**Gotchas:** Missing variables produce messages such as "Configure the Retrieval process to retrieve a single value for the secure secret manager in System settings." Sample processes: `\\TotalAgilityInstall\Sample Processes\External Storage Sample Package`.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syssecuresecretstorage.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_syssecuresecretsettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysexternalstorage.html

## Security key
Default key that encrypts sensitive data between client and server (e.g. secure server variables).
**Where:** **System** > **System settings** > **System** > **Security key**.
**Key storage**: **Internal** (shows default key; **Generate and Save** creates a new one) or **External** with synchronous processes: **Save key process** (one string initialization variable for the key) and **Retrieve key process** (one string output variable). **Create new process** available.
**Gotchas:** The security key must be the same on both servers when importing data from another server. Generating re-encrypts existing encrypted data (decrypt then re-encrypt). The retrieve-key process cannot use a secure server variable.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syssecuritykey.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysgensecuritykey.html

## System security prompt
Plain-text system-level instruction applied to all AI interactions; users cannot override it.
**Where:** **System** > **System settings** > **System** > **System security prompt** (blank by default; plain text only; needs system administrator permissions).
**Gotchas:** Not applied when using Capture for extraction. The example on the concept page says the final request sent is the system prompt when it conflicts with a user prompt.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syssecurityprompt.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_configurethesystemsecurityprompt.html

## Sample custom storage processes (Azure Key Vault, AWS Secrets Manager)
Reference processes for building your own vault connectors. All must be synchronous; connection inputs are read from configuration file settings.

| Sample process | Required variables | Activities |
|---|---|---|
| Retrieve Security Key (Azure) | output String `Security_Key`, ID `SECURITY_KEY` | Get Azure Credentials From Config (C# activity), Get Security Key using Azure SDK |
| Save Security Key (Azure) | initialization String `Security_Key`, ID `SECURITY_KEY` | Get Azure Credentials From Config, Save Security Key using Azure SDK (or REST PUT to Key Vault instead of a DLL) |
| Retrieve Single Value (AWS) | initialization String ID `SECRET1`, output ID `VALUE1` | Get AWS Credentials, Get Value 1 using AWS SDK, Extract Value 1 from Data Model |
| Retrieve Two Values (AWS) | initialization IDs `SECRET1`, `SECRET2`; outputs `VALUE1`, `VALUE2` | Get AWS Credentials, Get Value1/Value2 using AWS SDK, two extraction activities |

**Gotchas:** AWS Secrets Manager returns JSON by default; the sample extracts with a data model (e.g. SingleValue) whose field name must equal the JSON key name (e.g. Value1). A custom .NET DLL via a .NET node can replace the C# activity or the data-model extraction; add the DLL to TotalAgility .NET references.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sample_customstorageprocesses.html

## Access settings and access control list
Permission model for Advanced Studio and its areas.
**Where:** **System** > **Access settings** > **Access control list** > area > add > **Name** (group/individual, filterable by category) > **Type** > **Add** > **Save**. Only areas where the logged-in user has full control are listed.

| Area | Types | Default holders |
|---|---|---|
| Advanced Studio | Has access, Full control | installation user; Designers group (Studio) |
| Settings, Job clear down | Full control, Read/Write, Read | Administrators full control |
| Process, Business rule, Work type, Resource, Persona, Lock status search | Full control, Read/Write, Read | Designers full control |
| Custom forms | Full control, Has access; **Custom forms** tab: **Apply ACL** per form | all users full control by default; ACL applied by default to ManageResource.form, Processes.form, SecurityRoles.form, ViewWorkAllocationRules.form |
| Capture design (Transformation Designer; also classification/extraction groups and folder types in Advanced Studio) | Full control, Read/Write, Read | Designers |
| Devices (MFP) | Has access, Full control | installation user; Device Users full control |
| TotalAgility Studio | Has access, Full control | Designers; or TotalAgility App Users group |

Type meanings: Full control = create/modify and set others' permissions; Read/Write = create/modify, not permissions; Read = read-only.
**Gotchas:** A deny in any group denies the user; with multiple groups the lowest permission wins; explicit user permissions override group permissions (contradicts slightly: see Gaps). Explicit Devices permission does not give access to non-global MFP shortcuts; use the Device Users group. TotalAgility Studio designer login or direct URL requires TotalAgility Studio access.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysaccesssettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysaccesscontrolist.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysacltotalagilityareas.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysacldesigner.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_assignaccesstocustomforms.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysacltd.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysacldevices.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysaclquickapps.html

## Logon and authentication: federated security
Claims-based (federated) sign-in to TotalAgility through external identity providers (the page walks through the Advanced Studio logon; Workspace logon is not described on these pages). Without it, TotalAgility supports manual logon (username/password stored in TotalAgility; Azure and on-premise; no single sign-on, password lifecycle handled by TotalAgility) and Windows authentication (Kerberos ticket from AD).
**Where:** **System** > **Additional settings** > **Logon and authentication** > **Federated security**.
Top level: **Use federated security** (off; can be enabled only with an active provider); **Overwrite existing session** (Clear).
Add authentication provider tabs:

| Tab | Settings |
|---|---|
| General | **Name**; **Endpoint type**: WS-Federation (default: **Endpoint URL**, **Relying party**), SAML (**Endpoint URL**, **Binding type** HTTP-Redirect default or HTTP-Post, **Authentication context** default Any, **Relying party**), OpenID Connect (**OAuth server** with authorization code grant + PKCE + OpenID, **JSON web key set URL**); **Issuer identity**; **Sign out URL**; **Logout option** TotalAgility (default) or TotalAgility and Provider; **Active** (Clear); **Relay state only** (SAML only, recommended when provider requires exact ACS URL) |
| Response validation | **Certificate1**, **Certificate2**, **Certificate3** provider public keys; at least one; valid if any one verifies |
| User claims mappings | **Match to** User name (default) or Email; other fields Enter on login or From security token. The page contradicts itself on scope: the step says the mapping determines how an existing user is found at logon (and the launch section says an existing user is matched through the claims mappings), while a line on the tab says the mappings apply if the user does not exist in TotalAgility |
| User claims rules | **Category**, **Working category**, optional **Working group**; **Use custom user rules** (Name, Claim type, Claim value, category/working category/working group, of which at least one must be set, Groups; custom rules override defaults); when claims or claim rules change, TotalAgility updates the working group and group membership of the resource automatically; **Refresh group membership on logon** (selected; clear for providers that existed before upgrade); **Process** with `ResourceId` string initialization parameter, started when a resource is auto-created (**Create new process** available) |
| Signature settings (SAML only) | certificate with private key, **Password**, **Algorithm** (e.g. RSA-SHA1, must match IdP) |
| Response decryption (SAML only) | up to three assertion certificates with Password; one must decrypt |

Relying party: not needed if the provider's identifier is https://servername/TotalAgility/ (on-premise / multi-tenant) or https://servername// (Azure); ADFS uses relying party identifier, Azure AD uses APP ID URI (required on Azure if no relying party is set). If the provider uses a different identifier, it must match the relying party URL entered in TotalAgility.
Runtime: user is redirected to the provider (or chooses among several); existing users are matched by claim mapping, new ones created by claim rules. Group membership changes write an audit log entry.
Recovery mode for a broken configuration: `http://<server name>/TotalAgility/Designer/#/logon/recovery`, enter **Recovery mode session ID** (stored in **System Settings** > **User sessions**) > **Validate** > username/password; needs Advanced Studio access plus Read write or Full control on Settings.
**Gotchas:** OpenID Connect OAuth server is also the one to use for MCP Servers in the Generative AI chat control; the TotalAgility MCP server does not support OpenID Connect authentication. On an Azure tenant connected to an Integration server, the Integration server uses the same federated settings; restart its TotalAgility Application pool after changes.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_syslogonauthentication.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysfederatedsec.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/c_sysfedsecsupport.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/AdvancedStudio/All_Shared/SystemSettings/t_sysfederatedsecurity.html

## Ch. 11 System: Logon and authentication card (Password and logon, MFA, Resource extensions)
**Password**
| Setting | Facts |
|---|---|
| Password format | Regular expression or inline value all passwords must follow. Examples given (plain text): ^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[a-zA-Z\d]{8,}$ (8+ chars with upper, lower, digit); a second example for 8-10 chars plus a special character. |
| Password hashing algorithm | SHA-1 (default for upgrades) or Scrypt (default for clean installation). Changing it invalidates all existing passwords on save; you must give a default password and choose whether to force update for all users or only the current user. |
| Disable logon without password | On-premise: a message appears when an unauthorized user calls any Logon SDK method to get a session ID. |
| Reset password notification process | Process used for forgotten-password resets (default: SYSTEM Reset Password). |
| Security breach | Force all users to change password at next login. |
**Logon**
| Setting | Facts |
|---|---|
| Allow multiple user logons | Multiple active sessions across browsers/devices; each unique session consumes an additional license. Disabled: one active session per user per logon protocol; another login logs out the existing session or shows an error, depending on configuration. |
| Store workspace session ID as cookie | Session ID kept in a session cookie, shared across Workspace tabs. Selected by default; when selected you should not use the `SESSION_ID` global variable. |
| Logon state forms | Form per logon state, for example "AwaitingChangePassword" uses "ChangePassword.form". |
| Account lockout policy | Locks the account after too many failed logins within a time; lockout duration or manual lock/unlock by an administrator. |
| Maximum number of logon attempts | 0 to 999; 0 = never lock. (Default: 5) |
| Account lockout duration | 0 to 99,999 minutes; 0 = locked until an administrator unlocks. (Default: 30 Minutes) |
**Multifactor authentication**: enable independently for internal and external resources. Features: Passcode (first logon sends an emailed passcode with limited validity; a cookie is then set; without a valid cookie the passcode step repeats) and Password format (optional regex). The guide lists knowledge, possession and inherence factors as the MFA concept.
**Resource extensions**: system-level metadata for workers and groups (see Ch. 6).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Secure secret storage, Security key, Tungsten AI
- Secure secret storage: keep encryption keys, integration credentials and connection strings in an external repository such as Azure Key Vault or AWS Secrets Manager for use in integrations.
- Security key: default key encrypting sensitive data between client and server; can be regenerated; can be held in Azure Key Vault or AWS Secrets Manager. The security key should be the same when importing data from another server.
- Tungsten AI: out-of-the-box AI provider for Copilot in Extraction, OCR and generative AI applications; you can specify a fallback AI provider for a region when the Tungsten AI token allocation is used up.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Ch. 11 System: Access settings, Access control list
Permission areas: Advanced Studio, Settings, Process, Business rule, Work type, Resource, Custom forms, Persona, Lock status search, Job clear down, Capture design, Devices, TotalAgility Studio.
Defaults: Administrators full control of Settings and Job clear down; Device Users full control of Devices; Designers full control of Studio, Process, Business rule, Work type, Resource, Persona, Capture design, Lock status search, TotalAgility Studio.
**Gotchas:**
- A deny in any group the user belongs to denies access, even if another group grants it. Across several groups the lowest permission is used (full from one, read-only from another = read only).
- Direct user privileges override group privileges (individual "Full control" beats Everyone "Read").
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
