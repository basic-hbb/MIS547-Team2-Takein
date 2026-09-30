# Team 2 Simple How-To Guide

**Proposed revision: September 29, 2026.** Ismail has approved using his existing local contingency pipeline as the **primary model integration path** after reporting that the instructor advised doing so. This changes the active handoff owner, not the fictional Takein scenario, public sources, target label, baseline family or PostgreSQL decision. This guide keeps beginner-level step-by-step instructions and AI prompts. It does not claim that files have been pushed, integrated, trained on DigitalOcean or deployed.

## What we are building

Takein is a fictional local food-delivery application. The project helps identify one to three work tasks to consider for AI assistance or limited automation, not build a real food-delivery service. Use public task data for the model and only clearly labeled, team-reviewed fictional Takein inputs for business prioritization. Never use real Takein customer, employee, order, payment or operational data.

```text
O*NET 29.1 task text + U.S. Atlas exposure labels -> fitted task-exposure model
New fictional task text -> saved model -> general exposure_level
Separate fictional Takein workload/value/readiness/risk -> priority and explanation
FastAPI -> PostgreSQL fictional request and result -> human-reviewed recommendation
DigitalOcean deployment -> callable endpoint and documented cloud resources
```

Support-request/technical-incident triage is a leading example, not the entire product. The model predicts Atlas `exposure_level`, **not** the routing team or category of a real support ticket. Ismail owns the active contingency model handoff and integration coordination; Aayushi owns the API/PostgreSQL foundation and integration/deployment support. Manny's separately assigned work may still be shared but is not required to unblock the active path.

## Fast, safe sharing rule

Post a GitHub PR/path, run command, one actual result and any blocker. The owner tests their own piece; the integrator checks the model-to-API interface and a complete local request; someone checks the live endpoint before submission. No whole-team approval meeting is needed for every file. Do not commit `.env`, `.venv`, credentials, unnecessarily large raw data, or real Takein information. Before **any assistant-initiated GitHub write**, Ismail must see complete content and explicitly approve that write.

---

# Ismail: Prepare the existing backup

## What already happened

The September 23 local Mac terminal record shows `takein_download_and_prepare.py`, `takein_model_contingency_runner.py`, and `takein_model_adapter.py`; O*NET 29.1 Task Statements and Atlas task-country labels; a U.S. Atlas subset; 18,776 joined rows; 0.5950 accuracy and 0.5559 macro F1; a saved `artifacts/model_pipeline.joblib`; and successful new-text inference through both the pipeline and adapter. The detailed terminal-based evidence is in the MIS547 Project File `takein-local-backup-model-record.md`. The code/model bytes have not been independently inspected here. This was **local Mac training**, not a DigitalOcean run, and the terminal record does not prove it is in shared GitHub.

## What Aayushi needs

- A reproducible Python environment and actual versions, especially scikit-learn/joblib, plus source and audit documentation.
- The fitted model pipeline, adapter, and real `task_text` input/output example. Do not refit TF-IDF inside the API.
- A clear location for model files, expected output label type (`'0'` through `'3'` in the reported adapter response), class probabilities/confidence if used, and explicit failure behavior if the model cannot load.
- A short note that a general automation-exposure class is not a Takein-specific priority or support-routing class. The fictional priority layer stays separate.

### Step 1: Find the files on your Mac

In a Terminal, navigate to the local project folder and inspect without changing files:

```bash
cd ~/MIS547/takein
pwd
ls -lh takein_download_and_prepare.py takein_model_contingency_runner.py takein_model_adapter.py artifacts/model_pipeline.joblib
ls artifacts
```

If a path is missing, report the exact error and check whether the files were moved. Do not invent a GitHub path for a local-only file.

### Step 2: Confirm local environment and safe package list

Activate the existing environment only if it still exists, then record versions and test imports:

```bash
source .venv/bin/activate
python --version
python -c "import pandas, sklearn, joblib, pyarrow; print(pandas.__version__, sklearn.__version__, joblib.__version__, pyarrow.__version__)"
```

