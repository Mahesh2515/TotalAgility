# API model classes: audit

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `AuditCategorisations` [audit]: AuditCategory (AuditCategoryCollection); AuditLevel (AuditLevelCollection); AuditType (AuditTypeCollection)
- `AuditCategory` [audit]: AuditCategoryDescription (string); AuditCategoryType (short)
- `AuditCategoryCollection` [audit]: no properties listed
- `AuditEntriesFilter` [audit]: AuditTypes (AuditTypeCollection); Category (short); FromDateTime (DateTime); Level (short); ToDate (DateTime)
- `AuditEntry` [audit]: AuditDescription (string); AuditEntryDescription (string); AuditTime (DateTime); AuditType (short); Resource (ResourceIdentity); TargetProcess (ProcessIdentity); TargetResource (ResourceIdentity)
- `AuditEntry2` [audit]: AuditDescription (string); AuditEntryDescription (string); AuditTime (DateTime); AuditType (short); Category (int); CategoryDescription (string); Level (int); LevelDescription (string); Resource (ResourceIdentity); SourceIP (string); TargetProcess (ProcessIdentity); TargetResource (ResourceIdentity)
- `AuditEntry2Collection` [audit]: no properties listed
- `AuditEntryCollection` [audit]: no properties listed
- `AuditLevel` [audit]: AuditEntryLevel (short); AuditLevelDescription (string)
- `AuditLevelCollection` [audit]: no properties listed
- `AuditType` [audit]: AuditDescription (string); AuditEntryType (short)
- `AuditTypeCollection` [audit]: no properties listed
