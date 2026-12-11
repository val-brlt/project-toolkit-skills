# Health, debt and optimization

Bound audit scope by project size, risk, actual revision and available evidence. Reuse existing architecture, quality/security reports, CI, operational telemetry and cost records. Audit only relevant dimensions: functional reliability, maintainability, tests, dependency health, security controls, operational readiness, performance and cost. Mark unavailable/not applicable explicitly; do not invent metrics, scores or findings.

For technical debt, use software-architecture-analysis and codebase-design where applicable. Identify concrete affected code/architecture, observed maintenance friction, coupling, recurring defects, missing tests or unsupported components. Distinguish deliberate tradeoffs from harmful debt; avoid speculative refactors and style-only churn. Propose incremental remediation, benefits, risks, acceptance evidence and opportunity cost.

For optimization, use capacity-and-cost-engineering where applicable. Establish measured baseline, workload/time window, environment, units and relevant approved SLOs/budget. Identify bottlenecks from actual profiles, traces, queries or billing records; distinguish correlation from cause. Compare options and estimated versus measured gains, tradeoffs and regression risks. Do not run load tests, change resources or incur cost without separate scoped authorization. No production experiments or resource changes in this skill.

Summarize findings by severity, priority, confidence and evidence; avoid duplicate findings across dimensions. Recommend only proportionate work with measurable acceptance criteria and route via triage.md. A clean assessment is limited to observed scope and time, not proof of total health or security.
