# Team 2: Current Tasks

**Proposed revision: September 29, 2026.** This operational list reflects Ismail's approved use of his local contingency as the active model integration path. It does not imply that the shared repository, API, cloud training or endpoint has already been updated. Each owner posts a path, run command, result and blocker; no whole-team review of intermediate steps.

## Project reminder

Takein is a fictional 25-person local food-delivery application. A public-data task-exposure model informs a **separate**, human-reviewed prioritization using fictional Takein assumptions to rank one to three practical first-90-day AI-assistance opportunities. Human-reviewed support-request triage is the leading example, not the whole product. Do not use real Takein customer, employee, order, payment, or operational data.

**Established decisions:** O*NET 29.1 task data plus Global Automation Atlas U.S. labels joined on task IDs; Atlas `exposure_level` target; fitted TF-IDF and multiclass logistic regression; PostgreSQL as the structured serving database. The DigitalOcean cloud proof of concept must provide a callable inference endpoint. The previous tracker recorded October 10, 2026 at 11:59 p.m. Arizona time as the final deadline; check the course schedule for changes.

## Ismail: Contingency model and integration

**Do now:** Prepare the September 23 Mac-trained fallback for shared use. This is the active path after Ismail reported instructor advice and explicitly approved the switch September 29. Keep the current model/data/target decisions; do not present local training as cloud training.

**Provide for integration:**

- `takein_download_and_prepare.py`, `takein_model_contingency_runner.py`, `takein_model_adapter.py`, and `artifacts/model_pipeline.joblib`; source and join audits; test metrics; exact package versions and run instructions.
- A documented input of task text and output including the predicted `exposure_level`, its class probabilities/confidence if available, and human-review disclosure. Confirm actual shape from code instead of assuming the guide example is final.
- Provenance: O*NET 29.1 Task Statements and Atlas U.S. labels; 18,776 joined rows, 0.5950 accuracy and 0.5559 macro F1 are **reported local results** in `takein-local-backup-model-record.md`, not an independent/cloud test. The recorded run did not show a separate Atlas metadata download.
- A safe shared branch/PR or handoff location if approved. Exclude `.venv`, secrets and unnecessary raw public datasets. Test loading the fitted pipeline in the environment Aayushi will use.

**After the handoff:** Coordinate the API glue and local smoke test, the actual training-location/retraining explanation, cloud/network diagram, security/log/cost evidence, DigitalOcean deployment and final report. The instructor encouraged cloud training; rerun on DigitalOcean if selected and record evidence before claiming it happened.

**Status:** Local model and adapter run reported; shared package, portability, cloud training and API integration not yet verified.

## Aayushi: Integrate API and PostgreSQL

**Existing foundation:** The September 25 work log records merged PR #1 with `GET /health`, `POST /recommendations`, PostgreSQL schema and a teammate-reported local test using a temporary `stub_pending_model` result: https://github.com/basic-hbb/MIS547-Team2-Takein/pull/1 . Do not redo the first milestone from scratch.

**Do next:**

- Review the actual saved pipeline/adapter input and output with Ismail. Use the fitted TF-IDF transformer at inference time; do not refit it on API requests.
- Replace the temporary exposure result with the real saved-model prediction while keeping fictional Takein workload/value/readiness/risk logic separate. Do not turn an Atlas exposure label into an invented support-ticket category.
- Keep linked fictional `assessments` and `recommendations` records in PostgreSQL, a human-review flag and explicit errors if the model cannot load.
- Run one valid and one invalid request; record actual curl commands/outputs, model version/path and matching sanitized database IDs. Help deploy and test the smallest appropriate DigitalOcean service after local integration works.

**Status:** Foundation merged; contingency model integration, complete local test and cloud endpoint not verified.

## Manny: Nonblocking model handoff

Manny's original public-data/model assignment is documented in the prior plan. As of Ismail's September 29 report, no reviewable model/data artifact had been supplied. If one is available, send its exact PR/path, source counts, training result, saved pipeline and run instructions so it can be evaluated without delaying the current integration path. Do not infer that no private work exists or attribute anyone else's work to Manny.

**Status:** No reviewable handoff reported as of September 29; not on the current critical path. The detailed model-building steps remain available in the how-to guide for a separately submitted artifact.

## Lean handoff and testing

1. Ismail supplies the model path, dependency versions, new-task example and actual output; Aayushi confirms it loads in her API environment.
2. The integrator checks one complete local fictional assessment: real exposure prediction, separate priority/recommendation, API response and linked PostgreSQL record. Also test one invalid input. No whole-team review of every intermediate file.
3. Before submission, someone outside the hosting environment calls the live URL with sample fictional data and records the response, errors, database evidence, logs and actual resource/network diagram.
4. Update the tracker for a meaningful artifact, blocker, ownership, integration or deployment milestone. The decision log and context must record the approved model-handoff ownership change. Do not change model/data/target/database/scope without separate approval.

```text
Owner and date:
PR/path or local-only path:
Command and real result:
What is still unverified:
Blocker and next action:
```

Never put passwords, `.env`, `.venv`, real Takein data or private personnel notes into shared GitHub documentation. Before any GitHub file write, show the entire proposed content to Ismail and obtain explicit confirmation.
