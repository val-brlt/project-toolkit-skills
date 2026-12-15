# Recovery and rollback

Use the existing approved recovery runbook and native provider mechanisms. Read applicable resilience-and-recovery for exercised restore evidence and site-reliability-engineering for live incident containment/user-boundary verification. If the incident exceeds the declared operational scope, stop and escalate to the responsible operator; do not assume incident-command authority.

## Establish a safe recovery target

Identify the exact environment, failed deployment, current artifact(s), actual user/data impact, ongoing operations, last verified healthy target, available immutable artifact and current configuration/schema. Compare the candidate and recovery target against actual dependency, API, database and data-format compatibility. Confirm native capabilities, access, locks, cost/downtime, RTO/RPO when approved, verified backup/restore/reconciliation evidence where required. Never infer previous health from version order or backup existence. First deployment without a previous target needs an approved containment or recovery alternative.

Distinguish:
- application rollback (restore a verified compatible artifact);
- configuration/traffic recovery (approved routing, flag or configuration reversal);
- forward fix (reuse an existing approved runnable ticket or route new corrective work through planning/owning decision phase, then development, release and deployment);
- data recovery (restore, compensating migration or other approved reconciliation).

A code rollback is not a data rollback. For migrations, inspect actual applied steps and compatible readers/writers, irreversible operations, later writes and data-loss risks. Use migration-engineering where cross-system transitions apply. Do not run reverse migrations, truncate, reset, restore a database, discard writes or switch data sources without an independently reviewed, explicitly authorized exact data-recovery procedure, verified prerequisites and responsible owner. If safety cannot be established, stop and escalate; prefer approved containment/forward recovery rather than guessing.

## Authorization and action

Present exact target, current and intended recovery identity, cause/evidence, affected population, scope and commands, expected downtime/cost/data impact, success/abort criteria, migration constraints, re-verification and escalation owner. Obtain separate explicit rollback authorization bound to this plan and current state. Recheck identity, live state, ongoing deployment, evidence and authority immediately before acting. Use only the authorized existing provider/pipeline procedure; do not rewrite published versions, alter tags, disable safeguards or apply unreviewed code.

An automatic rollback may occur only under a preconfigured native policy explicitly approved before deployment, with declared bounded scope, triggers, target and abort/verification rules. Do not enable a new policy, broaden scope, assume a failed rollout was rolled back or independently trigger recovery based solely on a metric. Verify actual native action/target and outcome. Any extra data/production action requires its own authorization.

## Recovery closure

Record actual operation IDs, artifact identity, results and residual risk. Re-run affected operational checks on the actual recovered environment (see verification.md), including user-boundary behavior and data integrity/reconciliation as applicable. Confirm actual restoration or report failed/pending/unverified; successful command or green dashboard alone is insufficient. Preserve incident chronology and prior release evidence. Record current operational version separately from immutable historical delivery; never move tags or erase delivered history. If recovery is unsuccessful, stop unapproved retries, report impact and escalation path. Defects in existing approved runnable work route back to development; new corrective work goes through planning or the owning decision phase. Broader maintenance remains outside this skill. No autonomous redeployment.
