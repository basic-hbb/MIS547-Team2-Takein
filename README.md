# Takein: AI-Readiness Prioritization

MIS 547 Team 2 proof of concept for a fictional 25-person food-delivery app. It identifies up to three first-90-day AI-assistance opportunities for human review. No real Takein customer, employee, order, payment or operational data is used.

## Status

As of October 6, 2026, the implementation is on `main`. [PR #2](https://github.com/basic-hbb/MIS547-Team2-Takein/pull/2) was merged and closed at 21:44:29 UTC in merge commit `432b70eaa0a67535cb83119a7f66bed4e92abcf2`, preserving the eight branch commits. The documentation checkpoint was published in `6bc256aaaf15fb769893687b2357bf475b500158`. Use `main` for the reviewed implementation. No live redeployment or Git-history rewrite accompanied the merge.

Ismail prepared the data and trained the model on his Mac. FastAPI inference and PostgreSQL run on DigitalOcean. Cloud training was not performed; no instructor waiver is claimed. Aayushi supplied two contribution drafts on October 7; her edited option 2 is in `docs/aayushi-api-contribution-2026-10-07.md`, ready for inclusion in the final report. Ismail reports that she agreed to the edits. Final report assembly remains open. Ismail reports a pending instructor GitHub invitation; accepted access is not yet verified. Instructor DigitalOcean access is separately reported by Ismail.

## Try the endpoint

Only send fictional inputs. The demonstration uses HTTP, not HTTPS. A successful call saves a new batch.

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

The same input is in `examples/priorities-example.json`. The October 1 supplied test returned HTTP 200 and scores 80.00, 62.50 and 58.75. The first two were shortlisted; complaint drafting was deferred. Independent cloud SQL matched the returned batch. Risk 6 returned HTTP 422. These are dated smoke tests, not a guarantee of uptime or full reliability coverage.

## How it works

O*NET 29.1 task text joins to Atlas USA exposure labels by task ID. A saved TF-IDF/logistic-regression Pipeline predicts `exposure_level` 0-3. The API reuses the fitted transformer and does not retrain per request.

Separate `demo-v1` rules use fictional value, workload, readiness and risk ratings. Weights are 30% value, 25% workload, 20% readiness, 15% exposure and 10% lower risk. Exposure 0 is excluded from shortlisting; otherwise risk 4-5 is deferred; otherwise readiness 1-2 requires preparation. Eligible tasks rank first, then by score, with input-order ties. The shortlist may contain fewer than three or none. Every result requires human review. The scores are not ROI estimates, actual ticket routes or permission to act on real systems.

## Files and tests

| Path | Purpose |
|---|---|
| `api/` | FastAPI, trusted-model adapter and fictional scoring; local setup in `api/README.md` |
| `models/takein_model_pipeline.joblib` | Existing Mac-trained Pipeline |
| `examples/priorities-example.json` | Complete fictional sample |
| `tests/test_takein_prioritization.py` | Eleven offline scoring-rule tests |
| `Dockerfile`, `compose.yaml` | Existing single-host API/PostgreSQL configuration |
| `training/` | Reviewed scripts, core dependency pins and original source/evaluation records |
| `docs/project-context.md`, `docs/decision-log.md`, `docs/project-tracker.md` | Canonical context, decisions and status |
| `docs/local-model-handoff.md` | Dated test evidence and model identity |
| `docs/aayushi-api-contribution-2026-10-07.md` | Edited account of Aayushi's original local API/PostgreSQL foundation |
| `docs/diagrams/` | Process and cloud-network Mermaid diagrams |
| `.github/workflows/security-scan.yml` | Non-blocking Trivy filesystem and built-image scans |

From your own configured checkout:

```bash
python -m unittest discover -s tests -p 'test_takein_prioritization.py' -v
```

The supplied Mac evaluation reports 18,776 joined rows, accuracy 0.5950 and macro F1 0.5559. Performance is moderate and uneven; public exposure is only a proxy for business suitability. Source hashes, versions and preprocessing limits are in `training/README.md`. Only load trusted joblib files.

## Security and logs

Ismail supplied October 5 cloud-firewall evidence: public TCP 80, TCP 22 from one administrator IP and other inbound blocked. PostgreSQL has no published host port. The server `.env` was reported as mode 600, root-owned. Do not share real configuration, resolved Compose output or private keys.

The original API README included an example local database password. We checked the running containers with `docker inspect` and a Python script that compared the API's `DATABASE_URL` password and the database's `POSTGRES_PASSWORD` against the example without printing either credential. Both configured passwords were different from the example. Git history was not rewritten; the example remains in old commits, not in the current API README on `main`.

October 5 Trivy reports show five HIGH image findings, zero CRITICAL findings in the selected scan scope and one HIGH Dockerfile finding for no non-root USER. Fixed package versions are available but were not applied. Trivy jobs report HIGH/CRITICAL findings with available fixes and use exit code 0, so successful CI is not proof of a clean image. Local Bandit found one MEDIUM downloader issue; pip-audit found zero known vulnerabilities in the resolved requirements. See the handoff record for scan limits.

Application and Uvicorn access logs go to container output and are read with `docker compose logs`. `/health` is static, not a database readiness check. TLS, authentication, rate limits, centralized logs/alerts and tested recovery are not implemented or verified. Host `ufw` was inactive and root SSH login by key was allowed at the supplied check. No automatic deployment, Terraform or external image registry was introduced. GitHub Secrets, Vault/OpenBao and Elasticsearch are not deployed.

## Attribution and approvals

Aayushi Pandey built the FastAPI/PostgreSQL foundation. Ismail Saifudin owns the active model, provenance, integration and deployment/report coordination. As of October 6, Ismail reports that Manny Ries has supplied none of his assigned model or data artifacts. No implementation contribution from Manny is available for review or integration.

We used Perplexity for research and pulling documentation. Claude Sonnet 5.5 and GPT-6.1 Sol, accessed through Perplexity, helped Ismail write and debug code. Ismail reviewed the work and executed the reported tests.

Further runtime changes and model promotion require separate approval. Preserve existing local/cloud data, private configuration and the serving artifact.
