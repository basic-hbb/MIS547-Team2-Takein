# MIS 547 Team 2 Project Tracker

**Proposed September 30 status update, awaiting Ismail's approval for application/publication.** Preserve established decisions and ownership. Evidence is supplied terminal output, not assumed progress or an assistant-run Mac/cloud test.

## Established context

Fictional Takein is a 25-person local food-delivery scenario. The two-part POC combines a public task-exposure model and separate fictional-business prioritization to identify one to three first-90-day AI opportunities. Human review is required. Support/incident triage is a leading example, not the whole product.

O*NET 29.1 and Global Automation Atlas U.S. records align on task IDs; target is exposure_level; baseline is TF-IDF/logistic regression; serving database is PostgreSQL. The approved primary integration path uses Ismail's existing contingency. A separate Atlas metadata download was not shown in that run; explain the direct join accurately. Training was on Ismail's Mac, not DigitalOcean.

Prior tracker deadline: October 10, 2026, 11:59 p.m. Arizona time. This update does not independently reverify or change that course deadline.

## Active work

| Owner | Artifact or test | Status | Evidence or gap |
|---|---|---|---|
| Ismail, contingency handoff | Pipeline/adapter/dependencies plus scripts, audits and provenance | Local API-environment inference passed; shared handoff pending | Pipeline 6,046,796 bytes; SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82; exposure 2; pip check passed. Exact reviewed training/audit paths and PR remain pending. Prior local training record reports 18,776 rows, accuracy 0.5950 and macro F1 0.5559. |
| Aayushi, API/PostgreSQL foundation; Ismail, tested local integration | Replace stub and save fictional task/result | Local real-model HTTP/persistence smoke test passed | Aayushi foundation credited to PR #1. Ismail applied reviewed patch; model/tables loaded; health 200; valid POST 200; SQL assessment 1 linked to trained_model/exposure 2/human review. Local patch not yet published. |
| Ismail and Aayushi, full two-part integration | Separate fictional prioritization and recorded complete request | Incomplete | Endpoint explicitly does not calculate business priority or ticket-routing categories. No scoring rule/weights or full two-part test is claimed. |
| Ismail, records and coordination | Apply/publish reviewed context/log/tracker and handoff | Proposed documents ready for review; not applied/published | Blank POST 422; SQL blank count 0. Proposed evidence path docs/local-model-handoff.md. Shared .gitignore proposal adds .venv/ while preserving current patterns. |
| Manny, earlier assigned work | Share any reviewable separately assigned artifact | Prior handoff remained unreported as of September 29; current private work unknown | Do not infer motives or private completion. Approved critical path uses Ismail's contingency. |
| Ismail and Aayushi, cloud POC | Training/cadence record, deployment, outside-host endpoint test | Not verified | No DigitalOcean training result or live URL evidenced. Local Docker is not cloud architecture proof. |
| Ismail, final report with contributions | Diagrams, limitations, security/logs, spend comparison, README/access, citations and sample endpoint | Pending full integration/deployment evidence | Verify course requirements separately. Preserve process flow and add cloud-resource/network evidence. |

## September 30 milestone

One valid fictional request completed saved-model inference, HTTP response and linked PostgreSQL persistence. One whitespace-only request returned 422; SQL found zero blank assessments. This is a smoke test, not exhaustive reliability/security validation or the complete two-part POC.

Local container: mis547-team2-postgres; image postgres:18; volume mis547-team2-postgres-data; host binding 127.0.0.1:5433. Separate API .venv and private api/.env are local. Future runtime state must be checked, not assumed.

## Status and approval rules

Local evidence does not imply shared/cloud availability. Full two-part integrated means model plus separate fictional prioritization, API and PostgreSQL completed a recorded request. Cloud verified requires an outside-host call, documented resources/logs/stored record. A blocker needs exact error, owner and smallest next action.

No new scope, ownership, scoring or cloud architecture is approved by this update. Before GitHub writes, show the complete content and obtain explicit confirmation. Local patch approval is not publication approval. Never commit credentials, .env, .venv or unnecessary raw data. Shared .gitignore protects future clones; local .git/info/exclude does not travel with them. Do not recreate the existing database/data/config blindly.
