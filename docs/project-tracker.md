# MIS 547 Team 2 Project Tracker

**Proposed first version, September 24, 2026.** This page tracks reviewable work. It does not replace the authoritative `docs/project-context.md` and `docs/decision-log.md` or change the team’s approved ownership. Update a status only when there is an artifact, test result, or explicit team report. The project uses only fictional Takein assessments and public model-training data.

## Where we are

The goal is a small end-to-end cloud proof of concept: a public-data task-exposure model, a separate fictional Takein prioritization step, a FastAPI endpoint, PostgreSQL persistence, and a working DigitalOcean URL that the instructor can call with sample data. Human review is required. Support-request/incident triage is a leading example, not the entire product.

**Established model/data/database decisions:** O*NET 29.1 task text plus Global Automation Atlas U.S. labels joined by `task_id`; target `exposure_level`; TF-IDF plus multiclass logistic regression baseline; PostgreSQL as sole serving database.

**Course deadline:** Final project due October 10, 2026 at 11:59 p.m. Arizona time. A suggested September 27 handoff is only an internal target if agreed by the team.

## Active work

| Owner | Next reviewable artifact | Status | Evidence link or blocker |
|---|---|---|---|
| Manny | Reproducible public-data join; source/row/null/duplicate counts; baseline metrics; saved pipeline; run instructions | Awaiting reviewable handoff | Add exact GitHub PR/path or report a blocker. Do not infer whether local work exists. |
| Aayushi | FastAPI `GET /health` and `POST /recommendations`; local PostgreSQL write; setup README, curl example, safe logs; branch and PR to `main` | Awaiting reviewable PR or artifact | Add PR link, local run command, stored-record proof, and blocker. A temporary result is okay for the first local milestone only. |
| Ismail | Review PRs; agree on model-to-API contract; draft labeled process/cloud diagrams, security/log/cost checklist | In progress | Record reviewed paths and local test results here when available. |
| Team | Connect real model, separate fictional priority logic, API and PostgreSQL; test valid/invalid requests | Not yet verified end-to-end | Add local curl output, real-model proof, and persisted fictional record. |
| Team | Deploy the smallest viable API and PostgreSQL resources in DigitalOcean | Not yet verified deployed | Add live URL, exact curl input/output, resource names, logs, and DB proof. Do not touch other teams' resources. |
| Ismail with team review | Final report and handoff | Pending integration/deployment evidence | Add actual architecture diagrams, model limitations, security, observability, costs/alternative, repository README/access, citations, and endpoint example. |

## Simple status rules

- **Awaiting artifact:** A teammate may be working locally; the team cannot review it yet.
- **In progress:** Work has been reported or observed but has not passed the relevant test.
- **Ready for review:** PR or artifact path, run instructions, and sample result are supplied.
- **Complete:** Another teammate ran the instructions or inspected objective evidence and recorded the result.
- **Blocked:** Include the exact error, owner, and next requested help.

## Weekly update format

```text
Date:
Owner:
Artifact or PR link:
What works and how it was tested:
What is not done:
Blocker and next action:
```

## Decision and privacy rules

This tracker records work status, not proposed scope changes. Do not change the scenario, model, data, label, database, architecture, system boundary, or ownership here without Ismail's explicit approval and coordinated updates to `docs/project-context.md` and `docs/decision-log.md`. Do not claim a local test is a live cloud endpoint. Never put credentials, real Takein data, or private personnel/risk notes in this shared document. Before any GitHub create/update/push, Ismail must review the complete proposed content and explicitly confirm the write.
