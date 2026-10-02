# Takein FastAPI and PostgreSQL

The current API loads Ismail's fitted public-data task-exposure pipeline at startup. It is no longer the temporary stub. `POST /recommendations` returns exposure-only advice; `POST /priorities` adds separate fictional-business ranking and persists the batch. No actual ticket-routing category or autonomous action is predicted.

## Existing environments first

Do not recreate Ismail's existing database/container/volume, overwrite `api/.env`, or restart the working cloud deployment just to follow this README. The root `.env.example` now contains a server Compose `POSTGRES_PASSWORD` placeholder; copying it into `api/.env` does not configure a local database URL. The earlier `takein_user`/`takein_pass` example was not a production credential design and is removed.

For a new authorized local reviewer: use a trusted checkout containing the model, compatible Python, reachable PostgreSQL, and a privately configured database/role allowed to create/alter the application's tables. Startup currently runs DDL, so do not claim a production least-privilege migration design. Provision a new review database under your own administration, not by altering the live cloud database.

## Install and configure locally

Run from repository root, in your own review checkout. Python 3.13 is the recorded compatible family; the original Mac run reported 3.13.15. The API's four scientific dependency versions are pinned in `api/requirements.txt`; other API dependency minimums are not a full environment lock.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r api/requirements.txt
python -m pip check
```

If your existing review environment is already configured, reuse it rather than overwrite it. Do not commit or transfer a virtual environment.

The API reads `api/.env`, or existing process environment variables. Required setting is `DATABASE_URL`; `MODEL_PATH` defaults to `models/takein_model_pipeline.joblib`, resolved from repository root. Privately URL-encode credential characters when constructing the database URL. Never paste or commit a real connection string.

For a new local checkout only, this prompt creates a private file without printing the database URL and refuses to replace an existing file:

```bash
python - <<'PY'
from pathlib import Path
import getpass
import os
p = Path('api/.env')
if p.exists() or p.is_symlink():
    raise SystemExit('Existing api/.env preserved; configure it privately instead.')
url = getpass.getpass('Private PostgreSQL DATABASE_URL: ').strip()
if not url or '\n' in url or '\r' in url:
    raise SystemExit('Invalid configuration input.')
with p.open('x') as f:
    f.write('DATABASE_URL=' + url + '\nMODEL_PATH=models/takein_model_pipeline.joblib\n')
os.chmod(p, 0o600)
PY
```

Verify the expected trusted serving artifact before loading it:

```bash
python - <<'PY'
from pathlib import Path
import hashlib
p = Path('models/takein_model_pipeline.joblib')
expected = 'db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82'
actual = hashlib.sha256(p.read_bytes()).hexdigest()
if actual != expected:
    raise SystemExit('Model digest mismatch; stop and review provenance.')
print('Serving artifact digest matches the recorded Mac artifact.')
PY
```

A matching digest identifies the recorded bytes; it is not a model-quality or malware guarantee. Never load an untrusted joblib/pickle file.

## Start your local instance

```bash
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

Startup loads the saved fitted Pipeline and initializes/extends PostgreSQL tables. Failure to load a model or connect to the database stops startup with a sanitized message; no temporary prediction is substituted. Serving remains local unless you explicitly approve a deployment change. See `compose.yaml` for the separate demonstrated cloud configuration; this README does not instruct a live redeployment.

## API contract

| Route | Input | Behavior |
|---|---|---|
| `GET /health` | None | Static `{"status":"ok"}`; not continuous DB readiness proof |
| `POST /recommendations` | Nonblank `task_text` | Saved exposure inference, human-review disclosure, linked SQL write; no business ranking |
| `POST /priorities` | `inputs_are_fictional: true`, 1-20 candidates, optional strict integer `top_n` 1-3 | Exposure for each task, demo-v1 ranking, batch persistence and shortlist |

