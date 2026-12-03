# API model classes: document_container

Tungsten TotalAgility 2026.4. Generated from the official API documentation. One line per class: `Class` [namespace under Agility.Sdk.Model]: Property (type), ...

- `DocumentContainerIdentity` [document_container]: Id (string); Name (string); Scope (short)
- `DocumentProcessBasicRule` [document_container]: NoOfDocumentsRequired (int); State (short)
- `DocumentProcessBusinessRule` [document_container]: BusinessProcess (BusinessRuleIdentity)
- `DocumentProcessRule` [document_container]: DateRequiredMilestone (MilestoneIdentity); DateRequiredVariable (VariableIdentity); Description (string); DocumentDueProcess (ProcessIdentity); DocumentDueProcessInterval (Duration); DocumentType (DocumentTypeIdentity); DocumentUploadProcess (ProcessIdentity); Name (string); RestrictedDocument (bool); RuleData (DocumentProcessRuleData)
- `DocumentProcessRuleCollection` [document_container]: no properties listed
- `DocumentProcessRuleData` [document_container]: DocumentProcessBasicRule (DocumentProcessBasicRule); DocumentProcessBusinessRule (DocumentProcessBusinessRule)
