# MIS 547 Team 2: Canonical Project Context

**Proposed revision dated September 29, 2026.** This text records Ismail's decision to use his existing local model contingency for the integration path. It is not evidence that the GitHub repository, DigitalOcean training environment, or deployed API has already been updated.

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

- **Verified artifact from dated project work log:** Aayushi's FastAPI/PostgreSQL foundation was merged in PR #1 on September 25. Her reported local API/database test used a clearly labeled temporary model result; this does not establish real inference or a live deployment.
- **User-provided local evidence:** Ismail's backup pipeline and adapter loaded and predicted in his Mac environment. The local scripts, dependencies, and artifact still need inspection and a portable shared handoff.
- **Not yet verified:** The fallback in the API, a complete fictional-assessment-to-PostgreSQL result, training on DigitalOcean, a deployed live endpoint, and a selected retraining cadence or cloud resource plan. The instructor encouraged cloud training; do not describe the Mac run as cloud training. Record the actual location and timing of every run.
- **Current task:** Package and test Ismail's contingency pipeline with Aayushi's API, keep fictional priority logic separate, then validate the local end-to-end flow and deploy the smallest course-compliant DigitalOcean service. Cloud training or rerun needs an explicit implementation record before it can be claimed complete.

## System Boundary

The proof of concept uses fictional Takein information only. It does not predict layoffs, guarantee ROI, or modify real systems. It does not autonomously issue refunds, change orders, dispatch drivers, calculate delivery times, make fraud decisions, modify accounts/payments, change restaurant settings, or send unreviewed customer messages. A person decides whether to pilot, defer, route, or reject a recommendation.

## Context-Control Rule

Before responding to a project question or proposing a project change, read this file, `docs/decision-log.md`, and `docs/project-tracker.md` if it exists. Distinguish established decisions from documented artifacts, user-reported evidence, proposals, and unknowns. Do not infer project completion from an assignment or a local test. Any approved change to scenario, scope, data, target, model, database, architecture, system boundary, or ownership requires coordinated updates to context and decision log; update the tracker when ownership or status changes. Show the complete proposed content and obtain Ismail's explicit confirmation before creating, updating, deleting, or pushing any GitHub file.
