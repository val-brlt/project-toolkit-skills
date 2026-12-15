---
name: project-development
description: "Implement one approved, runnable GitHub ticket through a scoped plan, test-driven work, independent reviews, verified evidence and separately authorized Git delivery."
disable-model-invocation: true
---

# Project Development

Run only on explicit request. Coordinate one ticket in the actual application repository from selection to verified implementation and authorized PR creation. Communicate in French; preserve stable IDs and technical identifiers. Follow repository and nested AGENTS.md instructions, the [shared conventions](../project-scoping/references/versioning.md), approved scope, UX, architecture and planning sources. GitHub issue is canonical for the published ticket; a conflicting or materially revised issue requires reconciliation with its approved sources, not silent scope changes.

**Not this phase:** design new product scope, silently revise approved UX/architecture, replan releases, execute multiple tickets, merge, close issues directly, tag, publish releases, deploy or claim delivery. Explicit implementation authorization is not authorization to commit, push or create a PR.

## A. Select and establish a safe baseline

Read [ticket selection](references/ticket-selection.md). Accept a specific issue or propose the next runnable one in the nearest active detailed release. A request to recommend/select alone is read-only. For an explicit implementation request with automatic selection, show the selected ticket, reason and target version before starting; do not require a separate routine approval. Verify live eligibility even for a supplied issue. If there is no runnable ticket, report blockers rather than inventing work. Reuse an existing resumable ticket workspace if valid.

Inspect source approval and publication evidence, current issue, dependencies, relevant code/config/tests and applicable operational instructions. Establish and verify a scoped branch/worktree before code edits; if blocked, follow the explicit isolation/permission gate in [delivery](references/delivery.md). Record the actual base revision, unrelated changes and safe commands. Do not alter unrelated work or silently move to a different repository.

## B. Prepare the implementation plan

Read [implementation plan](references/implementation-plan.md) and [agent delegation](references/agent-delegation.md). Inspect the relevant code and approved references. Use the parent or Developer for routine discovery; delegate bounded read-only exploration only for a distinct, useful question under the delegation guidance. Write a proportionate plan with acceptance mapping, public testing seams, implementation slices, verification, risks and expected evidence. Show the plan in French and proceed for reversible decisions already supported by approved scope/design. Stop for explicit decisions when scope, public contracts, important architecture, security, migration risk or meaningful unresolved UX is affected; route changes to the owning phase and reconcile the published ticket. No downstream approval is implied.

## C. Implement one ticket

Delegate implementation to one native coding worker where available, with the reviewed plan, permitted files/operations, source references and test seams. The worker is the sole owner of code edits; the orchestrator coordinates and does not edit concurrently. Read the installed `tdd` guidance for testable behavior; use red-green vertical slices and independent expected outcomes at approved seams. For bugs, reproduce the failure before correction where possible. Use `programming-principles` and applicable `codebase-design`, `backend-engineering`, `frontend-design`, `migration-engineering` or other relevant installed expertise. Do not prescribe unnecessary frameworks.

Use `systematic-debugging` root-cause, hypothesis and verification techniques for unexpected failures; see [agent delegation](references/agent-delegation.md) for adapting its TDD cross-reference without installing a second workflow. Preserve existing tests/controls. Never suppress checks, weaken assertions, change approved behavior or expand the ticket merely to make a run green. Update directly affected operational documentation with actual verified facts; record wider harness gaps for review without silently adding unrelated scope.

## D. Verify and independently review

Read [quality gates](references/quality-gates.md). Run applicable repository-native checks in a safe environment and inspect actual diff and evidence. Use `verification-before-completion` before making success claims. Freeze a review snapshot of the scoped diff and relevant untracked files without committing just for review. Use the parent as the sole review coordinator: one independent Spec reviewer and one Standards reviewer implementing `code-review`'s two axes, one independent Security reviewer using `secure-software-engineering`, and a separate UX/UI reviewer when applicable using the running app and relevant `impeccable` and `design-critique` guidance. Do not spawn a nested review coordinator or duplicate those axes. Parallelize read-only work when safe; serialize checks that share mutable services or data. Document justified non-applicability and actual capability limits.

## E. Resolve findings and reverify

Keep review axes and native session roles separate. Collect and validate the round's findings, deduplicate correction work while preserving separate reports, and send one bounded batch of confirmed in-scope fixes to the sole Developer (spawn one if resuming review without a Developer). Escalate blocking safety or scope decisions promptly. Never reassign a reviewer as the correction worker. Run affected tests and fresh independent reviews only for invalidated axes, following the [review reuse gate](references/agent-delegation.md#review-reuse-gate). Preserve independently verified results only with demonstrated unchanged inputs and explicit final-snapshot reconciliation. Rerun final relevant gates before completion. Stop for unresolved required checks, contradictory sources, material new decisions, or repeated nonconvergent failures (three unsuccessful attempts at the same underlying problem triggers human arbitration). Do not bypass controls or confuse a deferred finding with a resolved one.

## F. Present the implementation and hand off

Present the ticket, exact scoped diff, acceptance evidence, test commands/results, four review outcomes or justified UX non-applicability, risks, unresolved/deferred findings, harness changes, and actual branch/status. For significant visual change, show an accessible preview of the running application or actual rendered evidence sufficient for review and explicitly ask for approval or requested changes in French; stop until the displayed revision is approved. A missing required preview is a blocker, not approval. Reverify after revisions.

Apply [delivery](references/delivery.md) for separate explicit commit, push and PR authorizations, each tied to the actual content/target. Recheck live eligibility and remote state at delivery. No automatic merge, direct issue closure, progress/delivery state projection or release publication. Report actual CI/PR status, including pending checks; implementation verified locally is not delivered software.

## Resume and completion

Keep minimal ticket-local scratch state as described in [delivery](references/delivery.md). On resume re-read live issue, approved sources, branch/diff, relevant evidence and approvals; stale content or changed inputs reopen only affected gates. Never repeat an already completed authorized remote operation without reconciliation. Stop after the selected ticket, even if other work is runnable. If native subagents or required tools are unavailable, disclose the limitation and follow the degraded path in agent delegation; never claim an independent review occurred when it did not.