A priority candidate has `name` (nonblank, at most 120 characters), `task_text` (nonblank, at most 4,000 characters), and strict integer `workload`, `value`, `readiness`, `risk` from 1 through 5. Extra candidate/request fields are forbidden. Strings, floats and booleans do not satisfy the rating fields. The fictional flag must be the actual boolean true. The legacy exposure-only request does not enforce the same priority-candidate text cap or explicit fictional flag, so it must also be used only for fictional demonstration text.

Responses from `/priorities` include `ranked_assessments`, `top_opportunities`, `scoring_version`, `disclosure`, `batch_id` and `inputs_are_fictional`. Each ranked record has model output, ratings, score, rank/status, explanation, required human review and stored assessment ID. Shortlisting is eligibility-first, then score descending, with stable input-order ties. Fewer than three or no opportunities is valid.

Exposure 0 is not supported for shortlisting; otherwise risk 4-5 is deferred; otherwise readiness 1-2 requires preparation; otherwise human review is required. Demo weights/linear normalization are disclosed demonstration choices, not calibrated business estimates.

## Tests and persistence

Use the current fictional sample from repository root:

```bash
curl -i http://127.0.0.1:8000/health
curl -i --connect-timeout 10 --max-time 60 \
  http://127.0.0.1:8000/priorities \
  -H 'Content-Type: application/json' \
  --data-binary @examples/priorities-example.json

python -m unittest discover -s tests -p 'test_takein_prioritization.py' -v
```

The 11 scoring-rule tests passed in the assistant environment; Ismail's October 1 Mac publication command also completed the test suite with `OK`. These are offline rule tests, not exhaustive HTTP/model/DB/CI coverage. The public smoke test and independent SQL results are recorded in `docs/local-model-handoff.md`.

Validate an invalid rating against your own local instance:

```bash
python -c 'import json; p=json.load(open("examples/priorities-example.json")); p["candidates"][0]["risk"]=6; print(json.dumps(p))' | \
  curl -i http://127.0.0.1:8000/priorities \
    -H 'Content-Type: application/json' --data-binary @-
```

Expected validation status is 422. Missing model returns 503; inference/scoring/DB runtime failures return sanitized 500 errors. Success is not returned if persistence fails.

The current startup DDL in `api/main.py` is authoritative for this implementation; the older `api/db/schema.sql`, if present, does not by itself document the added priority columns. Assessments store task text and optional fictional-input JSONB. Linked recommendations store model status/exposure, explanation, review flag, numeric score, rank/status, batch UUID and timestamps. The entire priority batch uses a single transaction with parameterized values.

After a successful priority call, an authorized database operator can use the returned UUID in this read-only query. Use privately configured database access; never put a live password into shared commands:

```sql
SELECT a.id, r.priority_rank, a.fictional_inputs->>'name' AS opportunity,
       r.exposure_level, r.priority_score, r.priority_status,
       r.human_review_required, a.fictional_inputs
FROM assessments a
JOIN recommendations r ON r.assessment_id = a.id
WHERE r.batch_id = '<returned-batch-uuid>'::uuid
ORDER BY r.priority_rank;
```

Replace the UUID placeholder with the actual response value. Do not expect IDs 1-3 for later calls. API failure messages are logged; separate persisted error/request-event tables are not implemented by the reviewed schema.

## Logs and operational limits

Application messages record startup, request receipt/completion and model/scoring/DB failures without intentionally printing passwords, database URLs or complete task bodies. Uvicorn also supplies access logs. Validation 422 is handled by the framework; a custom persistent validation audit is not claimed. Do not share plain `docker compose config`, environment dumps or private `.env` contents.

The deployed demo uses HTTP without verified TLS/authentication/rate-limit/firewall/least-privilege or central-monitoring/recovery evidence. Dockerfile does not declare a non-root user. Treat it as a fictional course demo, not a production-secure service. Static/container/history scans still need documented evidence or explicit recommendations. Do not change live settings or promote a new model without separate approval.
