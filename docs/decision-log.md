# MIS 547 Team 2: Decision Log

## Publication checkpoint

Verified October 1: Ismail approved the 12-file batch and pushed `23cbe0b15c6b5345837c06dfc88ebf1b22c04744` to integrate-contingency-model. PR #2 was verified open, draft and unmerged at that head. Earlier milestone a506171ddb6bae1926fbc16871d26892e11137dc remains historical. Prior awaiting-approval/unpublished wording is corrected. The subsequent README/training/evidence batch is proposed separately; its application/publication still requires approval and verified output.

| Date | Decision or record | Status | Notes |
|---|---|---|---|
| 2026-09-09 | Fictional SMB AI-readiness prioritization | Established decision | Identify up to three practical first-90-day assistance/limited-automation opportunities. |
| 2026-09-09 | Separate public exposure inference and fictional-business prioritization | Established decision | Fictional ratings do not train the public model; human review remains required. |
| 2026-09-09 | Clearly disclose fictional assessment assumptions | Established decision | Not real Takein/customer/employee data; independent team review of particular ratings is not inferred. |
| 2026-09-09 | O*NET 29.1 and Atlas USA records aligned on task IDs | Established decision | Actual contingency direct join; no separate Atlas task-metadata step shown. |
| 2026-09-09 | Atlas exposure_level target | Established decision | General exposure, not elimination, ROI, actual routing or pilot success. |
| 2026-09-10 | TF-IDF plus multiclass logistic regression | Established decision | Fitted saved Pipeline; no request-time TF-IDF refit or new model family proposed. |
| 2026-09-10 | PostgreSQL sole serving database | Established decision | Raw training files outside it; current assessment/result/priority schema does not establish separate persisted error/request audit tables. |
| 2026-09-10 | Fictional 25-person Takein food-delivery scenario | Established decision | Submitted title Takein: AI-Readiness Prioritization for Food-Delivery Operations. |
| 2026-09-10 | Human-reviewed support/technical-incident triage as leading example | Established decision | Example within broader prioritization, not the entire product. |
| 2026-09-18 | Align canonical records with submitted midterm | Established decision | Preserve two-part scope and responsible-use boundary. |
| 2026-09-29 | Adopt Ismail's Mac-trained September 23 contingency | Approved by Ismail | Instructor advice reported; no reviewable Manny handoff as of that report. 18,776 rows, accuracy 0.5950, macro F1 0.5559; no inference about unseen work/motives. |
| 2026-09-29 | Ismail owns active contingency provenance/integration; Aayushi retains foundation/support | Approved by Ismail | Manny's separately assigned later artifact may be reviewed fairly without blocking active integration. |
| 2026-09-30 | Local real-model API/PostgreSQL milestone | Verified supplied evidence; earlier approved publication | Model 6,046,796 bytes; Mac SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82; health/valid POST 200, blank 422, linked SQL and zero blank assessments. Published in a506171, draft PR #2. |
| 2026-10-01 | Record demo-v1 weights and gates | Reviewed implementation; approved October 1 publication | Value/workload/readiness/exposure/lower risk 30/25/20/15/10%; linear demo normalization. Exposure 0 excluded, risk 4-5 deferred, readiness 1-2 prepare first; all human reviewed. Not calibrated business weights/probabilities. |
| 2026-10-01 | Record single-host API/PostgreSQL serving arrangement | Reviewed artifacts/supplied evidence; approved publication | Reported DO host 45.55.79.89; app /opt/Team2-Project; project team2-project. API 80:8000; no DB host port; postgres:18, declared volume/healthcheck/bridge. Provider/firewall/runtime mount proof still pending. |
| 2026-10-01 | Public two-part smoke test and independent SQL | Verified supplied evidence; approved publication | Batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b; assessments 1-3; scores 80.00/62.50/58.75; first two shortlist, complaint deferred; risk 6 = 422. Not exhaustive recovery/load/security/cloud-training proof. |
| 2026-10-01 | Correct final-course deadline | Course fact, recorded separately | Uploaded schedule: final project October 11 at 11:59 PM AZ; student survey October 10. Recheck later live assignment changes. |
| 2026-10-01 | Publish prioritization/deployment records and run Mac scoring suite | Verified artifact | Ismail's approved command returned OK, committed/pushed 12 files to 23cbe0b15c6b5345837c06dfc88ebf1b22c04744; GitHub head verified. PR stays draft/unmerged; no runtime redeployment. |
| 2026-10-01 | Inspect actual patched training scripts and Mac audits | Verified supplied artifacts; subsequent handoff publication proposed | All ten review files present; three Python sources parse; no multi_class; matrix/report/metrics/join/split counts agree. New training/evidence paths proposed, not assumed published. |
| 2026-10-01 | Record serving-host capacity | Verified supplied terminal snapshot | 2 CPUs, 3.8 GiB RAM, 3.1 GiB available, 73 GB disk available; API about 120.2 MiB, DB 32.61 MiB. Not measured training requirements or a resource-price record. |
| 2026-10-01 | Isolated cloud-training helper not started | Verified user report; proposed deadline-focused deferral record | Initially conditionally approved; Ismail later questioned necessity and reported not started. No cloud training/model/cleanup occurred. Current priority is handoff/report; no cloud-training waiver inferred. |

## Unchanged boundaries and remaining work

No scenario, data source, target, baseline family, serving database, established ownership or human-review boundary changes in this batch. No real Takein data or autonomous action. The pipeline remains Mac-trained and cloud-served; no automatic model promotion/retraining is deployed. A suggested event/quality-triggered future maintenance policy is a proposal, not an implemented schedule.

New handoff files consist of two unchanged reviewed training scripts, reported core dependency pins, seven original small Mac evidence files and README/canonical updates. They contain no raw dataset or new model binary. Instructor repository access, live-report diagrams, threat model/network controls, safe logs/scans, observability, cost comparison and final report remain open. Published repo code and passed smoke tests do not guarantee production security or a final grade.

## Change and publication procedure

Describe proposed changes/rationale/files; distinguish course requirements, established choices, supplied evidence and unknowns. Obtain Ismail's approval; synchronize context/log and tracker for status/ownership; notify affected teammates accurately. Show complete content before each GitHub write and obtain separate exact approval for local application, publication, PR edit/readiness, merge or live changes. Preserve existing configuration/data and exclude secrets, private SSH material, .env/.venv/raw data/private personnel notes. Keep readable Project copies aligned after approved publication.
