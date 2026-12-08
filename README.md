<div align="center">

# Project Toolkit Skills

**From software idea to verified, human-governed ticket implementation.**

A collection of reusable agent workflows for scoping, designing, architecting, planning, implementing, and reviewing software projects.

[![Distribution checks](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml/badge.svg?branch=main)](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml)
[![Agent](https://img.shields.io/badge/Agent-Codex-24292f)](https://developers.openai.com/codex/)
[![Skills](https://img.shields.io/badge/Toolkit-9%20skills-0969da)](#skill-catalog)

[Quick start](#quick-start) · [Skill catalog](#skill-catalog) · [How it works](#how-it-works) · [Maintenance](#maintenance)

</div>

## Why Project Toolkit?

Coding agents are useful for implementation, but they still need a clear product scope, validated design, and actionable requirements. Project Toolkit provides the workflows that turn an idea into those inputs, without letting the agent silently make product decisions or start implementing prematurely.

- **Human-controlled decisions:** explicit review gates for scope, UX, architecture, and planning.
- **Traceable deliverables:** stable feature IDs and machine-readable contracts connect decisions across stages.
- **Incremental delivery:** define the functional MVP independently of software releases, then plan realistic SemVer deliveries.
- **Existing-project friendly:** reuse approved decisions, documentation, tracker settings, and established conventions.
- **Reproducible distribution:** pinned external skills, packaged validators, and CI checks for both installation methods.

## Quick start

> [!NOTE]
> The installation commands target the generated `distribution` branch. They will work once the first approved distribution is published. Until then, `main` contains the source skills, not the complete installable bundle. See [publication](#publish-a-version).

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
Use project-bootstrap to prepare the development harness.
Use project-development to implement approved GitHub issue #42.
Use project-review to independently review issue #42.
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
    E -->|Reviewed plan and tickets| F["Bootstrap · project-bootstrap"]
    F --> G["Implement one ticket · project-development"]
    G <-->|Review and bounded repair| H["Review · project-review"]
    H --> I["Verified local changes · human integration gate"]
```

Each stage starts on request, reuses approved upstream decisions, and produces artifacts for the next stage. `structure-project` supports functional documentation directly or through scoping. The architecture workflow also supports scopes with an approved no-UI justification.

**Planning is not implementation.** Approving a document or a design does not approve commits, pushes, GitHub publication, implementation, or delivery. Git and tracker writes follow separate authorization rules.

## Skill catalog

The nine first-party skills live in [`.agents/skills/`](.agents/skills/). Each skill folder has a `SKILL.md` entry point and, where needed, references, schemas, and validation scripts.

| Skill | When to use it | Key outputs |
| :--- | :--- | :--- |
| [`project-init`](.agents/skills/project-init/SKILL.md) | Set up a new or existing application repository | `AGENTS.md` conventions, tracker and domain documentation setup |
| [`project-scoping`](.agents/skills/project-scoping/SKILL.md) | Define an MVP or functional evolution | Approved functional scope, modules, feature cards, backlog |
| [`project-ux`](.agents/skills/project-ux/SKILL.md) | Design the approved user experience | Interactive HTML mockups, `UX-SUMMARY.md`, `UX-CONTRACT.json`, design system where applicable |
| [`project-architecture`](.agents/skills/project-architecture/SKILL.md) | Turn scope and UX into technical decisions | Architecture, technical design, ADRs where needed, architecture contract |
| [`project-planning`](.agents/skills/project-planning/SKILL.md) | Prepare implementation and delivery | `ROADMAP.md`, planning contract, reviewed GitHub issues and release plan |
| [`project-bootstrap`](.agents/skills/project-bootstrap/SKILL.md) | Prepare or audit the development harness | Reproducible commands, test environment, verification evidence |
| [`project-development`](.agents/skills/project-development/SKILL.md) | Implement one explicitly approved ticket | Local ticket context, scoped changes, tests, review evidence |
| [`project-review`](.agents/skills/project-review/SKILL.md) | Independently review a ticket | Acceptance traceability, findings and verdict |
| [`structure-project`](.agents/skills/structure-project/SKILL.md) | Preview, apply, or audit functional documentation | Canonical documentation, catalogue, structural validation |

### Development workflow

Invoke `project-development` in the same Codex chat used for the planning skills, with an approved issue number or ticket key. It checks the existing planning contract and source digests, then verifies live tracker readiness. It uses test-first implementation and may delegate exploration or coding to native subagents; a fresh reviewer is required for verification. If delegation is unavailable, invoke `project-review` from a separate session that did not implement the ticket. The bundled context script is read-only and does not prove remote readiness. `project-bootstrap` is optional when an existing application already has a verified harness. Foundation tickets can establish missing checks under the development workflow.

This first development workflow is intentionally sequential: one ticket, no custom agent configuration, no automatic commits, pushes, issue closure, release or deployment. Separate authorization is required for Git and tracker writes. Release orchestration and parallel execution are future work.

### What you get

The workflows keep the product requirements, design evidence, technical decisions, and release plan distinct. Functional features retain their identity as they evolve, while contracts help downstream agents trace work to approved requirements. Deliverables stay in the application workspace, using existing canonical documentation paths rather than creating duplicate document trees.

### Included external skills

The distributed toolkit combines its own workflows with pinned upstream skills covering discovery, domain modeling, frontend design, design critique, software architecture, engineering practices, research, and ticket design.

| Upstream project | Role in the toolkit |
| :--- | :--- |
| [Matt Pocock Skills](https://github.com/mattpocock/skills) | Discovery, domain modeling, codebase design, research, prototyping, tickets |
| [Magnus919 Agent Skills](https://github.com/magnus919/agent-skills) | Architecture and engineering specialties |
| [Anthropic Skills](https://github.com/anthropics/skills) | Frontend design |
| [Anthropic Knowledge Work Plugins](https://github.com/anthropics/knowledge-work-plugins) | Design critique and design-system management |
| [GitHub Awesome Copilot](https://github.com/github/awesome-copilot) | README authoring |
| [Impeccable](https://github.com/pbakaus/impeccable) | Visual quality and design refinement |

See [`skills-lock.json`](skills-lock.json) for the exact upstream paths, commits, and content hashes. All direct workflow dependencies are included; some imported skills refer to additional upstream specialties for separate tasks.

## Updating and configuration

**Skills CLI:** repeat the installation command to refresh the collection and include new skills. Review local customizations before replacing installed files. Replace `distribution` with `vX.Y.Z` to install a specific published version.

**Codex plugin:** refresh the marketplace and installed plugin, then start a new session:

```bash
codex plugin marketplace upgrade project-toolkit-skills
```

Register the marketplace with `--ref vX.Y.Z` to pin a specific published version.

### Runtime requirements

- Python 3 for the packaged validators.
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
python -B .agents/skills/project-development/tests/test_context.py
```

The [distribution workflow](.github/workflows/distribution.yml) restores pinned imports, assembles the shared skills tree, checks repeated Skills CLI installation without overwriting existing project conventions, and verifies Codex plugin installation. It runs tests against installed copies and archives the verified bundle as an Actions artifact on ordinary pushes and pull requests.

### Publish a version

After approval, dispatch **[Project Toolkit distribution](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml)** from `main` with the chosen SemVer (without the `v` prefix). The workflow adds the version to the generated plugin manifest and publishes the tested bundle to `distribution` together with its `vX.Y.Z` tag. The publication job requires write access to those refs. Both installation methods can target the same branch or tag.

## Feedback

Report bugs, suggest improvements, or discuss workflow changes through [GitHub Issues](https://github.com/val-brlt/project-toolkit-skills/issues). For repository-specific agent conventions, see [`AGENTS.md`](AGENTS.md).
