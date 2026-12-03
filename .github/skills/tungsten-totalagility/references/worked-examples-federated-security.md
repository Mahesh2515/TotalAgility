# Worked examples: Federated security

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- Federated Security tutorial: concepts, supported flows, IdP-initiated URL, load balancing
- Federated Security tutorial: WS-Federation and SAML scenarios
- Federated Security tutorial: just-in-time user provisioning
- Federated Security tutorial: SAML authentication provider for 10,000 cloud users (sample use case and provider setup)
- Federated Security tutorial: enable federated security and recover when logon fails
- Federated Security tutorial: logon flow, federated Logon form and logoff behaviour

## Federated Security tutorial: concepts, supported flows, IdP-initiated URL, load balancing
Claims-based (federated) authentication: a trusted third-party identity provider authenticates the user; TotalAgility only consumes the returned claims.

| Term | Meaning in the docs |
|---|---|
| Claims | Statements about a subject (name, group, employment status and so on). Token formats: SAML 1.1, SAML 2.0, Simple Web Token (SWT), JSON Web Token (JWT). Tokens are signed so the IdP can be verified; claims can carry extra data so the app need not call the IdP |
| Security Token Service (STS) | Authenticates a user and returns a claims token |
| Identity Provider (IdP) | Provides an STS. Examples: on-premise Windows Server AD with AD FS 2.0; cloud Microsoft Entra ID, OneLogin, Ping Federate |
| Federation Provider (FP) | Resource STS that trusts other STSs and can transform claims. Examples: AD FS 2.0, Ping Federate; Microsoft Entra ID, Microsoft Entra ID Access Control |
| Relying Party (RP) | Claims-aware application; TotalAgility is the RP |
Stated advantages: decouples authentication from applications; claims replace roles as finer authorisation artifacts; less user provisioning overhead; trusted (including partner) domains can be granted access; single sign-on across RP applications.
Standards: SAML, WS-Federation and OAuth2 are similar but incompatible. SAML and WS-Federation support single sign-out and metadata exchange. SAML is older and more common with SaaS vendors; WS-Federation is common in Microsoft environments; AD FS supports both.

Supported federation types: **Service Provider (SP)** initiated and **Identity Provider (IdP)** initiated; the federated security configuration applies to both.
- SP-initiated: log on via logon.html or logonform.form, get redirected to the provider, submit credentials, return to the configured landing page (for example GeneralWorkqueue.form).
- IdP-initiated: start at the IdP link, submit credentials, get redirected to TotalAgility. You must specify the redirect target (Advanced Studio or Workspace) in the URL and the `logonprotocol` query string parameter. On a custom form or generated Logonform.form use the ACS consumer URL on the IdP; it must match the URL TotalAgility sends when starting authentication:
  `https://[Server]/TotalAgility/FederatedLogin.aspx?Id=[AuthProviderId]&Protocol=Workspace&Origin=http://[Server]/TotalAgility/Forms/Custom/logon.html`
  The provider ID comes from column `PROVIDER_ID` of table [TotalAgility].[dbo].[AUTH_PROVIDER] in the main database.
**Gotchas:** In a load-balanced environment the servers have different machine keys by default, so TotalAgility cannot consistently read the AD FS token; generate a machine key and propagate it to all servers.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_fedsecurity_overview.html

## Federated Security tutorial: WS-Federation and SAML scenarios
The scenarios use WS-Federation with AD FS and Azure AD but can be configured for SAML. Every flow ends with TotalAgility (relying party) receiving a token via the client and extracting the claims.

