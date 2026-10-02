# Takein: AI-Readiness Prioritization

MIS 547 Team 2 proof of concept for a fictional 25-person local food-delivery application. It identifies up to three first-90-day AI-assistance opportunities for human review. It is not a real food-delivery platform, ticket-routing classifier, ROI forecast or autonomous operational system.

## Status and repository

October 1, 2026 checkpoint: the saved-model API, separate fictional prioritization, Docker/Compose configuration and supplied cloud smoke-test records are published on `integrate-contingency-model` in commit `23cbe0b15c6b5345837c06dfc88ebf1b22c04744`. [PR #2](https://github.com/basic-hbb/MIS547-Team2-Takein/pull/2) was last verified open, draft and unmerged. These README/training additions form a subsequent review batch; their publication is not assumed until its push is verified. Use the PR branch for the implemented system, not the older `main` foundation.

Data preparation and model training were performed by Ismail on his Mac. API/model inference and PostgreSQL serving were deployed to DigitalOcean. The proposed cloud training helper was not started; no cloud-trained result or instructor waiver is claimed. The final report, access verification, diagrams and security/observability/cost evidence are still being completed.

## Call the demonstrated endpoint

The October 1 outside-host test used [POST /priorities](http://45.55.79.89/priorities). Check current availability rather than assuming a dated test guarantees uptime. Only fictional inputs are allowed; the public demonstration uses HTTP, so never submit secrets or real customer/employee/operational information.

The following standalone sample does not require cloning the repository. It persists a new fictional batch if accepted:

```bash
curl -i --connect-timeout 10 --max-time 60 \
  http://45.55.79.89/priorities \
  -H 'Content-Type: application/json' \
  --data-binary @- <<'JSON'
{
  "inputs_are_fictional": true,
  "top_n": 3,
  "candidates": [
    {"name":"Support-request triage assistance","task_text":"Classify and route incoming technical support requests to the correct human team.","workload":5,"value":4,"readiness":4,"risk":2},
    {"name":"Weekly incident summaries","task_text":"Summarize recurring technical incidents for a weekly human staff review.","workload":3,"value":3,"readiness":4,"risk":1},
    {"name":"Complaint-response drafting","task_text":"Draft responses to customer complaints for review and approval by a human support agent.","workload":4,"value":4,"readiness":2,"risk":4}
  ]
}
JSON
```

From a checkout containing the sample, the equivalent request is:

```bash
curl -i --connect-timeout 10 --max-time 60 \
  http://45.55.79.89/priorities \
  -H 'Content-Type: application/json' \
  --data-binary @examples/priorities-example.json
```

Observed October 1 result, not a guarantee for every future artifact: HTTP 200; `trained_model`; exposure 2 for each sample; scores 80.00 / 62.50 / 58.75. The first two were shortlisted; high-risk complaint drafting was deferred. All required human review. Independent cloud SQL matched the returned batch and stored fictional ratings/results. Risk 6 returned HTTP 422. Each successful call gets a new UUID and assessment IDs.

## How the system works

```text
Public O*NET 29.1 task statements + Atlas USA exposure labels
    -> direct task-ID join -> train/test split
    -> fitted TF-IDF + logistic regression -> saved pipeline

Fictional task descriptions -> FastAPI -> saved exposure inference
    + separate fictional workload/value/readiness/risk ratings
    -> demo-v1 prioritization -> PostgreSQL records
    -> JSON shortlist/explanations -> human decision
```

The public model predicts numeric Atlas `exposure_level` 0-3, not a business priority or a ticket's destination. No fictional business inputs train it. `demo-v1` is a separate disclosed demonstration score: value 30%, workload 25%, readiness 20%, exposure 15%, lower risk 10%. Linear normalization and weights are not calibrated ROI/probability estimates. Exposure 0 is not shortlisted; otherwise risk 4-5 is deferred; otherwise readiness 1-2 requires preparation; otherwise human review is required. The shortlist may contain fewer than three or none.

PostgreSQL is the sole serving database. Raw public training files remain outside it. The API loads the fitted pipeline at startup and does not refit TF-IDF per request or substitute a stub on failure.

## Repository map

| Path | Purpose |
|---|---|
| `api/main.py` | FastAPI, validation, model startup and parameterized transactional PostgreSQL writes |
| `api/takein_model_adapter.py` | Load/predict interface for the trusted saved pipeline |
| `api/takein_prioritization.py` | Separate fictional demo-v1 scoring and eligibility gates |
| `api/README.md` | Accurate local setup, API contract, tests and persistence |
| `models/takein_model_pipeline.joblib` | Already published Mac-trained serving artifact; do not overwrite blindly |
| `examples/priorities-example.json` | Fictional three-opportunity request |
| `tests/test_takein_prioritization.py` | Eleven offline scoring-rule tests |
| `Dockerfile`, `compose.yaml` | Reviewed single-host API/PostgreSQL serving configuration |
| `.env.example` | Server Compose password placeholder, not a local API dotenv template |
| `training/README.md`, `training/requirements.txt` | Reproduction instructions and reported core training dependency pins |
| `training/takein_download_and_prepare.py` | Reviewed original public-source downloader and USA extraction |
| `training/takein_model_contingency_runner.py` | Reviewed original patched baseline trainer |
| `training/evidence/` | Original supplied Mac source/join/metrics/model-card evidence, not a new cloud run |
| `docs/project-context.md`, `docs/decision-log.md`, `docs/project-tracker.md` | Canonical decisions and evidence-based status |
| `docs/local-model-handoff.md` | Local/cloud test history, identity and handoff boundaries |

A newly authorized reviewer can check out the implemented branch using their own GitHub access:

```bash
git clone --branch integrate-contingency-model https://github.com/basic-hbb/MIS547-Team2-Takein.git
cd MIS547-Team2-Takein
```

Do not clone over an existing working directory. Instructor collaborator access has not yet been verified; verify it before submission. Do not share personal tokens or SSH private keys as an access workaround.

## Evaluation and limitations

The supplied September 23 Mac evidence reports 18,776 joined rows, 15,020 train / 3,756 test, accuracy 0.5950, macro F1 0.5559 and weighted F1 0.5811. Matrix/report/metric counts were independently recalculated and agree. This consistency check is not a new training reproduction. Class 0 recall is about 0.363; class 2 recall is about 0.819. Treat this as a moderate task-exposure baseline, not proof that a Takein pilot will succeed.

See `training/README.md` for exact sources/hashes, direct-join details, unmatched IDs, split and duplicate-text limitations. The Atlas source URL is mutable; future downloads must match the recorded hashes for an exact-source reproduction. Only load trusted joblib artifacts.

## Serving and security boundaries

Reviewed Compose publishes API host 80 to container 8000 and does not publish PostgreSQL's host port. It declares a DB healthcheck, persistent volume and shared bridge network. The word 'internal' in the network name is not proof of isolated networking. Root `.env` is for the server's private Compose password; local `api/.env` supplies a privately configured database URL. Never print resolved Compose configuration/environment values when sharing evidence.

Basic input validation, human-review disclosures, parameterized DB writes and sanitized application messages are implemented. The public demo is not verified as production-secure: TLS, authentication, rate limiting, provider firewall rules, least-privilege roles/container users, centralized logs/monitoring and recovery/scanning evidence still need review. `GET /health` is a static route, not a per-request database probe. No comprehensive secret-history/container scan is claimed.

No automatic GitHub Actions deployment, Terraform provisioning or external image registry was introduced by the reviewed workflow. Do not present unverified tools as deployed. No UI is required for the course endpoint demonstration.

## Attribution and change control

Ismail Saifudin: contingency training/artifact/provenance and integration, scope/architecture/security/observability/deployment/report coordination. Aayushi Pandey: merged FastAPI/PostgreSQL foundation and integration/deployment support. Manny Ries: original assigned model work; any later artifact may be reviewed fairly, but no private progress or motives are inferred. AI assistance was used in research, code drafts, debugging and documentation; Ismail executed the reported local/cloud tests and reviewed publication. The team remains responsible for verification and course acknowledgment/citations.

No real Takein data, layoffs, guaranteed ROI or autonomous refunds/order/payment/dispatch/account changes are in scope. Future model promotion, scope/data/target/database/architecture/ownership changes and GitHub writes require explicit review/approval and coordinated canonical records. This README is not the final course report or a cloud-training exemption.
