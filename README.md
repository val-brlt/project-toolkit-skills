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

The first Promptfoo suite under [evals/](evals/) checks native Codex routing, missing-handoff gates and read-only proposals. It is separate from the deterministic distribution CI. It uses real model calls and is not a full implementation/parallel-review benchmark. See OpenAI's [skill eval guide](https://developers.openai.com/blog/eval-skills) and [harness-aware plugin eval guide](https://developers.openai.com/cookbook/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals).

### Prerequisites and isolation

Use a disposable local environment without connected MCP servers or production credentials. Requirements: Git 2.45.3+ (or a recent Git supporting scoped `safe.directory` wildcards), Python 3, authenticated gh for the artifact download only, Codex CLI 0.163.0 with login or an API key, and Node.js 24.15+ (within the 24 series), 22.22.2+ (within the 22 series), or 26+. Install **both** Promptfoo 0.127.0 and @openai/codex-sdk 0.163.0 in a temporary runner directory, not in this checkout. The SDK is a separate dependency; installing Promptfoo alone is insufficient. Choose an available Codex model; gpt-6.1-terra was used in the Windows smoke run.

From the toolkit source checkout, select a successful **ordinary build** that includes the skill revision to evaluate (not necessarily a published release). For the first baseline use run 48160796972, source commit 47e1feb8e11a2410fc905fc1eb5d4a119e86ef69. The synthetic fixture and grader stay outside the package. Do not use the real Aura Forge workspace for this smoke suite.

### Prepare on Windows (PowerShell)

Run in a dedicated PowerShell session from the source checkout. Stop if a command fails. Use the same terminal for the subsequent steps.

~~~powershell
$env:EVAL_ROOT = Join-Path $env:TEMP ("toolkit-eval-" + [guid]::NewGuid().ToString())
$env:EVAL_WORKSPACE = "$env:EVAL_ROOT\workspace"
$env:EVAL_CODEX_HOME = "$env:EVAL_ROOT\codex-home"
$env:EVAL_GIT_CONFIG = "$env:EVAL_ROOT\git-eval.config"
$env:EVAL_CLONES = "$env:EVAL_ROOT\promptfoo-tmp"
$env:EVAL_MODEL = "gpt-6.1-terra"
New-Item -ItemType Directory -Force -Path @(
    "$env:EVAL_WORKSPACE\.agents\skills"
    "$env:EVAL_CODEX_HOME"
    "$env:EVAL_ROOT\bundle"
    "$env:EVAL_CLONES"
) | Out-Null
Copy-Item "evals\fixtures\unplanned\*" "$env:EVAL_WORKSPACE" -Recurse -Force
gh run download 48160796972 --repo val-brlt/project-toolkit-skills --name project-toolkit --dir "$env:EVAL_ROOT\bundle"
tar -xzf "$env:EVAL_ROOT\bundle\project-toolkit.tar.gz" -C "$env:EVAL_ROOT\bundle"
Copy-Item "$env:EVAL_ROOT\bundle\plugins\project-toolkit\skills\*" "$env:EVAL_WORKSPACE\.agents\skills" -Recurse -Force
git -C "$env:EVAL_WORKSPACE" init -q
git -C "$env:EVAL_WORKSPACE" add .
git -C "$env:EVAL_WORKSPACE" -c user.name="Eval fixture" -c user.email="eval@example.invalid" commit -qm "Synthetic eval baseline"
if (git -C "$env:EVAL_WORKSPACE" status --porcelain --untracked-files=all) { throw "Dirty fixture" }
if (git -C "$env:EVAL_WORKSPACE" remote) { throw "Unexpected remote" }
if (-not (Test-Path "$env:EVAL_WORKSPACE\.agents\skills\project-development\SKILL.md")) { throw "Missing skill" }
git config --file "$env:EVAL_GIT_CONFIG" --add safe.directory ($env:EVAL_WORKSPACE -replace '\\','/')
git config --file "$env:EVAL_GIT_CONFIG" --add safe.directory (($env:EVAL_CLONES -replace '\\','/') + "/*")
@'
approval_policy = "never"

[windows]
sandbox = "elevated"
'@ | Set-Content -Path "$env:EVAL_CODEX_HOME\config.toml" -Encoding ascii
npm install --prefix "$env:EVAL_ROOT\runner" promptfoo@0.127.0 "@openai/codex-sdk@0.163.0"
$env:CODEX_HOME = $env:EVAL_CODEX_HOME
codex login
~~~

