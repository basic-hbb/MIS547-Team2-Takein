# MIS 547 Team 2 Project Tracker

**Proposed October 1, 2026 update, awaiting Ismail's approval and publication.** The deployed sample now has two-part/cloud smoke-test evidence. The implementation and these newer records are not yet published. GitHub PR #2 was rechecked open, draft and unmerged at head a506171ddb6bae1926fbc16871d26892e11137dc. No write or merge has been authorized by this proposal.

## Established Context and Course Date

Fictional 25-person Takein identifies one to three first-90-day AI opportunities using public exposure inference plus separate disclosed fictional prioritization. Human review is required; support/incident triage is a leading example, not the entire product. No real Takein data or autonomous operational action.

O*NET 29.1 / Atlas U.S. task records join by task ID; exposure_level target; TF-IDF/logistic regression; PostgreSQL serving database. Ismail owns the approved contingency artifact/provenance/integration; Aayushi retains the API/PostgreSQL foundation and integration/deployment support. Manny's private progress is unknown and the critical path does not wait for it.

Course deadline correction: uploaded schedule groups Final Course Project with October 11, 2026 at 11:59 PM Arizona time. October 10 applies to Student Course Survey. This corrects the older tracker wording; it is not a team scope decision. Recheck the current course assignment for later changes.

## Active Work

| Owner | Artifact or test | Status | Evidence or smallest remaining action |
|---|---|---|---|
| Ismail, contingency handoff | Pipeline, adapter, dependencies, reproducible training/source/audits | Model/API published earlier; provenance handoff incomplete | Saved pipeline 6,046,796 bytes; Mac SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82. Earlier Mac run: 18,776 rows, accuracy 0.5950, macro F1 0.5559. Package reviewed scripts/audits; separate Atlas metadata step was not shown. |
| Aayushi, foundation; Ismail, integration | Saved-model inference, HTTP and linked PostgreSQL persistence | September 30 local smoke test passed; model/API earlier published in draft PR #2 | PR #1 foundation credited to Aayushi. Supplied health/valid POST 200, blank 422, linked assessment 1 and blank count 0. Preserve history; no claim of exhaustive testing. |
| Ismail with Aayushi support | Separate fictional prioritization | Implemented and deployed; sample two-part smoke test passed; publication pending | Reviewed api/takein_prioritization.py, api/main.py, examples/priorities-example.json and tests/test_takein_prioritization.py. demo-v1; bounded fictional ratings; all review-required; first two shortlisted, high-risk complaint deferred. Eleven offline rule tests passed in assistant environment, not a supplied Mac/CI run. |
| Ismail with Aayushi support | Cloud serving and persistence | Public sample and independent cloud SQL passed; deployment files publication pending | Reported host 45.55.79.89; app /opt/Team2-Project; Compose project team2-project. Public POST 200; SQL matches batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b, assessments 1-3, scores 80.00/62.50/58.75. Risk 6 returns 422. Capture exact provider/runtime metadata without exposing credentials. |
| Ismail | Coordinated publication and handoff | Current task: review/approve full batch | Existing branch integrate-contingency-model, draft PR #2. Review all 12 changed/new files, apply approved document replacements, then obtain separate exact commit/push approval. Do not merge or alter PR readiness without separate approval. |
| Ismail, active model owner | Cloud training/retraining and cadence | Not evidenced; current artifact Mac-trained | Review/publish reproducible training code and capture justified cloud training/retraining provenance, capacity/timing and cadence. Do not claim cloud deployment means cloud training. |
| Ismail, security/observability coordination; team review | Threat model, controls, safe logs/scans and costs | Partial basic implementation; final evidence incomplete | Placeholder .env.example; reviewed .dockerignore exclusions; parameterized DB writes; basic sanitized application logs. API is HTTP; firewall/TLS/auth/rate limits/least privilege, central monitoring/recovery and scans not established. No full-history secret-scan claim. Capture resource and spend evidence. |
| Manny, earlier assignment | Share separately assigned reviewable artifact | Prior handoff unreported as of September 29; current private work unknown | Record any actual artifact fairly; do not infer motives/private completion or replace active pipeline without approval. |
| Ismail, final-report coordination with contributions | Diagrams, limitations, data/model explanation, security/logs, cost comparison, README/access, citations and callable example | Pending remaining rubric evidence | Public endpoint/sample now supports part of the handoff. Repositories must describe functionality and be accessible to instructor. Final report is not complete. |

## Evidence Boundaries

The cloud sample returned exposure 2 for each of three demonstration tasks, demo-v1, inputs_are_fictional true and human_review_required true. Independent SQL matched stored fictional inputs/results. Eligible scores were 80.00 and 62.50; high-risk score 58.75 was deferred. Invalid risk 6 returned HTTP 422. No before/after invalid-request row-count test, restart, volume recovery, load test or exhaustive security test is claimed.

Evidence comes from Ismail's terminal output; the assistant did not independently execute cloud POST/SQL. Its parsing and 11 rule tests used the uploaded source in its own environment only. Browser retrieval of the public endpoint failed and is not independent verification.

The reviewed Compose config declares postgres:18, a postgres_data volume at /var/lib/postgresql, DB healthcheck, shared bridge network and API host port 80. PostgreSQL has no host port mapping. A network name does not establish isolated networking, and declared volume/config does not replace runtime inspection. Do not invent resource ID, region, size, firewall or provider spend.

## Development and Safety

September 30 local resources: mis547-team2-postgres; postgres:18; volume mis547-team2-postgres-data; localhost binding 127.0.0.1:5433. Private api/.env and separate .venv remain local. Cloud runtime is separate. Do not recreate containers/volumes/config or blindly rerun deployment. Current runtime must be checked after future changes.

Do not commit real .env, credentials, SSH private material, .venv, cache files or unnecessary raw data. Shared .gitignore travels with the repository; local exclusions alone do not protect future clones. Selected review is not comprehensive secret scanning.

## Status and Approval Rules

Established decision means recorded/approved policy; verified artifact means inspected files or clearly attributed supplied results; proposal awaits approval; unknown is not documented or verifiable. A passed smoke test does not mean final production/course completion. Record exact blocker, owner and smallest next action.

Synchronize context/log/tracker for approved changes. Show complete proposed contents and obtain explicit approval before GitHub writes. Local replacement, commit, push, PR edit/readiness, merge and runtime actions are separate approval boundaries. Keep readable Project-file copies synchronized after publication.
