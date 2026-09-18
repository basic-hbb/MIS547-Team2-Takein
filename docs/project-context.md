# MIS 547 Team 2 — Canonical Project Context

## Project Scenario

**Takein: AI-Readiness Prioritization for Food-Delivery Operations** is the project title used in the submitted midterm update. Takein is a fictional 25-person local food-delivery application.

## Primary Use Case

The proof of concept identifies and ranks one to three practical first-90-day opportunities for AI assistance or limited automation. AI-assisted technical-incident and support-request classification/routing is the leading Takein demonstration example, with human review for low-confidence, sensitive, or unusual cases.

## Two-Part Design

1. **General public-data model:** estimates whether a type of task is generally a plausible candidate for AI assistance or limited automation.
2. **Fictional Takein prioritization:** combines the general model result with fictional, team-reviewed business assumptions to identify one to three practical first opportunities.

## Current Model, Data, and Database Decisions

- **Training data:** O*NET 29.1 task data and Global Automation Atlas U.S. data.
- **Join key:** `task_id`.
- **Target label:** Atlas `exposure_level`.
- **Planned baseline:** TF-IDF task-text features and multiclass logistic regression.
- **Database:** PostgreSQL only. PostgreSQL stores fictional assessments, model outputs, priority scores, recommendations, timestamps, request status, and error records. Raw O*NET and Atlas files remain in the offline training workflow.

## System Boundary

The proof of concept uses fictional Takein information only. It does not predict layoffs, guarantee ROI, or modify real systems. It does not autonomously issue refunds, change orders, dispatch drivers, calculate delivery times, make fraud decisions, modify accounts/payments, change restaurant settings, or send unreviewed customer messages.

## Team Ownership

- **Ismail Saifudin:** project scope, methodology documentation, fictional scenario, architecture, security/observability/deployment coordination, integration, and final-report coordination.
- **Manny Ries:** public-data join, model dataset, baseline model, evaluation, saved pipeline, and model handoff documentation.
- **Aayushi Pandey:** local FastAPI application, PostgreSQL schema and persistence, endpoint testing, and API setup documentation.

## Current Task and Blocker

- **Current task:** Prepare the model-to-API integration contract and collect reviewable artifacts from Manny and Aayushi.
- **Active blocker:** The documented direct O*NET–Atlas join has not been executed locally. Joined-row counts, missing/duplicate notes, a clean dataset, and baseline evaluation are pending Manny's artifact.

## Context-Control Rule

Before responding to a project question or proposing a project change, read this file, `docs/decision-log.md`, and `docs/project-tracker.md` if it exists. Treat these documents and the submitted midterm as authoritative. If a claim is not documented or verifiable, label it **Unknown** or **Proposal** rather than inferring it from unrelated files.
