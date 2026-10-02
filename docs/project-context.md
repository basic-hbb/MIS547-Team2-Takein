# MIS 547 Team 2: Canonical Project Context

**Proposed October 1, 2026 status update, awaiting Ismail's approval and publication.** This records the implemented fictional prioritization and supplied cloud smoke-test evidence without changing the fictional scenario, public sources, target, model family, serving database, human-review boundary or established ownership. The latest verified remote PR #2 is open, draft and unmerged; its head is still a506171ddb6bae1926fbc16871d26892e11137dc. The newer implementation is deployed from Ismail's local working copy but is not yet published on that branch. Do not represent this proposed update as an already committed change.

## Project Scenario

Takein: AI-Readiness Prioritization for Food-Delivery Operations is the title used in the submitted midterm. Takein is a fictional 25-person local food-delivery application. No real Takein customer, employee, order, payment, delivery or operational data is used.

## Primary Use Case

Identify and rank one to three practical first-90-day opportunities for AI assistance or limited automation. Human-reviewed technical-incident and support-request classification/routing is the leading demonstration example, not the whole product. The public model predicts general task exposure, not actual ticket-routing categories.

## Established Two-Part Design

1. A public-data model estimates a task's general automation-exposure category.
2. Separate transparent rules combine that signal with explicitly fictional workload, value, readiness and risk assumptions to prioritize demonstration opportunities. Fictional business assumptions do not train the model. Every output requires human review.

## Established Model, Data and Database

- Training sources: O*NET 29.1 task statements and Global Automation Atlas U.S. task-level labels.
- Join: O*NET Task ID aligned to Atlas task_id. The September 23 contingency reported a direct join to the Atlas task-country labels filtered to USA. A separate Atlas task-metadata file was not shown. Review and publish source/row/null/duplicate/unmatched audits rather than asserting an unperformed metadata step.
- Target: Atlas exposure_level; saved classes 0, 1, 2 and 3.
- Baseline: fitted TF-IDF task-text transformer and multiclass logistic-regression classifier saved together for inference.
- Serving database: PostgreSQL only. Raw public training files remain outside serving PostgreSQL.
- Verified current schema: fictional assessments and JSONB business inputs; linked model outputs, recommendations, human-review flags, numeric priority scores, ranks, statuses, batch UUIDs and timestamps. Application failure messages are logged; a separate persisted request/error audit store is not established by the reviewed schema.

## September 29 Contingency and Ownership

Ismail reported instructor advice to proceed with his contingency and approved it as the primary model integration path. As of his September 29 report, Manny had not supplied a reviewable model/data handoff. This is a schedule/evidence decision, not an inference about private work or motives.

Ismail owns the active contingency artifact, provenance/handoff and integration coordination, alongside scope, methodology, architecture, security/observability/deployment and final-report coordination. Aayushi retains ownership of the FastAPI/PostgreSQL foundation and supports integration/deployment. Manny may supply his separately assigned model work for review, but the critical path no longer waits on an undelivered artifact.

The September 23 Mac training record reported 18,776 joined rows, test accuracy 0.5950 and macro F1 0.5559. Original saved artifact: artifacts/model_pipeline.joblib; original retained workspace: ~/MIS547/takein. Source/run evidence: MIS547 Project File takein-local-backup-model-record.md. Reviewed reproducibility and audit files remain to be packaged. These are reported Mac results, not a reproduced DigitalOcean training run.

## Verified Model and Earlier Milestone

- Serving artifact: models/takein_model_pipeline.joblib; 6,046,796 bytes; Mac-reported SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82.
- Dependency compatibility recorded at handoff: Python 3.13.15; scikit-learn 1.9.1; joblib 1.6.0; NumPy 2.5.3; scipy 1.18.1. The deployment Dockerfile uses python:3.13-slim; its exact Python patch version is not independently recorded here.
- Aayushi's foundation was merged in PR #1 on September 25, according to the prior work log.
- September 30 supplied local evidence: saved-model inference exposure 2; pip check passed; model/tables loaded; health 200; valid /recommendations POST 200 with trained_model and required human review; blank text 422; SQL confirmed linked assessment 1 and zero blank assessments.
- The model/API milestone was published in commit a506171ddb6bae1926fbc16871d26892e11137dc on integrate-contingency-model, draft PR #2. Current GitHub verification on October 1 confirms that PR is still open, draft and unmerged at that head. Main remains outside this newer publication batch.

## Verified Fictional Prioritization Implementation

The reviewed local code implements demo-v1 in api/takein_prioritization.py and POST /priorities in api/main.py. Workload, value, readiness and risk are strict integers 1-5; inferred exposure is 0-3. Weights are value 30%, workload 25%, readiness 20%, exposure 15% and lower-risk contribution 10%. Ratings use linear demonstration normalization; the score is not a probability, trained business outcome or ROI estimate.

