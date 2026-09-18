# Takein Project Scope

## Project Context

Takein is a fictional 25-person local food-delivery application. The company receives technical incidents and operational support requests related to its food-delivery platform. These requests may involve recurring application, delivery, account, order, restaurant, payment, or customer-support workflows.

The MIS 547 project will build a proof of concept for AI-readiness prioritization that supports human-reviewed technical-incident and support-request triage.

## Business Problem

A small food-delivery company can receive technical incidents and support requests faster than a limited operations or technical-support team can consistently review, categorize, and prioritize them. Manual triage can be slow and inconsistent, particularly when requests contain similar task descriptions but vary in urgency and potential suitability for AI-assisted handling.

Takein needs a lightweight system that can analyze a task or support-request description, produce a task-level classification result, and return a priority and recommendation for human review and routing.

## Proof-of-Concept Objective

The project will implement a cloud-hosted machine-learning inference service that:

1. Trains a baseline multiclass classifier using public O*NET task data joined with Global Automation Atlas U.S. data through `task_id`.
2. Uses task-text features to predict an Atlas-based `exposure_level`.
3. Accepts fictional Takein technical-incident or support-request assessments through an API.
4. Returns a model-informed exposure level, priority score, recommendation, and explanation.
5. Stores the assessment, model output, priority, recommendation, timestamps, request status, and error records in PostgreSQL.
6. Provides a documented, testable inference endpoint deployed using DigitalOcean resources.

## Intended Workflow

1. A Takein support or operations user submits a fictional technical incident or support-request description.
2. The FastAPI service preprocesses the task text using the same approach used during model training.
3. The API loads the saved model pipeline and predicts an `exposure_level`.
4. The service maps the model result to a human-readable triage priority and recommendation.
5. The API returns the result as JSON.
6. PostgreSQL records the request and response for auditability and later review.
7. A human reviewer decides how to handle, route, or escalate the request.

## In Scope

- A documented O*NET 29.1 and Global Automation Atlas U.S. data-join process using `task_id`.
- Training and evaluation of a simple multiclass baseline model, initially planned as logistic regression with TF-IDF task-text features.
- A saved model pipeline that can be loaded by the API.
- A FastAPI endpoint for fictional Takein task, incident, or support-request input.
- PostgreSQL as the single structured serving database.
- Database records for fictional assessment inputs, predictions, priority scores, recommendations, timestamps, request status, and errors.
- DigitalOcean deployment of the working proof of concept.
- Basic logging, error handling, security controls, and observability evidence.
- A curl-based endpoint demonstration, README instructions, architecture documentation, repository links, and cloud-cost evaluation.

## Out of Scope

- A consumer-facing food-ordering website or mobile application.
- Changes to Takein orders, refunds, deliveries, restaurant settings, accounts, or payments.
- Automated driver dispatch, fraud determinations, refunds, order cancellation, or unreviewed communication with customers.
- Real Takein customer, employee, order, financial, or operational data.
- A claim that model output is a final operational decision.
- A full production-scale retraining platform, continuous deployment pipeline, autoscaling system, or polished graphical user interface.

## Human Review and Responsible Use

The model produces a task-level prioritization signal to assist a human reviewer. It does not independently resolve technical incidents, alter food-delivery operations, or make customer-impacting decisions.

A human reviewer remains responsible for validating the request context, evaluating potential business impact, selecting the appropriate support or operational response, and approving any follow-up action.

## Data Boundary

The raw O*NET and Global Automation Atlas files belong to the offline data-preparation and model-training workflow. They will not be copied in full into the serving database.

PostgreSQL will contain only fictional Takein assessment inputs and application records needed to demonstrate inference, recommendations, statuses, timestamps, and error handling.

## Success Criteria

The proof of concept is successful when the team can demonstrate that:

- The public training-data join is documented and reproducible.
- A baseline model has been trained, evaluated, and saved as a reusable artifact.
- A user can submit fictional Takein technical-incident or support-request data to a working API endpoint.
- The endpoint returns a model-informed result, priority, recommendation, and explanation.
- PostgreSQL stores the submitted assessment and returned result.
- The DigitalOcean deployment, architecture, repository documentation, security approach, observability evidence, and estimated cloud costs are documented for the final report.
