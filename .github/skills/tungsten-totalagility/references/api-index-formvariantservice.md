# API index: FormVariantService

Tungsten TotalAgility 2026.4. Generated from the official API documentation: method names, parameters and return types only (6 methods).

Documentation: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/SDK_Documentation/latest/class_agility_1_1_sdk_1_1_services_1_1_form_variant_service.html

| Returns | Method | Parameters |
|---|---|---|
| `VariantIdentity` | `AddFormVariant` | string sessionId, string formVariantName, string formName, string formVariantDescription, FormVariantElements formElements |
| `void` | `DeleteFormVariant` | string sessionId, string formVariantName, string formName |
| `FormElements` | `GetFormElements` | string sessionId, string formName |
| `FormVariant` | `GetFormVariant` | string sessionId, string formVariantName, string formName |
| `VariantSummaryCollection` | `GetFormVariants` | string sessionId, string formName |
| `void` | `UpdateFormVariant` | string sessionId, string formVariantName, string formName, string newFormVariantName, string formVariantDescription, FormVariantElements formElements |
