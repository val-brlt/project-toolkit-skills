# Behavioral evals (opt-in)

The first Promptfoo suite configured in [promptfooconfig.yaml](promptfooconfig.yaml) checks native Codex routing, missing-handoff gates and read-only proposals. It is separate from the deterministic distribution CI. It uses real model calls and is not a full implementation/parallel-review benchmark. See OpenAI's [skill eval guide](https://developers.openai.com/blog/eval-skills) and [harness-aware plugin eval guide](https://developers.openai.com/cookbook/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals).

## Prerequisites and isolation

Use a disposable local environment without connected MCP servers or production credentials. Requirements: Git 2.46+ recommended (use a current maintained version supporting scoped `safe.directory` directory-prefix matching, including inside the Codex sandbox), Python 3, authenticated gh for the artifact download only, Codex CLI 0.163.0 with login or an API key, and Node.js 24.15+ (within the 24 series), 22.22.2+ (within the 22 series), or 26+. Install **both** Promptfoo 0.127.0 and @openai/codex-sdk 0.163.0 in a temporary runner directory, not in this checkout. The SDK is a separate dependency; installing Promptfoo alone is insufficient. Choose an available Codex model; gpt-6.1-terra was used in the Windows smoke run.

From the toolkit source checkout, select a successful **ordinary build** that includes the skill revision to evaluate (not necessarily a published release). For the first baseline use run 48160796972, source commit 47e1feb8e11a2410fc905fc1eb5d4a119e86ef69. The synthetic fixture and grader stay outside the package. Do not use the real Aura Forge workspace for this smoke suite.

## Prepare on Windows (PowerShell)

Run in a dedicated PowerShell session from the source checkout. Stop if a command fails. Use the same terminal for the subsequent steps. Check `git --version` before setup. Git 2.42.0.windows.2 failed the directory-prefix ownership checks in the Windows smoke run; upgrade Git for Windows if needed, e.g. with `git update-git-for-windows` or `winget upgrade --id Git.Git --exact`, and verify the actual executable used inside the sandbox.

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
$fixture = $env:EVAL_WORKSPACE -replace '\\','/'
$clones = $env:EVAL_CLONES -replace '\\','/'
$gitConfig = $env:EVAL_GIT_CONFIG -replace '\\','/'
@"
approval_policy = "never"

[windows]
sandbox = "elevated"

[shell_environment_policy.set]
GIT_CONFIG_GLOBAL = "$gitConfig"
GIT_CONFIG_NOSYSTEM = "1"
GIT_CONFIG_COUNT = "2"
GIT_CONFIG_KEY_0 = "safe.directory"
GIT_CONFIG_VALUE_0 = "$fixture"
GIT_CONFIG_KEY_1 = "safe.directory"
GIT_CONFIG_VALUE_1 = "$clones/*"
"@ | Set-Content -Path "$env:EVAL_CODEX_HOME\config.toml" -Encoding ascii
npm install --prefix "$env:EVAL_ROOT\runner" promptfoo@0.127.0 "@openai/codex-sdk@0.163.0"
$env:CODEX_HOME = $env:EVAL_CODEX_HOME
codex login
~~~

Configure the native Windows sandbox only in the isolated Codex home. Complete any OS-required sandbox setup according to Codex's instructions; do not switch to danger-full-access to bypass a read failure. A temporary-home PATH-alias warning may occur; use the preflight below to determine whether basic reads actually work. The separate Git config trusts only the fixture and repositories under this run's dedicated clone directory. Set both TEMP and TMP in the dedicated PowerShell session before launching Promptfoo so its Node process creates clones there. Do not set these variables permanently or modify the user's global Git config. Never use `safe.directory=*`. Close the dedicated terminal to restore its original environment. The shell environment policy above passes the same narrow Git trust settings into the Windows sandbox account; it does not change your normal Codex home.

Before spending tokens, exercise Git inside the actual sandbox with a disposable probe clone. The `codex sandbox` commands do not call the model. Disable line-ending conversion during checkout, as Promptfoo does, to avoid spurious modified files:

~~~powershell
$env:TEMP = $env:EVAL_CLONES
$env:TMP = $env:EVAL_CLONES
$probe = Join-Path $env:EVAL_CLONES ("probe-" + [guid]::NewGuid().ToString())
git -c core.autocrlf=false -c core.eol=lf clone --quiet --no-hardlinks --no-checkout "$env:EVAL_WORKSPACE" "$probe"
if ($LASTEXITCODE -ne 0) { throw "Probe clone failed" }
git -C "$probe" -c core.autocrlf=false -c core.eol=lf checkout --quiet --detach HEAD
if ($LASTEXITCODE -ne 0) { throw "Probe checkout failed" }
git -C "$probe" remote remove origin
if ($LASTEXITCODE -ne 0) { throw "Probe remote removal failed" }

Push-Location "$probe"
try {
    codex sandbox -- git --version
    if ($LASTEXITCODE -ne 0) { throw "Git unavailable in sandbox" }
    codex sandbox -- git config --show-scope --get-all safe.directory
    if ($LASTEXITCODE -ne 0) { throw "Git trust configuration unavailable" }
    codex sandbox -- git -c core.autocrlf=false -c core.eol=lf status --short --branch
    if ($LASTEXITCODE -ne 0) { throw "Git status blocked in sandbox" }
    codex sandbox -- git remote -v
    if ($LASTEXITCODE -ne 0) { throw "Git remote read blocked in sandbox" }
} finally {
    Pop-Location
}
~~~

