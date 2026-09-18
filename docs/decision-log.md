# MIS 547 Team 2 — Decision Log

This log records established decisions. Any approved change to scenario, scope, model, data, target label, database, architecture, system boundary, ownership, or status must update this log and `docs/project-context.md`.

| Date | Decision | Status | Notes |
|---|---|---|---|
| 2026-09-09 | Define the project as AI-readiness prioritization for a fictional SMB. | Established decision | The project identifies one to three practical first-90-day AI-assistance or limited-automation opportunities. |
| 2026-09-09 | Separate the public-data task-suitability model from the fictional-business prioritization layer. | Established decision | The model estimates general suitability; fictional business inputs demonstrate prioritization. |
| 2026-09-09 | Use fictional, team-reviewed AI-generated business-assessment assumptions only for the demonstration layer. | Established decision | They do not train the model and must be disclosed as fictional. |
| 2026-09-09 | Use O*NET 29.1 and Global Automation Atlas U.S. data, joined using `task_id`. | Established decision, pending validation | Manny must execute and document the local join. |
| 2026-09-09 | Use Atlas `exposure_level` as the planned target. | Established decision, pending validation | The output is a general automation-exposure category, not a task-elimination forecast. |
| 2026-09-10 | Use TF-IDF task text and multiclass logistic regression as the planned baseline. | Established decision, pending validation | Manny may document a necessary technical adjustment only if the validated data requires it. |
| 2026-09-10 | Use PostgreSQL as the sole structured serving database. | Established decision | PostgreSQL stores fictional assessment and application records; raw public data remains offline. |
| 2026-09-10 | Use Takein as the fictional 25-person local food-delivery scenario and project title in the submitted midterm. | Established decision | The submitted title is “Takein: AI-Readiness Prioritization for Food-Delivery Operations.” |
| 2026-09-10 | Use human-reviewed support-request and technical-incident triage as the leading Takein example. | Established decision | It is an example opportunity within the broader prioritization system, not the entire system. |
| 2026-09-18 | Correct canonical repository documents to match the submitted Takein midterm. | Established decision | Restore the two-part design and prevent treating triage as the complete product. |

## Change Procedure

1. Describe the proposed change, its rationale, and affected artifacts.
2. Obtain explicit approval from Ismail before changing canonical context.
3. Update this log and `docs/project-context.md`; update `docs/project-tracker.md` when ownership or status changes.
4. Notify Manny and Aayushi when a change affects model, data, API, database, or integration behavior.
