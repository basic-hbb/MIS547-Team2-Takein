# MIS 547 Team 2 work log

**Project:** Takein AI-readiness prioritization for food-delivery operations  
**Updated through:** September 29, 2026

This is a dated record of work and evidence, not a claim that the full system is complete. Planned assignments are not completed work. Local terminal output, teammate-reported tests, shared GitHub artifacts, and cloud deployment must be distinguished. Use only public model-training data and fictional Takein assessments.

## September 5–6: Course and team setup

- The team reviewed the course schedule, project instructions, initial lectures, and team contract, and established Slack as its primary coordination channel.
- The team set recurring planning and progress-check meetings. Source: Ismail's September 9 local work log.

## September 7–9: Concept and feasibility

- Ismail proposed identifying one to three recurring small-business tasks suitable for AI assistance or limited automation during an initial 90-day period. The team refined this into task-level decision support, rather than evaluating employees or predicting job loss.
- The team identified two distinct layers: a general task-exposure estimate from public data and a separate, human-reviewed prioritization using fictional business inputs such as workload, value, readiness, and risk.
- Ismail researched O*NET task data and Global Automation Atlas task-exposure labels, manually inspected sample records and source documentation, and assessed the sources as conceptually compatible for the midterm proposal. At that time, the full join and trained model had not been verified.
- Role directions were Manny for public-data/model work, Aayushi for application/database work, and Ismail for project framing, architecture/security, coordination and integration. These were assignments, not proof of completed deliverables. Source: Ismail's September 9 local work log.

## September 12–21: Midterm and definition

- September 12: Ismail created the shared GitHub repository and initial README. [Initial commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/c91fc59f33cd1f39eae69a3be7c3cbd0a7e7bbde).
- During the midterm period, the team submitted a Takein project update with the proposed public-data/model path and draft architecture. This log does not assign authorship of particular sections without a verified record.
- September 18: Ismail added and revised `docs/project-scope.md`, `docs/project-context.md`, and `docs/decision-log.md` to match the submitted Takein project and responsible-use boundaries. [Scope commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/678437e7e31c610184f6182f616c3ef20c7a6ec6) · [Context/decisions commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/6ef19b8c6c571bf0aa4829bde0b40dfb1d2e8b3a) · [Alignment commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/da8a1cd2d46c2da4e534f3501451e567e122582c).
- After the midterm, Ismail reviewed instructor feedback calling for a cloud-resource/network diagram in addition to the process-flow diagram and clearer accounts of training location, fitted TF-IDF at inference, secrets and logs. These are follow-up requirements, not completed deployments.

## September 23: Ismail's local model contingency

- Ismail created `/Users/ismail/MIS547/takein`, used `pyenv local 3.13.15` and a virtual environment, installed pandas, NumPy, scikit-learn, joblib and pyarrow, and ran `takein_download_and_prepare.py` on his Mac. The script downloaded O*NET 29.1 `Task Statements.txt` and Atlas `task_country_labels_analysis.parquet`, filtered Atlas to `iso3 == 'USA'`, and produced `data/atlas_us.csv` plus a source audit.
- His supplied terminal output reports 18,797 U.S. Atlas task rows. `takein_model_contingency_runner.py` joined 18,776 O*NET/Atlas task records. The audit reports 20 unmatched O*NET IDs and 21 unmatched Atlas IDs, zero Atlas label conflicts, and test metrics of accuracy 0.5950479233226837 and macro F1 0.5559105168328011 on 3,756 test rows.
- The first training attempt failed because the installed scikit-learn did not accept `multi_class="auto"` in `LogisticRegression`; Ismail removed that argument and reran successfully. The run wrote `artifacts/model_pipeline.joblib` and audit/metric files. He then reloaded the saved pipeline and ran new-text inference. `takein_model_adapter.py` produced an `exposure_level` prediction, class probabilities, confidence and a human-review disclosure.
- **Evidence classification:** These results come from Ismail's supplied terminal output, preserved in the readable MIS547 Project File `takein-local-backup-model-record.md`. The assistant did not inspect the local scripts or model bytes, reproduce the results independently, or find a shared repository PR for the backup. The run was on a Mac, not DigitalOcean. It showed a direct Task ID join using two downloaded source files; do not claim an Atlas task-metadata download or join without inspecting code.

