# API index: UserService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (21 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_user_service.html

| Returns | Method | Parameters |
|---|---|---|
| `void` | `ChangeForgottenPassword` | string sessionId, string newPassword |
| `LogonState` | `ChangePassword` | string sessionId, string oldPassword, string newPassword |
| `string` | `FederatedLogOff` | string sessionId |
| `void` | `ForgotPassword` | string emailAddress |
| `AuthenticationProvidersForSignIn` | `GetFederatedAuthenticationProvidersForSignIn` | string callbackUrl, short callbackProtocol, string origin |
| `AuthenticationProvidersForSignIn2` | `GetFederatedAuthenticationProvidersForSignIn2` | string callbackUrl, short callbackProtocol, string origin |
| `string` | `GetFederatedAuthenticationSignInUrl` | string callbackUrl, AuthenticationProviderIdentity authenticationProviderIdentity, short callbackProtocol, string origin |
| `string` | `GetHomePageUrl` | string sessionId |
| `LoggedOnUserCollection` | `GetLoggedOnUsers` | string sessionId |
| `LoggedOnUser2Collection` | `GetLoggedOnUsers2` | string sessionId |
| `Session` | `GetSession` | UserIdentity2 userIdentity |
| `Session` | `GetSessionWithPassword` | UserIdentityWithPassword userIdentity |
| `Session` | `GetSingleSignOnSession` | string systemSessionId, UserIdentity2 userIdentity |
| `void` | `LogOff` | string sessionId |
| `void` | `LogOffUsers` | string sessionId, StringCollection sessionIds |
| `void` | `LogOffUsers2` | string sessionId, StringCollection resourceIds |
| `Session2` | `LogOn2` | UserIdentity userIdentity |
| `Session2` | `LogOnWithEmailAddress2` | UserEmailIdentity userEmailIdentity |
| `Session2` | `LogOnWithPassword2` | UserIdentityWithPassword userIdentityWithPassword |
| `LogonState` | `SupplyPasscode` | string sessionId, string passcode |
| `Session` | `ValidateSession` | string sessionId |
