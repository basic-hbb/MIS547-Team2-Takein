# Takein model/API handoff and evidence

## Publication and identity

Verified October 6: the seven-file documentation checkpoint was published at 6bc256aaaf15fb769893687b2357bf475b500158 on integrate-contingency-model. PR #2 was merged and closed at 21:44:29 UTC in 432b70eaa0a67535cb83119a7f66bed4e92abcf2. The eight branch commits were preserved and main contains the reviewed implementation. Milestones: a506171 model/API; 23cbe0b prioritization/deployment; 20631e8 READMEs/training/evidence; 379bf35 Trivy workflow; 6bc256a documentation checkpoint. No live deployment, new model or Git-history rewrite accompanied publication or merge.

Aayushi built the API/PostgreSQL foundation, credited to PR #1. Ismail trained the active model and coordinated integration, deployment and reported tests. As of October 6, Ismail reports that Manny has supplied none of his assigned model or data artifacts. No implementation contribution from Manny is available for review or integration. Perplexity supported research/documentation; Claude Sonnet 5.5 and GPT-6.1 Sol through Perplexity helped Ismail code/debug. Supplied terminal results belong to Ismail, not an assistant-run cloud test.

October 7: Aayushi supplied two report writeups. Edited option 2, docs/aayushi-api-contribution-2026-10-07.md, describes her original local FastAPI/PostgreSQL foundation. Ismail reports she agreed to the changes. It retains her PostgreSQL 16/Homebrew local setup, two original endpoints, linked transaction and curl/SQL checks. It distinguishes Ismail's later saved-model and /priorities integration. The paragraph is ready for report assembly; it is not a new cloud implementation or test.

Serving model: models/takein_model_pipeline.joblib, 6,046,796 bytes; recorded Mac SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82. No fresh remote digest claimed. Original Mac workspace ~/MIS547/takein; original artifact artifacts/model_pipeline.joblib. Core versions/source hashes are retained in training/README.md and training/evidence/.

Mac run: O*NET 18,796 rows, Atlas USA 18,797; join 18,776, unmatched IDs 20/21. Stratified 80/20 split, seed 547: 15,020/3,756. Accuracy 0.5950479233226837, macro F1 0.5559105168328011, weighted F1 0.5810656224949322. Confusion matrix/report/counts agree by recalculation, not new training. Identical-text train/test overlap unverified; Atlas URL mutable. Direct task-ID join, no separate metadata step shown.

## Dated tests

September 30 local: startup loaded model/tables, pip check passed, health/valid recommendation 200, exposure 2, human review required, blank text 422. Independent SQL linked assessment 1 and found zero blank assessments. Development container mis547-team2-postgres, volume mis547-team2-postgres-data, host 127.0.0.1:5433; private api/.env and separate .venv. Do not recreate blindly.

October 1, 21:11:31 UTC public /priorities: HTTP 200, demo-v1, fictional true, batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b. Independent cloud SQL matched:

| Assessment/rank | Opportunity | Exposure | Score | Status |
|---|---|---|---|---|
| 1 | Support-request triage assistance | 2 | 80.00 | candidate_for_human_review |
| 2 | Weekly incident summaries | 2 | 62.50 | candidate_for_human_review |
| 3 | Complaint-response drafting | 2 | 58.75 | defer_high_risk |

All required review; first two shortlisted; stored ratings/disclosure matched. Risk 6 returned 422 at 21:13:21 UTC. No separate invalid-request before/after SQL count. Eleven offline rule tests passed in the assistant environment and Ismail's Mac output. Not exhaustive API/load/security/recovery/CI tests. October 5 after firewall attachment: browser showed status OK; HTTP 200 reported by Ismail.

## Serving and network evidence

App /opt/Team2-Project; Compose project team2-project. API 80:8000; postgres:18, no host DB port; shared bridge; declared postgres_data volume at /var/lib/postgresql and DB healthcheck. Volume recovery not tested. Reported provider resource: Team2-Project, NYC3, Ubuntu 24.04 LTS, 2 vCPU/4 GB/80 GB, $24/month. October 1 snapshot: 3.8 GiB RAM, 3.1 GiB available, 73 GB disk available, API about 120.2 MiB and DB 32.61 MiB. This is serving headroom, not training duration/memory or load evidence.

