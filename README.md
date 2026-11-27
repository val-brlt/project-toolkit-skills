# Project Toolkit Skills

Agent workflows for scoping, designing, architecting, and planning a software project. Each stage starts on request, reuses approved decisions, and gives the next stage reviewable deliverables.

| Stage | Skill | Deliverables |
| --- | --- | --- |
| Setup | [`project-init`](.agents/skills/project-init/SKILL.md) | Project-specific agent conventions and tracker setup |
| Scoping | [`project-scoping`](.agents/skills/project-scoping/SKILL.md) | Scope, modules, feature cards, and the functional backlog |
| UX/UI | [`project-ux`](.agents/skills/project-ux/SKILL.md) | Interactive HTML mockups, UX summary, and UX contract |
| Architecture | [`project-architecture`](.agents/skills/project-architecture/SKILL.md) | Architecture, technical design, ADRs as needed, and architecture contract |
| Planning | [`project-planning`](.agents/skills/project-planning/SKILL.md) | Roadmap, planning contract, and reviewed GitHub issues and release plan |
| Documentation | [`structure-project`](.agents/skills/structure-project/SKILL.md) | Functional document layout and validators for new and legacy projects |

The workflows keep scope, approval, implementation, and delivery separate. They preserve stable feature IDs, use existing documentation paths, and ask for approval at each stage's review gates. User-facing deliverables default to French. GitHub publication, commits, and pushes follow the project's authorization rules.

## Install

The commands below target the generated `distribution` branch. They become available when the first approved release has been published. Use one installation method per Codex environment to avoid duplicate skills and hooks.

### Skills CLI

Use Git and Node.js 22.20 or later. Run this command from the application project root.

```bash
npx skills@latest add https://github.com/val-brlt/project-toolkit-skills/tree/distribution/plugins/project-toolkit/skills --skill "*" --agent codex
```

The command installs the entire collection, including the references, schemas, and scripts. Codex CLI, Codex Desktop, and the Codex extension for VS Code can discover repository skills under `.agents/skills/`. For another agent, change `--agent codex` to a [supported identifier](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Agent-specific features, including hooks and subagent tooling, depend on the selected client.

Repeat the install command to update the full collection and pick up new skills. Before migrating from an older install, review any edits to the installed skill files you want to keep. To select a specific release, use `vX.Y.Z` in place of `distribution`.

### Codex plugin

Use Git and a Codex CLI version that supports Git marketplaces and `plugin add`. The workflow verifies against CLI `0.163.0`.

```bash
codex plugin marketplace add val-brlt/project-toolkit-skills --ref distribution
codex plugin add project-toolkit@project-toolkit-skills
```

Start a new Codex session and select a skill from the Project Toolkit plugin. In Codex Desktop, restart after registering the marketplace and look for Project Toolkit in Plugins. A checkout of the published branch is also usable as a [local repo marketplace](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually). Use Skills CLI for the Codex VS Code extension, which does not support native plugin installation.

Refresh a Git marketplace and its installed plugin with the command below, then start a new session. Register the marketplace with `--ref vX.Y.Z` to pin a specific release.

```bash
codex plugin marketplace upgrade project-toolkit-skills
```

### Initialize the application project

Open the application repository and ask Codex to use `project-init`, or select the plugin's setup skill. Review the proposed changes to `AGENTS.md`, tracker and triage conventions, and domain documentation paths. Projects with established conventions can keep their existing configuration. Open a workflow only when you are ready to use it. For example, ask Codex to use `project-scoping` with your idea or `project-planning` with approved scope, UX, and architecture.

The validators require Python 3. Workflows that read or publish to GitHub require an authenticated `gh` CLI or the project's configured GitHub agent and access to the intended repository and Project. Validators read packaged resources from the installed skill's directory. Workflows keep their inputs and deliverables in the application workspace.

Impeccable's launcher may download its pinned engine on first use. Review the bundled hooks in Codex CLI with `/hooks` or in Desktop settings. For a local skills install, `project-init` can help enable Impeccable's project hooks on request. Review any existing Impeccable hook entries before switching installation methods.

## Maintain and verify

[`skills-lock.json`](skills-lock.json) records every external skill's source, path, commit, and content hash. It includes Matt Pocock Skills, Magnus919 Agent Skills, Anthropic Skills and Knowledge Work Plugins, GitHub Awesome Copilot, and Impeccable. The collection includes all the Toolkit's direct workflow dependencies. Some imported skills refer to additional upstream specialties for separate tasks.

Restore the lockfile in a scratch directory when working on dependencies. Run these commands from the source checkout in a POSIX shell.

```bash
mkdir -p .scratch/toolkit-dependencies
cp skills-lock.json .scratch/toolkit-dependencies/
cd .scratch/toolkit-dependencies
npx skills@1.9.1 install --frozen-lockfile --agent codex
```

To update a dependency, run `npx skills@1.9.1 update --project <skill>` in that directory, or use `skills add` with an explicit new commit and skill path. For a renamed entry, pass the matching `--rename` when re-adding it. Review the upstream changes and the lockfile diff before copying the lockfile back. Recheck the new lockfile in a clean directory.

The [distribution workflow](.github/workflows/distribution.yml) restores the locked imports, assembles one marketplace and plugin tree, and verifies both installation paths. It runs the contract tests against installed copies and stores the tested bundle as an Actions artifact. To run the Toolkit's two contract suites from the source checkout, use the commands below.

```bash
python -B .agents/skills/project-scoping/tests/test_contracts.py
python -B .agents/skills/project-planning/tests/test_contract.py
```

After approving a release, dispatch **Project Toolkit distribution** from `main` with the chosen SemVer. The job adds that version to the generated manifest and publishes the tested bundle to `distribution` with its matching `vX.Y.Z` tag. The job requires write access to those refs. Both install paths can select the same branch or tag. The workflow prepares artifacts on ordinary pushes and pull requests.

```text
main/
  .agents/skills/                     Toolkit sources, validators, and references
  skills-lock.json                    Locked external skills
  .agents/plugins/marketplace.json     Marketplace manifest
  plugins/project-toolkit/            Codex manifest and hooks
  .github/workflows/distribution.yml   Assembly, tests, and manual publication
  docs/agents/                        Conventions for this repository
distribution/
  .agents/plugins/marketplace.json     Marketplace manifest
  plugins/project-toolkit/            Complete plugin with the shared skills tree
```
