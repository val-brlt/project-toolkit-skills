# Development harness reference

Keep this project-specific document short, versioned and discoverable via AGENTS.md. It is not a second architecture contract.

- Runtime/toolchain versions and lockfiles; repository-relative working directories.
- Setup/install and local start instructions, required services, environment variable names (never secret values), test data/reset instructions and sandbox limitations.
- Verification matrix: check ID, exact command and working directory, applicability, prerequisites, expected result. Include unit, integration, build, lint, typecheck, E2E/visual, architecture and security where relevant; justify omitted checks.
- How to run a targeted test and the complete mandatory suite. CI should invoke equivalent commands; distinguish local results from actual CI results.
- Approved source references, known baseline failures, evidence of setup smoke test and any blockers.
- Safe foundation path: a ticket that creates the harness can use staged checks available at each step; it must demonstrate the newly introduced checks before completion. Missing commands are not passes.

Record check results with actual exit codes, test counts where applicable, and concise evidence. Prefer commands that agents can execute without interactive prompts. No production services or destructive operations by default.

