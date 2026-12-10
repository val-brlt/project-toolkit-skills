# Native agent delegation

Use Codex native subagents when the current client exposes them. Do not require custom TOML agent definitions, a second Codex window, an external orchestrator, background jobs or new dependencies. Inspect available tools instead of assuming tool names or agent types; use native worker/explorer/default roles when exposed and appropriate. Parent owns sequencing, decision gates, permissions and evidence. Track native session identity and its assigned mission; a role name or a final report alone is not proof of independent delegation. Subagents inherit environment and may inherit write/network permissions: a read-only brief is a behavioral constraint, not a sandbox guarantee. Use an actual read-only role/permission boundary when available.

## Task briefs

Give each agent only the relevant ticket, source links/IDs, working directory, pinned base and current scoped snapshot, constraints and allowed operations. Require factual outputs with file/line or acceptance references and actual command results. The parent checks returns against the diff and evidence.

| Mission | Scope and expected result |
| --- | --- |
| Explorer (optional) | Read-only map of relevant source, patterns, existing tests and risks. No edits. |
| Developer (one active owner) | Implement the approved plan in small slices; own code/test changes, safe local checks and affected operational docs. Report actual changes, failing/passing evidence and blockers. No commit/push/tracker writes or other authorization escalation. |
| Spec reviewer | Fresh independent context; compare ticket, approved sources and actual diff including untracked files. Report missing, incorrect, extra and regression behavior, citing acceptance/source and code. |
| Standards/code reviewer | Fresh independent context; compare diff with repository coding standards, architecture and applicable heuristics. Report concrete violations and distinguish judgment calls. |
| Security reviewer | Fresh independent context; inspect changed trust boundaries, auth, inputs, secrets, data and dependencies; use installed secure-software-engineering and existing tools. Report risk, evidence, applicability and limits. |
| UX reviewer | Fresh independent context when applicable; inspect actual running test/local UI against approved UX, design system and observable states. Report deviations, accessibility and evidence, not just source or screenshot impressions. |

## Role and round boundaries

- One native session, one mission throughout the ticket: a Developer session never becomes a reviewer; an Explorer or reviewer never becomes a Developer, even via follow-up or resume. Reuse an existing Developer only for its own implementation/correction work; if no Developer exists (including a candidate supplied at the review stage), spawn a distinct Developer after parent confirmation of a finding. Do not have a reviewer prepare or apply a fix or write its regression test.
- Before a review round, wait until the Developer has completed its work and is no longer editing. The parent records the snapshot and delegates each required axis to a distinct reviewer with a fresh context. Use the client's explicit fresh/non-forked context option when available; pass the task brief and approved inputs, not the Developer's conversation or earlier conclusions as authoritative evidence. Record the actual session identities and context mode. If fresh independent context cannot be established, report the limitation rather than certify independence.
- Reviewers do not edit production code, tests, branch, issue, settings or approvals. A safe read-only analysis or isolated check may be executed when permitted; do not run simultaneous checks that mutate shared fixtures, caches or ports. Coordinate access to a shared preview with the parent. They may propose a reproduction or correction, not perform it in the shared code.
- Parent waits for and reads each actual report, validates material findings against the pinned snapshot, and records the decision before delegating correction to the Developer. After edits, invalidate reviews whose inputs changed; use newly spawned independent reviewer sessions for those axes, not follow-ups of the previous reviewers. Each required axis must have evidence covering the final snapshot; reuse an unaffected result only when the parent verifies that all its reviewed inputs and scope are unchanged and records that justification. Otherwise rerun that axis. Do not let the Developer edit during a review round.

Record only concise review evidence in the existing ticket scratch space: round, native session identity, mission, snapshot identity, relevant commands/results, findings and limits, and parent disposition. No raw internal messages, new agent framework or mandatory report schema.

## Imported skill integration

Read the installed SKILL.md and necessary local references directly when no Skill invocation tool exists. Do not claim a tool invocation that did not occur. Follow project-specific rules first and do not install dependencies during a workflow.

- `tdd`: apply its test quality and red-green vertical slices at pre-agreed seams. The approved ticket/design and established conventions supply confirmed seams; clarify material uncertainty in the plan gate. Significant refactoring belongs in the scoped review/correction stage. `codebase-design` is already available for relevant vocabulary.
- `code-review`: supply the pinned base, current diff including untracked files, canonical ticket and repository standards up front. Preserve its separate Spec/Standards reports, fresh parallel contexts where available and smell heuristic baseline. Do not demand a new commit or duplicate setup interview to locate the spec. Parent evaluates blocking findings without merging the axes or treating smell heuristics as mandatory violations.
- `systematic-debugging`: apply root cause, evidence, hypothesis and focused fix techniques. Its upstream superpowers:test-driven-development cross-reference is intentionally fulfilled by the installed `tdd` method in this workflow; use `verification-before-completion` for fresh evidence. Do not install or activate an additional Superpowers orchestration system. Avoid diagnostic logging of secrets, personal data or production inputs; never mutate production to reproduce a problem.
- `verification-before-completion`: run actual relevant commands and verify the full output and exit status; use acceptance checklist and VCS evidence. Demonstrate red/green safely in the scoped environment rather than reverting user work or destructive edits to satisfy an example.
- `secure-software-engineering`, `impeccable`, `design-critique` and other existing skills provide domain expertise, not authority to change scope, auto-install tools or commit.

## Unavailable subagents or tools

If no native subagent tool is exposed, the orchestrator can implement serially and perform explicitly labeled self-checks, but these are not independent reviews. Offer a manual separate reviewer/session or actual available native facility for missing required review axes. Do not silently downgrade independence, mark the gate passed or create a PR claiming full readiness without the required evidence; stop for human decision on the blocked handoff. If only some parallelism is unavailable, run independent agents serially; independence matters more than simultaneity. Report exact missing capability and preserve completed work.
