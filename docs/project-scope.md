# Takein Project Scope

## Purpose

Takein is a fictional workforce-transition planning service. It helps organizational leaders identify job tasks that may be more exposed to AI-enabled automation or augmentation, then prioritize where to conduct a human review, employee-skills assessment, or reskilling discussion.

The MIS 547 proof of concept accepts a fictional task assessment through an API, applies a trained baseline classification model to task text, returns an exposure-level prediction and plain-language recommended action, and records the assessment and recommendation in PostgreSQL for auditability.

## Business Problem

Organizations often lack a consistent way to identify recurring work tasks that may be candidates for AI augmentation. Manual review across a large task inventory is time-consuming and inconsistent. Takein provides an initial, model-informed prioritization signal so leaders can direct human review and workforce-planning conversations toward the tasks that may warrant attention first.

## Proof-of-Concept Objective

Build and deploy a small, end-to-end machine-learning inference system on DigitalOcean that:

1. Uses public task and AI-exposure data to train a baseline text-classification model.
2. Receives fictional Takein task-assessment data through a REST API.
3. Produces an exposure-level prediction, priority, and plain-language recommendation.
4. Stores both the submitted assessment and returned recommendation in PostgreSQL.
5. Provides a documented endpoint, sample curl request, and reproducible repository artifacts.

## In Scope

- A reproducible public-data preparation and model-training workflow.
- A baseline supervised text-classification model using task text as input and an Atlas exposure-level label as target.
- A saved model pipeline that can be loaded by the API.
- A FastAPI inference endpoint for fictional task-assessment requests.
- PostgreSQL tables for assessments and recommendations.
- A model-informed response containing exposure level, priority, recommendation, and explanation.
- DigitalOcean deployment of the proof of concept.
- Basic application logging, database audit records, and error handling.
- Basic security controls: no committed credentials, environment-based configuration, restricted database access, and static-code or container-scanning evidence where practical.
- An architecture diagram, cost evaluation, repository documentation, and curl-based demonstration evidence.

## Out of Scope

- A public-facing website or polished graphical user interface.
- Authentication, employee accounts, or role-based dashboards.
- Real customer, employee, personnel, or proprietary Takein data.
- Automated hiring, firing, promotion, compensation, scheduling, or any other employment decision.
- Treating a prediction as a definitive statement that a role will be replaced by AI.
- Production-scale data ingestion, continuous retraining, autoscaling, or a fully automated CI/CD pipeline.

## Responsible-Use Boundary

The model output is a prioritization signal for human review, not an employment decision. A predicted exposure level may help identify tasks for a workforce-planning discussion, workflow analysis, or reskilling assessment. Human decision-makers must review task context, business needs, fairness considerations, and potential employee impact before acting.

## Success Criteria

The proof of concept is successful when the team can demonstrate all of the following:

- The model-training dataset can be reproduced from documented public sources.
- The trained baseline model can be evaluated and saved as a reusable artifact.
- A reviewer can send fictional task-assessment data to a working endpoint.
- The endpoint returns a readable, model-informed recommendation.
- The API stores the submitted assessment and resulting recommendation in PostgreSQL.
- The deployment, repository, logging/security approach, and estimated cloud costs are documented for the final report.
