# Deliverable conventions (architecture phase)

Read this reference when producing or revising documentation. These are **logical roles**; never duplicate a repository's existing canonical documents merely to match example filenames.

Use [shared conventions](../../project-scoping/references/versioning.md) for canonical paths, backlog, progress, delivery and re-entry; the sections below specify artifact contents.

## First discover current paths

Resolve the logical paths below against the discovered DOCS_ROOT and existing ADR location. Step D prepares the complete package as draft; step E approves those exact files after validation; step F changes only approval/readiness metadata.

```text
<existing-docs-root>/
├── architecture/
│   ├── ARCHITECTURE.md
│   ├── adr/                           # existing ADR path takes precedence
│   │   └── NNNN-relevant-decision.md   # only when warranted
│   ├── TECHNICAL-DESIGN.md             # new global MVP, or reuse an existing design path
│   └── ARCHITECTURE-CONTRACT.json      # same rule; no forced release partition
└── versions/<existing-baseline>/architecture/  # retained when already present
```

## Scratch comparisons (not canonical architecture deliverables)

Scratch comparisons are working review materials maintained in step B. Use [technical comparisons](technical-comparisons.md) for their paths, contents, lifecycle and Git handling.

## ARCHITECTURE.md (global architecture, human-facing French)

Keep short, factual, canonical and organized by **subject**, never by a chronology of appended corrections. Suggested sections when relevant:

1. Purpose, scope, relationship to current shipped code and approved target state.
2. Context and system topology; clear external dependencies.
3. Architectural principles and key technical choices (links to existing ADRs).
4. Major modules, responsibilities, allowed dependencies/interfaces.
5. Data ownership and high-level data lifecycle.
6. Authentication/security/privacy and relevant trust boundaries.
7. Runtime/deployment/operations, observability, backup/recovery and shared development-harness decisions if applicable; link to existing operational instructions without duplicating them.
8. Link to approved version-specific designs and version boundaries.

Keep version-specific diffs out of this document. When current shipped code differs from the approved target, label both rather than silently implying the target is already delivered.

## TECHNICAL-DESIGN.md (MVP foundations and bounded deltas, French)

Recommended sections (omit irrelevant ones):

1. Functional scope ID/path, document approval status, verified inputs and optional already-approved release context.
2. Global MVP goals/foundations versus requested change, non-goals and accepted constraints; no future-only implementation.
3. Architecture delta: `new`, `modified`, `unchanged`, `deprecated` by module versus actual code/approved baseline. Initial foundations do not imply an initial release.
4. Design and responsibilities, high-impact data model relationships, contracts and critical technical flows. Reference IDs/diagrams/approved mockups.
5. Security, failure handling, data migration and operational constraints applicable now.
6. Risks, verification strategy, required compatibility, acceptance/evidence needed for planning. Use [development harness guidance](development-harness.md) for affected capabilities, current evidence, approved target controls, necessary foundations, prerequisite ordering and acceptance evidence. Keep this in existing sections; do not require a separate harness document or new contract fields.
7. Short decision index with links to ADRs and unresolved `blocking`/`nonblocking` questions.
8. Known functional/UX/technical dependencies, independently testable slices and acceptance, public-contract compatibility and explicit stability criteria. Release intentions and evidence of actual delivery remain separate and may be unknown.

For a compatible PATCH without consequential architectural change, retain the existing design and ADRs. Record only bounded impact, affected invariants/interfaces/UX if any, verification and rollback concerns and the structured change slice. Do not generate a full new design or repeat comparisons merely for a number increment. A verified major impact reopens only the affected decisions.

Do not paste the full `UX-CONTRACT.json` or duplicate functional specs. Use stable links and concise rationale.

## ADR (sparse, existing format preferred)

Create only if **all** apply:
- Reversal later would be costly.
- A future maintainer would reasonably wonder why this choice was made.
- Real alternatives existed with consequential trade-offs.

Typical fields: status (`proposed`, `accepted`, `superseded`), context and drivers, alternatives, chosen option **only after approval**, consequences/risks, feature/version scope, evidence links, date/approval reference if verifiable. Revisions to accepted choices are a new superseding ADR or updated existing ADR only according to repo conventions; never forge historical sign-off.

## ARCHITECTURE-CONTRACT.json (agents/planning, English keys)

Schema is in `references/architecture-contract.schema.json`. Use *only validated identifiers and existing files*. Minimal but meaningful data:

- Version identity, status and paths to approved functional/UX inputs.
- Modules with actual responsibility, inter-module dependencies and source feature/UX IDs.
- Shared interfaces/events with provider, consumers and meaningful contract constraints.
- Data entities, ownership, relationships/invariants relevant to implementation ordering.
- Accepted ADR references, impactful nonfunctional requirements and crosscutting controls.
- Existing-to-target version delta and migration/compatibility notes where applicable.
- Traceability from functional features to modules and critical flows.
- Open questions and planning blockers, explicitly tracked.
- `approval.status` and `handoff.planning_ready`: true readiness only after verified user approval and no blockers.
- `schema_version: "1.1"` adds shared `delivery` metadata. Keep `version.id`, `version.status`, `technical_design_path`, baseline, sources and all existing IDs/traceability. `version.id` is the documentation baseline (e.g. `mvp` or legacy `v1`), not an automatic software version. `version.status` remains historical design/baseline status; new design approval uses `approval.status`. Actual delivery comes only from the delivery ledger and evidence.
- `delivery.scope.feature_refs` matches scoped module/traceability FEAT references. Progress items cover those FEATs and existing MOD/IFACE/DATA IDs plus linked FLOW/SCREEN/ACT as relevant. Do not invent UX items absent from the approved UX source. Global scope/dependencies can be planning-ready with `releases: []`.

Legacy `"1.0"` remains accepted without `delivery`; validators warn that software release/progress metadata is unavailable. Format updates must preserve existing data and verified approvals, use unknown progress and empty assignments unless evidenced, and undergo reviewed approval before replacing approved contracts. Shared schema dependency stays packaged with all three skills.

The structured contract is **an index/hand-off**, not a copy of the prose docs. Omitting an irrelevant optional category is better than inserting invented placeholder architecture. Use JSON `null` or omit optional fields to distinguish unknown from accepted values.

## When a requirement changes after approval

Apply the shared preservation rules to the affected feature/UX sources before updating the architecture package. Route changed package content through D–F, retaining stable IDs and attributable decision evidence.

## Planning gate checklist

- [ ] Functional scope and document baseline verified; any release intentions and actual delivery state remain independently evidenced, possibly unknown.
- [ ] Functional scope and UX inputs present and approved, including contract or transparent exception/blocker.
- [ ] Shared technical contracts sufficiently defined for dependent/parallel agents.
- [ ] Module ownership, dependencies and key invariants coherent.
- [ ] Relevant harness controls have an approved design or justified exclusion, honest current evidence and actionable planning prerequisites; no claim that planned controls are already active.
- [ ] No future-only scope silently included.
- [ ] Every consequential agenda item meets step B's completion criterion in [the architecture workflow](../SKILL.md).
- [ ] No unresolved blocking question, migration or interface conflict.
- [ ] Global and version architecture, UX, functional specs and JSON contract agree.
- [ ] The complete draft files and scoped diff were validated and shown before final package approval; evidence identifies that exact content. Later substantive edits reopen E.
- [ ] Commit and push not performed without two distinct explicit approvals.

## Design depth and bounded PATCH (workflow step C)

Design only necessary elements:
- System context and deployable/runtime shape; responsibilities and allowed dependencies for modules.
- Logical data ownership, entities, relationships, invariants, lifetime/version semantics, and migrations (especially shared data changes). No exhaustive schema-by-column unless essential to reliable planning.
- **Shared** interfaces/contracts (HTTP operations, events, message shapes, errors, auth, versioning) sufficiently clear for parallel agents; no implementation signatures for private details.
- Key end-to-end flows tied to UX and functional IDs, including important UI states, authorization, transactions, concurrency, partial failures, retries, and recovery where relevant.
- Security/privacy and operational controls proportionate to the actual system; test/verification strategy and architectural acceptance evidence. Apply [development harness guidance](development-harness.md) to define the minimum necessary reproducibility, enforceable constraints, verification and observability, with planning prerequisites and expected evidence.
- For later versions: existing component/code mapping, what's unchanged, what is added/modified/deprecated, compatibility, data migrations, rollout/rollback concerns, and risk to shipped behavior.

Apply the shared compatibility/stability policy. Populate dependency edges and slice acceptance criteria for downstream planning.

**PATCH path:** first perform a bounded impact check against accepted architecture, interfaces, data invariants, UX and operational risks. If a compatible fix introduces no consequential new choice, reuse accepted ADRs, design and mockups; update only affected sections, verification expectations, compatibility/rollback notes and the contract's change slice. Reuse the existing design path and document unchanged foundations. Do not require a full architecture cycle, new ADR or repeated technology comparisons. Escalate a real boundary/security/migration impact regardless of the requested PATCH label; a breaking fix is not automatically PATCH.

Apply `codebase-design` to avoid shallow pass-through layers and hypothetical seams. Favor the simplest design that satisfies approved needs. If an approved architecture exposes a missing product decision, **return that question to the appropriate source documents** and seek approval; do not invent product behavior in technical files.