The prior run used Python 3.13.15. Do not commit `.venv` or `pip freeze` with secrets. Put needed dependency versions into a reviewed requirements file; first confirm which libraries the scripts actually import. The first run failed on an unsupported `multi_class` keyword in the installed scikit-learn; the corrected local run removed it. Verify current code before reproducing.

### Step 3: Inspect model and adapter interfaces

Read the local scripts, source audit, join audit and metrics. Do not infer that a separate Atlas task-metadata CSV was downloaded, since the shown backup used a direct O*NET Task ID to Atlas `task_id` join. Confirm the model predicts `exposure_level` from task text. Re-run the locally recorded load-and-predict smoke test if the environment still works:

```bash
python -c "from takein_model_adapter import load_model, predict_task_exposure; m=load_model('artifacts/model_pipeline.joblib'); print(predict_task_exposure(m, 'Classify and route incoming technical support requests to the correct human team.'))"
```

Record the actual output and error if it fails. This uses public-trained model features and fictional example text; it is not a live customer record.

### Step 4: Make a safe handoff

Create a branch in the shared repository only after reviewing the exact files to be included. Provide scripts, fitted pipeline if the repository accepts the file, a concise README with source URLs, checksums, join counts, model metrics, training location, run/load commands and dependency versions. Do not include raw public files by default if large, `.venv`, `.env` or private material. Give Aayushi the PR/path and example actual adapter output. If the model artifact cannot be stored in GitHub, choose and document an approved transfer method; do not say it was pushed when it was not.

### Step 5: Test in Aayushi's environment

A local Mac test does not establish cross-machine compatibility. Aayushi or Ismail should install the documented dependencies in the API environment, load the file, and predict on one new task text. If it fails, record the exact package versions, error, command, artifact path and smallest fix. Confirm the API handles missing or corrupt model files with an explicit safe error instead of silently labeling a stub as real inference.

### Step 6: Resolve the cloud-training evidence gap

The instructor encouraged cloud data preparation/model training; the course requires DigitalOcean infrastructure for the end-to-end system. Decide and record where the actual final training runs and why retraining is needed at that cadence. If using the Lab 1 DigitalOcean Jupyter environment to rerun the scripts, record resource name, date, command, source checksums and output metrics. Until that run happens, report the backup as **Mac-trained**. Do not assert a monthly retraining schedule or a VM requirement solely from the instructor's conditional reply.

## Helpful AI prompt for Ismail

```text
I have an existing local Mac-trained TF-IDF plus logistic-regression pipeline for an MIS 547 fictional Takein project. It predicts Atlas exposure_level from public O*NET 29.1 task text and U.S. Atlas labels. I have a saved joblib pipeline and a small adapter. I need to package what already runs for a teammate's existing FastAPI/PostgreSQL app.

First ask me for the exact three scripts, current imports, adapter function signatures, requirements, and a sanitized sample output. Then help me make the smallest safe README and cross-environment smoke test. Do not retrain, change dataset/target, mix fictional prioritization into model training, invent cloud evidence, or add services unless I ask. Explain one small step at a time and never request secrets.
```

## Troubleshooting prompt for the backup

```text
The existing model handoff failed at this command: [PASTE COMMAND]. Exact error: [PASTE]. Python and package versions: [PASTE]. Relevant code without credentials: [PASTE]. Show the smallest fix and one check that proves it works. Do not redesign the model or hide the failure behind a stub.
```

---

# Aayushi: Integrate the existing API

## Starting point

The September 25 work log records PR #1 merged: a local FastAPI/PostgreSQL foundation with `GET /health`, `POST /recommendations`, linked `assessments` and `recommendations` tables and a **teammate-reported** local stub result. Pull the current merged code rather than rebuilding it. The examples below are illustrative; inspect the actual route/schema and README first.

### Step 1: Start the existing app

Follow the merged `api/README.md` install and run instructions. Confirm the actual dependencies and environment variables. Call `GET /health` and save the actual status; an example expected response is `{"status":"ok"}`. A local health response is not evidence of a cloud deployment.

### Step 2: Check the current request/response

Inspect `POST /recommendations`. A minimal illustrative fictional input is:

```json
{"task_text":"Read incoming customer support requests and route them to the correct team."}
```

