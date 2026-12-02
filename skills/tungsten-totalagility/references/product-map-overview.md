# Product map: Overview

Tungsten TotalAgility 2026.4. Distilled from the official documentation; every topic ends with its source pages.

## Contents

- What changes solution behaviour (builder summary)
- Table of contents (whole guide) - map of chapters
- Preface - Introduction to TotalAgility, On-Premise Multi-Tenancy, Tungsten Analytics

## What changes solution behaviour (builder summary)
- Each tenant gets its own on-premise SQL Server database; the Tenant Master database holds the tenant register plus TotalAgility data (processes, forms, jobs). A different Azure Blob Storage account is supported per tenant and instance; documents use the tenant's storage account at runtime.
- Tenant session ID: generated on tenant creation; can be set manually (a GUID) in Advanced Studio at **System > System settings > User sessions > System session ID**, for example to keep the same session ID when moving from development to production.
- Licences are set at deployment level, then allocated per tenant per environment (station and volume licences).
- **Maximum Ingest Threads** (1 to 5, default 1) caps concurrent polls per import source in Import connection.
- Retention policy (versions kept for forms, processes, rules, data models, packages, test suites; time-based retention for users, audit log, packs; document retention) removes items automatically.
- Expiration Date deactivates a tenant in all its environments; a TMS-wide post-expiry retention period (default 60 days) then deletes it permanently.
- Devices (MFPs): a device profile decides which forms appear as buttons on its MFPs (plus logon mode and custom metadata fields a shortcut can read); a failed scan job can start a TotalAgility process you build. See the Devices topics.
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/c_managetenants.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_createtenant.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managelicensing.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_configtenantgensettings.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_manageretentionpolicy.html, https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/help/TenantManagementSystem/TotalAgility_tenantmanagementsystem_opmt_help/t_managestorageaccount.html

## Table of contents (whole guide) - map of chapters
The part file starts with the full table of contents for the 228-page guide; useful to know
where topics live even though parts 2 and 3 are other lanes.
| Chapter | Title | Guide page |
|---|---|---|
| 1 | Imaging | 15 |
| 2 | Transformation | 16 |
| 3 | Case and business process modeling | 22 |
| 4 | Model the user interface | 99 |
| 5 | Workspace | 131 |
| 6 | Resources in TotalAgility | 136 |
| 7 | System data | 140 |
| 8 | Capture | 152 |
| 9 | Translation | 161 |
| 10 | Queries | 163 |
| 11 | System (incl. system settings, access settings, GitHub, GitHub file manager) | 164 |
| 12 | Packages (incl. solution rollback, patch package) | 209 |
| 13 | TotalAgility Studio | 213 |
| 14 | Generative AI | 214 |
| 15 | Testing | 215 |
| 16 | Benchmarking (KB Prompts, KB Tests, AI Prompts, AI Tests) | 216 |
| 17 | Integrate with other systems (web service references, .NET assemblies, RPA, OAuth servers, TotalAgility Rest API, TotalAgility SDK JSON payload, TotalAgility OAuth clients, MCP servers, MCP user consent) | 218 |
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf

## Preface - Introduction to TotalAgility, On-Premise Multi-Tenancy, Tungsten Analytics
- TotalAgility combines multichannel capture, BPM, adaptive case management and mobile in one product.
  Prebuilt integration to Tungsten Insight, RPA, Tungsten SignDoc and Tungsten Communications Manager
  (the guide lists BI/analytics, data integration and e-signature capabilities against these four).
- Generative AI providers supported, for example ("such as"): OpenAI, Azure OpenAI, Custom LLM; used to create workflows with
  their associated forms.
- **On-Premise Multi-Tenancy** (optional version, aimed at shared service centres and BPOs): includes a
  tenant management system, a production environment and an additional deployment environment. One
  instance serves all tenants; each tenant's data is isolated.
- **Tungsten Analytics for TotalAgility**: extension that tracks data through the workflow for BI
  dashboards (charts, grids, pivot tables, reports); can also read the User Tracking tables and external
  databases.
- Documentation can be used offline by downloading it per language from the Tungsten Automation
  Fulfillment Site (see Release Notes).
Sources: https://docshield.tungstenautomation.com/TotalAgility/en_US/2026.4-h0tqjseu7p/print/TungstenTotalAgilityFeaturesGuide_EN.pdf
