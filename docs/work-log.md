# MIS 547 Team 2 work log

**Project:** Takein AI-readiness prioritization for food-delivery operations  
**Updated through:** September 25, 2026

This is a chronological record of work and evidence, not a claim that the full system is complete. Add future entries with dates, contributors, artifact links, results, and remaining blockers. Planned assignments are not completed work. Early entries are based on Ismail's local work log last updated September 9; later GitHub milestones are linked below.

## September 5–6: Course and team setup

- Team reviewed the course schedule, project instructions, initial lectures, and team contract, and established Slack as its primary coordination channel.
- Team set recurring planning and progress-check meetings. Source: Ismail's September 9 local work log.

## September 7–9: Concept and feasibility

- Ismail proposed identifying one to three recurring SMB tasks suitable for AI assistance or limited automation during an initial 90-day period. The team refined this into task-level decision support, rather than evaluating employees or predicting job loss.
- Team identified two distinct layers: a general task-exposure estimate from public data and a separate, human-reviewed prioritization using fictional business inputs such as workload, value, readiness, and risk.
- Ismail researched O*NET task data and Global Automation Atlas task-exposure labels, manually inspected sample records and source documentation, and assessed the sources as conceptually compatible for the midterm proposal. At this point, the full data join and trained model were not yet verified.
- Team discussed role directions: Manny for public-data/model work, Aayushi for application/database work, and Ismail for project framing, security/architecture, coordination, and integration. These are responsibilities, not evidence of completed teammate deliverables. Source: Ismail's September 9 local work log.

## September 12–21: Midterm and project definition

- September 12: Ismail created the shared GitHub repository and initial README. [Initial commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/c91fc59f33cd1f39eae69a3be7c3cbd0a7e7bbde).
- Midterm period: Team submitted a midterm project update using the Takein scenario, proposed public-data/model path, and draft architecture. This log does not assign authorship of specific midterm sections without a verified record.
- September 18: Ismail added and revised `docs/project-scope.md`, `docs/project-context.md`, and `docs/decision-log.md` to align the repository with the submitted Takein project and its responsible-use boundaries. [Scope commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/678437e7e31c610184f6182f616c3ef20c7a6ec6) · [Context and decisions commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/6ef19b8c6c571bf0aa4829bde0b40dfb1d2e8b3a) · [Alignment commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/da8a1cd2d46c2da4e534f3501451e567e122582c).
- After the midterm, Ismail reviewed instructor feedback calling for a cloud-resource/network diagram as well as the process-flow diagram, and for a clearer account of cloud training, secrets, and logs. These are follow-up requirements, not completed deployments.

## September 24: Team handoff documentation

- Ismail added `docs/team2-current-tasks.md`, `docs/team2-simple-how-to-guide.md`, and `docs/project-tracker.md` so the team had a shared task and handoff reference. [Documentation commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/11766eae1326b340566b2cc4a4626627f281b86b).
- The immediate handoff was a working local API/database artifact from Aayushi and a model/data artifact to be integrated later. The task documents record assignments; they do not by themselves prove implementation.

## September 24–25: API and PostgreSQL foundation

- Aayushi implemented a local FastAPI proof of concept with `GET /health` and `POST /recommendations`, a PostgreSQL schema for linked `assessments` and `recommendations`, setup instructions, dependencies, and an example environment file. [Implementation commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/630c5144c7b30ffc490c4b18fb81ecf7cd5e260e) · [PR #1](https://github.com/basic-hbb/MIS547-Team2-Takein/pull/1).
- Aayushi shared local test output: a `POST /recommendations` response with `model_status: stub_pending_model`, `exposure_level: 2`, and `human_review_required: true`. Her PostgreSQL query output showed an assessment with `id = 2` and a recommendation with matching `assessment_id = 2`. This is teammate-provided local evidence, not an independent test or cloud deployment.
- Ismail reviewed the PR scope and the shared curl/database evidence, clarified the branch-to-`main` PR workflow, merged [PR #1](https://github.com/basic-hbb/MIS547-Team2-Takein/pull/1) on September 25, and verified that the API files were on `main`. [Merge commit](https://github.com/basic-hbb/MIS547-Team2-Takein/commit/fe88b1524dc3103f70c6fb15648976c8bcef8724).

## Status at September 25

- **Verified in shared GitHub:** Project documentation, task guidance, and the merged FastAPI/PostgreSQL foundation.
- **Reported local test:** Aayushi's temporary API response and matching PostgreSQL records.
- **Not yet demonstrated in the shared project:** A real model connected to the API, an independently reproduced end-to-end test, automated CI checks, or a live cloud endpoint.
- **Next checkpoint:** Confirm the model artifact, provenance, input/output contract, and integration owner; replace the stub in a reviewed change; test the complete flow before selecting deployment resources.
- **Attribution gap:** This log does not yet have verified artifact links or completion evidence for Manny's model/data assignment or a complete record of offline midterm contributions. Add those when confirmed; do not infer completion from an assignment.
