# Takein Project Scope

**Proposed status alignment: September 29, 2026.** This revision records the approved active model handoff and does not broaden the project's business use case, data sources, target, model family, database, or system boundary.

## Project Definition

Takein is a fictional 25-person local food-delivery application. This MIS 547 proof of concept helps Takein identify and prioritize one to three recurring work tasks that it should consider first for AI assistance or limited automation.

The system uses two separate components. First, a public-data machine-learning model estimates a task's general automation exposure or AI suitability. Second, fictional Takein business-assessment inputs show how the company could combine that general result with workload, value, readiness, and risk to prioritize practical first-90-day opportunities.

## Business Problem

Takein support and operations staff process recurring digital requests about late deliveries, missing items, account access, payment questions, restaurant-order synchronization, and driver-app problems. The business needs a structured way to decide which internal tasks should be considered first for AI assistance or limited automation.

One likely early recommendation is AI-assisted classification and routing of incoming technical incidents or support requests, with human review of low-confidence, sensitive, or unusual cases. The current public-data model predicts a general task-exposure category, **not** the routing category of a real support request.

## Public-Data Model

The established plan uses public O*NET 29.1 task information and Global Automation Atlas U.S. task-level labels. The identifier alignment is O*NET `Task ID` to Atlas `task_id`; the target is Atlas `exposure_level`. The baseline is fitted TF-IDF task-text features plus multiclass logistic regression. This model answers: **Could AI plausibly help with this type of task?** It does not by itself know Takein-specific value or risk.

**Active integration path approved September 29:** Ismail's September 23 local contingency run is the primary model artifact to package and connect to the API. Ismail reports instructor advice to proceed with it and approved the switch because no reviewable handoff from Manny had been supplied as of September 29. The local run reported 18,776 joined task rows, test accuracy about 0.595, macro F1 about 0.556, a loadable joblib pipeline and adapter inference. These are terminal-based Mac results, not independent cloud tests; code, provenance and the final shared handoff still need inspection. The run did not show a separate Atlas task-metadata CSV or intermediate metadata join. Document the actual implemented direct-ID path accurately without claiming a change in data source or target. See MIS547 Project File `takein-local-backup-model-record.md`.

This is an ownership/status update, not a claim that Manny performed no work. Any later Manny artifact can be recorded and evaluated without blocking the approved contingency integration path.

## Fictional Takein Prioritization

The model output will be combined with team-reviewed, AI-generated fictional Takein assessment inputs: task volume, minutes per task, business importance, data readiness, data sensitivity, exception rate, human-review availability, and integration difficulty. These fictional inputs do not train the model. They demonstrate how Takein could rank one to three practical first-90-day opportunities. This layer answers: **Should this fictional business try this task first?**

## In Scope

- Reproducible validation of the O*NET 29.1 and Global Automation Atlas U.S. task-data join using aligned task IDs, with recorded matched/unmatched counts and source provenance.
- A simple supervised baseline predicting Atlas `exposure_level`, with metrics, limitations and a saved fitted text-processing/classifier pipeline.
- Clearly labeled fictional Takein assessment inputs and separate, human-reviewed priority logic.
- A FastAPI endpoint returning the real model result, priority, recommendation and explanation, with useful errors.
- PostgreSQL records for fictional assessment inputs, model output, priority score, recommendation, timestamps, request status and errors. Raw public training data stays outside the serving database.
- Minimum DigitalOcean deployment, actual process and cloud-resource/network diagrams, logs, basic security controls, repository documentation, a callable endpoint with sample curl and a cost/alternative discussion.
- Accurate disclosure of training location and retraining rationale. The September 23 Mac run is a local contingency; DigitalOcean training and live deployment must not be claimed until performed and documented.

## Out of Scope

- Real Takein customer, employee, order, payment, delivery or operational data.
- Predictions of layoffs, employee replacement, guaranteed ROI, actual savings or actual business outcomes.
- Autonomous refunds, order changes, driver dispatch, delivery-time calculation, fraud decisions, payment/account changes or unreviewed customer communication.
- A polished customer website, mobile app, AI agents, RAG, LLM fine-tuning, deep learning, complex microservices, real-time streaming, Kubernetes, Terraform, full CI/CD or advanced monitoring unless explicitly required by the course rubric.

## Human Review and Disclosure

The model produces a general task-level signal, not a final operational decision. A human remains responsible for reviewing every recommendation and deciding whether to pilot, defer, route or reject an opportunity.

> The Takein assessment inputs in this proof of concept are AI-generated fictional scenario assumptions reviewed by the project team. They are not real client data and are not used to train the machine-learning model.
