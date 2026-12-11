# Development harness planning

Planning schedules missing approved capabilities that enable safe, verifiable implementation. It does not choose a new stack, design the harness, install tools, implement CI or execute tickets. Use [architecture harness guidance](../../project-architecture/references/development-harness.md) for phase responsibilities, not as evidence of decisions in the application project.

## 1. Identify gaps and prerequisites before release partitioning

Read the actual approved ARCHITECTURE.md, TECHNICAL-DESIGN.md, applicable contracts and ADRs, operational instructions if present, current code/config/tests/CI and existing issues. Reuse the evidence vocabulary from [project-init](../../project-init/references/agent-ready-repository.md): verified, inspected only, pending, not applicable. Record source links and evidence in the existing planning state; read-only discovery does not prove a command or gate works.

For each relevant approved capability (local/test startup, configuration, fixtures, tests, architectural enforcement, diagnostics, CI, security or UI verification), establish the actual baseline, gap, affected approved outcome, required acceptance evidence, and prerequisite relationship. Reuse adequate existing capabilities or existing tickets instead of creating duplicates. A capability may be inspected but not yet verified; schedule verification only when needed and do not presume it is missing.

- If an essential capability must exist before a dependent ticket can be implemented or verified safely, schedule an independently verifiable foundation ticket or a suitable existing prerequisite, with a reason for the blocking edge.
- If a capability can be established and verified within a feature slice, keep it in that ticket instead of forcing a separate horizontal phase. Schedule nonessential improvements only when they serve approved scope; avoid making every feature wait for every harness improvement.
- If a missing capability requires an unresolved consequential technical choice or a changed approved requirement, route only that decision to its owning phase. Do not invent a target mechanism or mark affected work agent-ready. Older approved architecture without an explicit harness section remains valid; identify genuine gaps from available evidence and request a bounded design decision only where necessary.

Apply the same procedure to the affected execution/verification prerequisites on the bounded PATCH path. Do not reopen unrelated foundations or add speculative work.

## 2. Integrate with the existing change and release model

Use the existing release-planning procedure and shared SemVer rules. Supporting foundation work must enable approved scope. Prefer adding acceptance outcomes and tickets to a suitable approved in-scope change, or propose a separate supporting CHANGE when an independent outcome and dependency justify it. Any material change to an approved partition or change scope requires the existing review gates before publication.

Respect the actual schema and validator: a ticket has exactly one target version, at least one CHANGE in that release and at least one approved, non-future item_ref belonging to its linked changes; each linked CHANGE must intersect the ticket's item_refs. Use actual affected FEAT/MOD/IFACE/DATA or other valid source refs, not fictitious features or placeholder technical IDs. Trace the underlying architecture decision/section in the ticket body. Preserve coverage of all items in each detailed change and compatibility of UX/architecture projections. If a necessary foundation or dependency cannot be represented faithfully, report the gap and obtain a reviewed source/contract correction before marking the affected handoff ready; do not silently extend schemas.

Map genuine change prerequisites and ticket dependencies consistently, including cross-release prerequisites; no dependency may point to a later release or introduce a cycle. Use verified existing issue URLs for external blockers and the normal native GitHub dependency publication process. Preferred ordering and possible merge conflicts are not blocking edges. Keep one canonical roadmap and issue tracker.

## 3. Prepare actionable tickets with to-tickets

Keep the upstream ticket template and vertical-slice approach. For each affected ticket, add only relevant context to its existing sections, not a mandatory new document or universal checklist:

- Approved outcome and source links/IDs, including the architectural invariant, applicable UX flow or requirement, and the relevant existing operational instructions when available.
- Acceptance checklist of observable success/failure or regression scenarios and verification evidence. For foundation work, describe a demonstrable capability, not just installation of a tool. For feature work, include relevant existing checks and any necessary new behavior checks. Do not invent exact commands, numerical thresholds, security guarantees or implementation signatures not yet determined.
- True prerequisites, current gap/known evidence and any important verification constraints or unavailable environment. State relevant UI preview, test data, safety and isolation needs where applicable; keep no-UI checks proportionate.

Example outcomes, not default tickets: a local test instance starts using documented prerequisites and synthetic data; an architectural rule accepts an allowed dependency and rejects a forbidden one; a CI check detects a deliberately failing regression in a safe test; a browser test observes an approved user flow on the running app. Use only the examples appropriate to the approved project and define success evidence without prescribing private implementation details.

## 4. Review and hand off

Include material foundations, coverage, verification expectations and justified blocking edges in the ordinary ticket and package review. Apply existing validators, projection checks, manifest and authorization gates unchanged. Existing approvals are reused when scope and content are unchanged.

Distinguish a specification-ready ticket from a currently runnable ticket. A pending foundation with a fully specified approved ticket and native dependency is not by itself a planning blocker; its dependent tickets remain blocked until prerequisites are actually satisfied. Report the nearest detailed release's candidate frontier using current issue state, configured readiness label, open blockers, claims/conflicts and known actual prerequisites. Identify unknown or unverified prerequisites separately; do not assert execution readiness from a label or closed issue alone. Unresolved source/design conflicts, missing approvals or publication problems remain planning blockers under G.

Development must recheck live issue and repository state before selecting or executing a ticket, verify actual prerequisite capabilities and obtain any required authorizations. Planning does not reserve a ticket, claim test success, implement changes or start development automatically.
