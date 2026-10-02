# MIS 547 Team 2: Canonical Project Context

## October 1 publication and evidence checkpoint

Verified artifact: Ismail approved the October 1 12-file batch and pushed it to `integrate-contingency-model` in commit `23cbe0b15c6b5345837c06dfc88ebf1b22c04744`. GitHub verified that head in draft PR #2, still open and unmerged; no merge or live redeployment occurred. The earlier model/API milestone remains commit a506171ddb6bae1926fbc16871d26892e11137dc. This corrects the prior pre-approval/pre-publication wording; it does not authorize further writes.

The subsequent README/training handoff is a separate proposed local/publication batch. Its intended paths are `training/README.md`, `training/requirements.txt`, two reviewed training scripts and seven original evidence files, plus updated READMEs and these coordinated records. Presence in a proposal is not verified publication. No new model, raw dataset, secret, deployment or retraining is introduced.

## Established scenario and primary use case

Takein: AI-Readiness Prioritization for Food-Delivery Operations is the submitted project title. Takein is a fictional 25-person local food-delivery application. The POC identifies up to three practical first-90-day AI-assistance or limited-automation opportunities. Human-reviewed support-request/technical-incident triage is a leading example, not the whole product or a real ticket-routing classifier.

The two components remain separate: public-data task-exposure inference and clearly disclosed fictional workload/value/readiness/risk prioritization. Fictional business assumptions do not train the model. Every output requires human review. No real Takein customer, employee, order, payment, delivery or operational data is used.

## Established model, data and database

- Sources: O*NET 29.1 Task Statements and Global Automation Atlas U.S. task-country labels, filtered on observed iso3 = USA.
- Join: O*NET Task ID aligned to Atlas task_id, one-to-one inner join after the reviewed cleaning/deduplication. No separate Atlas task-metadata file/join was shown; do not claim it was performed.
- Target: Atlas exposure_level, saved classes 0, 1, 2, 3; general task exposure, not layoffs, routing destinations, ROI or business success.
- Baseline: fitted TF-IDF task-text transformer plus multiclass logistic regression, saved together. The API does not refit TF-IDF per request.
- Serving database: PostgreSQL only; raw public training files remain outside it. Current schema stores fictional assessment text/JSONB ratings, linked model outputs/recommendations, review flags, priority scores/ranks/statuses, batch UUIDs and timestamps. Application failures are logged, but a separate persisted request/error audit store is not established by the reviewed schema.

## Established contingency and ownership

September 29: Ismail reported instructor advice to proceed with his contingency and approved it as the primary integration path because no reviewable Manny model/data handoff had arrived as of that report. This is an evidence/schedule decision, not an inference about private work or motives.

Ismail owns the active contingency artifact, provenance/handoff and integration coordination, plus scope/methodology, architecture/security/observability/deployment and final-report coordination. Aayushi retains the merged FastAPI/PostgreSQL foundation and supports integration/deployment. Manny's separately assigned artifact may still be reviewed fairly; the critical path no longer waits on an undelivered artifact. Aayushi's foundation is credited to PR #1, merged September 25 according to the prior work log.

## Verified training record and artifact identity

The supplied original Mac source/join/metrics records report O*NET 18,796 rows, Atlas USA 18,797, joined 18,776, unmatched IDs 20 / 21 and zero reported text/label conflicts. Stratified 80/20 row split, random state 547: 15,020 train / 3,756 test. Accuracy 0.5950479233226837, macro F1 0.5559105168328011, weighted F1 0.5810656224949322. Per-class recall is uneven; class 0 about 0.363, class 2 about 0.819.

October 1 source review: the three supplied Python scripts parsed successfully; trainer's obsolete multi_class argument was removed; split precedes Pipeline fit. Recalculation of confusion matrix/report/metrics/counts agrees. This is inspection/internal consistency, not an independently reproduced training run. Identical task-text overlap across train/test was not audited; mutable source URLs require recorded-hash verification. The original workspace remains ~/MIS547/takein and original artifact artifacts/model_pipeline.joblib.

Serving artifact: models/takein_model_pipeline.joblib, 6,046,796 bytes, Mac-reported SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82. The assistant verified published presence/size earlier, not a fresh remote binary digest. Reported original environment: Python 3.13.15; pandas 3.0.6; scikit-learn 1.9.1; joblib 1.6.0; NumPy 2.5.3; scipy 1.18.1; pyarrow 25.0.1. API scientific pins remain unchanged. Dockerfile uses python:3.13-slim; exact cloud Python patch version is not recorded here.

## Verified demo-v1 implementation and tests

Weights: value 30%, workload 25%, readiness 20%, exposure 15%, lower-risk contribution 10%. Ratings workload/value/readiness/risk are strict integers 1-5; inferred exposure is 0-3. Linear normalization and weights are disclosed demonstration choices, not a trained/calibrated business score or probability.

