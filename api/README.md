# Takein FastAPI and PostgreSQL

The API loads Ismail's saved public-data exposure Pipeline at startup. `/recommendations` is exposure-only. `/priorities` adds fictional ranking and stores a complete batch. No stub is substituted on failure.

## Local setup

Do not recreate the existing database, overwrite `api/.env`, replace the model or restart the cloud deployment to follow this guide. Use your own review checkout and privately provisioned PostgreSQL database. Startup performs table creation/extension, so the configured role needs those permissions; a separate migration role is not implemented.

From repository root:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r api/requirements.txt
python -m pip check
```

Reuse an existing configured environment instead of replacing it. Scientific dependency pins match the recorded Mac environment; other API requirements are minimum versions, not a full lock.

Privately set `DATABASE_URL` in the process environment or `api/.env`. URL-encode credential characters. `MODEL_PATH` defaults to `models/takein_model_pipeline.joblib`, relative to repository root. The root `.env.example` is a server Compose `POSTGRES_PASSWORD` placeholder, not a local API template. Never publish a real URL or copy the server's private configuration into a review checkout.

For a new checkout only, this creates a mode-600 local file and refuses to overwrite an existing one:

```bash
python - <<'PY'
from pathlib import Path
import getpass, os
p = Path('api/.env')
if p.exists() or p.is_symlink():
    raise SystemExit('Existing api/.env preserved.')
url = getpass.getpass('Private PostgreSQL DATABASE_URL: ').strip()
if not url or '\n' in url or '\r' in url:
    raise SystemExit('Invalid input.')
fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, 'w') as f:
    f.write('DATABASE_URL=' + url + '\n')
PY
```

Check the trusted model before loading it:

```bash
python - <<'PY'
from pathlib import Path
import hashlib
p = Path('models/takein_model_pipeline.joblib')
expected = 'db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82'
if hashlib.sha256(p.read_bytes()).hexdigest() != expected:
    raise SystemExit('Model digest mismatch; stop for review.')
print('Digest matches the recorded Mac artifact.')
PY
```

A matching digest identifies bytes, not model quality or safety of an untrusted source. Then start locally:

```bash
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

## Contract and tests

| Route | Contract |
|---|---|
| `GET /health` | Static `{"status":"ok"}`; no per-call database probe |
| `POST /recommendations` | Nonblank task_text; exposure and linked persistence, no business ranking |
| `POST /priorities` | Actual boolean fictional flag true; 1-20 candidates; top_n strict integer 1-3 |

Each priority candidate has a nonblank name up to 120 characters, nonblank task_text up to 4,000 characters, and strict integer workload/value/readiness/risk from 1-5. Extra priority fields are forbidden. The legacy route lacks the same text cap and explicit fictional flag; use it only for fictional input too.

```bash
curl -i http://127.0.0.1:8000/health
curl -i --connect-timeout 10 --max-time 60 \
  http://127.0.0.1:8000/priorities \
  -H 'Content-Type: application/json' \
  --data-binary @examples/priorities-example.json
python -m unittest discover -s tests -p 'test_takein_prioritization.py' -v
```

Changing a risk rating to 6 returns HTTP 422. An unavailable model returns 503; inference/scoring/database failures return sanitized 500 responses. Model or database startup failure stops startup. These examples are not permission to run writes against the live database.

Results include ranked_assessments, top_opportunities, scoring_version, disclosure, batch_id and fictional-input disclosure. All records require human review. Eligibility gates and weights are documented in the root README. Offline rule tests passed in the assistant environment and in Ismail's supplied Mac output, not a full CI/API/database suite.

## Persistence and operations

`api/main.py` startup DDL defines the current schema; the older standalone SQL file does not describe all priority columns. A transaction saves all candidates in linked assessments and recommendations, including deferred candidates. Stored values include task text, JSONB ratings/disclosure, exposure, explanation, review flag, score/rank/status, batch UUID and timestamps. SQL values are parameterized. Failure does not return a successful persisted batch.

An authorized operator can use the returned UUID in this read-only query through privately configured access:

```sql
SELECT a.id, r.priority_rank, a.fictional_inputs->>'name' AS opportunity,
       r.exposure_level, r.priority_score, r.priority_status,
       r.human_review_required
FROM assessments a
JOIN recommendations r ON r.assessment_id = a.id
WHERE r.batch_id = '<returned-batch-uuid>'::uuid
ORDER BY r.priority_rank;
```

Replace the UUID placeholder; later IDs will differ from the recorded smoke test. Separate persisted error/request-event tables are not implemented. Application messages and Uvicorn access logs go to container output; do not share environment dumps or real configuration.

The original API README included an example local database password. We checked the running containers with `docker inspect` and a Python script that compared the API's `DATABASE_URL` password and the database's `POSTGRES_PASSWORD` against the example without printing either credential. Both configured passwords were different from the example. History was not rewritten.

The October 5 provider firewall restricts SSH to one administrator IP and allows public HTTP. The server `.env` was reported as 600 root:root; PostgreSQL has no host port. TLS, authentication, rate limits, centralized logs/alerts and tested recovery are not verified. Host ufw was inactive, root SSH by key allowed and the Dockerfile has no non-root USER. Trivy's five HIGH image findings and HIGH Dockerfile issue remain open. See `docs/local-model-handoff.md`. This is a fictional course demo, not a production-secure service.
