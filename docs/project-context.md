# MIS 547 Team 2: Canonical Project Context

## Established decisions

Takein is a fictional 25-person food-delivery app. The primary use case is to identify up to three first-90-day AI-assistance opportunities. Human-reviewed support/incident triage is the leading example, not the entire system or an actual routing classifier.

The public model estimates general exposure; separate transparent rules use fictional workload, value, readiness and risk ratings. Those ratings do not train the model. All outputs require human review. No real Takein customer, employee, order, payment or operational data is used.

- Sources: O*NET 29.1 Task Statements and Atlas task-country labels filtered on iso3 = USA.
- Join: O*NET Task ID to Atlas task_id, direct one-to-one join after cleaning. No separate Atlas metadata join was shown.
- Target: exposure_level, classes 0-3.
- Model: fitted TF-IDF plus multiclass logistic regression, saved together; no request-time refit.
- Database: PostgreSQL only for structured serving records; raw training files remain outside it.
- Ownership: Ismail owns the active contingency model/provenance/integration and architecture/security/deployment/report coordination. Aayushi owns the FastAPI/PostgreSQL foundation and supports integration/deployment. As of October 6, Ismail reports that Manny has supplied none of his assigned model or data artifacts. No implementation contribution from Manny is available for review or integration.

Ismail approved the contingency path September 29 after reporting instructor advice. No reviewable Manny handoff had arrived as of that report. The team proceeded with Ismail's artifact rather than wait for the missing handoff. This records delivered work, not private activity.

## Verified artifacts and supplied evidence

Mac training on September 23: 18,776 joined tasks; 15,020 train and 3,756 test; accuracy 0.5950, macro F1 0.5559. Source/join audits, metrics, matrix, model card, scripts and core pins are published under training/. Their internal consistency was checked; no new training reproduction or identical-text split-overlap audit is claimed.

Serving artifact: models/takein_model_pipeline.joblib, 6,046,796 bytes. Recorded Mac SHA-256: db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82. No fresh remote-binary digest is claimed. Original workspace ~/MIS547/takein; original artifact artifacts/model_pipeline.joblib. Recorded Python/scientific versions are in training/README.md.

September 30 supplied local evidence: health/valid POST 200, exposure 2, required human review, blank text 422, linked SQL and zero blank assessments. October 1 supplied public /priorities and independent cloud SQL matched batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b and scores 80.00/62.50/58.75. First two opportunities shortlisted; complaint drafting deferred. Risk 6 returned 422; no invalid-request before/after SQL count was run. Eleven offline scoring tests passed in the assistant environment and supplied Mac output, not full CI integration tests.

Published milestones: a506171 model/API integration; 23cbe0b prioritization/deployment; 20631e8 READMEs/training evidence; 379bf35 Trivy workflow; 6bc256a approved seven-file documentation checkpoint. PR #2 was marked ready for review on October 6, then merged and closed at 21:44:29 UTC in merge commit 432b70eaa0a67535cb83119a7f66bed4e92abcf2. The eight branch commits were preserved and the implementation is now on main. The documentation publication and merge were separately approved and verified. No live deployment, retraining, model replacement or Git-history rewrite followed.

Verified team-supplied artifacts, October 7: Aayushi provided two API/PostgreSQL contribution drafts. Edited option 2 is recorded in docs/aayushi-api-contribution-2026-10-07.md; Ismail reports her agreement to the edits. It describes her original local PostgreSQL 16/Homebrew foundation and two original endpoints. Later saved-model integration, /priorities and added priority schema fields remain credited to Ismail. This does not change ownership or establish a new cloud test. Her paragraph is ready for report inclusion; final report assembly is not yet complete.

## Current implementation and security

Demo-v1 weights: value/workload/readiness/exposure/lower risk 30/25/20/15/10%. Ratings are strict integers 1-5, exposure 0-3, with linear demonstration normalization. Exposure 0 excluded; otherwise risk 4-5 deferred; otherwise readiness 1-2 prepare first; otherwise human review. Eligible first, then score descending, with input-order ties. Shortlist may be smaller or empty. /priorities requires fictional true, 1-20 candidates and top_n 1-3; /recommendations remains exposure-only.

