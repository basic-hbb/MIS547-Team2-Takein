# Takein model/API handoff: local history and cloud evidence

**Proposed October 1, 2026 update, awaiting Ismail's approval and publication.** The September 30 sections preserve supplied local history. The October 1 section records newer prioritization/public HTTP/cloud SQL evidence. Contingency artifact and integration: Ismail Saifudin. API/PostgreSQL foundation: Aayushi Pandey, PR #1. User terminal results are not assistant-run cloud tests.

## September 30 boundary and publication history

Fictional Takein uses a general public-data task-exposure model and separate fictional-business prioritization. This record verifies only the local exposure-model/API/PostgreSQL smoke test. The model is not an actual ticket-routing classifier, ROI forecast or layoff prediction. No real Takein operational/personnel/customer data is used. Business ranking was unfinished at that historical September 30 milestone; the newer implementation is recorded below. The model, API patch and milestone documents are published on integrate-contingency-model in milestone commit a506171ddb6bae1926fbc16871d26892e11137dc and draft [PR #2](https://github.com/basic-hbb/MIS547-Team2-Takein/pull/2). The PR is unmerged at this checkpoint. No cloud deployment had been verified at that historical checkpoint. On October 1, GitHub PR #2 remains open, draft and unmerged at the recorded head; newer prioritization/deployment files are not yet published.

## Model identity

- Local path: models/takein_model_pipeline.joblib.
- Size: 6,046,796 bytes.
- SHA-256 computed on Ismail's Mac: db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82.
- Type: fitted Pipeline with TF-IDF and logistic regression; classes 0, 1, 2, 3.
- Original retained workspace: ~/MIS547/takein.
- Shared working copy: ~/MIS547/MIS547-Team2-Takein.
- API originals backup: ~/MIS547/takein-api-backup.MBA86s.
- Approved local changes: api/main.py, api/requirements.txt, api/takein_model_adapter.py; copied model at the path above.
- Final reviewed training-script/audit/provenance paths and publication of those additional records are still pending; the saved model and API artifact are already published on the PR branch. No binary model is embedded in this document.

## Environment and provenance

Reported Python 3.13.15; scikit-learn 1.9.1; joblib 1.6.0; NumPy 2.5.3; scipy 1.18.1. Installed API packages include FastAPI 0.142.2, Uvicorn 0.54.0, Pydantic 2.13.5, psycopg2-binary 2.9.13 and python-dotenv 1.2.3. Separate repository .venv installed successfully; pip check reported no broken requirements. The original training environment was retained.

Established sources: O*NET 29.1 Task Statements and Global Automation Atlas U.S. task-country labels. The earlier local record reports a direct Task ID/task_id join, Atlas iso3 USA filter, 18,776 joined rows, exposure_level target, test accuracy 0.5950479233226837, macro F1 0.5559105168328011 and weighted F1 0.5810656224949322. A separate Atlas metadata download/join was not shown. These are earlier reported training results, not recomputed by the September 30 API test. Source/run audit evidence is in the MIS547 Project File takein-local-backup-model-record.md; reviewed shared provenance and reproducibility remain to be packaged.

## Local runtime

PostgreSQL runs in mis547-team2-postgres, image postgres:18, persistent volume mis547-team2-postgres-data, host binding 127.0.0.1:5433 to container 5432. Local database/role is takein. This is a development setup, not production privileges or the selected cloud architecture.

Private DATABASE_URL is configured in api/.env. Do not print or commit it. MODEL_PATH is models/takein_model_pipeline.joblib; the approved API resolves relative model paths from repository root. The shared .gitignore published on the PR branch preserves .env, venv/, __pycache__/, *.pyc and .DS_Store, adding .venv/. This does not prove a comprehensive secret scan.

Successful launch from repository root:

```bash
source .venv/bin/activate
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

A new reviewer needs the reviewed code, trusted model with the recorded digest, compatible Python/dependencies, reachable PostgreSQL and privately configured DATABASE_URL. Install api/requirements.txt into a separate environment. Do not copy someone else's .venv or credentials, or load untrusted joblib artifacts. The existing local container/volume/config must not be recreated blindly.

## September 30 observed local results

Startup reported model loaded/tables initialized and application startup complete.

GET /health returned HTTP 200 with {"status":"ok"}.

Valid fictional request:

```json
{"task_text":"Classify and route incoming technical support requests to the correct human team."}
```

HTTP 200 response:

```json
{"model_status":"trained_model","exposure_level":2,"recommendation":"Human review required: this is a general public-data task-exposure estimate. Consider it alongside fictional Takein workload, value, readiness, and risk. This endpoint does not yet calculate business priority or routing categories.","human_review_required":true}
```

Blank input {"task_text":"   "} returned HTTP 422 with 'task_text must contain non-whitespace text.' Independent SQL joined assessment 1 to its recommendation, containing the exact valid fictional task, trained_model, exposure 2 and human review t. SQL COUNT WHERE btrim(task_text) = '' returned 0.

To repeat HTTP checks after privately configuring and starting your own local instance:

```bash
curl -i http://127.0.0.1:8000/health
curl -i http://127.0.0.1:8000/recommendations \
  -H 'Content-Type: application/json' \
  -d '{"task_text":"Classify and route incoming technical support requests to the correct human team."}'
curl -i http://127.0.0.1:8000/recommendations \
  -H 'Content-Type: application/json' \
  -d '{"task_text":"   "}'
```

The observed exposure 2 result belongs to this artifact/input, not every future model version. Check linked SQL persistence separately; health alone is not persistence proof.

## Unfinished work and course boundary

Reviewed training/provenance/audits, cloud training/retraining, production privileges/network/secrets, scanning/centralized observability, cadence and costs remain open. Separate fictional scoring and the public/cloud two-part sample now have the October 1 evidence below. This does not make the full final submission complete.

The course expects DigitalOcean project resources and cloud implementation, with training/retraining explanation and sample inference data. The final rubric evaluates data/preprocessing, implementation, security including no secrets in version control, observability, costs, an accessible endpoint and repository README/access. This smoke test supports only part of that evidence. Localhost is not a public instructor endpoint. The model was trained on a Mac; contingency approval is not an inferred exemption from course expectations. This is not the final report.

## Publication gate

Ismail separately approved publishing the milestone branch and creating draft PR #2. This checkpoint does not authorize future writes, marking the PR ready, merging or deployment. Review complete proposed changes and obtain explicit confirmation for each future external write. Canonical context/log/tracker must reflect approved status updates together. Exclude credentials, .env, .venv and unnecessary raw data.

## October 1 reviewed implementation and cloud evidence

The reviewed source uses demo-v1, a separate demonstration rule, not a newly trained business model. Workload/value/readiness/risk are strict integers 1-5; exposure is 0-3. Contributions: value 30%, workload 25%, readiness 20%, exposure 15%, lower risk 10%, using linear normalization solely for the demonstration.

Exposure 0 is not shortlisted. Otherwise risk 4-5 is deferred; otherwise readiness 1-2 requires preparation; otherwise the opportunity is a candidate for human review. Every output requires human review. Eligible candidates rank first, then score descending, with stable input-order ties. POST /priorities accepts 1-20 candidates explicitly labeled inputs_are_fictional true and top_n 1-3; the shortlist can contain fewer than requested. POST /recommendations remains exposure-only.

Reviewed files: api/main.py, api/takein_prioritization.py, tests/test_takein_prioritization.py, examples/priorities-example.json, Dockerfile, compose.yaml, .dockerignore and .env.example. The password in .env.example is a placeholder, not a real credential. The assistant parsed all three supplied Python files and ran all 11 supplied scoring-rule tests successfully in its own environment on October 1. This is not a separate Mac/cloud/API integration run or CI evidence.

The reported DigitalOcean serving host is 45.55.79.89. Operator cloud SQL ran by SSH in /opt/Team2-Project, Compose project team2-project, service db. The reviewed Compose config declares API host 80 to container 8000; PostgreSQL has no published host port; both services use a bridge network; DB healthcheck and postgres_data volume are declared. Dockerfile uses python:3.13-slim. Exact provider ID/region/size, firewall and mounted-volume runtime evidence must be captured separately. Do not infer isolation from the network's name.

### Supplied public request and SQL

Outside-host POST /priorities returned HTTP 200 at 21:11:31 UTC on October 1. Independent cloud SQL later matched batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b:

| Assessment | Rank | Opportunity | Exposure | Score | Priority status | Human review |
|---|---|---|---|---|---|---|
| 1 | 1 | Support-request triage assistance | 2 | 80.00 | candidate_for_human_review | true |
| 2 | 2 | Weekly incident summaries | 2 | 62.50 | candidate_for_human_review | true |
| 3 | 3 | Complaint-response drafting | 2 | 58.75 | defer_high_risk | true |

SQL also confirmed stored fictional ratings, scoring_version demo-v1 and inputs_are_fictional true for all three. The public shortlist contained only assessments 1 and 2. Human review is required; no real operational action is authorized. An outside-host health 200 was recorded in the preceding supplied work log.

Changing the first candidate's risk to 6 returned HTTP 422 at 21:13:21 UTC, with location body/candidates/0/risk and message 'Input should be less than or equal to 5'. A separate before/after row-count test for this invalid request was not performed.

These tests prove the supplied sample's public model inference, separate fictional ranking, HTTP output and independently queried cloud persistence. They are not exhaustive load, security, restart or recovery tests. The assistant did not independently run the cloud POST/SQL; browser fetch attempts did not complete. Current model training remains the earlier Mac run, not a new cloud training run.

### Reviewer commands after publication

From a checkout containing the published implementation and sample, a reviewer can call the currently running fictional demo:

```bash
curl -i --connect-timeout 10 --max-time 30 \
  http://45.55.79.89/health

curl -i --connect-timeout 10 --max-time 60 \
  http://45.55.79.89/priorities \
  -H 'Content-Type: application/json' \
  --data-binary @examples/priorities-example.json
```

A valid call persists a new fictional batch; do not assume assessment IDs stay 1-3. Use the returned batch_id for an authorized operator's independent SQL verification. Do not supply SSH private keys or database credentials to a public API caller. Never use real Takein or sensitive data in this public HTTP demonstration.

Run offline scoring tests in the configured Python environment from repository root:

```bash
python -m unittest discover -s tests -p 'test_takein_prioritization.py' -v
```

### Remaining handoff and approval

Publish the reviewed implementation/deployment files and coordinated records to the existing PR branch after approval. Update README/public examples, review training scripts/provenance/audits, resolve cloud training/cadence evidence, verify instructor repository access and complete security/observability/cost/report/diagram evidence. The final rubric requires endpoint/sample and accessible repositories with READMEs; no UI is required. The uploaded schedule groups Final Course Project with October 11, 2026, 11:59 PM AZ; Student Course Survey is October 10. Verify any newer live course assignment change separately.

Basic application logs exist in reviewed code, but central persistence/monitoring is not established. HTTP/TLS/auth/rate limits, firewall, least-privilege users/roles, scan results, restart/recovery and final spend remain unverified. /health is a static response, not a continuous DB readiness test. No comprehensive secret-history or container scan is claimed.

This proposed recording does not authorize a code push, PR edit/readiness change, merge, redeployment, model replacement or new resource. Preserve existing data/configuration. Complete proposed content and separate explicit confirmation are required for each external write.
