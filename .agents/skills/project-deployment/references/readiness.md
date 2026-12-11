# Deployment preparation and readiness

## Establish the candidate and operational baseline

Read actual release publication evidence from project-release, the approved version/CHANGE mappings and applicable source contracts. Verify released commit, tag and artifact provenance/digest against the approved target. Never equate a tag, a green build or a prepared release with a published deployable artifact. For a provider-managed source deployment, require an exact verified source revision and build policy. If publication is absent, return to project-release. An existing coupled publish/deploy pipeline may be used only after project-release has approved the exact release candidate and the human has separately authorized both publication and deployment effects, for this exact environment; see deployment.md. Do not invent a release or publish by accident.

Inspect actual environment, last healthy deployment/artifact, running configuration/schema, current health and ongoing operations. For first deployment, record that no previous deployment exists and verify a suitable approved containment/recovery procedure; never fabricate a rollback target. Check native pipeline definition/ref, triggers, inputs, credentials mechanism, environment gates, operational access and ability to pin the candidate. Confirm actual prerequisites and observable checks instead of relying on documentation alone.

## Proportionate readiness review

Classify every relevant prerequisite as verified, inspected only, pending, failed, unavailable or justified not applicable. Require evidence for mandatory controls and safe execution; no generic requirement to adopt a new stack.

- Release identity, planned scope, dependency and environment compatibility; required integrated release tests and actual artifact evidence.
- Pipeline capability, permission boundaries, configuration/secret availability without values, network/dependency connectivity, resource limits, costs, deployment conflicts, protection gates and operational ownership.
- Health baseline, existing SLOs/SLIs and actual observability access, critical journeys, planned smoke tests, error/latency/traffic indicators where relevant. Establish explicit approved pass/fail thresholds, observation window and stop/abort criteria; do not invent numeric thresholds.
- For data/schema changes, inspect approved migration code and exact ordering, compatibility with old/new versions, locking/downtime/resource impact, backup/restore evidence where required, rehearsal and reconciliation checks. Load migration-engineering for cross-system transitions. Ensure recovery does not assume schema downgrades are safe.
- Recovery target, verified availability/compatibility, native rollback or roll-forward mechanism, escalation owner, RTO/RPO and restore exercise evidence when required. For destructive/irreversible steps, require a separately reviewed explicit recovery plan and authorization. Never infer recoverability from backup existence.
- Required staging or equivalent rehearsal, risk-based independent review when evidence is invalidated or policy requires it; reuse existing evidence when applicable. Distinguish missing foundation from a defect in the candidate. Route code/infrastructure changes through the owning phases; do not implement here.

## Freeze the plan

Use existing scratch/runbook tooling, no mandatory JSON. Preserve exact reviewed plan bytes or hashes, target identity, release/artifact and previous deployment IDs, pipeline definition/ref and exact inputs/operations, expected configuration/schema changes, required native approvals, explicit migration effects, exposure/cost/downtime, timing/observation windows, verification checks/thresholds, stop criteria, recovery scope and any configured automatic rollback policy. Record evidence links, known limits and operational owner. Protect sensitive references; no secret values.

Present in French: candidate and target, readiness evidence, required pending approvals, risks, proposed actions and recovery plan. Obtain explicit human plan approval tied to exact reviewed content. A failed/missing mandatory prerequisite blocks execution, even if a draft plan can be reviewed. Plan approval does not grant deployment, migration, production access, recovery or direct tracker-write authorization. Changes to candidate, target, effects, recovery assumptions or required controls reopen affected approval gates.