Current schema records task text, fictional JSONB inputs, linked model outputs/recommendations, review flags, scores/ranks/statuses, batch UUIDs and timestamps. Batch writes are parameterized and transactional. Separate persisted error/request audit tables are not implemented.

Reported DigitalOcean Team2-Project: NYC3, Ubuntu 24.04 LTS, 2 vCPU, 4 GB RAM, 80 GB disk, $24/month. App /opt/Team2-Project; Compose project team2-project; API 80:8000; PostgreSQL 18 has no host port. Shared Docker bridge, declared postgres_data volume at /var/lib/postgresql and DB healthcheck. Actual volume recovery is untested. October 1 resource output showed 3.1 GiB RAM available and API/DB usage about 120.2/32.61 MiB; this is serving headroom, not training/load evidence.

October 5 supplied firewall screenshot: Basic-access-control-ismailssh, five rules and one attached Droplet; Ismail identifies it as Team2-Project. Inbound TCP 80 from all IPv4/IPv6; TCP 22 from one administrator IP; other inbound blocked. Outbound ICMP/TCP/UDP allowed. Post-attachment health returned OK, with HTTP 200 reported by Ismail. No blocked-source scan or new SSH-mode validation is claimed. Host ufw was inactive and root SSH login by key allowed at the supplied check; password login was disabled. Private server .env was reported as 600 root:root.

The original API README included an example local database password. We checked the running containers with `docker inspect` and a Python script that compared the API's `DATABASE_URL` password and the database's `POSTGRES_PASSWORD` against the example without printing either credential. Both configured passwords were different from the example. Ismail chose to leave history unchanged. This is a current-configuration check, not a historical-use audit or direct verification of PostgreSQL's stored password.

October 5 Trivy reports: declared requirement targets zero findings; image five HIGH and zero CRITICAL in selected scope; Dockerfile DS-0002 HIGH for no non-root USER. Package fixes were not applied. Jobs use exit code 0, filter HIGH/CRITICAL and ignore unfixed findings. Local Bandit/pip-audit/detect-secrets evidence and limits are in the handoff. No full-history secret-scan or production-security claim. Four Trivy jobs for 6bc256a completed successfully on October 6 before the merge; this confirms scanner completion, not clean findings or full application testing.

## Current task and unknowns

Current task: incorporate Aayushi's edited contribution into the final report, record main as the deliverable branch, verify accepted instructor GitHub access and perform a near-submission endpoint check. Documentation checkpoint publication and PR #2 merge are complete. Further writes or runtime changes require separate approval.

Ismail reports the instructor invitation pending and instructor DigitalOcean access available; accepted GitHub collaborator access is not verified. Aayushi's contribution has been supplied and edited; final report assembly remains open. Public HTTP lacks verified TLS/auth/rate limits. Central logging/alerts, least-privilege container/runtime roles and tested backups/recovery remain open. GitHub Secrets, Vault/OpenBao and Elasticsearch are not deployed.

Training/preparation remain Mac-based. The isolated cloud helper was not started; cloud training is not completed or verified waived. No scheduled retraining or automatic deployment exists. Proposed future maintenance: review source/quality changes, train a separate candidate, compare evaluation and approve promotion. No new model or cadence decision is made here.

Course fact, separate from project decisions: uploaded schedule places final project October 11, 2026, 11:59 PM Arizona time; survey October 10. Recheck the live assignment for later changes.

## Boundary and change control

No layoff prediction, ROI guarantee or autonomous refunds/order/payment/account changes, dispatch, delivery-time/fraud decisions, restaurant changes or unreviewed messages. A person decides whether to pilot, prepare, defer or reject.

Read this file, docs/decision-log.md and docs/project-tracker.md before project advice. Label Established decision, Verified artifact, Proposal and Unknown. Approved scope/model/data/target/database/architecture/boundary/ownership changes must update context and decision log, plus tracker for status/ownership. Show complete proposed contents and obtain approval before each GitHub write; merge/runtime changes need separate approval. Preserve private .env/.venv, keys, local/cloud data and the serving artifact. Keep Project-file copies aligned after approved publication.