## September 24: Team handoff documentation

- Ismail added `docs/team2-current-tasks.md`, `docs/team2-simple-how-to-guide.md`, and `docs/project-tracker.md` as shared task/handoff references. [Documentation commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/11766eae1326b340566b2cc4a4626627f281b86b).
- The original assignments sought a local API/database artifact from Aayushi and a model/data artifact from Manny. Assignment documents alone do not prove implementation.

## September 24–25: API and PostgreSQL foundation

- Aayushi implemented a local FastAPI proof of concept with `GET /health` and `POST /recommendations`, linked `assessments`/`recommendations` PostgreSQL tables, setup instructions, dependencies and an example environment file. [Implementation commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/630c5144c7b30ffc490c4b18fb81ecf7cd5e260e) · [PR #1](https://github.com/basic-hbb/MIS547-Team2-Takein/pull/1).
- Aayushi shared local output of a `POST /recommendations` response with `model_status: stub_pending_model`, `exposure_level: 2`, `human_review_required: true`, and matching assessment/recommendation IDs in PostgreSQL. This is teammate-provided local evidence, not an independently reproduced test or cloud deployment.
- Ismail reviewed the PR and shared curl/database evidence, clarified the branch-to-`main` workflow, merged [PR #1](https://github.com/basic-hbb/MIS547-Team2-Takein/pull/1) September 25, and verified that API files were on `main`. [Merge commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/fe88b1524dc3103f70c6fb15648976c8bcef8724).

## September 29: Switch to the contingency integration path

- Ismail reports that the instructor advised proceeding with his contingency plan. Ismail explicitly approved using the locally tested September 23 pipeline as the primary artifact to package for API integration. His reason: no reviewable model/data handoff had been received from Manny as of September 29, and the course deadline leaves limited time for integration and cloud deployment. This is a record of the artifact and schedule, not a judgment about Manny's motives or unseen local work.
- The decision does not establish that Ismail's scripts or model have been pushed to shared GitHub, that Aayushi's API loads them, that the model was trained on DigitalOcean, or that a live endpoint works. Ownership of the active contingency handoff and integration coordination moves to Ismail; Aayushi continues on API/PostgreSQL integration and deployment support. Manny's prior assignment and any later work can be recorded accurately without making it a critical-path dependency.
- Required next evidence: inspect/package scripts and fitted pipeline with source provenance and dependencies; obtain a shared PR/path if approved; demonstrate the model in the API with separate fictional prioritization and a linked PostgreSQL record; document training location and cadence, perform any cloud rerun actually chosen, and test the deployed DigitalOcean endpoint externally. Update `docs/project-context.md`, `docs/decision-log.md`, and `docs/project-tracker.md` together for this ownership/status decision.

## Status at September 29

- **Established:** The fictional Takein two-part design and O*NET/Atlas TF-IDF/logistic-regression baseline, `exposure_level` target and PostgreSQL serving database remain unchanged.
- **Shared GitHub artifact recorded:** Aayushi's merged FastAPI/PostgreSQL foundation, with a stub result in the reported local test.
- **Local evidence recorded:** Ismail's working Mac-trained contingency pipeline and adapter, supported by terminal output and a separate Project-file evidence record.
- **Not yet demonstrated:** Portable shared model handoff, real-model API integration, independent end-to-end result, cloud training, or a live DigitalOcean inference endpoint.
- **Attribution:** Do not credit Manny's unsubmitted work to Ismail or Ismail's local backup to Manny. Record any future artifact with its author, date, PR/path, and actual test evidence.
