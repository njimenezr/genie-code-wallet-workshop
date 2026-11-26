# Build Log — Virtual Wallet Genie Code Workshop

## 2026-11-26

- Reviewed the existing Genie Code workshop structure and interaction model.
- Reviewed current local product guidance for Declarative Automation Bundles, Lakeflow Spark Declarative Pipelines, Metric Views, Genie Agents and AppKit.
- Confirmed with Sage that Genie Ontology is GA and that Genie Agent is the current name for Genie Space, while resource names may still contain `space`.
- Chose a single connected operations-and-adoption journey with synthetic data.
- Added an instruction app, a sequential prompt journey, participant configuration substitution and local validation tests.
- No Databricks resources were created or modified while authoring this workshop.
- The first HTTP smoke-test attempt failed because `uvicorn` was not installed globally.
- The inherited FastAPI pin `0.115.5` was unavailable from the configured package proxy; updated the isolated app dependencies to available versions before retrying.
- Validation result: 6/6 workshop content and static-workaround tests passed.
- Python compilation result: `main.py` and `tests/test_workshop.py` passed.
- HTTP smoke result: `/`, `/api/workshop`, `/api/tracks/wallet-operations` and `/api/prompts.md` returned `200` from the local isolated environment.
- Added a self-contained `frontend/index_static.html` workaround that embeds workshop data and works from `file://` without FastAPI.
- Added dev/prod workspace onboarding, participant-created OAuth profiles, two Bundle targets and an approval-gated production promotion step.
- The first 14-step validation found an unused `workspace_user` configuration field; removed it instead of requesting unnecessary participant input.

