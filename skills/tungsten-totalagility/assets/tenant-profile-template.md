<!--
Template: local tenant profile.
Save the filled copy as tenant-profile.local.md in the workspace root.
- It stays out of version control: tenant-profile.local.md must be listed in .gitignore.
- It never holds credentials: no passwords, tokens, session IDs, client secrets or API keys.
- It holds no customer or production data.
The agent reads it before recommending a feature, because what is available depends on the
TotalAgility version and the deployment type. Product facts here are limited to names:
deployment types from findings/sdk-concepts.md and findings/pdf-best-practices.md (Azure,
on-premise, on-premise multi-tenant); product parts from findings/studio-1.md and
findings/as-basics.md; where to read the version from findings/00-version-deltas.md
("Where to check build").
-->

# Tenant profile (local, not committed)

Save the filled copy as `tenant-profile.local.md`. It stays out of version control (list it
in `.gitignore`) and never holds passwords, tokens, session IDs, client secrets or API keys.

Last updated: <date>   Updated by: <name>

## Product

| Field | Value |
|---|---|
| TotalAgility version (full number; shown at the bottom right of **System** > **System settings** in Advanced Studio) | <e.g. 2026.x.y> |
| Planned upgrade and date | <version, month> or none |
| Deployment type | <Azure (cloud) / on-premise / on-premise multi-tenant> |
| Licence tier or edition | <as named in your contract> |
| Parts in use | <Advanced Studio / TotalAgility Studio / DocAI Studio / Transformation Designer / Workspace / Capture client> |

## Environments

Names and roles only. No host names if your team treats them as confidential.

| Environment | Purpose | Who may change it | Read-only for the agent? |
|---|---|---|---|
| <dev> | build | <team> | yes |
| <test> | test | <team> | yes |
| <prod> | live | <team> | yes |

## Naming rules

| Item | Rule | Example |
|---|---|---|
| Category | <rule> | <example> |
| Process / case | <rule> | <example> |
| Form | <rule> | <example> |
| Variable | <rule> | <example> |
| Package | <rule> | <example> |
| Test plan / test script | <rule> | <example> |

## Design standards

- <standard, for example: every process has exception handling>
- <standard>
- Review checklist in use: `assets/design-review-checklist.md` plus <local additions>

## Integrations that exist

| Integration | Kind (web service, .NET, Generative AI provider, MCP, import source, GitHub, other) | Environments | Owner |
|---|---|---|---|
| <name> | <kind> | <dev, test, prod> | <team> |

## Rules for the agent on this tenant

- Do not run anything against a tenant unless the engineer asks for it in the chat.
- <other local rule>
