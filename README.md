<div align="center">

# Project Toolkit Skills

**From software idea to verified delivery and maintenance.**

A collection of reusable agent workflows for scoping, designing, architecting, planning, developing, releasing, deploying, and maintaining software projects.

[![Distribution checks](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml/badge.svg?branch=main)](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml)
[![Agent](https://img.shields.io/badge/Agent-Codex-24292f)](https://developers.openai.com/codex/)
[![Skills](https://img.shields.io/badge/Toolkit-10%20skills-0969da)](#skill-catalog)

[Quick start](#quick-start) · [Skill catalog](#skill-catalog) · [How it works](#how-it-works) · [Maintenance](#maintenance)

</div>

## Why Project Toolkit?

Coding agents are useful for implementation, but they still need a clear product scope, validated design, and actionable requirements. Project Toolkit provides the workflows that turn an idea into those inputs, then implement approved tickets without letting the agent silently make product decisions or bypass review gates.

- **Human-controlled decisions:** explicit review gates for scope, UX, architecture, and planning.
- **Traceable deliverables:** stable feature IDs and machine-readable contracts connect decisions across stages.
- **Incremental delivery:** define the functional MVP independently of software releases, then plan realistic SemVer deliveries.
- **Existing-project friendly:** reuse approved decisions, documentation, tracker settings, and established conventions.
- **Reproducible distribution:** pinned external skills, packaged validators, and CI checks for both installation methods.

## Quick start

> [!NOTE]
> The installation commands target the latest approved `distribution` branch. `main` contains source skills, not the complete installable bundle; new source changes become available after an approved [publication](evals/README.md#publish-a-version).

Choose **one** installation method per Codex environment to avoid duplicate skills and hooks.

### Option 1 — Skills CLI

**Requirements:** Git and Node.js 22.20 or later. Run from your application project root:

```bash
npx skills@latest add https://github.com/val-brlt/project-toolkit-skills/tree/distribution/plugins/project-toolkit/skills --skill "*" --agent codex
```

This installs the complete collection, including references, schemas, scripts, and external dependencies. Codex CLI, Desktop, and the VS Code extension can discover local skills under `.agents/skills/`.

For another agent, replace `codex` with a [supported agent identifier](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Agent-specific hooks, subagents, and other features depend on the client; the distribution is verified against Codex.

### Option 2 — Codex plugin

**Requirements:** Git and a Codex CLI version supporting Git marketplaces and `plugin add` (CI uses `0.163.0`).

```bash
codex plugin marketplace add val-brlt/project-toolkit-skills --ref distribution
codex plugin add project-toolkit@project-toolkit-skills
```

Start a new Codex session and select a skill from Project Toolkit. In Codex Desktop, restart after registering the marketplace and find Project Toolkit in Plugins. A checkout of the published branch also works as a [local repository marketplace](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually). Use the Skills CLI for the VS Code extension, which does not support native plugin installation.

### Start your first project

Open your application repository in Codex and ask it to use `project-init`. Review the proposed changes before applying them. Then start the workflow you need:

```text
Use project-init to configure this repository.
Use project-scoping to define the MVP for my application.
Use project-ux to design the approved scope.
Use project-architecture to review the technical architecture.
Use project-planning to turn the approved design into a release roadmap.
Use project-development to implement the next runnable ticket.
Use project-release to integrate PR #42.
Use project-release to prepare version 0.1.0.
Use project-release to publish the approved version 0.1.0.
Use project-deployment to prepare deployment of version 0.1.0 to staging.
Use project-deployment to deploy the approved version 0.1.0 to staging.
Use project-deployment to verify that staging deployment.
Use project-maintenance to audit project health or triage a reported bug.
```

These are separate requests, not a command to run every stage automatically. For an existing application, start at the relevant stage with its approved inputs. User-facing deliverables and review exchanges default to **French**; technical identifiers and machine-readable fields remain in English.

## How it works

```mermaid
flowchart TD
    A["Setup · project-init"] --> B["Scoping · project-scoping"]
    B <-->|Functional documentation| S["structure-project"]
    B -->|Approved scope| C["UX/UI · project-ux"]
    C -->|Approved UX| D["Architecture · project-architecture"]
    D -->|Approved architecture| E["Planning · project-planning"]
    E -->|Reviewed plan and tickets| F["Development · project-development"]
    F -->|Reviewed PR| G["Integration · project-release"]
    G -->|More tickets| F
    G -->|Version complete| H["Prepare and publish · project-release"]
    H -->|Published candidate, when deployment applies| I["Prepare, deploy, verify, recover · project-deployment"]
    I -->|Operational feedback| J["Audit and triage · project-maintenance"]
    J -->|New business requirements| B
    J -->|Changed UX| C
    J -->|Technical decisions| D
    J -->|New corrective work| E
    J -->|Existing approved runnable ticket| F
    J -->|Authorized operational recovery| I
```

Each stage starts on request, reuses approved upstream decisions, and produces artifacts for the next stage. `structure-project` supports functional documentation directly or through scoping. The architecture workflow also supports scopes with an approved no-UI justification.

**Planning is not implementation.** Approving a document or a design does not approve commits, pushes, GitHub publication, implementation, or delivery. Git and tracker writes follow separate authorization rules.

Development processes one approved, runnable issue per invocation. It uses the repository's existing harness, a proportionate implementation plan, independent spec/code/security reviews and UX review where applicable, plus separate commit, push and PR approvals. Significant UI changes require explicit review of the running application. It does not merge or publish releases. Release uses three explicit modes: integrate one verified PR, prepare an approved version at an exact candidate commit, and publish that candidate after separate authorization. It reuses existing checks and release tooling, reconciles actual delivery evidence, and does not deploy to production. Deployment uses four explicit modes: prepare, deploy, verify and rollback. It reuses approved environments and native pipelines, requires separate authorization per target and recovery action, and verifies actual operational delivery without imposing new infrastructure. A coupled publication/deployment pipeline requires the exact approved release candidate and distinct publication and deployment execution authorizations. Maintenance diagnoses, prioritizes and routes findings to the owning phase; it neither monitors continuously nor implements fixes. Every arrow above is a possible handoff, not automatic execution.

## Skill catalog

The ten first-party skills live in [`.agents/skills/`](.agents/skills/). Each skill folder has a `SKILL.md` entry point and, where needed, references, schemas, and validation scripts.

| Skill | When to use it | Key outputs |
| :--- | :--- | :--- |
| [`project-init`](.agents/skills/project-init/SKILL.md) | Set up a new or existing application repository | `AGENTS.md` conventions, tracker and domain documentation setup |
| [`project-scoping`](.agents/skills/project-scoping/SKILL.md) | Define an MVP or functional evolution | Approved functional scope, modules, feature cards, backlog, agreed domain glossary updates when needed |
| [`project-ux`](.agents/skills/project-ux/SKILL.md) | Design the approved user experience | Interactive HTML mockups, `UX-SUMMARY.md`, `UX-CONTRACT.json`, design system where applicable |
| [`project-architecture`](.agents/skills/project-architecture/SKILL.md) | Turn scope and UX into technical decisions | Architecture, technical design, ADRs where needed, architecture contract |
| [`project-planning`](.agents/skills/project-planning/SKILL.md) | Prepare implementation and delivery | `ROADMAP.md`, planning contract, reviewed GitHub issues and release plan |
| [`project-development`](.agents/skills/project-development/SKILL.md) | Implement one approved, runnable GitHub issue | Scoped plan, tested code, independent reviews, authorized commit/push/PR |
| [`project-release`](.agents/skills/project-release/SKILL.md) | Integrate a reviewed PR, prepare or publish an approved version | Verified merge, release candidate, authorized publication, delivery evidence |
| [`project-deployment`](.agents/skills/project-deployment/SKILL.md) | Prepare, deploy, verify or recover an approved version in one environment | Reviewed deployment plan, authorized execution, operational verification and recovery evidence |
| [`project-maintenance`](.agents/skills/project-maintenance/SKILL.md) | Audit, triage, diagnose incidents, assess dependencies, debt and optimization | Evidence-backed findings and reviewed handoff |
| [`structure-project`](.agents/skills/structure-project/SKILL.md) | Preview, apply, or audit functional documentation | Canonical documentation, catalogue, structural validation |

### What you get

The workflows keep the product requirements, design evidence, technical decisions, and release plan distinct. Functional features retain their identity as they evolve, while contracts help downstream agents trace work to approved requirements. Deliverables stay in the application workspace, using existing canonical documentation paths rather than creating duplicate document trees.

### Included external skills

The distributed toolkit combines its own workflows with pinned upstream skills covering discovery, domain modeling, frontend design, design critique, software architecture, engineering practices, research, ticket design, test-driven development, debugging, and verification.

| Upstream project | Role in the toolkit |
| :--- | :--- |
| [Matt Pocock Skills](https://github.com/mattpocock/skills) | Discovery, domain modeling, codebase design, research, prototyping, tickets, TDD and two-axis code review |
| [Magnus919 Agent Skills](https://github.com/magnus919/agent-skills) | Architecture and engineering specialties |
| [Anthropic Skills](https://github.com/anthropics/skills) | Frontend design |
| [Anthropic Knowledge Work Plugins](https://github.com/anthropics/knowledge-work-plugins) | Design critique and design-system management |
| [Impeccable](https://github.com/pbakaus/impeccable) | Visual quality and design refinement |
| [Superpowers](https://github.com/obra/superpowers) | Systematic debugging and verification before completion |

See [`skills-lock.json`](skills-lock.json) for the exact upstream paths, commits, and content hashes. The lock includes 30 external skills: workflow dependencies and selected architecture specialties reached through those dependencies. Load applicable guidance only; some imported skills refer to further upstream specialties that are not bundled. Standalone README authoring and skill-authoring utilities are outside the bundled application workflows and can be installed separately when needed.

## Updating and configuration

**Skills CLI:** repeat the installation command to refresh the collection and include new skills. Review local customizations before replacing installed files. Replace `distribution` with `vX.Y.Z` to install a specific published version.

**Codex plugin:** refresh the marketplace and installed plugin, then start a new session:

```bash
codex plugin marketplace upgrade project-toolkit-skills
```

Register the marketplace with `--ref vX.Y.Z` to pin a specific published version.

### Runtime requirements

- Python 3 for the packaged validators.
- Native Codex subagents for independent development reviews; when unavailable, the workflow reports the missing review capability rather than claiming independence. Development uses the application project's existing runtime and test/browser tools.
- An authenticated `gh` CLI or the application project’s configured GitHub agent for tracker operations, with access to the intended repository and Project.
- Impeccable may download its pinned engine on first use. Review bundled hooks via `/hooks` in Codex CLI or Desktop settings. For a local skills installation, `project-init` can help enable project hooks on request. Check existing Impeccable hook entries before switching installation methods.

## Repository layout

```text
main/                                  # Source and maintenance
  .agents/skills/                      # First-party skills and validators
  .agents/plugins/marketplace.json      # Marketplace manifest
  plugins/project-toolkit/              # Codex manifest and hooks
  skills-lock.json                     # Pinned external skills
  .github/workflows/distribution.yml    # Build, verification, publication
  docs/agents/                         # Repository conventions

distribution/                          # Generated at publication
  .agents/plugins/marketplace.json      # Marketplace manifest
  plugins/project-toolkit/              # Complete plugin, including skills/
```

## Maintenance

### Restore or update dependencies

Run from the source checkout in a POSIX shell. Restore locked imports in an isolated workspace rather than overwriting the first-party skill tree:

```bash
mkdir -p .scratch/toolkit-dependencies
cp skills-lock.json .scratch/toolkit-dependencies/
cd .scratch/toolkit-dependencies
npx skills@1.9.1 install --frozen-lockfile --agent codex
```

To update a dependency, run `npx skills@1.9.1 update --project <skill>` in that workspace, or use `skills add` with an explicit new commit and skill path. For a renamed entry, pass the matching `--rename` when re-adding it. Review upstream changes and the lockfile diff before copying the lockfile back. Verify the updated lockfile in a clean directory.

### Verify the toolkit

Run the first-party contract suites from the source checkout:

```bash
python -B .agents/skills/project-scoping/tests/test_contracts.py
python -B .agents/skills/project-planning/tests/test_contract.py
```

The [distribution workflow](.github/workflows/distribution.yml) restores pinned imports, assembles the shared skills tree, checks repeated Skills CLI installation without overwriting existing project conventions, and verifies Codex plugin installation. It runs tests against installed copies and archives the verified bundle as an Actions artifact on ordinary pushes and pull requests.

## Behavioral evals (opt-in)

The Promptfoo suite evaluates real Codex skill routing and workflow behavior separately from distribution CI. The initial development evaluation campaign includes a **5/5** offline smoke baseline, live tracker and implementation scenarios, review/correction and manual delivery-gate checks. See the detailed limitations and historical results below; strict post-correction independence has not been revalidated. Release, deployment and maintenance workflows have not been behaviorally evaluated.

See [evals/README.md](evals/README.md) for setup, execution, isolation, results and limitations.

## Feedback

Report bugs, suggest improvements, or discuss workflow changes through [GitHub Issues](https://github.com/val-brlt/project-toolkit-skills/issues). For repository-specific agent conventions, see [`AGENTS.md`](AGENTS.md).
