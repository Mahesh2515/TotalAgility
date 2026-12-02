# API model classes: users

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `LogonState` [users]: FormName (string); LogonStateType (short)
- `Session` [users]: DisplayName (string); IsValid (bool); LogonState (LogonState); ResourceId (string); SessionId (string); UsingExistingSession (bool)
- `Session2` [users]: DisplayName (string); IsValid (bool); LogonState (LogonState); ReserveLicenseUsed (bool); ResourceId (string); SessionId (string); SessionIdStoredAsCookie (bool); UsingExistingSession (bool)
- `UserEmailIdentity` [users]: EmailAddress (string); LogOnProtocol (short)
- `UserIdentity` [users]: LogOnProtocol (short); UnconditionalLogOn (bool); UserId (string)
- `UserIdentity2` [users]: LogOnProtocol (short); UserId (string)
- `UserIdentityWithPassword` [users]: LogOnProtocol (short); Password (string); UnconditionalLogOn (bool); UserId (string)
- `UserSession` [users]: DisplayName (string); IsValid (bool); LogonState (LogonState); ReserveLicenseUsed (bool); ResourceId (string); SessionId (string); SessionIdStoredAsCookie (bool); UsingExistingSession (bool)
