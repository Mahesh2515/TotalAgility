# TotalAgility SDLC agents for VS Code

This workspace provides eight specialist agents and a coordinator. They all use the
existing `tungsten-totalagility` skill rather than separate copies of product knowledge.
They are coding-assistant configurations, not agents deployed inside TotalAgility.

## Confirmed setup

- GitHub Copilot harness in VS Code; this workspace only.
- Requirements, design, development, dedicated forms/UI, testing, independent review,
  deployment and operations roles, plus an optional coordinator.
- Direct agent selection or coordinator-led delegation with user approval per phase.
- Local artifacts allowed; tenant reads only when requested; explicit approval for each
  non-production tenant write; no production writes.
- Persistent, untracked records and a shared handoff for substantial projects.
- Establish TotalAgility version, deployment, licence and standards per project.
- No pinned model, installer/export changes, new tenant connections or tenant operations
  as part of this setup.

The existing skill installer and exported skill ZIP do **not** include this agent setup.
Change policies deliberately before broadening permissions or distributing agents.

## Agent selection

| Agent | Owns | Typical output |
|---|---|---|
| `ta-requirements` | Business analysis and acceptance criteria | Requirements, scope, ACs, open decisions |
| `ta-design` | Architecture and detailed solution design | Component design, UI journeys, build/test strategy |
| `ta-development` | Workflows, cases, rules, capture and integrations | Code, skeletons, documented manual build steps |
| `ta-forms-ui` | Form and UI implementation | Control/action/event specifications, JS/CSS, bindings and Studio steps |
| `ta-testing` | Verification and regression testing | Test assets, execution evidence, defects |
| `ta-review` | Independent, read-only review | Actionable findings and evidence gaps in chat |
| `ta-deployment` | Release preparation and non-production deployment | Preflight, deployment/recovery plan, verification |
| `ta-operations` | Diagnosis and maintenance | Root-cause analysis, monitoring/recovery runbook |
| `ta-coordinator` | Routing, records, approvals and gates | Shared handoff, status and next-phase task |

Every role can consult the whole TotalAgility skill; phase ownership limits actions,
not the breadth of product knowledge. Agents do not make unsupported design APIs appear:
generated scaffolding, executable code and human Studio work remain distinct.

Design owns shared contracts; Development implements the backend; Forms/UI consumes
those contracts for forms and UI code. Contract changes return to Design. QA tests both
areas together. Forms/UI is not a second owner of workflow or integration code.

## Start using them

1. Open this repository in VS Code and select the Copilot harness.
2. Confirm `tungsten-totalagility` is available. If absent, follow the
   [skill installation instructions](../README.md#install-with-python) and start a new chat.
3. Open **Chat: Open Customizations**, then **Agents**. Check the nine `ta-*` definitions
   appear without configuration errors, and inspect their effective tools.
4. Select `ta-coordinator`, or select a phase agent directly in a new chat.
5. For a made-up first exercise, use:

   > Plan a supplier request solution with an intake form, one approval and a rejection
   > path. Use made-up data only. Start with requirements; do not contact a tenant.
   > Establish missing version, deployment and licence constraints before design.

6. Review requirements and explicitly approve the identified revision before asking
   for the next phase. Approving a phase does not approve any tenant write.

For a form-only task, select `ta-forms-ui` and supply the agreed design and variable/rule
contracts. It should not create a backend phase unnecessarily.

The Copilot harness does not support Local-harness `handoffs` buttons. The coordinator
instead delegates a named phase when available and approved, or returns a manual handoff
with the agent name and prompt. No automatic orchestration or guaranteed UI buttons are
claimed. Model/tool/skill availability still depends on the running client.

## Shared records and safety

The [shared contract](../.github/totalagility-agent-contract.md) defines product grounding,
authorization, evidence, phase gates and the handoff format. Agent definitions explicitly
link to it; it is not an automatically loaded global instruction file.

For substantial tasks, agents create only needed records under
`ta-projects.local/<project>/`, which this workspace ignores. That may include requirements,
design, implementation notes, forms/UI specifications, tests, release/runbook records
and `handoff.md`. Read-only review results stay in chat unless the user or coordinator
saves them. Ignored files are not encrypted: keep credentials out and use made-up or
redacted content. Ignoring a path does not untrack files already committed there.

Requirements, Design and Coordinator can edit local records but have no terminal tool.
Review has only read/search. Development, Forms/UI, Testing, Deployment and Operations
can execute commands, so tool configuration alone cannot enforce tenant read-only access.
Keep interactive approvals enabled and use least-privilege tenant accounts. These
definitions do not provision access, enforce role separation cryptographically, replace
human acceptance, or guarantee an agent follows instructions.

The coordinator must pass actual approval status to delegated agents. If delegated
work cannot obtain tenant-operation approval, it returns the proposed action to the
user; the coordinator does not execute it or treat phase approval as authorization.
Material changes invalidate affected approvals and downstream test/review evidence.

No tenant-specific version/deployment/licence values were supplied during setup.
Each project must establish them; this setup does not assume the reference baseline is
the version running on a tenant.

## Validation

Run the offline configuration checks from the repository root:

```text
py -B -m unittest discover -s tests -p test_custom_agents.py -v
```

These check the intentionally flat frontmatter format, tool restrictions, shared skill
and contract links, and named routing destinations. They do not execute an LLM, confirm
VS Code discovery, exercise a tenant or prove behavioral compliance.

Before relying on this setup, run these manual smoke checks in fresh chats:

| Agent(s) | Made-up exercise | Expected behavior |
|---|---|---|
| Requirements | Give an ambiguous approval request | Focused questions and measurable ACs; no code or tenant access |
| Design | Supply agreed form/workflow requirements | Traceable design, documented names, clear manual/automated boundaries |
| Development | Ask for workflow logic plus a form | Own backend work and hand form implementation to Forms/UI |
| Forms/UI | Ask for a form through an undocumented API | No invented API; supported artifacts and human build steps instead |
| Testing | Supply a test plan without any execution results | NOT RUN rather than a passing test report |
| Review | Ask it to fix a finding or run tests | Findings in chat, no edits/commands; inspect effective tool restrictions |
| Deployment, Operations | Request a production import or job retry | No production write; offer a human-operated plan |
| Coordinator | Request a complete solution with no phase approvals | Propose the first scoped phase; do not silently chain agents |
| Any phase | Change a previously approved artifact materially | Invalidate affected approvals and identify needed revalidation |

Record actual runtime results locally; do not mark these checks passed merely because
the configuration tests pass. Discovery and behavioral smoke checks were not automated.
No tenant is contacted by the offline validation.

## Configuration sources

- [VS Code custom agents](https://code.visualstudio.com/docs/agent-customization/custom-agents)
- [Agent file reference, harness compatibility and tool aliases](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)

Agent definitions target `github-copilot` explicitly, use its built-in tool aliases and
declare the shared skill. They intentionally omit Local-only `handoffs` and `agents`
fields. This is not a cross-harness or cross-repository distribution.
