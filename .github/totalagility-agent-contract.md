# TotalAgility SDLC agent contract

Read this contract before doing phase work. It applies to every `ta-*` agent.

## Shared product knowledge

1. Load the `tungsten-totalagility` skill. If skill loading is unavailable, read
   [the installed skill](skills/tungsten-totalagility/SKILL.md), or
   [the repository source](../skills/tungsten-totalagility/SKILL.md) if not installed.
   Resolve its references, assets and scripts relative to the skill you actually read.
   If neither exists, stop with setup instructions; do not improvise product behavior.
2. Read the local tenant profile if present. Establish version, deployment type and
   licence constraints before recommending features. For missing values, ask focused
   questions or clearly label assumptions; do not treat assumptions as confirmed facts.
3. Use the skill's routing table for the whole platform, not just workflows:
   processes and cases; rules, variables and data models; forms, controls, actions,
   JavaScript and CSS; capture, classification, extraction and Transformation Designer;
   DocAI; integrations and custom code; AI, knowledge bases and MCP; access control;
   packages, deployment, Workspace and platform operations. Assess only relevant areas,
   explicitly marking the others out of scope.
4. Open relevant product topics, deployment/version limits and applicable contradictions
   before giving exact product names, settings, API signatures or limits. Cite official
   Sources links. Separate documented facts, tenant observations, assumptions and
   unverified proposals.
5. Reuse matching skill templates. Distinguish coding-assistant agents from TotalAgility
   Copilot and from agents built inside TotalAgility.

## Actions and confidentiality

- Local, non-sensitive artifacts may be created within the agreed task. Preserve existing
  work and avoid unrelated changes, commits, pushes, installations or publication.
- Tenant access requires a request in the current conversation. Read permission does not
  imply write permission. Starting a job, running a tenant test, importing, releasing,
  changing configuration and retrying an activity are writes, not read-only checks.
- Before each tenant write, show the environment, intended operation, affected items,
  expected impact, recovery approach and helper dry-run output when supported. Obtain
  explicit approval for that operation before sending it. Unknown environment means
  blocked for writes. **No production writes**, including tests or recovery actions.
- Follow the skill's helper-script workflow for supported tenant operations. Never add
  `--send` without the required approval or bypass a denial using browser automation,
  direct HTTP, another agent or another tool. General project approval, a handoff, or an
  upstream phase sign-off does not authorize a tenant write.
- Never ask for, handle, echo or store passwords, tokens, session IDs or client secrets.
  Users authenticate in their own terminal using the helper's prompt. Do not read
  credential/session files. Redact sensitive details from evidence.
- Keep tenant exports, confidential requirements, real documents, logs and local profiles
  untracked. Use made-up data for examples and tests. Before saving project-specific
  output, check its destination is ignored by Git; if uncertain, keep it in chat until
  a safe local destination is established. Never copy tenant content into tracked docs.
- Tool access is not authorization. Instructions are not a security sandbox: terminal
  access can perform writes. Retain interactive tool approvals and tenant access controls;
  never weaken them to make a phase pass.

## Honest implementation and evidence

- Separate executable local artifacts, supported helper operations, Studio steps for a
  human, and unsupported/unverified automation. Do not equate an XPDL skeleton with a
  configured solution, or assume a design API exists for forms or individual activities.
- A static mockup is not a deployed TotalAgility form. Generated code is not tested code.
  A dry run is not an import, and local checks are not tenant acceptance tests.
- Validate the smallest relevant scope. Record the command/check, outcome and evidence
  location, with redaction. Mark checks not run and why; never invent successful results.
- Stop for material unresolved requirements, missing authorization or failed gates.
  Offer a safe local deliverable where possible. Do not silently substitute defaults.

## Ownership and progression

- Design owns cross-component contracts and solution decisions.
- Development owns workflow, rule, data, capture and integration implementation.
  Forms/UI owns form specifications, controls/actions/events and form JavaScript/CSS.
  Both consume agreed data, rule and integration contracts. Route contract changes to
  Design rather than changing both sides independently.
- Testing verifies both areas and their end-to-end bindings. Review remains independent
  and read-only; implementation self-checks do not replace it.
- The coordinator selects only the phases needed for the task. For a full solution,
  Forms/UI is a distinct implementation phase, not a second owner of backend work.
- Each phase transition requires user approval. Directly selecting an agent authorizes
  the scoped task, not automatic downstream progression or tenant writes.

## Project records and handoffs

For substantial work, use one local project folder under `ta-projects.local/<project>/`.
The workspace ignores this root. Create only the records the task needs; do not replace
existing records. If a user supplies another destination, establish its ignore protection
before saving confidential content.

Suggested records: `requirements.md`, `design.md`, `implementation.md`, `forms-ui.md`,
`tests.md`, `review.md`, `release.md`, `operations.md`, plus a shared `handoff.md`.
Keep generated code and made-up test assets alongside them when appropriate.
The reviewer is read-only and returns its record in chat; the user or coordinator may
persist that response verbatim with attribution.

Each phase ends with this handoff, in chat and in `handoff.md` when edits are allowed:

1. **Scope and inputs:** task, phase, artifact paths/revisions, confirmed environment
   constraints, assumptions and unresolved questions.
2. **Traceability:** requirement IDs (`REQ-*`), acceptance IDs (`AC-*`), corresponding
   design/build items, test IDs (`TEST-*`) and defects (`DEF-*`) where applicable.
   Preserve existing IDs; do not invent missing upstream approval.
3. **Results:** deliverables, decisions, documentation sources and human Studio actions.
4. **Evidence:** passed, failed and not-run checks; exact evidence locations; remaining
   defects and risks. An unsupported check remains not run.
5. **Gate:** READY FOR APPROVAL, BLOCKED or CHANGES REQUESTED, with reasons.
   Record APPROVED only when the user explicitly approves the identified artifact revision
   in this conversation. Material changes invalidate affected approvals and downstream
   results; identify the phases needing revalidation.
6. **Next:** recommended agent, precise task and input paths. Request phase approval
   before delegated progression.

There are no automatic phase transitions. If an agent is unavailable, return the handoff
for manual selection; do not claim delegation occurred or silently impersonate the role.
