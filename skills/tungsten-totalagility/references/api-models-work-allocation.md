# API model classes: work_allocation

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `AutoWorkAllocationOptions` [work_allocation]: EndDate (DateTime); ResourceSkillUsage (short); StartDate (DateTime); UCMAPresenceServiceURL (string); UseDesignTimeResource (bool)
- `AutoWorkAllocationOptions2` [work_allocation]: EndDate (DateTime); ResourceSkillUsage (short); StartDate (DateTime); UseDesignTimeResource (bool)
- `WorkAllocationRule` [work_allocation]: Category (CategoryIdentity); Description (string); Id (string); Identity (WorkAllocationRuleIdentity); LastModifiedDate (DateTime); LastModifiedResource (ResourceIdentity); Name (string); RuleData (WorkAllocationRuleDataCollection)
- `WorkAllocationRuleData` [work_allocation]: ActivityName (string); ActivityPriority (short); ActivityRAG (short); Description (string); FilterDetails (WorkTypeFilterConfiguration); JobPriority (short); JobRAG (short); PriorityType (short); ProcessId (string); ProcessName (string); RulePriority (short); State (string); Type (short); WorkQueueDefinition (WorkQueueDefinitionIdentity); WorkQueueQueryIdentity (QueryIdentity)
- `WorkAllocationRuleIdentity` [work_allocation]: Id (string); Name (string)
- `WorkAllocationRuleIdentityCollection` [work_allocation]: no properties listed
