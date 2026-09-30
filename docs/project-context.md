# MIS 547 Team 2: Canonical Project Context

**Proposed status update dated September 30, 2026, awaiting Ismail's review and approval for application/publication.** Preserve the September 29 approved contingency decision. New evidence below comes from terminal output supplied by Ismail, not an assistant execution on the Mac. No scope, model, dataset, target, ownership or cloud-architecture change is proposed. Full fictional prioritization and cloud deployment are not complete.

## Project Scenario

**Takein: AI-Readiness Prioritization for Food-Delivery Operations** is the title used in the submitted midterm. Takein is a fictional 25-person local food-delivery application. No real Takein customer, employee, order, payment, delivery, or operational data is used.

## Primary Use Case

The proof of concept identifies and ranks one to three practical first-90-day opportunities for AI assistance or limited automation. AI-assisted technical-incident and support-request classification/routing is the leading Takein demonstration example, with human review for low-confidence, sensitive, or unusual cases. This example is not the whole product, and the public-data model predicts task exposure rather than actual ticket routing categories.

## Two-Part Design

1. **General public-data model:** estimates a task's general automation-exposure category.
2. **Fictional Takein prioritization:** combines that general result with clearly labeled, team-reviewed fictional business assumptions to identify one to three practical first opportunities. These fictional assumptions do not train the model.

## Established Model, Data, and Database Decisions

- **Training data:** O*NET 29.1 task statements and Global Automation Atlas U.S. task-level labels. The September 23 contingency run used the O*NET Task Statements file and Atlas task-country labels; a separate Atlas task-metadata file was not shown in that run. Inspect code and explain the direct join accurately rather than claiming the planned metadata step was executed.
- **Join key:** O*NET `Task ID` aligned to Atlas `task_id`; validation of matched and unmatched rows is required.
- **Target label:** Atlas `exposure_level`.
- **Baseline:** Fitted TF-IDF task-text transformer and multiclass logistic-regression classifier saved together for inference.
- **Serving database:** PostgreSQL only. It stores fictional assessments, model outputs, priority scores, recommendations, timestamps, request status, and error records. Raw public training files remain outside the serving database.

## September 29 Integration Decision

Ismail reports that the instructor advised using his contingency plan, and Ismail approves adopting it as the team's primary **model integration path**. Ismail's September 23 local Mac run reported 18,776 joined task rows, 0.5950 test accuracy, 0.5559 macro F1, a saved `artifacts/model_pipeline.joblib`, and a working `takein_model_adapter.py` inference example. The detailed source, audit, and terminal-evidence record is `takein-local-backup-model-record.md` in the MIS547 Project Files. Those numbers are user-supplied local run evidence, not an independently reproduced cloud result.

**Reason:** As of Ismail's September 29 report, no reviewable model/data artifact had been received from Manny, and the final course deadline is approaching. Using an existing locally tested fallback allows the team to start integration without waiting on an unverified handoff. This is a schedule and evidence decision, not a judgment about anyone's motives or unobserved local work.

**Ownership for this path:** Ismail owns the contingency model artifact, its provenance and handoff, and integration coordination. Aayushi continues to own the FastAPI/PostgreSQL foundation and supports model integration and deployment. Manny may still provide his separately assigned model work for consideration, but his undelivered artifact is no longer a prerequisite for the primary integration path. This is a change in active model-handoff ownership, not a claim that Manny did no work.

## Implementation Status and Blockers

- **Verified artifact from prior work log:** Aayushi's FastAPI/PostgreSQL foundation was merged in PR #1 on September 25. Her earlier local test used a temporary result.
- **Verified artifact, supplied terminal evidence, September 30:** Ismail applied the approved real-model API patch locally. The fitted Pipeline loaded through the adapter in the separate API .venv and predicted exposure 2 for the fictional support-routing example. Dependencies installed and pip check passed.
- **Verified artifact, supplied terminal evidence:** Startup loaded the model and initialized tables. Health returned 200; the valid fictional POST returned 200 with trained_model, exposure_level 2 and human_review_required true; blank input returned 422. Independent SQL confirmed linked assessment 1 with that task/result and zero blank assessments.
- **Milestone boundary:** Local saved-model inference, HTTP validation/response and linked PostgreSQL persistence passed a smoke test. The separate fictional-business ranking is not implemented in the current endpoint, so the full two-part POC is not complete.
- **Verified model identity from supplied output:** models/takein_model_pipeline.joblib is 6,046,796 bytes, classes 0 through 3, SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82. This digest was computed on Ismail's Mac; no assistant re-hash or shared publication is claimed.
- **Shared handoff status:** API patch/model remain local working-copy changes. Reviewed scripts/audits/provenance and a published PR still need completion. No GitHub push or canonical-document update has been performed by this workflow.
- **Unknown/unverified:** Full two-part integration, DigitalOcean training/deployment/public endpoint, production database/network/secrets controls, scanning/centralized observability, retraining cadence and final costs.
- **Current task:** Apply/publish approved status and handoff records safely, keep the real-model milestone reviewable, then implement separate fictional prioritization and validate/deploy the course POC. Do not repeat completed setup without a specific diagnostic reason.

## September 30 Local Test Setup

Container mis547-team2-postgres uses image postgres:18 and persistent volume mis547-team2-postgres-data. Host binding is 127.0.0.1:5433 to container 5432. This is a local development test, not the selected cloud architecture. Private DATABASE_URL is in api/.env; API serves on 127.0.0.1:8000. The new proposed shared ignore rules preserve the existing patterns and add .venv/. Detailed proposed evidence/handoff path: docs/local-model-handoff.md. Localhost does not establish an instructor-accessible cloud endpoint.

## System Boundary

The proof of concept uses fictional Takein information only. It does not predict layoffs, guarantee ROI, or modify real systems. It does not autonomously issue refunds, change orders, dispatch drivers, calculate delivery times, make fraud decisions, modify accounts/payments, change restaurant settings, or send unreviewed customer messages. A person decides whether to pilot, defer, route, or reject a recommendation.

## Context-Control Rule

Before responding to a project question or proposing a project change, read this file, `docs/decision-log.md`, and `docs/project-tracker.md` if it exists. Distinguish established decisions from documented artifacts, user-reported evidence, proposals, and unknowns. Do not infer project completion from an assignment or a local test. Any approved change to scenario, scope, data, target, model, database, architecture, system boundary, or ownership requires coordinated updates to context and decision log; update the tracker when ownership or status changes. Show the complete proposed content and obtain Ismail's explicit confirmation before creating, updating, deleting, or pushing any GitHub file.
