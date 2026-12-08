---
name: project-development
description: Implement one explicitly selected approved ticket with traceable context, incremental tests, bounded repair and independent review.
disable-model-invocation: true
---

# Project Development

Run only on explicit request in the application repository. French for user-facing exchanges; English for machine fields. Act as the main Codex session's workflow orchestrator. Skills carry methods; use native subagents only when useful. No custom agents or external orchestrator required.

Read [execution rules](references/execution.md) before starting. Never redesign approved scope, UX or architecture, create a competing backlog, change delivery status, or commit, push, merge, publish, close issues or change tracker fields without separate explicit authorization. Authorization to develop a ticket covers only its scoped implementation and safe local verification.

## A. Discover and gate

Locate actual target repo, git remote, AGENTS.md, canonical DOCS_ROOT, approved PLANNING-CONTRACT.json, source contracts and existing harness reference. Inspect git status and existing scratch state. Confirm exact selected ticket (issue number or TICKET key); if user asks for next ticket, list candidates and ask them to select/authorize one, not an entire release. Use the configured GitHub agent for read-only tracker discovery. Resolve the installed skill directory and run from target root:

`python "<skill-dir>/scripts/ticket_context.py" <planning-contract> --docs-root <DOCS_ROOT> --ticket <key-or-issue-number>`

This produces a deterministic local handoff, not proof of remote readiness. Validate actual approval evidence and source contracts with their existing validators; verify the exact target repository, open issue and ticket marker, approved wording/criteria and milestone, configured readiness label, native open blockers, planned internal/external prerequisites (closed with actual integration evidence), claims and conflicts. Never infer readiness from a label or a closed issue alone. Unavailable evidence, changed source, invalid contract, unresolved dependency, missing permission or scope mismatch blocks implementation. Route design/product changes to their owning phase and re-plan affected tickets.

Read the harness reference; for missing prerequisites stop and recommend project-bootstrap, except for an explicitly selected approved foundation ticket that establishes those prerequisites. Record current HEAD, pre-existing changes, plan digest and source digests in scratch before editing.

## B. Context and implementation plan

Create a bounded ticket context under the scratch path defined in the execution reference. Resolve selected stable refs to canonical feature cards, UX summary/contract and approved mockup(s) or no-UI exception, architecture/ADRs, interfaces, existing code and acceptance criteria. Read additional context only as needed. Do not copy entire documentation trees. Map each criterion to a planned behavioral test/check. Identify affected files, risk and commands. Present concise plan; ask only for consequential decisions or scope expansion. Baseline verification: record actual failures before edits.

For extensive exploration, optionally delegate a read-only task to a native explorer. For complex coding, optionally use a native worker; only one writer at a time for this ticket. Main agent may implement directly. Pass explicit context paths, acceptance criteria, applicable constraints, workspace and allowed scope. Ask subagents to load the relevant installed technical skills (e.g. programming-principles, backend-engineering, secure-software-engineering, frontend-design or impeccable), checking that they are present. Their recommendations cannot override the approved design or authorization boundaries. If delegation is unavailable, implement in the main session; never represent it as a separate worker.

## C. Implement incrementally

Use the approved worktree/branch or an isolated clean workspace. Do not switch a dirty checkout or discard pre-existing changes. Request approval for new branch/worktree operations if needed. Implement only the selected ticket. Use the test-first method in the execution reference: one observable behavior at a time, expected failing test, minimum change, passing test, refactor and regression check. Document justified alternatives for tasks where a failing behavioral test is not meaningful. Keep actual evidence, including failures. Do not edit approved contracts, weaken tests, add unrelated changes or use production secrets.

## D. Verify and independently review

Run targeted and mandatory harness checks; record commands, working directories, exit status, test counts and failures. Recheck all acceptance criteria, approved design and source digests. Review actual scoped diff and untracked files. Use the project-review procedure (read the sibling SKILL.md) as the review phase authorized by this development request; delegate to a fresh native subagent if supported. Give original approved context and actual changes, not just implementer summary. Reviewer does not edit. If independent review is unavailable, stop at awaiting_independent_review and invite a fresh session to invoke project-review; never relabel self-review as independent.

Address blocking findings in the same scope, rerun affected checks and mandatory checks and request renewed independent review of the final change set. At most two repair rounds after the initial review; unresolved blockers stop. If source approval, scope, baseline or diff changes materially, revalidate and re-review. No blanket success from an agent's assertion.

## E. Handoff and resume

Write a local execution record with evidence and status per the execution reference. Report exact scope, diff, tests, acceptance evidence, reviewer findings, limitations and unrelated changes. Do not claim verified if required checks or independent review are missing. Integration and delivery are separate; obtain separate authorization for commit, push, PR/merge and tracker operations. Do not close the issue merely because local tests pass.

On resume, compare stored HEAD, plan digest, source digests and current scoped changes; reconcile real tracker state and rerun invalidated checks. Preserve previous evidence, stop on conflict, and do not silently overwrite prior work. No automatic progression to another ticket.

