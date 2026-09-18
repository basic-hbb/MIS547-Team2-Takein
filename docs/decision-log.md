# MIS 547 Team 2 — Decision Log

This log records approved project decisions. A change to the project scenario, model task, data source, target label, database, architecture, or system boundary must be added here with its date, rationale, and approval.

| Date | Decision | Rationale / evidence | Status |
|---|---|---|---|
| 2026-09-17 | Use **Takein** rather than QuickBite as the project business name. | Established in the restored project conversation and midterm revision direction. | Approved |
| 2026-09-17 | Define Takein as a fictional 25-person local food-delivery application. | Established project scenario. | Approved |
| 2026-09-17 | Use human-reviewed AI-assisted technical-incident and support-request triage as the primary business use case. | Keeps the proof of concept focused on task-level classification and routing, not real food-delivery operations. | Approved |
| 2026-09-17 | Use O*NET 29.1 task data and Global Automation Atlas U.S. data, joined through `task_id`. | Established planned public-data path. | Approved, pending reproducibility validation |
| 2026-09-17 | Use Atlas `exposure_level` as the planned model target. | Established in the midterm project direction. | Approved, pending data validation |
| 2026-09-17 | Use TF-IDF task-text features and multiclass logistic regression as the planned baseline model. | Simple, explainable baseline; Manny may validate the exact implementation after the data join. | Approved, pending data validation |
| 2026-09-17 | Use PostgreSQL as the sole structured serving database. | PostgreSQL stores fictional assessments, outputs, priorities, recommendations, timestamps, request status, and error records. | Approved |
| 2026-09-17 | Keep raw O*NET and Atlas files in the offline training workflow rather than copying them in full to PostgreSQL. | Separates model training data from the lightweight serving database. | Approved |
| 2026-09-17 | Require human review of all model outputs and prohibit autonomous operational actions. | The proof of concept must not issue refunds, change orders, dispatch drivers, make fraud decisions, alter payments/accounts, or send unreviewed customer messages. | Approved |
| 2026-09-17 | Deploy the proof-of-concept inference service using DigitalOcean resources. | Course project requirement. | Approved |

## Change Procedure

1. Propose the change with the affected file(s), rationale, and implementation impact.
2. Obtain explicit team/project-lead approval.
3. Update this log and the canonical context file in the same commit or linked commits.
4. Notify Manny and Aayushi if the change affects data, model, API, database, or integration behavior.