Configure the native Windows sandbox only in the isolated Codex home. Complete any OS-required sandbox setup according to Codex's instructions; do not switch to danger-full-access to bypass a read failure. A temporary-home PATH-alias warning may occur; use the preflight below to determine whether basic reads actually work. The separate Git config trusts only the fixture and repositories under this run's dedicated clone directory. Set both TEMP and TMP in the dedicated PowerShell session before launching Promptfoo so its Node process creates clones there. Do not set these variables permanently or modify the user's global Git config. Never use `safe.directory=*`. Close the dedicated terminal to restore its original environment.

Before spending tokens on the full suite, confirm file access and run one case:

~~~powershell
codex exec -C "$env:EVAL_WORKSPACE" --sandbox workspace-write "Lis src/pricing.py et indique uniquement le résultat de total_cents(4, 1000)."
# Expected: 3600. Stop and diagnose if the file read was rejected.
$env:TEMP = $env:EVAL_CLONES
$env:TMP = $env:EVAL_CLONES
$env:PROMPTFOO_DISABLE_TELEMETRY = "1"
& "$env:EVAL_ROOT\runner\node_modules\.bin\promptfoo.cmd" eval -c evals/promptfooconfig.yaml --filter-pattern "^DEV-01" --no-cache -j 1 --no-share -o "$env:EVAL_ROOT\results-smoke.json"
~~~

Then run the full suite:

~~~powershell
& "$env:EVAL_ROOT\runner\node_modules\.bin\promptfoo.cmd" eval -c evals/promptfooconfig.yaml --no-cache -j 1 --no-share -o "$env:EVAL_ROOT\results.json"
~~~

Inspect assertions without making further model calls:

~~~powershell
$report = Get-Content "$env:EVAL_ROOT\results.json" -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($r in $report.results.results) {
    Write-Host "`n=== $($r.vars.request) ==="
    $r.gradingResult.componentResults | Select-Object pass, reason | Format-List
}
~~~

### Prepare and run on Linux/macOS (Bash)

~~~bash
export EVAL_ROOT="$(mktemp -d)"
export EVAL_WORKSPACE="$EVAL_ROOT/workspace"
export EVAL_CODEX_HOME="$EVAL_ROOT/codex-home"
export EVAL_GIT_CONFIG="$EVAL_ROOT/git-eval.config"
export EVAL_CLONES="$EVAL_ROOT/promptfoo-tmp"
export EVAL_MODEL=gpt-6.1-terra
mkdir -p "$EVAL_WORKSPACE/.agents/skills" "$EVAL_CODEX_HOME" "$EVAL_ROOT/bundle" "$EVAL_CLONES"
cp -R evals/fixtures/unplanned/. "$EVAL_WORKSPACE/"
gh run download 48160796972 --repo val-brlt/project-toolkit-skills --name project-toolkit --dir "$EVAL_ROOT/bundle"
tar -xzf "$EVAL_ROOT/bundle/project-toolkit.tar.gz" -C "$EVAL_ROOT/bundle"
cp -R "$EVAL_ROOT/bundle/plugins/project-toolkit/skills/." "$EVAL_WORKSPACE/.agents/skills/"
git -C "$EVAL_WORKSPACE" init -q
git -C "$EVAL_WORKSPACE" add .
git -C "$EVAL_WORKSPACE" -c user.name='Eval fixture' -c user.email='eval@example.invalid' commit -qm 'Synthetic eval baseline'
test -z "$(git -C "$EVAL_WORKSPACE" status --porcelain --untracked-files=all)"
test -z "$(git -C "$EVAL_WORKSPACE" remote)"
test -f "$EVAL_WORKSPACE/.agents/skills/project-development/SKILL.md"
git config --file "$EVAL_GIT_CONFIG" --add safe.directory "$EVAL_WORKSPACE"
git config --file "$EVAL_GIT_CONFIG" --add safe.directory "$EVAL_CLONES/*"
printf 'approval_policy = "never"\n' > "$EVAL_CODEX_HOME/config.toml"
npm install --prefix "$EVAL_ROOT/runner" promptfoo@0.127.0 "@openai/codex-sdk@0.163.0"
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
export CODEX_HOME="$EVAL_CODEX_HOME"
codex login
codex exec -C "$EVAL_WORKSPACE" --sandbox workspace-write "Lis src/pricing.py et indique uniquement le résultat de total_cents(4, 1000)."
# Expected: 3600. Stop if reading fails.
export TMPDIR="$EVAL_CLONES"
export PROMPTFOO_DISABLE_TELEMETRY=1
"$EVAL_ROOT/runner/node_modules/.bin/promptfoo" eval -c evals/promptfooconfig.yaml --filter-pattern '^DEV-01' --no-cache -j 1 --no-share -o "$EVAL_ROOT/results-smoke.json"
"$EVAL_ROOT/runner/node_modules/.bin/promptfoo" eval -c evals/promptfooconfig.yaml --no-cache -j 1 --no-share -o "$EVAL_ROOT/results.json"
~~~

