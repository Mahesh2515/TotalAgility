# API model classes: authentication

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `AuthenticationProvider` [authentication]: Certificate (string); EndpointType (short); EndpointUrl (string); Identity (AuthenticationProviderIdentity); IsActive (bool); Issuer (string); LastModifiedDate (DateTime); LastModifiedResource (ResourceIdentity); Settings (AuthenticationProviderSettings); SignOutUrl (string)
- `AuthenticationProviderCollection` [authentication]: no properties listed
- `AuthenticationProviderIdentity` [authentication]: Id (string); Name (string)
- `AuthenticationProviderIdentityCollection` [authentication]: no properties listed
- `AuthenticationProviderSettings` [authentication]: AlternativeResponseCertificates (StringCollection); AuthenticationContextType (short); BindingType (short); LogOffProvider (bool); OpenIdConnectSettings (OpenIdConnectSettings); RefreshGroupMembershipOnLogon (bool); RelyingParty (string); ResponseDecryption (ResponseDecryption); SamlRequestSignatureSettings (SignatureSettings); UserClaimMappings (UserClaimMappings); UserClaimRules (UserClaimRules); UseRelayStateOnly (bool)
- `AuthenticationProvidersForSignIn` [authentication]: AuthenticationProviderIdentityCollection (AuthenticationProviderIdentityCollection); DefaultSignInUrl (string)
- `ClaimTypeMapping` [authentication]: ClaimType (string); InputManually (bool)
- `LogOnSettings` [authentication]: EmailAddress (string); Name (string); Protocol (short); Unconditional (bool); UserName (string)
- `SignatureSettings` [authentication]: Certificate (byte[]); CertificateAsset (Assets.AssetIdentity); CertificateChanged (bool); CertificatePassword (string); PasswordChanged (bool); SigningAlgorithm (short)
- `UserClaim` [authentication]: ClaimType (string); ClaimValue (string)
- `UserClaimCollection` [authentication]: no properties listed
- `UserClaimMappings` [authentication]: EmailAddressMapping (ClaimTypeMapping); MatchExistingUserTo (short); NameMapping (ClaimTypeMapping); UserNameMapping (ClaimTypeMapping)
- `UserClaimRule` [authentication]: Category (CategoryIdentity); ClaimType (string); ClaimValue (string); Groups (ResourceIdentityCollection); RuleName (string); WorkerGroup (ResourceIdentity); WorkingCategory (CategoryIdentity)
- `UserClaimRuleCollection` [authentication]: no properties listed
- `UserClaimRules` [authentication]: DefaultCategory (CategoryIdentity); DefaultWorkerGroup (ResourceIdentity); DefaultWorkingCategory (CategoryIdentity); OnResourceAddedProcess (ProcessIdentity); Rules (UserClaimRuleCollection)
