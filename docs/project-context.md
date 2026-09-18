# MIS 547 Team 2 — Canonical Project Context

## Project

**Takein: AI-Readiness Prioritization for Food-Delivery Operations**

## Business Scenario

Takein is a fictional 25-person local food-delivery application.

## Primary Use Case

Human-reviewed AI-assisted technical-incident and support-request triage. The system helps prioritize and route fictional Takein technical incidents or support requests; it does not independently resolve them or make changes to food-delivery operations.

## ML Task

Multiclass task-text classification using TF-IDF features and logistic regression as the planned baseline, subject to validation after the documented data join.

## Training Data

O*NET version 29.1 task data joined to Global Automation Atlas U.S. data using `task_id`.

## Target Label

Atlas `exposure_level`.

## Serving Database

PostgreSQL only. PostgreSQL stores fictional assessment inputs, model outputs, priority scores, recommendations, timestamps, request-status information, and error records. Raw O*NET and Atlas files remain part of the offline training process and are not copied in full to the serving database.

## Expected System Workflow

1. A user submits a fictional Takein technical-incident or support-request assessment to the API.
2. The API applies the same text preprocessing used during training.
3. The API loads the saved model pipeline and predicts `exposure_level`.
4. The service returns a model-informed exposure level, priority, recommendation, and explanation.
5. PostgreSQL stores the fictional request and result for auditability.
6. A human reviewer decides how to handle, route, or escalate the request.

## System Boundary

The proof of concept does not autonomously issue refunds, change orders, dispatch drivers, make fraud decisions, modify accounts or payments, change restaurant settings, or send unreviewed customer communications. It uses fictional Takein data only.

## Team Ownership

- **Ismail Saifudin:** project coordination, documentation, architecture, model/API integration, progress tracking, and final-report coordination.
- **Manny Ries:** O*NET–Atlas data join, baseline model training/evaluation, saved model artifact, and model handoff documentation.
- **Aayushi Pandey:** local FastAPI application, PostgreSQL schema/persistence, endpoint behavior, testing evidence, and API setup documentation.

## Current Status

- Corrected project scope: complete in `docs/project-scope.md`.
- Model/data work: assigned to Manny; artifact pending.
- API/database work: assigned to Aayushi; artifact pending.
- Next Ismail deliverable: model-to-API integration contract and delivery tracker.

## Context-Control Rule

This file and `docs/decision-log.md` are the canonical project source of truth. Before proposing, drafting, or changing project scope, data, model, database, architecture, or roles, read both files. If a request conflicts with them or the evidence is incomplete, stop and ask Ismail before proceeding.