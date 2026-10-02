# Takein model/API handoff and evidence

## Publication and authorship

October 1: Ismail approved and pushed the 12-file implementation/deployment/status batch to integrate-contingency-model in `23cbe0b15c6b5345837c06dfc88ebf1b22c04744`. GitHub confirmed that head; draft PR #2 remains open/unmerged. Earlier model/API milestone a506171 remains historical. This replaces the stale pending-publication wording, not the prior test history. The subsequent README/training/evidence handoff is proposed separately and not presumed published.

Ismail Saifudin: contingency training/artifact/provenance and integration. Aayushi Pandey: merged FastAPI/PostgreSQL foundation, PR #1, and support. Manny's separately assigned work may be reviewed; no private progress/motives inferred. AI assistance supported code drafts/debugging/docs; user-run results remain attributed to Ismail, not assistant/cloud/CI execution.

## Model identity and training history

Existing serving path models/takein_model_pipeline.joblib; 6,046,796 bytes; Mac SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82; fitted TF-IDF/logistic-regression Pipeline, classes 0-3. Original artifact artifacts/model_pipeline.joblib in ~/MIS547/takein; repository ~/MIS547/MIS547-Team2-Takein. API originals backup ~/MIS547/takein-api-backup.MBA86s; October 1 document backup /Users/ismail/MIS547/takein-docs-before-oct1-l3dc7t2k.

Reported Mac environment: Python 3.13.15; pandas 3.0.6; scikit-learn 1.9.1; joblib 1.6.0; NumPy 2.5.3; scipy 1.18.1; pyarrow 25.0.1. Earlier installed API versions reported FastAPI 0.142.2, Uvicorn 0.54.0, Pydantic 2.13.5, psycopg2-binary 2.9.13, python-dotenv 1.2.3; pip check passed. These are historical reported versions, not independently remeasured current cloud versions. The Dockerfile uses python:3.13-slim.

The original Mac run directly joined O*NET 29.1 Task Statements and Atlas task-country labels after iso3 = USA filter; no separate Atlas task-metadata file/join shown. O*NET 18,796 rows; Atlas USA 18,797; join 18,776; unmatched 20 / 21; zero reported conflicts. Stratified 80/20 row split, seed 547: 15,020 / 3,756. Accuracy 0.5950479233226837, macro F1 0.5559105168328011, weighted F1 0.5810656224949322. Matrix/counts/metrics agree by assistant recalculation of supplied files; no new training fit was executed. Identical task-text overlap across split was not audited and source URL mutability requires hash checks.

The reviewed original scripts and small audit/evaluation records are proposed under training/ with exact paths listed in training/README.md. The already published API adapter remains unchanged; it is not redundantly copied. No raw dataset/new binary in this batch. Existing source/run history also remains in Project file takein-local-backup-model-record.md.

## September 30 local smoke-test history

Local PostgreSQL container mis547-team2-postgres, image postgres:18, persistent volume mis547-team2-postgres-data, host 127.0.0.1:5433 -> container 5432; role/database takein. Local API 127.0.0.1:8000; private DATABASE_URL in api/.env; separate .venv. These development resources must not be blindly recreated or confused with cloud serving.

Startup loaded the saved pipeline and initialized tables. Health returned 200. Fictional task 'Classify and route incoming technical support requests to the correct human team.' returned 200, trained_model, exposure 2 and required human review. Legacy response explains general public exposure and does not calculate business priority/routing categories. Whitespace-only task returned 422 with 'task_text must contain non-whitespace text.' Independent SQL linked assessment 1 to that task/result; blank assessment count was 0. This was supplied Mac terminal evidence, not CI or a cloud run.

Successful root command was `python -m uvicorn api.main:app --host 127.0.0.1 --port 8000` in the configured environment. A fresh reviewer should follow api/README.md; root .env.example now configures server Compose password, not local API DATABASE_URL. Preserve existing private config; never share it or load untrusted joblib files.

## October 1 public prioritization and SQL

