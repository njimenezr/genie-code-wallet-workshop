# Decisions — Virtual Wallet Genie Code Workshop

## 2026-11-26 — Connected journey

[YOUR WORDS]

- Decision: Build one Wallet Operations journey from raw events through an AppKit application.
- Options considered: operations and adoption, risk and fraud, financial reconciliation.
- Selected: operations and adoption.
- Rationale: It exercises pipeline quality, governed KPIs, semantic context, natural-language analysis and an executive application without introducing an unrelated ML workflow.

## 2026-11-26 — App data access

[YOUR WORDS]

- Decision: Use AppKit Analytics against the governed Metric View.
- Options considered: Analytics through a SQL Warehouse or Lakebase synced tables.
- Selected: Analytics.
- Rationale: The application serves aggregations, trends and filters rather than sub-second operational lookups or transactional write-back.

## 2026-11-26 — Product interpretation

[YOUR WORDS]

- Decision: Interpret “App spaces” as a Databricks App plus a Genie Agent, formerly Genie Space.
- Rationale: The App provides the curated experience while the Genie Agent provides governed conversational analysis over the same semantic layer.

## 2026-11-26 — Development and production workspaces

[YOUR WORDS]

- Decision: Use separate participant-provided Databricks workspaces for development and production.
- Decision: Create separate, participant-named OAuth CLI profiles for local workshop execution.
- Decision: Require an explicit promotion approval before production deployment.
- Rationale: Environment separation is visible in the Bundle while personal OAuth remains separate from the service identity required by automated CI/CD.