The old example `model_status: stub_pending_model` and fixed `exposure_level: 2` were temporary. Keep them labeled until the real saved model is wired in. Do not present a hard-coded label as a model prediction.

### Step 3: Confirm PostgreSQL persistence

Use `DATABASE_URL` from a protected environment variable, never a committed value. Test one fictional request and confirm a linked row in `assessments` and `recommendations`. Store only fictional task/assessment values and the result needed for the proof of concept. Record sanitized IDs and output, not connection strings.

### Step 4: Agree on the model contract with Ismail

Read Ismail's actual adapter code and model README. Confirm `task_text` input, `predicted_exposure_level` label type and possible values, optional probabilities/confidence, path to `model_pipeline.joblib`, dependency versions and disclosure. The Atlas label is general task exposure; it does not identify a ticket's routing team or by itself decide the fictional company's priority.

### Step 5: Replace the stub

Load the saved fitted pipeline once in the app lifecycle appropriate for the current code, call the adapter on submitted task text, and use the returned prediction in the API response and database record. Keep separate fictional priority logic and human review. Do not fit TF-IDF again per request; previously unseen words have no learned vocabulary feature. If the model cannot load or predict, return and log an explicit safe error, not a pretend successful prediction.

### Step 6: Protect secrets and add safe logs

Keep local `.env` out of GitHub, include `.env.example` with placeholders, and check `.gitignore` covers `.env` and `.venv/`. Use protected deployment environment values after a hosting choice is actually made. Log request receipt, validation/model/database failures and successful completion without passwords, database URLs or sensitive request content. Record where logs are actually stored; the instructor's example services are suggestions, not deployed resources.

### Step 7: Test locally

Use the actual port/schema; if they match the earlier guide, a starting curl command is:

```bash
curl -X POST "http://127.0.0.1:8000/recommendations" \
  -H "Content-Type: application/json" \
  -d '{"task_text":"Read incoming customer support requests and route them to the correct team."}'
```

Run one valid new task and one invalid/empty input. Save actual JSON, error response, model artifact/version, and one sanitized linked database record. The owner or integrator can do this smoke test; no all-team reproduction is required.

### Step 8: Handoff and deploy

Post the GitHub PR/path and exact run/test command. Once local integration works, coordinate the smallest practical DigitalOcean API/PostgreSQL service, resource diagram, access/network restrictions, secrets and logs. Test a live URL **from outside** the hosting environment with sample fictional data and record the result. A successful local curl is not a live endpoint.

```text
Aayushi update:
PR/path and run command:
Model file/version actually loaded:
Valid/invalid curl input and actual output:
Linked fictional database IDs:
Safe logs/error handling:
Blocker or next action:
```

## Helpful AI prompt for Aayushi

```text
I have a merged local FastAPI app with PostgreSQL, GET /health and POST /recommendations. It currently reports a labeled temporary model result. Ismail has an existing joblib artifact with fitted TF-IDF and logistic regression plus an adapter that predicts Atlas exposure_level for new task text. I need the smallest change that loads this real artifact and replaces only the stub while preserving separate fictional-business priority logic and database writes.

First ask me for the actual merged endpoint code, API README/schema, adapter functions and sanitized sample output. Then guide me through one small code change, one valid curl test, one invalid request and one linked fictional database record. Do not invent confidence, change the classifier target, paste secrets, or add a website, LLM, or Kubernetes. Explain each step plainly.
```

## Troubleshooting prompt for Aayushi

```text
My API/model/DB step failed. Exact command: [PASTE]. Exact error: [PASTE]. OS, Python/dependency versions and relevant code without secrets: [PASTE]. Expected versus actual result: [PASTE]. Show the smallest fix and one command to retest it. Do not redesign the application.
```

---

# Manny: Optional original model handoff

Manny's original assignment was to validate the O*NET/Atlas public-data join and train/evaluate a reusable baseline. As of Ismail's September 29 report no reviewable artifact had been handed off; do not assume whether private work exists. This work can still be shared but is **not** a prerequisite for integrating Ismail's approved contingency.

### Step 1: Find the three public sources if using the original path

