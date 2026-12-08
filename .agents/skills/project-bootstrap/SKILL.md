---
name: project-bootstrap
description: Prepare or audit the approved application's reproducible development and verification environment before implementing tickets.
disable-model-invocation: true
---

# Project Bootstrap

Run only on explicit request in the application repository. Communicate in French by default; keep technical identifiers in English. Do not initialize the toolkit source repository by mistake. Reuse project-init conventions. This phase owns the development harness, not product decisions, feature implementation or release.

1. Locate repository root, DOCS_ROOT, AGENTS.md, approved architecture/ADRs and planning contract. Check git status, existing build/test scripts, CI, dependencies, runtime versions, local services and secrets policy. Do not overwrite unrelated changes. Verify the approved inputs using their existing validators; stop on conflicts or missing approval. An existing project may already have the necessary harness.
2. Propose a minimal reproducible harness matching the approved stack: install/setup, local start, isolated test data, unit/integration tests, applicable browser/E2E checks, lint, typecheck, build, architecture/security checks, and CI. Prefer existing package scripts or task runners over imposing Make, Docker or a new stack. Document applicable commands, working directories, prerequisites and safe test environments; justify non-applicable checks. Never use production data, credentials or destructive migrations for validation.
3. Identify foundation tickets in the approved plan. If this work implements a planned ticket, route it through project-development (its foundation path); do not silently fulfill it here. For standalone harness setup, present exact proposed files/commands, dependency or network access, and risks. Obtain explicit approval of the setup scope before modifying files or installing dependencies. No commit, push, tracker write, or publication without separate authorization.
4. Apply only approved setup changes, preserving existing conventions. Use relevant installed platform-engineering, programming-principles or secure-software-engineering skills when needed, subject to these restrictions. Run safe verification commands and a small real smoke test in the intended environment. A test runner with zero tests is not proof of working tests. Do not hide failures or weaken checks.
5. Produce or update one canonical harness reference (default docs/agents/development.md, reuse existing equivalent), following [development reference](references/development.md). Link it from AGENTS.md only with approved changes. Record actual commands, results, limitations, and environment assumptions; keep secrets out. Report whether the harness can execute a normal ticket. On re-entry, verify rather than regenerate. If a necessary command fails or is unavailable, state the blocker and route it to a foundation ticket or approved setup.

Report scoped diff, actual checks, pending work and requested authorizations. Stop; do not begin product development automatically.

