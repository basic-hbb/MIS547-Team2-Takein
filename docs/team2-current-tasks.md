# Team 2: Current Tasks

**Working guide for the fictional Takein MIS 547 project.** The authoritative project decisions are in `docs/project-context.md` and `docs/decision-log.md`. This page does not change ownership or scope.

## The goal

Build the smallest working cloud proof of concept that helps fictional Takein rank one to three tasks for possible AI assistance. A public-data model estimates general task exposure. Separate fictional Takein inputs help rank practical opportunities. A person reviews every recommendation. Do not use real Takein data or build a full food-delivery app.

## Manny: Data and model

**Do now:** Join O*NET 29.1 task text to Global Automation Atlas U.S. task labels using `task_id`. Train the planned TF-IDF plus multiclass logistic-regression baseline to predict Atlas `exposure_level`.

**Share for review:** One runnable notebook or script; source/download instructions; counts for source, joined, missing and duplicate rows; a clean dataset or a way to reproduce it; accuracy and macro F1; one limitation; a saved pipeline containing both text processing and model; and exact run instructions. Send partial work and the exact blocker if anything is unfinished.

**Done when:** Another teammate can reproduce the join, load the saved pipeline, and get a prediction for a new task description.

## Aayushi: API and PostgreSQL

**Do now:** Build a small local FastAPI application. Start with `GET /health` and `POST /recommendations` accepting a fictional `task_text`. Connect PostgreSQL with `DATABASE_URL` from an environment variable. Save one fictional assessment and its result in `assessments` and `recommendations`. A clearly labeled temporary model result is fine for the first local test, but it is not the final endpoint.

**Share for review:** Push your code to a branch in the shared repository `basic-hbb/MIS547-Team2-Takein` and open a pull request into `main`. No separate repository is needed if your shared-repo access works. Include a README with exact install/start steps, one curl request and response, proof of a stored record, `.env.example`, a `.gitignore` that excludes `.env` and `.venv/`, and one safe error or log example. A draft PR with a clear blocker is useful.

**Done when:** Another teammate can run the API locally, make the example request, and confirm it created a PostgreSQL record. Later, replace the temporary result with the team's saved model and retest.

## Ismail: Integration and final proof

**Do now:** Review the shared artifacts and PRs; agree on the model-to-API interface; keep scope and documentation consistent. Draft process and cloud diagrams, security/logging checks, and a cost comparison. Label a diagram *proposed* until the pictured resources exist.

**Next:** Test the real model, API, fictional priority logic, and PostgreSQL together. Coordinate the smallest appropriate DigitalOcean deployment. Verify a live endpoint by curl, a saved fictional record, basic security controls, and useful logs. Assemble the report with actual diagrams, model results and limits, cloud costs, repository access, and citations.

**Done when:** The instructor can call the live endpoint with sample data and the team can show the corresponding stored record and deployed architecture.

## Team check-in

**Suggested internal checkpoint:** Share reviewable work by Sunday, September 27, if the team agrees, so there is time for testing before Ismail's travel. This is not the course deadline. Send blockers sooner.

```text
Name:
What works now:
GitHub branch/PR or artifact path:
How to run/test it:
What is missing or blocked:
```

Do not put secrets, `.env`, `.venv`, or real Takein information in GitHub. The final course project is due October 10, 2026 at 11:59 p.m. Arizona time.
