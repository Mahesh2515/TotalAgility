# API index: DynamicResourceService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (6 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_dynamic_resource_service.html

| Returns | Method | Parameters |
|---|---|---|
| `string` | `AddResource` | string sessionId, ResourceIdentity resourceIdentity, string existingDynamicResourceXml |
| `string` | `AddResources` | string sessionId, ResourceIdentityCollection resourceIdentityCollection, string existingDynamicResourceXml |
| `string` | `AddResourcesUsingJobRole` | string sessionId, RoleIdentity roleIdentity, JobIdentity jobIdentity, string existingDynamicXml |
| `DynamicResourceInfo` | `DeleteResource` | string sessionId, ResourceIdentity resourceIdentity, string existingDynamicResourceXml |
| `DynamicResourceInfo` | `DeleteResources` | string sessionId, ResourceIdentityCollection resourceIdentityCollection, string existingDynamicXml |
| `int` | `GetNumberOfResources` | string sessionId, string dynamicXml |
