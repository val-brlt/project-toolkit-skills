# Agent-ready repository guidance

The goal of setup is to make the repository discoverable and its actual capabilities understandable to coding agents. Setup records the baseline and gaps; it does not design the architecture, install tools, implement CI, or execute tickets.

## 1. Discover the existing environment

Inspect relevant existing instructions (including applicable nested `AGENTS.md` files), README and developer docs, manifests and lockfiles, task runners, CI workflows, environment examples, test configuration and source layout. Prefer the repository's existing conventions and executable entry points to new wrappers. Distinguish current implementation from an approved target architecture or proposed tooling.

For each relevant capability, record its source and one of these evidence states:

- **Verified**: the exact safe command was executed in the relevant environment and its outcome is known.
- **Inspected only**: a command, configuration or capability exists in the source, but was not executed or confirmed operational.
- **Pending**: the capability is missing, unresolved or unavailable; record the reason or dependency, not an invented command.
- **Not applicable**: record a brief justification based on the actual project.

Read-only discovery is the default. Do not install dependencies, start services, mutate data, run migrations, change CI or security settings, or access production systems during setup without explicit authorization. Never copy secrets, tokens, private environment values or production data into agent instructions. Do not run a command solely to label it verified if it would be unsafe, disruptive or outside the approved setup scope.

## 2. Make context progressively discoverable

Use `AGENTS.md` as a short map, not a duplicate manual. Preserve existing instructions and their precedence, including local/nested rules. Link only to actual authoritative files (or files being created in the approved setup). Keep existing canonical paths rather than moving documentation to match examples. Link to functional documentation, architecture/ADRs and the issue tracker where they exist and are relevant; do not create placeholder product documents.

Prefer linking to existing operational docs. When no equivalent exists and the repository has useful facts or concrete gaps to document, propose the smallest useful addition using these logical roles and default paths:

### `docs/agents/development.md` — running and observing the project

- Source map: main modules, entry points, applicable local instructions and links to canonical architecture or domain documentation.
- Prerequisites: supported runtimes, package managers and configuration sources; existing dependency installation/bootstrap commands.
- Safe local or test startup, shutdown and isolation requirements; sample configuration paths, service dependencies and known constraints.
- Test fixtures, seed/reset procedures, test identities and mocked services where applicable; never real credentials or production data.
- Existing ways to inspect logs, diagnose failures and access local UI/API or health endpoints.
- Existing test/build/check entry points, or links to their canonical instructions.

### `docs/agents/quality.md` — verifying work

- Existing quality commands and CI checks, their scope, prerequisites and source paths.
- Repository-specific test conventions, acceptance evidence, architecture constraints and available enforcement, security and UI/accessibility checks where applicable.
- Existing review, branch, PR and authorization conventions; link rather than duplicate tracker or other instructions.
- Known quality gaps and limitations. Do not present proposed controls as active requirements or successful checks.

Use concise sections in the repository's established language (French by default for new user-facing toolkit deliverables). Do not require both files when one existing document covers the relevant roles. If the repository is new and has no technical decisions or operational facts yet, defer the missing sections/files and report the prerequisites instead of inventing a stack or generating empty boilerplate. Avoid duplicating generic workflow rules that belong to installed skills.

## 3. Prepare the handoff

Show the proposed `AGENTS.md` links and any new or changed operational documents, the evidence states and material gaps. Identify the owner of the next action: architecture for unresolved technical decisions, planning for scheduling approved missing foundations, and development for implementing or verifying them. Do not automatically start any phase or add tracker items.

After approval, verify that links resolve and that commands and rules match their authoritative sources; disclose unexecuted checks. Re-entry should refresh only stale or newly known facts, preserve project-specific instructions, and avoid parallel sources of truth. A completed setup is not proof that the application runs, the harness is complete, or a ticket is development-ready.