| Scenario | Topology | Flow in brief |
|---|---|---|
| 1 | TotalAgility on-premise + local AD FS 2.0 | Client logs into the domain (Kerberos ticket), AD FS issues the claims token, client submits it |
| 2 | On-premise TotalAgility + remote AD FS over the Internet | Works because AD FS can be exposed over HTTPS without VPN, unlike Windows authentication |
| 3 | TotalAgility Azure or on-premise + remote on-premise AD FS 2.0 | Same as 2 |
| 4 | On-premise TotalAgility + local FP (such as AD FS) federating to a partner's AD FS | Partner STS authenticates; local FP issues the FP token for TotalAgility |
| 5 | Titled on-premise + AD over the Internet; described as TotalAgility Azure with Azure AD | AD FS issues the token |
| 6 | TotalAgility Azure + Azure AD synchronised with on-premise AD | Azure AD STS issues the token |
| 7 | TotalAgility Azure + Azure AD | Client authenticates to Azure AD; Azure AD issues the token |
| 8 | TotalAgility Azure + Azure ACS + on-premise AD | AD FS issues an IdP token, Azure ACS validates it and issues an FP token |
| 9 | TotalAgility Azure + Azure ACS + other IdPs (such as Google Account) | User chooses IdP; ACS converts IdP token to FP token |
| SAML | TotalAgility Azure + SAML cloud IdP OneLogin | IdP returns a SAML token, passed to TotalAgility in an HTTP form post from the browser or device; TotalAgility validates it |
**Gotchas:** Scenario titles are inconsistent (the list names scenario 3 "TotalAgility with on-premise AD" while the page says "TotalAgility Azure with on-premise AD"; scenario 5 duplicates scenario 2's title but describes Azure AD). The diagrams themselves are images.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_fedsecuritywithwsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario1fswsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario2fswsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario3fswsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario4fswsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario5fswsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario6fswsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario7swsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario8swsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_scenario9swsfed.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_fedsecuritywithsaml.html

## Federated Security tutorial: just-in-time user provisioning
Ways users get into TotalAgility: LDAP synchronisation from Active Directory, or a TotalAgility SDK API for user creation. With federation, once the token signature validates, TotalAgility looks the user up by the unique identifier in the token (usually an email address) and creates a session if the user exists.
If the user does not exist, the IdP is treated as the source of truth: TotalAgility can create the user from the claims (first name, last name, email, role and more) and sign them in at the same time (just-in-time provisioning), which eases onboarding of many users.
**Gotchas:** The pages describe the behaviour but not where JIT provisioning is switched on or which claim names map to which user fields: Not stated in the docs (in this lane).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_justintimesuserprov.html

## Federated Security tutorial: SAML authentication provider for 10,000 cloud users (sample use case and provider setup)
Goal: authenticate every TotalAgility user against a cloud SAML authentication provider (10,000 users in several groups), create users on first logon from claims, and map provider groups to TotalAgility groups.
Use case requirements: on first logon each user gets the Default Category, the Default Working Category and the Users group; username from claim `User.Username`, name from `User.FirstName`, email from `User.email`; users are uniquely identified by username; a multi-valued claim Groups carries the provider groups, mapped as Domain Admins to Administrators, Contributors to Designers, Sales Team to Sales, Marketing Team to Marketing.
**Where:** Advanced Studio **System** > **Additional settings** > **Logon and authentication** > **Federated security** > **Federated security** dialog > **Add** icon > configure tabs > **Save**. Then enable federated security (next topic).

General tab:

| Setting | Tutorial value / meaning |
|---|---|
| **Name** | Any text |
| **Endpoint type** | **SAML** (pick what the provider supports) |
| **Endpoint URL** | Provider endpoint URL |
| **Binding type** | **HTTP Redirect** (depends on what the provider supports) |
| **Authentication context** | How the IdP authenticates the user |
| **Relying party** | Blank |
| **Issuer** | Provider's issuer URL (defined by the provider) |
| **Sign out URL** | Blank |
| **Logout** | TotalAgility (see logoff topic) |
| **Active** | Selected |
| **Relay state only** | Clear; only available for the SAML endpoint type |

Response validation tab: TotalAgility validates the signed response, so add the certificate thumbprint obtained from the provider. Up to three certificate thumbprints (**Certificate1** and so on), which helps with rolling certificates. The tutorial pastes the whole content of a sample `Cert.txt` (from the "Getting Started" section of the documentation portal) into **Certificate1**; it must match the provider's certificate.

User claims mappings tab:

| Setting | Meaning | Tutorial |
|---|---|---|
| **Match to** | Match existing TotalAgility users by user name or email address after provider logon | **User name** |
| **User name** | From a security token claim or entered on first logon | **From security token**, `User.Username`. If **Match to** is user name it must come from a claim (cannot be entered) and must be unique per user in the provider |
| **Name** | Claim or manual on first logon | **From security token**, `User.FirstName` |
| **Email address** | Claim or manual on first logon; must be a claim if matching on email | **From security token**, `User.email` |

User claims rules tab: category, working category and working group for users created on first logon (tutorial: default category, default working category, Users group). **Use custom user rules** adds rules under **Custom user rules** (**Add custom user rule** dialog) that set category, working category and working groups from claim values, including multi-value claims (same claim type tested for different values). Tutorial rules, each "if claim type `http://schemas.xmlsoap.org/claims/Groups` has value X, add the user to working group Y if not already there": Domain Admins to Administrators, Contributors to Designers, Marketing Team to Marketing, Sales Team to Sales (dialog fields shown only as images).
Signature settings tab: certificate to sign TotalAgility's authentication request, if the provider requires it. Skipped in the tutorial.
Response decryption tab: upload up to three certificates to decrypt SAML assertions; at least one must have the correct decryption details. Skipped in the tutorial.
**Gotchas:** The skip reasons on the Signature settings and Response decryption tabs are worded the opposite way to the action ("as we do need a certificate"); the intent appears to be that they are not needed here. The procedure lists five tabs but the page also documents a sixth, **Response decryption**.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/c_sampleusecase.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/t_setupauthprov.html

## Federated Security tutorial: enable federated security and recover when logon fails
Enable: in the **Federated security** dialog select **Use federated security** > **Close**, then restart TotalAgility services and the IIS website to activate it.
Recovery mode (workaround if logon through the provider fails, to fix the provider or federated settings):
1. Get the current recovery mode session ID from Advanced Studio **System** > **System settings** > **Logon and authentication** > **User sessions** (see "Change the recovery mode session ID" in the main Help).
2. Browse to `http://<TotalAgilityServer>/TotalAgility/designer/#/logon/recovery`, enter it in **Recovery mode session ID** > **Validate**.
3. Log in with a username and password.
**Gotchas:** The two pages give different menu roots (**Additional settings** vs **System settings**) for the logon and authentication settings.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/t_enable_fs.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/t_recoverymodesessionid.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/t_setupauthprov.html

## Federated Security tutorial: logon flow, federated Logon form and logoff behaviour
Once enabled, all logons to Advanced Studio and Workspace use federated authentication, and each user is added on first logon from the provider settings and their claims.
Automatic-claims logon flow: user opens the standard TotalAgility URL; browser is redirected to the provider's logon page (if several providers are configured the user picks one); user enters credentials and the provider validates them; the provider returns the claims to TotalAgility via a callback URL; TotalAgility applies the claim mappings and rules, adds the user if new, logs them on; the Advanced Studio or Workspace home page appears. Credential entry is skipped when the provider supports single sign-on and already has a session (usually a browser session cookie).
Manual claims: if any mapping is set to be entered by the user, the callback shows a page to enter that data, only on the first logon.
Federated Logon form: **User interface** > **Forms** > **Generate** > **Logon form** > **Generate logon form** dialog > **Type** **Federated security** > **Generate and release**. You can modify the generated form to redirect to any other form after authentication.
Logoff depends on the provider's **Logout** setting (General tab):

| Value | Effect |
|---|---|
| TotalAgility | Logs out of TotalAgility only |
| TotalAgility and Provider | Logs out of TotalAgility and the authentication provider |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/t_logon.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TutorialFederatedSecurity/TotalAgility_Tutorial_FederatedSecurity/t_logoff.html