POST /priorities combines saved public exposure inference with separate demo-v1 fictional ratings. Value/workload/readiness/exposure/lower-risk weights 30/25/20/15/10%; linear demonstration normalization only. Strict rating integers 1-5, exposure 0-3, fictional boolean true, 1-20 candidates, top_n 1-3. Exposure 0 excluded; otherwise risk 4-5 deferred; otherwise readiness 1-2 prepare first; otherwise candidate review. All outputs require human review; eligible-first score-descending ranking with input-order ties; shortlist can be smaller/empty. Legacy /recommendations stays exposure-only.

At 21:11:31 UTC October 1, Ismail's outside-host POST returned 200, demo-v1, fictional true and batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b. Independent cloud SQL matched:

| Assessment | Rank | Opportunity | Exposure | Score | Status | Human review |
|---|---|---|---|---|---|---|
| 1 | 1 | Support-request triage assistance | 2 | 80.00 | candidate_for_human_review | true |
| 2 | 2 | Weekly incident summaries | 2 | 62.50 | candidate_for_human_review | true |
| 3 | 3 | Complaint-response drafting | 2 | 58.75 | defer_high_risk | true |

SQL also stored all three fictional ratings, demo-v1 and inputs_are_fictional true. Shortlist contained only 1 and 2. At 21:13:21 UTC, risk 6 returned 422 with location body/candidates/0/risk, message 'Input should be less than or equal to 5'. No separate invalid-request before/after row-count test was run. Outside-host health 200 was recorded in the preceding supplied work log.

Eleven offline scoring-rule tests passed in the assistant environment. Ismail's Mac publication command also ran the suite and returned OK before committing/pushing 23cbe0b. These are not exhaustive HTTP/model/DB/load/security/recovery tests or CI evidence. The assistant did not independently run cloud POST/SQL; browser retrieval failed. Future runtime availability must be checked rather than inferred from a dated result.

## Cloud arrangement and resource snapshot

Reported DigitalOcean host 45.55.79.89; operator SSH SQL used app /opt/Team2-Project, Compose project team2-project, service db. Reviewed API port 80:8000, PostgreSQL no published host port, postgres:18, declared postgres_data volume/DB healthcheck/shared bridge. The network name alone is not isolated networking proof. Exact provider ID/region/size/image/firewall/runtime mount evidence remains to be captured separately.

October 1 supplied snapshot: 2 CPUs, total RAM 3.8 GiB, 3.1 GiB available; root filesystem 77 GB total, 73 GB available. API team2-project-api-1 about 120.2 MiB/0.21% CPU; DB team2-project-db-1 about 32.61 MiB/0% CPU. This is observed serving headroom, not cloud-training measurements or price evidence.

The guarded cloud-training helper was conditionally approved but Ismail explicitly reported not starting it. It remains unrun/deferred while handoff/report work is prioritized; no cloud model/training result/cleanup or promotion occurred. Current model remains Mac-trained, DigitalOcean-served; no instructor cloud-training waiver was inspected.

## Reviewer handoff and safety

Root README provides a clone-free complete public sample and checked-out sample command. api/README.md provides accurate local setup/contracts/tests and returned-UUID SQL verification. training/README.md provides actual preprocessing/dependencies/hashes/original metrics and optional separate-workspace reproduction, not live retraining. Do not replace the live artifact or restart services merely to read these docs. Every successful demo call persists a new fictional batch; do not assume later IDs remain 1-3.

The public demonstration uses HTTP: no real/sensitive Takein data. Parameterized transactions, validation, human review and sanitized basic messages exist, but no complete TLS/auth/rate-limit/firewall/least-privilege/central-observability/recovery/scan evidence is established. Static health is not a database readiness probe. Real .env/.venv/private SSH material/raw data/private personnel notes must never be committed. Selected-file review is not comprehensive secret-history/container scanning.

Final report/diagrams, threat model/controls, logs/scans/monitoring, cost comparison, instructor collaborator access, retraining discussion and citations remain pending. Course expects DigitalOcean resources and training explanation; actual Mac training must be disclosed. Uploaded schedule groups final project October 11 at 11:59 PM AZ; survey October 10; recheck a later live assignment change separately. No final-grade/completion guarantee.

No GitHub write/PR edit/readiness/merge/live deployment/model or scope change is authorized just by this document. Complete proposals and explicit approval are required; synchronize canonical context/log/tracker and readable Project copies after approved publication. Preserve existing artifacts and configuration.
