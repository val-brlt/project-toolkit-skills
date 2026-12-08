# Proportionate implementation plan

Plan privately in the application repo's ignored/local scratch space, using the canonical issue and approved sources as the scope boundary. The plan is not a new specification or release plan.

## Discover only relevant context

Read applicable nested instructions, code and tests, project vocabulary, affected canonical FEAT/FLOW/SCREEN/ACT/MOD/IFACE/DATA/CHANGE references and ADRs. For UI work read the approved HTML, UX contract, summary and shared design system; use [UX verification guidance](../../project-ux/references/visual-quality.md). For environment or gates, read actual operational instructions and approved [harness design](../../project-architecture/references/development-harness.md). Inspect existing conventions, test entry points, safe local/test setup and baseline state. Avoid scanning unrelated modules or copying whole contracts into scratch.

## Plan contents

Use a concise Markdown plan, scaled to risk:

- Ticket URL/key, target version, base revision, source paths/IDs and acceptance criteria.
- Existing behavior and affected boundary; intended changes, non-goals, likely files/modules and incremental testable slices.
- Public interfaces/testing seams with a short note on what each catches and misses. Treat already approved interfaces, acceptance examples and established test conventions as confirmed; ask only about materially undecided seams or changes to public behavior, not every routine test.
- Expected tests and actual native commands when known, safety/environment prerequisites, required architecture/security/UX checks and evidence per acceptance criterion. Do not invent commands or numeric thresholds.
- Risks, migration/rollback or compatibility concerns where relevant, required approvals, and review applicability. Mark genuine unknowns.

For a bug, plan root-cause investigation, failing reproduction and regression evidence. For foundation work, plan observable capability checks including a failing case where appropriate. For documentation-only work, use relevant lint/link/semantic checks instead of artificial TDD.

## Decision gate

Show a short French plan before edits. Continue on reversible local choices within approved behavior, technology and architecture. Stop for a material new dependency or service, changed public interface/data contract, security/trust-boundary change, destructive or risky migration, new supported device or meaningful changed UX, ambiguity in approved business behavior, incompatible architecture, or significant scope expansion. Obtain a specific human decision via the owning phase where required; reconcile changed source/ticket approvals before implementation. Do not turn a planning ambiguity into an implicit implementation decision.

Revise affected plan portions after new evidence. If scope remains unchanged, no repeated approval is required for routine correction. For verification details that depend on implementation, record the observed command and result once known.
