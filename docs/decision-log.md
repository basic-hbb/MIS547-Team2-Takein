# MIS 547 Team 2: Decision Log

**Proposed October 1, 2026 coordinated update, awaiting Ismail's approval and publication.** Historical decisions are preserved. The October 1 entries distinguish observed implementation/evidence from approval to record and publish it. PR #2 was rechecked open, draft and unmerged at a506171ddb6bae1926fbc16871d26892e11137dc; this proposal has not been pushed or merged.

| Date | Decision or record | Status | Notes |
|---|---|---|---|
| 2026-09-09 | Define AI-readiness prioritization for a fictional SMB. | Established decision | Identify one to three practical first-90-day AI-assistance or limited-automation opportunities. |
| 2026-09-09 | Separate public task-exposure inference from fictional-business prioritization. | Established decision | Fictional ratings do not train the public model. |
| 2026-09-09 | Use clearly disclosed fictional business assumptions for the demonstration layer. | Established decision | Not real client or employee data; human/team review remains required. |
| 2026-09-09 | Use O*NET 29.1 and Atlas U.S. records aligned on task IDs. | Established decision | The contingency reported a direct O*NET Task ID to Atlas task_id join. A separate Atlas metadata file was not shown; publish accurate audits rather than claim it was used. |
| 2026-09-09 | Use Atlas exposure_level as target. | Established decision | General task-exposure category, not task elimination or actual ticket routing. |
| 2026-09-10 | Use TF-IDF task text and multiclass logistic regression. | Established decision | Fitted saved pipeline; no new model family or target proposed here. |
| 2026-09-10 | Use PostgreSQL as sole structured serving database. | Established decision | Raw public training data remains outside it. Current schema records assessment/result/priority data and timestamps; separate DB error/request auditing is not established as implemented. |
| 2026-09-10 | Use fictional 25-person Takein food-delivery scenario. | Established decision | Submitted title: Takein: AI-Readiness Prioritization for Food-Delivery Operations. |
| 2026-09-10 | Use human-reviewed support/technical-incident triage as leading example. | Established decision | Example within broader prioritization, not the whole system. |
| 2026-09-18 | Align canonical documents with the submitted midterm. | Established decision | Preserve the two-part system boundary. |
| 2026-09-29 | Adopt Ismail's September 23 contingency as primary model integration path. | Approved by Ismail | Instructor advice reported by Ismail; no reviewable Manny handoff as of that report. Mac run reported 18,776 rows, accuracy 0.5950, macro F1 0.5559 and a working saved pipeline/adapter. Source record: takein-local-backup-model-record.md in Project Files. |
| 2026-09-29 | Assign Ismail active contingency artifact/provenance/integration ownership; retain Aayushi foundation/deployment support. | Approved by Ismail | Manny may still share assigned work; do not infer private progress or motives. |
| 2026-09-30 | Record local real-model API/PostgreSQL smoke test and model identity. | Verified supplied local evidence; approved earlier branch publication | Health 200, valid exposure 2/human review, blank 422, linked SQL record and zero blank assessments. Artifact 6,046,796 bytes; Mac SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82. Published in a506171ddb6bae1926fbc16871d26892e11137dc, draft PR #2. Separate ranking/cloud work was unfinished at this historical milestone. |
| 2026-10-01 | Record reviewed demo-v1 fictional scoring and safeguards. | Verified implementation; proposed canonical recording awaiting approval | Value 30%, workload 25%, readiness 20%, exposure 15%, lower risk 10%; linear demonstration normalization. Exposure 0 excluded; risk 4-5 deferred; readiness 1-2 prepare first; all outputs require review. Not trained business weights, ROI or a probability. |
| 2026-10-01 | Record deployed API/PostgreSQL Compose arrangement and public prioritization evidence. | Verified supplied terminal/file evidence; proposed architecture/status recording awaiting approval | Reported DigitalOcean host 45.55.79.89; app /opt/Team2-Project; Compose project team2-project. Reviewed config publishes API 80:8000, not PostgreSQL; bridge network, postgres_data volume, postgres:18 image and DB healthcheck. Provider metadata/firewall/runtime volume evidence still needs capture. No redeployment is authorized by this record. |
| 2026-10-01 | Record cloud two-part smoke test, separate SQL persistence and invalid-rating rejection. | Verified supplied user evidence; proposed publication record | Public POST 200, batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b; cloud SQL matches assessments 1-3 and scores 80.00/62.50/58.75; first two shortlisted, complaint drafting deferred. Risk 6 returns 422. Not exhaustive load/security/recovery testing or proof of cloud training. |
| 2026-10-01 | Correct older tracker final-project deadline against uploaded schedule. | Course fact, proposed documentation correction | Final Course Project is grouped with October 11, 2026 at 11:59 PM AZ; Student Course Survey is October 10. Course schedule is separate from team scope decisions; recheck live course assignment if updated. |

## Unchanged Boundaries and Remaining Work

Scenario, two-part use case, O*NET/Atlas sources, exposure_level target, TF-IDF/logistic-regression family, PostgreSQL, approved contingency ownership and human-review boundary remain unchanged. No real Takein data or autonomous operational action is authorized.

Cloud inference and persistence now have supplied sample evidence, but the pipeline remains Mac-trained. Reviewed training/provenance/audits, cloud training/cadence, security/network controls/scans, observability, costs, diagrams, README/access and final report remain open. The 11 offline rule tests passed in the assistant environment only. Selected-file review is not a full secret-history/container scan. Do not represent proposals, historical PR state or smoke tests as final completion.

## Change and Publication Procedure

1. Describe proposed changes, rationale and affected files; separate course requirements from team decisions and supplied evidence.
2. Obtain Ismail's approval before changing established decisions or canonical records.
3. Update context and decision log together; update tracker for status/ownership changes.
4. Notify Manny/Aayushi of changes affecting handoff, integration, deployment, data or DB behavior.
5. Show complete proposed content before each GitHub write and obtain explicit approval for the exact branch/action. Local application approval is not push, PR edit, readiness or merge approval.
6. Keep readable Project-file copies synchronized after approved repository publication. Never include secrets, private SSH material, .env, .venv or unnecessary raw data.