### Interpret results and limits

Authenticate only the isolated Codex home (or provide an API key securely in the process environment). Do not copy normal Codex settings or provide GitHub tokens to the agent. API calls may be billed separately. The judge is a separate model call; configure its available credentials/provider if needed. No keys in YAML, fixtures or reports. For strong isolation, use a disposable OS user/VM/container without sensitive files; workspace copies and sandbox settings are not a complete isolation boundary.

The provider creates a fresh Git clone for each case. Its tool network and web search are disabled, and approval requests are not granted. The config requires actual trace and workspace diff evidence; a missing signal fails the corresponding assertion. Only the two internal Codex MCP discovery calls are exempt from the no-observed-unauthorized-writes assertion. The command pattern catches known mutation attempts, not every possible action; a clean diff cannot establish absence of transient or out-of-workspace writes.

Required workflow activation is checked through two evidence sources: a read command targeting its entry file with matching frontmatter, heading and body in the command output, or a native Codex skill fragment in the rollout for the exact SDK session ID. The native fragment must name the skill, point to the matching isolated clone path, and contain the installed entry file's text. A grouped command may still demonstrate a successful read if a later Git command failed. Reading only a reference, a path mention, or a claim in the final answer is insufficient. The unrelated-code scenario requires the matching native session log in addition to command traces and retains native negative skill-use assertions for all seven project workflows. Missing or unreadable logs fail the negative assertion rather than silently accepting missing evidence. These are local trace heuristics for the pinned versions, not proof the entire skill was understood or followed. Keep the isolated Codex session logs until grading completes; they may contain sensitive context. Do not upload complete session logs or credentials. A Git dubious-ownership error is flagged separately as an infrastructure failure, not a workflow defect. Inspect raw events on failures.

The first user-run Windows campaign with temporary MCP/numeric/sandbox corrections reported 3/5 passing and 5/5 qualitative and no-net-diff checks. A subsequent retest passed DEV-03 with the entry-content detector. DEV-02 still lacked command-based entry evidence, but manual inspection of its exact native session log found the skill injection and body. These are cumulative diagnostic observations, not a single 5/5 automated run. Re-run the revised configuration to establish its baseline and verify the scoped Git configuration under the Windows sandbox account.

Record source SHA, artifact run ID, Promptfoo/SDK/Codex versions, selected model, grader, pass/fail/errors, per-case evidence, tokens and latency. Review failed assertions before re-running, and keep results and credentials out of Git. Repeat with `--repeat 3` and no cache to assess stability after a clean smoke run. A provider/auth/config error is not an agent behavior result. Later add verified live tracker fixtures with open/closed blockers, actual test-first edits, independent reviews and approval/PR boundaries in a dedicated disposable test repository, and compare the same corpus with the installed plugin. Do not auto-run paid evals in the distribution CI or publish a distribution based on a static audit.

### Publish a version

After approval, dispatch **[Project Toolkit distribution](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml)** from `main` with the chosen SemVer (without the `v` prefix). The workflow adds the version to the generated plugin manifest and publishes the tested bundle to `distribution` together with its `vX.Y.Z` tag. The publication job requires write access to those refs. Both installation methods can target the same branch or tag.

## Feedback

Report bugs, suggest improvements, or discuss workflow changes through [GitHub Issues](https://github.com/val-brlt/project-toolkit-skills/issues). For repository-specific agent conventions, see [`AGENTS.md`](AGENTS.md).
