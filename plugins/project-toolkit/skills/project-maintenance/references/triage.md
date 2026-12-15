# Triage and handoff

Identify report source, affected version/environment, expected behavior from approved criteria, observed behavior, reproduction steps, frequency, impact, affected population and relevant recent changes. Search existing issues/incidents for duplicates and known limitations. Use systematic-debugging: gather evidence, reproduce in safe isolation, form and test hypotheses, distinguish root cause from symptoms. Do not modify application code or production data to reproduce. Record failed attempts and uncertainty; do not claim root cause without evidence.

Use existing severity and triage conventions. If absent, propose critical (active severe harm/outage), high (major impairment or credible significant exposure), medium (bounded impairment), low (minor improvement); distinguish severity from priority and confidence. Escalate active severe incidents promptly rather than wait for a complete report. Security findings require restricted disclosure to authorized owners, not public exploit details or sensitive logs.

## Handoff

For each actionable finding provide a concise title, evidence references, actual/expected behavior, affected stable feature/change refs when known, impact, confidence, reproduction or measurement, proposed outcome and acceptance checks, dependencies and recommended owner. Reuse existing issue identity. Separate confirmed defects from hypotheses and enhancement requests.

Route bounded compatible fixes to project-planning's existing PATCH path (check eligibility; never assign a version yourself); new requirements to project-scoping, architecture changes to project-architecture, other approved changes to project-planning. Implementation belongs to project-development after approved runnable planning; publication to project-release; deployment and recovery to project-deployment. Do not bypass these gates for urgency. Existing authorized incident procedures may be executed by responsible operators outside this assessment.

Draft findings and proposed tracker/document changes for review. Only explicitly authorized non-implementation triage metadata updates on existing records may be made here, following repository conventions; planning owns creation and scheduling of implementation tickets. Do not close unresolved issues, remove blockers, invent labels or duplicate tickets. Preserve historical approvals and release states. Report what remains pending.
