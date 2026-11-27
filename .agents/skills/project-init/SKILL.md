---
name: project-init
description: Set up Project Toolkit conventions in a new or existing application project while preserving its instructions, documentation, and tracker configuration.
disable-model-invocation: true
---

# Project Toolkit setup

Run on explicit request from the application project. Discuss proposed changes with the user in French unless the project or user requests another language.

1. Locate the actual application repository root. Read `AGENTS.md` and its referenced instructions, existing `docs/agents/`, the Git remote, and any tracker, triage, domain, and hook configuration. Reuse the project's canonical paths. Ask which repository to use if the remote or tracker is ambiguous, especially in a fork.
2. Propose only the missing conventions and show the exact files or settings they affect. For a project with no equivalent, use `AGENTS.md` to link to `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md`, and `docs/agents/domain.md` as applicable. Extend existing sections in place and preserve project-specific text, labels, paths, and ownership rules.
3. For GitHub Issues, confirm the target owner and repository with read-only `gh` commands. Record the existing tracker method, native issue dependencies and sub-issues, and the existing readiness label. If the project has no readiness label, propose `ready-for-agent`. For planning, verify the configured GitHub agent can query and update the intended issues, milestones, and Project when authorized. Record unavailable capabilities for the planning handoff. If needed, propose a GitHub agent or label configuration explicitly. Any GitHub write, including creating a label, requires explicit approval for that action.
4. Record the existing domain layout. For a single context use the root `GLOSSARY.md` and `docs/adr/` as defaults. Reuse `GLOSSARY-MAP.md` and context-specific paths when already established. Leave glossary and ADR creation to domain modeling when terms or decisions are agreed.
5. If the user wants Impeccable hooks, check existing project and plugin hooks. With the Codex plugin, use its bundled hooks and Codex's hook review. With a local skills installation, locate the installed `impeccable/SKILL.md` and, after approval, use its bundled launcher with `hooks on` from the project root. Use `sh` with the Unix launcher and the `.cmd` launcher on Windows. Show any duplicate or conflicting entries and preserve unrelated hooks. Review resulting changes and any skipped configuration.
6. Apply only the approved edits to the target project. Verify the paths, repo identity, label and hook status that were in scope. A repeated setup should leave an already configured project unchanged. Report what changed and any open prerequisites without automatically starting a workflow, committing, pushing, or publishing.
