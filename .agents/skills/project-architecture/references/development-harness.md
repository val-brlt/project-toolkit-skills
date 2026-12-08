# Development harness design

Architecture defines the smallest useful environment and controls that let developers and coding agents implement, observe and verify approved behavior. It does not implement the environment, add CI files, write application code or publish tickets. Planning schedules approved missing foundations; development implements and verifies them.

## 1. Discover before proposing

Read existing operational references (including `docs/agents/development.md` and `docs/agents/quality.md` if present), code, manifests, lockfiles, runtime configuration, tests, CI and accepted ADRs. Apply the evidence vocabulary from [project-init](../../project-init/references/agent-ready-repository.md): verified, inspected only, pending, not applicable. A verified capability requires actual relevant execution and a known outcome; source inspection alone is not verification. Do not install tools, execute unsafe commands, access production data or mutate services to demonstrate readiness.

For an existing project, reuse adequate mechanisms and identify only real gaps or affected controls. For a new project, define approved targets as pending implementation. Apply the bounded PATCH path to compatible fixes; do not require a full harness redesign, a new ADR or reapproval of unaffected decisions.

## 2. Design only the controls the project needs

Use existing stack-native commands, maintained libraries, configuration and CI integrations before proposing custom scripts or infrastructure. Select tools according to approved stack, project risks, operating constraints and evidence. Do not impose a container platform, browser framework, telemetry backend, coverage percentage or uniform architecture pattern. Research consequential uncertain choices against primary sources and use the normal decision and approval procedure; leave reversible local implementation details to development.

Consider the following areas, scaling depth to scope and risk:

| Area | Design intent and examples |
| --- | --- |
| Reproducible environment | Supported runtime and dependency resolution, safe configuration examples, documented bootstrap/start/stop, isolated local and test environments, deterministic fixtures or resettable synthetic data, mocks for unavailable or costly dependencies. Consider isolated worktrees, ports and data only where concurrent execution requires them. |
| Enforceable architecture | Identify meaningful invariants: module boundaries, allowed dependencies, public interface compatibility, data ownership, security boundaries. Choose appropriate static checks, architecture tests, schema/contract tests or existing tools. Define a manual review when mechanical enforcement is not practical. |
| Verification strategy | Map important behaviors, failure paths and invariants to suitable unit, integration, contract, end-to-end or regression tests. For applicable UI, plan a reproducible running preview, representative flows/states/viewports, browser and accessibility verification against the approved UX. Do not force browser tooling onto no-UI projects. |
| Observability and diagnostics | Provide proportionate ways to observe actual behavior and failures: useful error output, logs, health checks, diagnostics and traces when warranted. Specify safe access, redaction and local/test isolation; avoid exposing credentials, personal data or production systems. |
| Quality and security gates | Define the applicable automated checks and where they run (local and/or CI): build, lint, types, tests, architecture constraints, secret/dependency scanning or static analysis as justified. Identify high-risk changes needing deeper review, including auth, authorization, migrations and external boundaries. Respect existing repository rules; do not silently weaken checks or imply a clean scan proves security. |

## 3. Make the design actionable for planning

Record shared choices in the canonical `ARCHITECTURE.md` and scope-specific requirements in the applicable `TECHNICAL-DESIGN.md` sections. Link to existing operational instructions and accepted decisions; do not create a mandatory separate harness document or extend JSON schemas just to restate prose.

For each meaningful capability or missing foundation, record only the information needed for downstream execution:

- Purpose and affected requirement, invariant or architectural decision; link to actual source references where available.
- Current capability and evidence state, relevant existing command/configuration or observed gap.
- Approved target mechanism (or justified exclusion / unresolved choice), expected executable check or observable acceptance evidence, and known constraints. Do not invent exact commands or thresholds that depend on implementation.
- Required prerequisites and affected work that cannot be safely implemented or verified before this foundation exists. Separate essential blockers from improvements that can be delivered incrementally alongside features. Avoid speculative dependencies or a mandatory all-foundations-first stage.

Where useful, group related foundations into independently verifiable slices for planning. Example: a required module boundary check passes a valid import and rejects a deliberately invalid import; a reproducible test environment starts from documented prerequisites and runs the existing smoke check using synthetic data. Examples are not universal acceptance criteria.

Use existing validated contract fields for relevant module/interface dependencies, constraints and acceptance evidence where supported. Do not invent feature IDs for technical foundations, modify the shared delivery object or imply a release assignment. Keep unsupported detail in approved canonical prose and link to it in the downstream handoff. Planning owns ticket decomposition, release allocation and GitHub dependencies.

## 4. Review the handoff

Review design sufficiency and actual capability separately. An approved target can be planning-ready while its implementation is pending, provided no consequential design decision or required source is unresolved and the missing work has a clear acceptance outcome and dependency intent. Escalate unresolved material constraints under the normal architecture decision process. A passing documentation validator does not prove a running application, a working gate or implementation readiness.

Include material harness decisions, gaps, manual verification limitations and necessary foundations in the normal architecture package review. Apply the existing exact-package approval gate. Do not change approved operational instructions or mark pending capabilities verified on the strength of the architecture package alone. Development refreshes operational instructions when commands and controls are actually implemented and verified.
