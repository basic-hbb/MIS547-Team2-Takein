# Team 2: Simple How-To Guide

**Goal:** One small end-to-end demonstration, not a perfect model or a large cloud architecture. Takein is fictional. Use public data for the model and fictional, team-reviewed inputs for business prioritization. A person makes the final pilot decision.

The canonical project decisions are in `docs/project-context.md` and `docs/decision-log.md`. See `docs/team2-current-tasks.md` for the current team assignments after that page is approved and added to GitHub.

## The whole project in one picture

```text
O*NET + Atlas U.S. -> trained text-model pipeline
Fictional task request -> FastAPI -> model result
Fictional Takein assessment -> separate priority and recommendation
Result + input -> PostgreSQL
Instructor -> live DigitalOcean endpoint -> sample JSON response
```

The model predicts Atlas `exposure_level` for **work-task descriptions**. It does not classify real support tickets, predict layoffs, guarantee savings, or decide by itself which Takein work to automate. Support-request triage is one possible fictional example within the broader ranking exercise.

## Everyone: Share work safely

Work in the shared repository `basic-hbb/MIS547-Team2-Takein`. If you have write access, use your own branch and open a pull request (PR) targeting `main` so the team can review. Aayushi can use `feature/fastapi-postgres`. Do not make a separate repo unless an access problem requires discussion. A PR can be marked draft when unfinished. Send Ismail the PR link or exact artifact path.

Never commit `.env`, passwords, API keys, database URLs, `.venv/`, or real Takein information. Commit `.env.example` with placeholder values instead. If stuck, post the exact command, error, file path, and what you tried.

## Manny: One reusable model

1. In the DigitalOcean Jupyter environment if available, inspect the actual columns in O*NET 29.1 task data and Atlas task-country labels. Filter Atlas to the U.S. using its observed country field. Document where the files came from.
2. Check `task_id` types, missing and duplicate IDs, and rows that do not match. Join the task text to U.S. `exposure_level` labels; print the source and joined row counts.
3. Split the clean data into training and test sets. Train TF-IDF task-text features plus multiclass logistic regression. Report accuracy, macro F1, per-class results, and a limitation. Do not rename numeric labels without confirming their definitions.
4. Save text processing and classifier together in one loadable pipeline. Show one prediction on a new task description. Add package requirements and a short README with exact commands.
5. Push the code and small reviewable artifacts to your branch or send a reproducible handoff. Avoid committing huge raw public datasets by default. If blocked, share what works and the error now.

**First proof to send:** Source/U.S./joined counts, runnable code, metrics, saved pipeline path, and how to run one inference. If you ran in DigitalOcean Jupyter, include evidence of that run; do not describe a local run as cloud training.

### AI helper for Manny

AI can help you learn or debug one step at a time. Start with this prompt and show the AI the **public file columns**, not passwords or private data:

```text
I am a beginner working on an MIS 547 class project. Use the simplest possible Python approach. I have public O*NET 29.1 Task Statements and Global Automation Atlas task-country labels. The planned join is task_id, the U.S. filter should be confirmed from the actual country column, the target is exposure_level, and the model is TF-IDF plus multiclass logistic regression.

First ask me for the exact filenames and column names. Then teach me one step at a time: check missing and duplicate IDs, join and print row counts, split train/test, train a baseline, report accuracy and macro F1, and save one complete pipeline. Explain each command in plain English. Do not add deep learning, embeddings, RAG, new datasets, or extra cloud services.
```

If an error occurs, ask:

```text
Here is the exact error, the command that produced it, and the nearby code: [PASTE]. Here are the public dataframe column names: [PASTE]. Explain the cause in plain English and show the smallest correction. Do not redesign the project.
```

Run and understand the code yourself. Verify all AI suggestions against the actual files.

## Aayushi: One local API

1. Make a small FastAPI app with `GET /health` returning `{"status":"ok"}`. Put the exact startup command in `api/README.md`.
2. Add `POST /recommendations` accepting `{"task_text":"Read incoming support requests and route them to the right team."}`. For the first milestone, a result marked `stub_pending_model` is fine. Keep `human_review_required: true`. Do not present that stub as the final model.
3. Connect PostgreSQL using an environment variable named `DATABASE_URL`. Create `assessments` and `recommendations` tables. Save a fictional request and its result; verify both records exist.
4. Add `.env.example`, `.gitignore` for `.env` and `.venv/`, a basic error response, and safe logs without credentials or sensitive content.
5. Test locally with curl and include the command and example output in the README:

```bash
curl -X POST "http://127.0.0.1:8000/recommendations" \
  -H "Content-Type: application/json" \
  -d '{"task_text":"Read incoming support requests and route them to the right team."}'
```

6. Push a branch to the shared repo and open a PR into `main` with what works and what is pending. Suggested files are `api/main.py`, `api/requirements.txt`, `api/README.md`, `db/schema.sql`, `.env.example`, and `.gitignore`. The actual working layout may differ.

**First proof to send:** PR link, exact local start command, curl response, PostgreSQL stored-record evidence, and any blocker. After that, work with Ismail to load the team's saved model once at API startup, replace the temporary result, and test a real inference plus database write.

### AI helper for Aayushi

Use this prompt to learn one small piece at a time:

```text
I am a beginner building an MIS 547 class proof of concept. Teach me the smallest local FastAPI app with PostgreSQL. First make GET /health work. Then add POST /recommendations accepting fictional task_text and returning a clearly labeled temporary model result. Then store the fictional request and response in assessments and recommendations tables using DATABASE_URL from an environment variable. Include a curl test, a README, .env.example, a .gitignore for .env, and safe error logging.

Start with the folder structure and one small step. Explain each file and how to test it before moving on. Do not add Docker, cloud deployment, authentication, a website, or Kubernetes yet. Never include real credentials.
```

For a specific failure:

```text
I ran this command: [PASTE]. This exact error appeared: [PASTE]. The relevant code is: [PASTE CODE WITHOUT SECRETS]. Explain the smallest fix and one test to verify it. Do not add unrelated tools or redesign the app.
```

Review the code, run it locally, and confirm the database record yourself. Do not paste a real `DATABASE_URL` into an AI tool.

## Ismail: Connect and deploy

1. Run Aayushi's README instructions and review Manny's code/model handoff. Agree on the `task_text` input, model artifact path, numeric label and probabilities, and human-review disclosure.
2. Verify the API calls the **real** pipeline, then applies a separate, transparent fictional Takein assessment to produce a recommendation. Confirm the database stores the request and result. Test an empty request and a database failure as well as a valid request.
3. Draft two diagrams: the data/training/inference flow and the cloud components/network boundary. Revise them to match what is **actually deployed**.
4. Choose the smallest practical API and PostgreSQL setup in DigitalOcean, then deploy and test a live `curl` request. Keep credentials in protected environment settings and database access limited. Capture logs and one persisted fictional record.
5. In the final report, include the business goal, data and model results/limitations, actual diagrams, live URL and sample curl, security and logs, actual cloud resources and normal monthly costs, an alternative-cost comparison, repository README/access, and citations. A free class credit does not make the underlying service cost zero.

**Final proof to collect:** Live URL, exact sample request/response, stored record, deployed-resource diagram, logs/security evidence, cost comparison, and repository link accessible to the instructor.

### AI helper for Ismail

```text
I am coordinating a small MIS 547 cloud design proof of concept for a fictional company. First ask me which API and database artifacts actually run and which DigitalOcean resources actually exist. Then help me produce a simple process diagram and cloud-resource diagram, a checklist for secrets/network/logging and a live curl test, and a normal monthly cost comparison. Label unbuilt resources as proposed. Keep the public task-exposure model separate from fictional business prioritization. Do not add Kubernetes, GPU, an LLM endpoint, or real customer data.
```

Use AI to check wording and evidence gaps, not to invent screenshots, resource settings, costs, test results, or citations.

## Stop when the minimum works

Do not add a website, LLM endpoint, AI Agent, GPU, Kubernetes, RAG, another database, or a second model merely because the option exists. The final course project requires a working end-to-end DigitalOcean ML system and a callable endpoint with sample data. The course schedule lists October 10, 2026 at 11:59 p.m. Arizona time for the final.

## AI use and help

AI may assist research and group assignments, but the course syllabus requires proper acknowledgment and citation. Check the code and claims before submission. Never paste passwords, tokens, private data, or real Takein information into a prompt. When blocked, send:

```text
I was trying to:
I ran:
I got this exact error:
File or GitHub path:
What already works:
What help I need:
```
