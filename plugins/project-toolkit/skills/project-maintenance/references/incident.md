# Incident diagnosis

Resolve exact live environment, deployment/artifact, incident owner, authorized observation scope and current impact. Use existing incident runbook and site-reliability-engineering. If severe harm is ongoing, notify the responsible operator through the agreed channel or explicitly report inability to do so; do not claim notification without evidence. Do not assume incident-command authority.

Establish timeline with timestamps/time zones, symptoms, affected users/services, recent deployments/configuration changes, actual health metrics, logs/traces and dependency status. Prefer existing read-only observability; avoid customer data, secret values, destructive tests or excessive load. Distinguish missing telemetry from healthy behavior. Identify competing hypotheses and evidence; avoid attributing blame or claiming a root cause prematurely.

Propose least disruptive containment/recovery options, blast radius, expected impact, data/schema compatibility, recovery target, success/abort criteria and owner. Route operational execution to project-deployment and its separate authorization/recovery gates or the authorized incident operator. Never restart, scale, change traffic, flags, credentials, data or roll back here. If no safe option is established, escalate.

After recovery, inspect actual verified user-boundary and data-integrity evidence from project-deployment or authorized operators. Do not declare resolved from a green dashboard alone. Draft a blameless timeline, contributing factors, unresolved risks and follow-up acceptance criteria; route corrective work through planning. Preserve historical delivery evidence and distinguish current operational health. No continuous monitoring or autonomous incident closure.
