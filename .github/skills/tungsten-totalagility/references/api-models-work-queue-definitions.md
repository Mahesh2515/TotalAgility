# API model classes: work_queue_definitions

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `FieldFilter` [work_queue_definitions]: Filter (FieldFilterInfoCollection); FilterOperator (short)
- `FieldFilterInfo` [work_queue_definitions]: FieldValue (string); Id (string); IsFieldUsed (bool); Name (string); OperatorValue (short)
- `FieldFilterInfoCollection` [work_queue_definitions]: no properties listed
- `WorkQueueDefinition` [work_queue_definitions]: CategoryIdentity (CategoryIdentity); Fields (WorkQueueDefinitionFieldCollection); Id (string); Identity (WorkQueueDefinitionIdentity); LastModifiedOn (DateTime); Metadata (string); Name (string); ResourceAccessTokens (ResourceAccessCollection); ResourcePermissionType (short)
- `WorkQueueDefinitionField` [work_queue_definitions]: DefaultValue (object); DisplayName (string); FieldType (short); FieldValue (object); Name (string); Position (short); Scope (short)
- `WorkQueueDefinitionFieldCollection` [work_queue_definitions]: no properties listed
- `WorkQueueDefinitionFieldSummary` [work_queue_definitions]: FieldType (short); Identity (WorkQueueDefinitionFieldIdentity)
- `WorkQueueDefinitionFieldSummaryCollection` [work_queue_definitions]: no properties listed
- `WorkQueueDefinitionIdentity` [work_queue_definitions]: Id (string); Name (string)