October 5 supplied screenshot: Basic-access-control-ismailssh, five rules, one attached Droplet; Ismail identifies Team2-Project. Inbound TCP 80 all IPv4/IPv6, TCP 22 one administrator IP; other inbound blocked. Outbound ICMP/all TCP/all UDP allowed. No blocked-source network test claimed. Supplied host checks showed ufw inactive, root SSH by key allowed, password/keyboard-interactive SSH disabled. Server .env 600 root:root.

The original API README included an example local database password. We checked the running containers with `docker inspect` and a Python script that compared the API's `DATABASE_URL` password and the database's `POSTGRES_PASSWORD` against the example without printing either credential. Both configured passwords were different from the example. This checks current environment values, not direct stored-password authentication or historical usage. Ismail chose not to rewrite history. Old examples remain in history, not in the current API README on main.

## October 5 scans and limits

| Scan | Reported result | Limit |
|---|---|---|
| Local Bandit | 636 lines; one MEDIUM B310 in downloader | Fixed HTTPS inputs; not a serving exploit assessment |
| Local pip-audit | Zero known vulnerabilities in 32 resolved packages | Resolved requirements need not match October 1 deployed image |
| Local detect-secrets | Seven hex high-entropy flags | Locations consistent with published digests; no proof of complete secret absence |
| Local history pattern search | 14 reachable commits; no private-key/AWS/GitHub-token matches; seven password-URL matches | Original example in api/README.md; not a comprehensive history scan |
| Trivy filesystem | Requirements targets zero; Dockerfile 19/20 checks passed, DS-0002 HIGH | No non-root USER; no listed secret findings is not a clean-history guarantee |
| Trivy image | Five HIGH, zero CRITICAL in selected scope | October 5 CI image, not October 1 deployed image; exploitability not assessed |

Image findings: libpcre2-8-0 CVE-2026-103111, installed 10.46-1~deb13u2, fixed 10.46-1~deb13u3; msgpack GHSA-6v7p-g79w-8964, 1.1.2 to 1.2.1; setuptools CVE-2025-47273, 70.3.0 to 78.1.1; urllib3 CVE-2026-97687 and CVE-2026-97689, 2.7.0 to 2.8.0. The three Python packages are not declared requirements; origin is not shown by the supplied report. Findings were retained as recommended fixes, not remediated.

Workflow .github/workflows/security-scan.yml: pushes to working branch/main, PRs to main and manual dispatch; read-only contents permission. Filesystem scans dependencies/secrets/misconfiguration; image job builds without publishing, then scans. Reports upload as artifacts. Both filter HIGH/CRITICAL, ignore unfixed findings and use exit code 0. Four October 5 check runs were completed with success at the October 6 review; this is scanner completion, not clean findings or an application test. Four jobs for the 6bc256a documentation commit also completed successfully before merge. No new scan-report contents were assessed for those runs; the findings listed above are from the supplied October 5 reports.

## Limits and handoff

Application/Uvicorn messages go to container output, inspected through docker compose logs. October 2 access evidence showed health 200 and unknown-route probes answered 404. No compromise conclusion follows. /health is static. No central logs/retention/alerts, verified TLS/auth/rate limits, non-root container, separate migration role or tested backup recovery. Vault/OpenBao, GitHub Secrets deployment and Elasticsearch are not implemented.

Model remains Mac-trained and DigitalOcean-served; cloud helper never started. No cloud-training waiver, scheduled retraining or automatic promotion claimed. Future candidate training/promotion requires separate approval. Root/API/training READMEs provide sample, private setup and optional isolated reproduction. Successful calls save new batches; do not reuse historical IDs as fresh evidence.

Documentation checkpoint publication and PR #2 merge are complete. Aayushi's edited contribution is ready to incorporate. Remaining: verified accepted instructor GitHub access, final report assembly and a near-submission endpoint check. No additional runtime/history/code change is authorized by this document. Never publish private .env, keys, virtual environments, unnecessary raw data or private personnel notes.
