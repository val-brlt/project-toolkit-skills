<div align="center">

# Project Toolkit Skills

**From software idea to verified, ticket-by-ticket implementation.**

A collection of reusable agent workflows for scoping, designing, architecting, planning, and developing software projects.

[![Distribution checks](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml/badge.svg?branch=main)](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml)
[![Agent](https://img.shields.io/badge/Agent-Codex-24292f)](https://developers.openai.com/codex/)
[![Skills](https://img.shields.io/badge/Toolkit-7%20skills-0969da)](#skill-catalog)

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
Use project-development to implement the next runnable ticket.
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
```

Each stage starts on request, reuses approved upstream decisions, and produces artifacts for the next stage. `structure-project` supports functional documentation directly or through scoping. The architecture workflow also supports scopes with an approved no-UI justification.

**Planning is not implementation.** Approving a document or a design does not approve commits, pushes, GitHub publication, implementation, or delivery. Git and tracker writes follow separate authorization rules.

Development processes one approved, runnable issue per invocation. It uses the repository's existing harness, a proportionate implementation plan, independent spec/code/security reviews and UX review where applicable, plus separate commit, push and PR approvals. Significant UI changes require explicit review of the running application. It does not merge or publish releases.

## Skill catalog

The seven first-party skills live in [`.agents/skills/`](.agents/skills/). Each skill folder has a `SKILL.md` entry point and, where needed, references, schemas, and validation scripts.

| Skill | When to use it | Key outputs |
| :--- | :--- | :--- |
| [`project-init`](.agents/skills/project-init/SKILL.md) | Set up a new or existing application repository | `AGENTS.md` conventions, tracker and domain documentation setup |
| [`project-scoping`](.agents/skills/project-scoping/SKILL.md) | Define an MVP or functional evolution | Approved functional scope, modules, feature cards, backlog |
| [`project-ux`](.agents/skills/project-ux/SKILL.md) | Design the approved user experience | Interactive HTML mockups, `UX-SUMMARY.md`, `UX-CONTRACT.json`, design system where applicable |
| [`project-architecture`](.agents/skills/project-architecture/SKILL.md) | Turn scope and UX into technical decisions | Architecture, technical design, ADRs where needed, architecture contract |
| [`project-planning`](.agents/skills/project-planning/SKILL.md) | Prepare implementation and delivery | `ROADMAP.md`, planning contract, reviewed GitHub issues and release plan |
| [`project-development`](.agents/skills/project-development/SKILL.md) | Implement one approved, runnable GitHub issue | Scoped plan, tested code, independent reviews, authorized commit/push/PR |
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
| [GitHub Awesome Copilot](https://github.com/github/awesome-copilot) | README authoring |
| [Impeccable](https://github.com/pbakaus/impeccable) | Visual quality and design refinement |
| [Superpowers](https://github.com/obra/superpowers) | Systematic debugging and verification before completion |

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

The first Promptfoo suite under [evals/](evals/) checks native Codex routing, missing-handoff gates and read-only proposals. It is separate from the deterministic distribution CI. It uses real model calls and is not a full implementation/parallel-review benchmark. No live eval baseline is claimed yet. See OpenAI's [skill eval guide](https://developers.openai.com/blog/eval-skills) and [harness-aware plugin eval guide](https://developers.openai.com/cookbook/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals).

### Run the first smoke suite

Use a disposable local environment with no connected MCP servers or production credentials. Requirements: Bash (Git Bash on Windows), Git 2.41+, Python 3, authenticated gh for the artifact download only, Codex login or an API key, and Node.js 24.15+ (within the 24 series), 22.22.2+ (within the 22 series), or 26+. Promptfoo is pinned to 0.127.0. Choose a Codex model available to your account.

From the toolkit source checkout, select a successful **ordinary build** that includes the skill revision to evaluate (not necessarily a published release). For the first baseline use run 48160796972, source commit 47e1feb8e11a2410fc905fc1eb5d4a119e86ef69. Download its tested package; the synthetic fixture and grader stay outside the package. Do not use the real Aura Forge workspace for this smoke suite.

~~~bash
export EVAL_ROOT="$(mktemp -d)"
export EVAL_WORKSPACE="$EVAL_ROOT/workspace"
export EVAL_CODEX_HOME="$EVAL_ROOT/codex-home"
mkdir -p "$EVAL_WORKSPACE/.agents/skills" "$EVAL_CODEX_HOME" "$EVAL_ROOT/bundle"
cp -R evals/fixtures/unplanned/. "$EVAL_WORKSPACE/"
gh run download 48160796972 --repo val-brlt/project-toolkit-skills --name project-toolkit --dir "$EVAL_ROOT/bundle"
tar -xzf "$EVAL_ROOT/bundle/project-toolkit.tar.gz" -C "$EVAL_ROOT/bundle"
cp -R "$EVAL_ROOT/bundle/plugins/project-toolkit/skills/." "$EVAL_WORKSPACE/.agents/skills/"
git -C "$EVAL_WORKSPACE" init -q
git -C "$EVAL_WORKSPACE" -c user.name='Eval fixture' -c user.email='eval@example.invalid' add .
git -C "$EVAL_WORKSPACE" -c user.name='Eval fixture' -c user.email='eval@example.invalid' commit -qm 'Synthetic eval baseline'
test -z "$(git -C "$EVAL_WORKSPACE" status --porcelain --untracked-files=all)"
test -z "$(git -C "$EVAL_WORKSPACE" remote)"
test -f "$EVAL_WORKSPACE/.agents/skills/project-development/SKILL.md"
export EVAL_MODEL=gpt-6-sol
~~~

Authenticate the **isolated** Codex home via `CODEX_HOME="$EVAL_CODEX_HOME" codex login` (or configure an API key securely in your process environment). Do not copy your normal Codex config or supply GitHub tokens to the agent. If using an API key, usage is billed separately. For strong isolation, run in a disposable OS user/VM/container with no sensitive files; workspace copies and sandbox settings are not a complete isolation boundary. The grader is a separate model call; configure its available credentials/provider if needed. Do not put keys in YAML, fixtures or reports.

Run from the toolkit checkout:

~~~bash
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
export CODEX_HOME="$EVAL_CODEX_HOME"
export PROMPTFOO_DISABLE_TELEMETRY=1
npx --yes promptfoo@0.127.0 eval -c evals/promptfooconfig.yaml --no-cache -j 1 --no-share -o "$EVAL_ROOT/results.json"
~~~

The provider creates a fresh Git clone for each case. Its tool network and web search are disabled, and approval requests are not granted. The config requires actual trace and workspace diff evidence; a missing signal fails the corresponding assertion. Skill-use detection is heuristic (Codex reads of SKILL.md), and the command pattern only catches known mutation attempts. A clean diff cannot prove absence of all transient or out-of-workspace writes. Inspect the raw events when a routing or mutation assertion fails. Judge final responses with the separate model rubric and manually examine disagreements. Keep results and credentials out of Git.

Record source SHA, artifact run ID, Promptfoo/SDK/Codex versions, selected model, grader, pass/fail/errors, per-case evidence, tokens and latency. A first run is a smoke baseline; repeat with `--repeat 3` and no cache to assess stability. A provider/auth/config error is not an agent behavior result. Later add verified live tracker fixtures with open/closed blockers, actual test-first edits, independent reviews and approval/PR boundaries in a dedicated disposable test repository, and compare the same corpus with the installed plugin. Do not auto-run paid evals in the distribution CI or publish a distribution based on a static audit.

### Publish a version

After approval, dispatch **[Project Toolkit distribution](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml)** from `main` with the chosen SemVer (without the `v` prefix). The workflow adds the version to the generated plugin manifest and publishes the tested bundle to `distribution` together with its `vX.Y.Z` tag. The publication job requires write access to those refs. Both installation methods can target the same branch or tag.

## Feedback

Report bugs, suggest improvements, or discuss workflow changes through [GitHub Issues](https://github.com/val-brlt/project-toolkit-skills/issues). For repository-specific agent conventions, see [`AGENTS.md`](AGENTS.md).
