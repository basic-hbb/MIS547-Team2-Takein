# Takein Project Scope

## Project Definition

Takein is a fictional 25-person local food-delivery application. This MIS 547 proof of concept helps Takein identify and prioritize one to three recurring work tasks that it should consider first for AI assistance or limited automation.

The system uses two separate components. First, a public-data machine-learning model estimates a task's general automation exposure or AI suitability. Second, fictional Takein business-assessment inputs show how the company could combine that general result with workload, value, readiness, and risk to prioritize practical first-90-day opportunities.

## Business Problem

Takein support and operations staff process recurring digital requests about late deliveries, missing items, account access, payment questions, restaurant-order synchronization, and driver-app problems. The business needs a structured way to decide which internal tasks should be considered first for AI assistance or limited automation.

One likely early recommendation is AI-assisted classification and routing of incoming technical incidents or support requests, with human review of low-confidence, sensitive, or unusual cases.

## Public-Data Model

The planned model uses public O*NET 29.1 task information and Global Automation Atlas U.S. task-level labels. The planned direct identifier-based join uses `task_id`; the planned target is Atlas `exposure_level`. The planned baseline is multiclass logistic regression with TF-IDF task-text features, subject to Manny's reproducible local data-join validation.

The model answers: **Could AI plausibly help with this type of task?**

## Fictional Takein Prioritization

The model output will be combined with team-reviewed, AI-generated fictional Takein assessment inputs: task volume, minutes per task, business importance, data readiness, data sensitivity, exception rate, human-review availability, and integration difficulty.

These fictional inputs do not train the model. They demonstrate how Takein could rank one to three practical first-90-day opportunities.

The prioritization layer answers: **Should this fictional business try this task first?**

## In Scope

- Reproducible O*NET 29.1 and Global Automation Atlas U.S. data-join validation using `task_id`.
- A simple supervised baseline model that predicts Atlas `exposure_level`.
- A saved model pipeline loadable by the serving application.
- Clearly labeled fictional Takein assessment inputs and simple priority logic.
- A FastAPI endpoint that returns a model result, priority, recommendation, and explanation.
- PostgreSQL storage for fictional assessment inputs, model output, priority score, recommendation, timestamps, request status, and errors.
- A minimum DigitalOcean deployment, logs, basic security controls, repository documentation, endpoint demonstration, and cost discussion.

## Out of Scope

- Real Takein customer, employee, order, payment, delivery, or operational data.
- Predictions of layoffs, employee replacement, guaranteed ROI, actual savings, or actual business outcomes.
- Autonomous refunds, order changes, driver dispatch, delivery-time calculation, fraud decisions, payment/account changes, or unreviewed customer communication.
- A polished customer website, mobile app, AI agents, RAG, LLM fine-tuning, deep learning, complex microservices, real-time streaming, Kubernetes, Terraform, full CI/CD, or advanced monitoring unless explicitly required by the course rubric.

## Human Review and Disclosure

The model produces a general task-level suitability signal, not a final operational decision. A human remains responsible for reviewing every recommendation and deciding whether to pilot, defer, route, or reject an opportunity.

> The Takein assessment inputs in this proof of concept are AI-generated fictional scenario assumptions reviewed by the project team. They are not real client data and are not used to train the machine-learning model.
