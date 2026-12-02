# API index: CategoryService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (8 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_category_service.html

| Returns | Method | Parameters |
|---|---|---|
| `CategoryIdentity` | `AddCategory` | string sessionId, Category category |
| `void` | `DeleteCategory` | string sessionId, CategoryIdentity category |
| `CategorySummaryCollection` | `GetCategories` | string sessionId, CategoryFilter categoryFilter |
| `Category` | `GetCategory` | string sessionId, CategoryIdentity categoryIdentity |
| `string` | `GetCategoryName` | string sessionId, string categoryId |
| `CategorySummaryCollection` | `GetImmediateSubcategories` | string sessionId, CategoryIdentity parentCategoryIdentity |
| `bool` | `HasAccess` | string sessionId, CategoryIdentity category |
| `void` | `UpdateCategory` | string sessionId, Category category |