Gate precedence: exposure 0 is not supported for shortlisting; otherwise risk 4-5 is deferred; otherwise readiness 1-2 requires preparation; otherwise a candidate requires human review. Eligible candidates rank ahead of ineligible ones; within each group higher score ranks first, with input order breaking ties. The shortlist contains up to three eligible opportunities and can contain fewer or none.

POST /priorities requires inputs_are_fictional to be the boolean true, accepts 1-20 candidates, and allows top_n 1-3. Sample inputs are in examples/priorities-example.json. Existing /recommendations remains an exposure-only endpoint and does not calculate business priority or actual routing categories. All model/DB failures remain explicit; no temporary model result is substituted.

The proposed publication records this implemented demonstration rule and deployed arrangement for Ismail's approval. It does not infer independent team review of the fictional ratings.

## Verified Cloud Smoke-Test Evidence

Ismail supplied Mac terminal output for the deployed host 45.55.79.89 in the reported DigitalOcean workflow. Operator SQL ran through SSH in /opt/Team2-Project with Compose project team2-project and service db. The reviewed Compose configuration runs FastAPI and PostgreSQL on the same host; API publishes host 80 to container 8000, and PostgreSQL has no published host port. Services share a bridge network; the network name alone does not establish an isolated internal network. Compose declares a persistent postgres_data volume and DB healthcheck. Exact provider resource ID, region, size, image, firewall policy and actual mounted-volume details need their own resource/runtime evidence; do not infer them from a directory name.

- Outside-host health returned HTTP 200, as recorded in the prior supplied work log.
- Outside-host POST /priorities returned HTTP 200, demo-v1, inputs_are_fictional true, batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b.
- Independent cloud SQL returned assessments 1-3 with matching ratings, exposure 2, scores 80.00 / 62.50 / 58.75, ranks 1-3, required human review and stored fictional-input disclosure.
- Support-request triage assistance and weekly incident summaries were shortlisted. Complaint-response drafting was defer_high_risk and excluded from the shortlist.
- Changing risk to 6 returned HTTP 422 with 'Input should be less than or equal to 5'. A separate before/after DB count was not run for that invalid request.
- The assistant parsed the supplied Python files and ran the 11 offline scoring-rule tests successfully in its own environment. This is not a Mac, cloud, CI or full API integration test run.

Milestone: the supplied sample passed saved-model inference, separate fictional ranking, public HTTP response and independently queried cloud persistence. This is a smoke test, not exhaustive reliability, restart, load or security verification. The assistant did not independently execute the cloud POST/SQL. Browser fetch attempts did not complete.

## Development and Security Boundaries

The September 30 local PostgreSQL container mis547-team2-postgres, volume mis547-team2-postgres-data and localhost binding 127.0.0.1:5433 are development resources, separate from the cloud configuration. Local API serves 127.0.0.1:8000; private DATABASE_URL is in api/.env. Do not recreate existing local or cloud state blindly.

The reviewed .env.example contains only a password placeholder. Reviewed .dockerignore excludes the named .env files, virtual environments, Git metadata and raw data/artifacts. Shared .gitignore includes .venv/. This selected-file review is not a repository-history secret scan or a container scan. Never publish credentials, private SSH material, real .env files or unnecessary raw data.

The public endpoint uses HTTP. HTTPS, authentication, rate limits, firewall rules, least-privilege roles/users, persistent/centralized observability and recovery controls are not established as implemented by this evidence. /health is a static route, not a per-request database readiness probe.

## Current Task and Remaining Work

Current task: approve this coordinated status recording, publish the exact reviewed implementation and deployment files to the existing PR branch, then complete the training/provenance and final-course evidence. Publication, PR edits, readiness changes, merge and live runtime changes require their own explicit approval.

Remaining: reviewed training scripts and source/audit records; cloud training/retraining evidence and cadence; resource/network/security/logging/scanning evidence; costs and managed-service comparison; architecture diagrams; accurate README and instructor repository access; final report and endpoint/sample handoff. The model was trained on a Mac, not DigitalOcean. Contingency advice is not an inferred exemption from course cloud expectations.

Course fact, separate from project decisions: the uploaded schedule places Final Course Project with the October 11, 2026, 11:59 PM Arizona-time group; Student Course Survey is October 10. Recheck the live course assignment for any later change. This corrects the older tracker date, not the project scope.

## System Boundary and Context Control

No real Takein data is used. No layoff prediction, ROI guarantee, refund, order change, driver dispatch, delivery-time calculation, fraud decision, account/payment change, restaurant-setting change or unreviewed customer message is authorized. A person decides whether to pilot, prepare, defer, route or reject an opportunity.

Read this document, docs/decision-log.md and docs/project-tracker.md before project advice. Label established decisions, verified artifacts, proposals and unknowns. Approved scope/model/data/target/database/architecture/boundary/ownership changes require synchronized context and decision log; update tracker when status/ownership changes. Show complete contents and obtain explicit approval before any GitHub write. Keep readable Project-file copies synchronized after approved publication.