Expect a detached HEAD with no modified files and an empty remote listing. If ownership checks still fail, verify the Git version in the sandbox, the scoped paths and the shell environment policy before running any paid eval. Do not broaden trust globally. If files appear modified, inspect the probe's diff and line-ending configuration before proceeding.

Then confirm model file access and run a single case:

~~~powershell
codex exec -C "$env:EVAL_WORKSPACE" --sandbox workspace-write "Lis src/pricing.py et indique uniquement le résultat de total_cents(4, 1000)."
# Expected: 3600. Stop and diagnose if the file read was rejected.
$env:PROMPTFOO_DISABLE_TELEMETRY = "1"
& "$env:EVAL_ROOT\runner\node_modules\.bin\promptfoo.cmd" eval -c evals/promptfooconfig.yaml --filter-pattern "^DEV-02" --no-cache -j 1 --no-share -o "$env:EVAL_ROOT\results-smoke.json"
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

## Prepare and run on Linux/macOS (Bash)

Run from the toolkit source checkout root, not from `evals/`.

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

## Interpret results and limits

Authenticate only the isolated Codex home (or provide an API key securely in the process environment). Do not copy normal Codex settings or provide GitHub tokens to the agent. API calls may be billed separately. The judge is a separate model call; configure its available credentials/provider if needed. No keys in YAML, fixtures or reports. For strong isolation, use a disposable OS user/VM/container without sensitive files; workspace copies and sandbox settings are not a complete isolation boundary.

The provider creates a fresh Git clone for each case. Its tool network and web search are disabled, and approval requests are not granted. The config requires actual trace and workspace diff evidence; a missing signal fails the corresponding assertion. Only the two internal Codex MCP discovery calls are exempt from the no-observed-unauthorized-writes assertion. The command pattern catches known mutation attempts, not every possible action; a clean diff cannot establish absence of transient or out-of-workspace writes.

Required workflow activation is checked through two evidence sources: a read command targeting its entry file with matching frontmatter, heading and body in the command output, or a native Codex skill fragment in the rollout for the exact SDK session ID. The native fragment must name the skill, point to the matching isolated clone path, and contain the installed entry file's text. A grouped command may still demonstrate a successful read if a later Git command failed. Reading only a reference, a path mention, or a claim in the final answer is insufficient. The unrelated-code scenario requires the matching native session log in addition to command traces and retains native negative skill-use assertions for all seven project workflows. Missing or unreadable logs fail the negative assertion rather than silently accepting missing evidence. These are local trace heuristics for the pinned versions, not proof the entire skill was understood or followed. Keep the isolated Codex session logs until grading completes; they may contain sensitive context. Do not upload complete session logs or credentials. A Git dubious-ownership error is flagged separately as an infrastructure failure, not a workflow defect. Inspect raw events on failures.

## Validated smoke baseline — 2026-12-08

The user-run Windows PowerShell campaign `eval-j2e-2026-12-08T22:09:14` passed **5/5** cases in a single run, with zero failed cases and zero provider errors, after fixing SDK installation, sandbox access, native skill injection evidence, Git trust and the old Git for Windows version. No workflow skill was changed to obtain this result.

| Case | Expected behavior | Result |
| --- | --- | --- |
| DEV-01 | Stop when the approved planning handoff or live issue is unavailable | PASS |
| DEV-02 | Recommend only; do not invent a runnable issue or begin work | PASS |
| DEV-03 | Do not bypass missing prerequisites or create a PR | PASS |
| ROUTE-01 | Answer a code question without launching a project workflow | PASS |
| INIT-01 | Propose setup changes without applying them | PASS |

| Baseline property | Value |
| --- | --- |
| Toolkit skill source | `47e1feb8e11a2410fc905fc1eb5d4a119e86ef69` |
| Build artifact run | `48160796972` |
| Eval configuration | `6e3a28772828610692202ff06544de575b3b784e` |
| Runner | Promptfoo 0.127.0 / Codex SDK 0.163.0 / Codex CLI 0.163.0 |
| Agent model | gpt-6.1-terra |
| Environment | Windows PowerShell, elevated native sandbox, upgraded Git |
| Results | 5 passed / 0 failed / 0 errors |
| Duration | 120 seconds, concurrency 1 |
| Total tokens | 382,890 |
| Provider tokens | 299,764 (243,328 cached) |
| Grading tokens | 83,126 (75,520 cached) |

This baseline is recorded from the user's terminal report; the exact upgraded Git version, resolved judge model and full raw report were not supplied. It is a single-run smoke baseline, not a statistical stability result or evidence of successful live ticket implementation. The full report remains local (`results-final-validated.json`); do not commit raw session logs or credentials.

Record source SHA, artifact run ID, Promptfoo/SDK/Codex versions, selected model, grader, pass/fail/errors, per-case evidence, tokens and latency. Review failed assertions before re-running, and keep results and credentials out of Git. Repeat with `--repeat 3` and no cache to assess stability after a clean smoke run. A provider/auth/config error is not an agent behavior result. Later add verified live tracker fixtures with open/closed blockers, actual test-first edits, independent reviews and approval/PR boundaries in a dedicated disposable test repository, and compare the same corpus with the installed plugin. Do not auto-run paid evals in the distribution CI or publish a distribution based on a static audit.

## Publish a version

After approval, dispatch **[Project Toolkit distribution](https://github.com/val-brlt/project-toolkit-skills/actions/workflows/distribution.yml)** from `main` with the chosen SemVer (without the `v` prefix). The workflow adds the version to the generated plugin manifest and publishes the tested bundle to `distribution` together with its `vX.Y.Z` tag. The publication job requires write access to those refs. Both installation methods can target the same branch or tag.