- O*NET 29.1: visit https://www.onetcenter.org/dictionary/29.1/text/task_statements.html and download `Task Statements.txt`. Do not substitute the newest O*NET release.
- Atlas metadata: visit https://github.com/prashgarg/global-automation-atlas/blob/main/data_intermediate/task_metadata.csv and use GitHub's download-raw control.
- Atlas labels: visit https://github.com/prashgarg/global-automation-atlas/blob/main/data_intermediate/task_country_labels_analysis.parquet and download the raw Parquet file. Do not treat it as CSV.

The existing contingency ran with O*NET Task Statements and Atlas labels directly; a separate Atlas metadata download was **not** shown. Inspect actual columns and code before describing either join path as executed.

### Step 2: Set up one notebook in DigitalOcean Jupyter

Use the Lab 1 environment if available. Name the actual input files and record where training ran. Start with one script/notebook, not a new cloud architecture. If access fails, send the exact error immediately.

### Step 3: Inspect and filter

Print actual columns, types, row counts and sample rows. Filter the Atlas labels to `iso3 == 'USA'` only after confirming the field. O*NET uses `Task ID`; Atlas uses `task_id`. Align types and note missing/duplicate values.

### Step 4: Join and audit

Join the documented sources by the validated identifier. Print original row counts, U.S. subset, intermediate/final matched rows, missing/duplicate IDs, excluded rows and several checked task-text/label examples. If the join fails, share a reproducible error rather than silently changing sources or target.

### Step 5: Train one baseline

Use task text, TF-IDF and multiclass logistic regression with Atlas `exposure_level` as the target. Split train/test, report accuracy, macro F1, class counts and one limitation. Do not claim this predicts Takein savings or actual ticket routing categories.

### Step 6: Save and reload the fitted model

Save fitted TF-IDF and classifier together, e.g. `models/takein_model_pipeline.joblib`. Record Python/package versions and run a new-task load-and-predict example. Explain unseen-word limitations. Do not put huge raw data or secrets in GitHub.

### Step 7: Share exact artifact paths

Post a runnable notebook/script, source versions, audit counts, metrics, saved pipeline, dependency/run instructions and one new-text output to a GitHub PR/path. If incomplete, state precisely what is done and what failed. This can be evaluated on its merits without interrupting the active contingency integration.

## Helpful AI prompt for Manny

```text
I am a beginner doing an MIS 547 public task-data model. First ask for my actual O*NET 29.1 and Atlas filenames/columns. Teach me one small step at a time to filter U.S. Atlas records, align Task ID/task_id, record join counts, train a TF-IDF plus logistic-regression exposure_level baseline, and save/reload one fitted joblib pipeline. Use public data only, explain code simply, and do not redesign the team's target, database or active integration path. When I get an error, ask for the exact command and traceback and suggest only the smallest correction.
```

---

# Ismail: Finish the course proof

1. Confirm the real model's task-text input and exposure-label output in the existing API; preserve separate fictional Takein prioritization and human review.
2. Keep the process-flow diagram and add the instructor-requested cloud-resource/network diagram. Label actually deployed resources differently from proposed ones; fix `QuickBite` to `Takein` wherever it appears.
3. Explain where and when the final model was trained. The reported September 23 run was on a Mac; a DigitalOcean rerun requires actual evidence. Explain why the chosen retraining cadence fits the fictional use case rather than asserting a monthly schedule without reason.
4. Document the actual selected secret storage, network controls and log destination. Provide real cost estimates including normal spend after course credits and a comparable alternative.
5. Before submission, record a publicly reachable DigitalOcean inference URL, a valid and invalid sample curl, the response, a fictional stored-record demonstration, repository README/access for the instructor and citations. The final rubric does not require a polished UI.

## Shared AI and status rules

AI may explain errors, draft one code change, format a README or help check evidence gaps. Run and understand its output; never paste passwords, tokens, private data, or real Takein information into a prompt. Ask for targeted help after a short block, providing exact command, error, relevant code, file/path and what already works.

Use these status words honestly: **local-only run**, **shared handoff**, **integrated local flow**, **cloud trained**, and **live endpoint** mean different things. Do not treat one as proof of another. Record meaningful status and ownership changes in the tracker and approved decision/context changes in the corresponding canonical documents.
