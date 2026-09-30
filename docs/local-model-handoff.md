# Takein local model/API handoff and evidence

**Proposed September 30 document, awaiting Ismail's approval for application/publication.** Contingency model and local test: Ismail Saifudin. API/PostgreSQL foundation: Aayushi Pandey, PR #1. Results below come from Ismail's supplied terminal output, not an assistant-run reproduction.

## Boundary and availability

Fictional Takein uses a general public-data task-exposure model and separate fictional-business prioritization. This record verifies only the local exposure-model/API/PostgreSQL smoke test. The model is not an actual ticket-routing classifier, ROI forecast or layoff prediction. No real Takein operational/personnel/customer data is used. Business ranking remains unfinished. Local working-copy files have not been demonstrated in a shared model PR or cloud deployment.

## Model identity

- Local path: models/takein_model_pipeline.joblib.
- Size: 6,046,796 bytes.
- SHA-256 computed on Ismail's Mac: db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82.
- Type: fitted Pipeline with TF-IDF and logistic regression; classes 0, 1, 2, 3.
- Original retained workspace: ~/MIS547/takein.
- Shared working copy: ~/MIS547/MIS547-Team2-Takein.
- API originals backup: ~/MIS547/takein-api-backup.MBA86s.
- Approved local changes: api/main.py, api/requirements.txt, api/takein_model_adapter.py; copied model at the path above.
- Final reviewed training-script/audit/provenance paths and publication are still pending. No binary model is embedded in this document.

## Environment and provenance

Reported Python 3.13.15; scikit-learn 1.9.1; joblib 1.6.0; NumPy 2.5.3; scipy 1.18.1. Installed API packages include FastAPI 0.142.2, Uvicorn 0.54.0, Pydantic 2.13.5, psycopg2-binary 2.9.13 and python-dotenv 1.2.3. Separate repository .venv installed successfully; pip check reported no broken requirements. The original training environment was retained.

Established sources: O*NET 29.1 Task Statements and Global Automation Atlas U.S. task-country labels. The earlier local record reports a direct Task ID/task_id join, Atlas iso3 USA filter, 18,776 joined rows, exposure_level target, test accuracy 0.5950479233226837, macro F1 0.5559105168328011 and weighted F1 0.5810656224949322. A separate Atlas metadata download/join was not shown. These are earlier reported training results, not recomputed by the September 30 API test. Source/run audit evidence is in the MIS547 Project File takein-local-backup-model-record.md; reviewed shared provenance and reproducibility remain to be packaged.

## Local runtime

PostgreSQL runs in mis547-team2-postgres, image postgres:18, persistent volume mis547-team2-postgres-data, host binding 127.0.0.1:5433 to container 5432. Local database/role is takein. This is a development setup, not production privileges or the selected cloud architecture.

Private DATABASE_URL is configured in api/.env. Do not print or commit it. MODEL_PATH is models/takein_model_pipeline.joblib; the approved API resolves relative model paths from repository root. The shared .gitignore proposal preserves .env, venv/, __pycache__/, *.pyc and .DS_Store, adding .venv/. This does not prove a comprehensive secret scan.

Successful launch from repository root:

```bash
source .venv/bin/activate
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

A new reviewer needs the reviewed code, trusted model with the recorded digest, compatible Python/dependencies, reachable PostgreSQL and privately configured DATABASE_URL. Install api/requirements.txt into a separate environment. Do not copy someone else's .venv or credentials, or load untrusted joblib artifacts. The existing local container/volume/config must not be recreated blindly.

## Observed results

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

Shared publication/reproducible training handoff, separate fictional scoring, full two-part request, DigitalOcean training/deployment, instructor-accessible URL, production privileges/network/secrets, scanning/centralized observability, retraining policy and cloud costs remain unverified.

The course expects DigitalOcean project resources and cloud implementation, with training/retraining explanation and sample inference data. The final rubric evaluates data/preprocessing, implementation, security including no secrets in version control, observability, costs, an accessible endpoint and repository README/access. This smoke test supports only part of that evidence. Localhost is not a public instructor endpoint. The model was trained on a Mac; contingency approval is not an inferred exemption from course expectations. This is not the final report.

## Publication gate

No GitHub push is authorized by this draft. Review exact files and complete proposed content, then obtain explicit confirmation before publication. Canonical context/log/tracker must reflect approved status updates together. Exclude credentials, .env, .venv and unnecessary raw data.
