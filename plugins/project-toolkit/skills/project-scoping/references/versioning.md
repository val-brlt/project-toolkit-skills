# Shared scope, version and delivery conventions

Read this reference before changing functional, UX or architecture documents. This is the authoritative reference for shared paths, backlog, progress, delivery and re-entry rules; phase workflows specify their own actions and approval gates. Reading it does not invoke another workflow.

## Four independent concepts

- **MVP**: the global functional objective, indispensable `FEAT-*` and measurable success criteria in `MVP.md`. It may span several `0.x.y` deliveries. Index future-only capabilities in the canonical backlog.
- **Software version**: an identified software state, normally `MAJOR.MINOR.PATCH`, without a `v` prefix. Historical identifiers such as `v1` remain documentation identities, without an inferred SemVer equivalent.
- **Release**: actual delivery of a version. Proposed/planned release records are intentions, not evidence of delivery.
- **Milestone**: a functional or delivery objective with success criteria. Achieving the MVP milestone is independent of declaring the first stable version.

`1.0.0` means the first stable public contract according to explicit, human-approved stability criteria, never automatically MVP completion. Record which APIs, events, file formats, integrations or other externally relied-on behavior constitute public contracts. Do not invent stability thresholds.

## SemVer policy

Follow [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html): incompatible public-contract changes increment MAJOR; compatible functionality (including public deprecation) increments MINOR; compatible fixes increment PATCH. Reset lower components on a MAJOR/MINOR increment. Feature importance, effort and commercial priority do not determine the bump. Published contents are immutable.

For `0.x.y`, use this explicit project convention until a different convention is approved: compatible fixes increment PATCH; new functionality or incompatible changes increment MINOR and reset PATCH. Document every incompatibility and migration even while MAJOR is zero. `0.x.y` contracts remain unstable. The first delivery number and release assignments stay undecided until dependency analysis and human validation. Store normal `X.Y.Z` numbers in the release ledger; prerelease/build labels, if needed, require an explicit extension of this model and must never be silently stripped.

## Canonical paths and backlog

Discover the existing DOCS_ROOT, glossary, ADRs and approved source paths before writing. Reuse their authoritative locations. Read the applicable root `GLOSSARY.md` or the context glossaries referenced by `GLOSSARY-MAP.md` when they exist. Use agreed domain terms consistently in functional documents, user-facing UX labels (using their agreed French equivalents where applicable), architecture, tickets, code identifiers and tests as appropriate. Do not force renaming of unrelated existing code or translations. Flag material vocabulary conflicts or gaps; do not redefine agreed behavior silently. Scope/UX/architecture may refine terminology through their existing human decision and document approval gates; planning and development consume the agreed vocabulary and escalate semantic changes to the owning phase. Missing glossary files alone are not a blocker; create them lazily through domain modeling when meaningful terms are agreed. Reviewed changes update ordinary canonical sections; preserve delivered baselines, original approved summaries and approval evidence. Moving or revising a historical snapshot requires an explicit reviewed decision. A new change scope is identified by its functional ID, without requiring a software version.

Use one living backlog: `BACKLOG.md` for a new project; reuse an existing `FUTURE-FEATURES.md` until an explicitly reviewed migration updates its links. If both root files exist, resolve which is canonical before applying or completing an audit; do not create competing catalogues.

The backlog indexes future needs **and features outside the selected change**. Distinguish approved features outside this change (link their original scope), deferred enhancements, proposals/unresolved decisions and rejected items. Reference the same canonical FEAT cards and keep decision, development and delivery states as evidenced. Being outside one change never removes a feature from its approved MVP or makes it future, unapproved or undelivered. A pending enhancement references its existing FEAT and names the delta. Scope documents remain authoritative for membership; backlog entries link them rather than copy their requirements. Promotion into an approved scope requires explicit functional approval.

## Canonicals, progress and partial delivery

- `MVP.md` links indispensable canonical feature cards and records global success criteria, exclusions, functional dependencies, unresolved decisions and the MVP milestone. It remains useful without any release number. It is not a pointer equating MVP with an initial version.
- One canonical card per `FEAT-*`, under the existing modules tree. Preserve source links, approved behavior and acceptance criteria. Integrate approved refinements into the ordinary sections with a reviewed diff, rather than addenda. Preserve delivered baselines and original summary snapshots.
- Separate decision (`approved`, `proposed`, `rejected`, `unresolved`), planned versions (possibly empty), development (`unknown`, `not_started`, `in_progress`, `complete`) and delivery (`unknown`, `not_delivered`, `partial`, `delivered`). Approval of scope, HTML or architecture proves none of implementation or shipment.
- Describe incremental slices as stable `CHANGE-*` entries with their own acceptance criteria and dependencies; they reference the same feature/flow/screen/interaction/module IDs. A released slice does not deliver the entire feature. Whole-item `delivered` requires all its approved acceptance criteria, complete development and verifiable delivery evidence. Keep partial progress explicit.
- Milestone achievement requires evidence for all success criteria and delivery of every indispensable MVP feature. Stability has its own criteria and approval. Neither follows from a percentage or a single release.
- Known dependency edges identify their kind (`functional`, `ux`, `technical`), reason and decision status. Unknown dependencies remain questions/blockers. Only project-planning assigns releases after dependency analysis and human approval; other skills may record already-approved assignments without inventing a schedule or implementation tickets.

## Structured handoff and compatibility