Gate precedence: exposure 0 is not shortlisted; otherwise risk 4-5 deferred; otherwise readiness 1-2 prepare first; otherwise candidate for human review. Eligible candidates rank first, then score descending, with stable input-order ties. The shortlist may contain fewer than three or none. POST /priorities requires the boolean inputs_are_fictional true, 1-20 candidates and top_n 1-3; sample is examples/priorities-example.json. Existing POST /recommendations remains exposure-only.

September 30 supplied local milestone: model and tables loaded; pip check passed; exposure 2; health/valid POST 200; whitespace-only POST 422; independent SQL linked assessment 1 and found zero blank assessments. Local originals backup: ~/MIS547/takein-api-backup.MBA86s.

October 1 public sample: HTTP 200, demo-v1, fictional true, batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b. Independent cloud SQL matched assessment IDs 1-3, exposure 2, scores 80.00/62.50/58.75, ratings and required human review. First two were shortlisted; complaint drafting was defer_high_risk. Risk 6 returned 422. The assistant ran 11 offline rule tests successfully; Ismail's Mac publication command later ran that suite and returned OK. This is not CI or exhaustive integration/load/recovery/security coverage. No invalid-request before/after row-count test was performed. The assistant did not independently run cloud POST/SQL; browser fetch attempts failed.

## Verified serving arrangement and open controls

Reported DigitalOcean host: 45.55.79.89; app /opt/Team2-Project; Compose project team2-project; operator SQL used service db. Reviewed configuration publishes API 80:8000, not PostgreSQL; postgres:18, DB healthcheck, postgres_data volume at /var/lib/postgresql and shared bridge network. The network name is not evidence of isolated networking. Exact provider resource ID/region/size/image/firewall and mounted-volume runtime proof still need independent evidence.

October 1 supplied host snapshot: 2 available CPUs; RAM 3.8 GiB total, 3.1 GiB available; filesystem 77 GB total, 73 GB available. Running team2-project-api-1 used about 120.2 MiB, team2-project-db-1 about 32.61 MiB. These are a point-in-time serving snapshot, not measured training capacity/duration or future availability.

The isolated cloud-training helper was proposed with safeguards and initially approved conditionally, but Ismail explicitly reported it was not started. Current deadline-focused priority is reviewed handoff/report work, not running that helper. Cloud training remains unperformed/deferred, not completed or confirmed waived. No isolated job cleanup, new cloud model or model promotion is needed. A future run/promotion requires renewed confirmation of intent/resources and appropriate evidence/records.

Private local DATABASE_URL is in api/.env; root .env.example is a server Compose password placeholder, not a local API dotenv template. Shared ignore rules include .venv/. Do not commit/print real secrets, .env, private SSH material, virtual environments or unnecessary raw data. Selected-file review is not a secret-history/container scan.

The public demo uses HTTP. TLS/authentication/rate limiting/provider firewall/least-privilege users and roles, central observability, scans and recovery evidence are not established as complete. /health is a static route, not a per-request DB probe. No automatic GitHub Actions deployment, Terraform or external registry is established by this workflow. Do not present optional services as deployed.

## Current task, course boundary and safety

Current task: finalize the coordinated README/training/evidence handoff, correct publication/test wording, then complete diagrams, security/logging/cost evidence, instructor access and the final report. Publication/PR edits/readiness/merge/runtime changes require separate approval. Keep the live model and existing local/cloud data/configuration unchanged unless a specific approved diagnostic/change requires otherwise.

The older local container mis547-team2-postgres, volume mis547-team2-postgres-data and 127.0.0.1:5433 binding are development resources, separate from cloud serving. Local API 127.0.0.1:8000, private api/.env and .venv must not be overwritten/recreated blindly.

Course facts are separate: uploaded schedule groups Final Course Project with October 11, 2026 at 11:59 PM Arizona time; Student Course Survey is October 10. Verify any later live-assignment change. Course expects DigitalOcean resources, training/retraining explanation and a callable sample endpoint. Ismail's reported instructor awareness/contingency advice is not an inspected cloud-training exemption. No scheduled retraining/cadence is implemented; maintenance discussion must label any proposed policy as such.

System boundary: no real Takein data, layoffs/guaranteed ROI, autonomous refunds/order changes/dispatch/delivery-time calculation/fraud/account or payment/restaurant changes, or unreviewed customer messages. A human decides whether to pilot, prepare, defer, route or reject.

Read this file, decision log and tracker before project advice. Established decisions, verified artifacts, proposals and unknowns must be distinguished. Approved scope/model/data/target/database/architecture/boundary/ownership changes require synchronized context/log and tracker for status/ownership. Show complete contents and obtain explicit approval before GitHub writes; keep readable Project copies aligned after publication. This handoff proposal is not already published and does not authorize merge/redeployment.