New UX contracts use `schemaVersion: 2`; new architecture contracts use `schema_version: "1.1"`. Both add a `delivery` object conforming to [delivery.schema.json](delivery.schema.json). Old UX `1` and architecture `"1.0"` remain readable and valid; validators report that release state is unknown. Schema numbers describe the document format, not a software release.

Retain the legacy `version`, `scope`, `status`, sources, coverage and traceability fields. `version` / architecture `version.id` identify the existing **document baseline**, possibly `v1` or `mvp`; they do not assert delivery. `status` remains the document's approval state. `scope` remains the authoritative functional source path. Actual software versions occur only in `delivery.releases` and item assignments.

`delivery` fields:

| Field | Meaning |
| --- | --- |
| `scope` | Stable scope ID, `mvp` / `change` / `legacy` kind, existing canonical path relative to DOCS_ROOT, and in-scope `FEAT-*` IDs. Never derive scope from a filename alone. |
| `items` | One progress record per referenced item, stable `ref`, `scope` (`mvp`, `future`, `supporting`), approved acceptance criteria and independent decision/planning/development/delivery fields. Include features plus relevant FLOW/SCREEN/ACT or MOD/IFACE/DATA IDs. Future context alone does not create designed or developed items. |
| `releases` | Possibly empty ledger; unique SemVer numbers, verified baseline or `null`, proposal/planning/development/delivery status, approval and evidence references. Each change has stable ID, affected items, kind, compatibility, summary, slice acceptance criteria and prerequisite change IDs. |
| `dependencies` | Directed edges: `from_ref` depends on `to_ref`; both reference known items. Kind and reason preserve functional/UX/technical ordering inputs. |
| `milestones` | Stable objectives with criteria, status (`open` / `achieved`) and evidence. An MVP milestone is independent of a release. |
| `public_contracts`, `stability_criteria`, `stability_approval_ref` | Known compatibility boundary, criteria for stability and explicit human acceptance; empty arrays / `null` mean unresolved, never stable by default. |

`planned_versions` includes only human-approved assignments to non-proposed records; every assignment must have a matching release change. `delivered_versions` references actually delivered records and matching changes; `evidence_refs` supports actual progress. Future-only items have no release assignments or implementation claims in an MVP handoff. `no_ui` and UX `covered` concern design coverage only.

Validators check structure, IDs, reference consistency, evidence presence and common false-delivery claims. Humans still verify evidence contents, actual acceptance, external dependencies and approval authority. A structurally valid contract is not approval or shipment. Architecture `handoff.planning_ready` means dependencies and design are ready for planning; releases may still be empty.

Before handoff, compare UX and architecture scope IDs, shared FEAT/FLOW/SCREEN/ACT progress, release versions/statuses, change identities and evidence references. Shared records must agree; investigate a conflict instead of overwriting another phase's approval. These contracts are phase views of the same approved objective. The planner owns the consolidated release proposal; neither phase infers it from the other. The explicitly invoked project-release workflow reconciles actual integration and delivery progress across current contracts using reviewed evidence, preserving original approval provenance and source-digest history. Project-deployment supplies verified operational evidence and applies the same reviewed progress procedure when the approved delivery definition requires deployment. The current running version, failed rollout or rollback belongs to operational history; it does not rewrite a previously delivered SemVer version or erase historical delivery evidence. Approved global MVP membership stays in `MVP.md`, not in a second feature catalogue.

## Phase ownership and re-entry routing

An approved handoff is an input to the next explicitly requested workflow, not authorization to execute it. Setup records actual capabilities; scoping owns functional intent; structure-project previews/applies/audits functional documents (the sole final document approval stays with scoping when delegated); UX owns observable experience and visual approval; architecture owns consequential technical decisions; planning owns version assignments and reviewed implementation tickets; development owns one approved runnable ticket and its separately authorized PR; release owns integration and candidate/publication approval; deployment owns separately authorized operational execution and recovery; maintenance diagnoses and routes findings. Imported guidance never expands these permissions.

Route new or changed business behavior to scoping (or UX's explicit functional refinement gate for its bounded refinements), changed UX to UX, consequential technical changes to architecture, and new corrective work against unchanged approved behavior/design to planning's bounded PATCH eligibility check or ordinary planning as applicable. An already approved, runnable ticket can go directly to development; reconcile a changed ticket first. A defect in an existing in-flight ticket/candidate returns to its approved development correction/review process, with planning or other decision owners involved only for material changes. Operational recovery goes to deployment or an authorized incident operator; urgency does not grant authorization. Reuse unaffected approved sources and evidence.

Approval of an outcome, a draft/manifest, and execution of a remote or operational write are distinct where the owning workflow requires them. Technical tool/sandbox permission is not business authorization. Selection, status, audit-only or recommendation requests do not imply canonical, tracker, Git or operational writes; report proposed follow-up and request its separate authorization when applicable.

## Re-entry and idempotence

Read canonical documents, existing scratch state and approval evidence before asking questions. Match scopes by stable ID/path, features by FEAT ID, UX by FLOW/SCREEN/ACT ID, technical objects by existing IDs, changes by CHANGE ID, releases by exact SemVer, and milestones/dependency edges by stable identity. Update these same records in place. A second run with unchanged inputs must produce no new cards, galleries, scope folders, release records or comparisons. Release partitioning alone reuses approved design and HTML. Reapprove only changed decisions/design; preserve old approvals with their actual coverage.
