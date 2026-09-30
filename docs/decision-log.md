# MIS 547 Team 2: Decision Log

**Proposed status update dated September 30, 2026, awaiting Ismail's approval for application/publication.** Existing established decisions and contingency ownership are unchanged. Record the supplied local test evidence and model identity without claiming complete two-part integration or cloud deployment. Local patch approval did not authorize a GitHub push.

| Date | Decision | Status | Notes |
|---|---|---|---|
| 2026-09-09 | Define the project as AI-readiness prioritization for a fictional SMB. | Established decision | Identify one to three practical first-90-day AI-assistance or limited-automation opportunities. |
| 2026-09-09 | Separate the public-data task-exposure model from the fictional-business prioritization layer. | Established decision | The public model estimates general suitability; fictional Takein inputs demonstrate prioritization and do not train the model. |
| 2026-09-09 | Use fictional, team-reviewed AI-generated business-assessment assumptions only for the demonstration layer. | Established decision | Disclose these as fictional, not real client data. |
| 2026-09-09 | Use O*NET 29.1 and Global Automation Atlas U.S. task records aligned on `task_id`. | Established decision | Ismail's local contingency reported a direct O*NET `Task ID` to Atlas `task_id` join. The run did not show a separate Atlas task-metadata file; verify and document that implementation rather than asserting the metadata step occurred. |
| 2026-09-09 | Use Atlas `exposure_level` as the target. | Established decision | General automation-exposure category, not a forecast of task elimination. |
| 2026-09-10 | Use TF-IDF task text and multiclass logistic regression as the baseline. | Established decision | The September 23 local fallback run reported a fitted, loadable pipeline and test metrics. Final shared/cloud implementation is pending. |
| 2026-09-10 | Use PostgreSQL as the sole structured serving database. | Established decision | Store fictional assessments and application records; raw public training data remains outside serving PostgreSQL. |
| 2026-09-10 | Use Takein as the fictional 25-person local food-delivery scenario. | Established decision | Submitted midterm title: “Takein: AI-Readiness Prioritization for Food-Delivery Operations.” |
| 2026-09-10 | Use human-reviewed support-request and technical-incident triage as the leading example. | Established decision | Example within the broader prioritization system, not the whole product. |
| 2026-09-18 | Align canonical repository documents with the submitted Takein midterm. | Established decision | Restore the two-part design. |
| 2026-09-29 | Adopt Ismail's September 23 locally trained contingency as the primary model artifact to package and integrate with the API. | Approved by Ismail; integration pending | Ismail reports that the instructor advised proceeding with his contingency. As of Ismail's September 29 update, no reviewable model/data handoff had arrived from Manny. The existing local run reported 18,776 joined rows, accuracy 0.5950, macro F1 0.5559, a loadable `model_pipeline.joblib`, and a working adapter. This avoids delaying integration; it does not mean the shared API or cloud deployment already uses the model. Evidence: MIS547 Project File `takein-local-backup-model-record.md`. |
| 2026-09-29 | Assign Ismail ownership of the active contingency model handoff and integration coordination; keep Aayushi on API/PostgreSQL and deployment support. | Approved by Ismail; status/ownership update | Manny's original assignment and any potential later artifact should be recorded fairly, but the critical path no longer waits for it. Do not infer motives or claim no private work exists. Record this ownership update in context and tracker. |
| 2026-09-30 | Record the local real-model API/PostgreSQL smoke-test milestone and model identity. | Verified artifact from Ismail's terminal; proposed status record awaiting approval | Health 200; valid recommendation 200 with exposure 2/human review; blank input 422; SQL confirmed assessment 1 and zero blank assessments. Model is 6,046,796 bytes, SHA-256 db7a363e24b33e9c75b540ece62926ff24d998c82a90673b8cf0ba00e41cfd82. Separate fictional prioritization, shared handoff and cloud deployment remain unfinished. Proposed record: docs/local-model-handoff.md. |

## Unchanged Boundaries

No change is approved here to the fictional Takein scenario, two-part use case, O*NET/Atlas sources, `exposure_level` target, baseline model family, PostgreSQL database, human-review boundary, or DigitalOcean course deliverable. The current pipeline was trained on a Mac, **not** on DigitalOcean. The local exposure-model/API/PostgreSQL smoke test passed from supplied terminal evidence. Full two-part integration, shared handoff, cloud training, actual deployment resources, retraining cadence and final public endpoint remain to be documented or implemented; do not invent their completion.

## Change Procedure

1. Describe a proposed change, its reason, and affected artifacts; separate instructor requirements from team choices and user-reported evidence.
2. Obtain Ismail's explicit approval before changing established project decisions.
3. Update `docs/decision-log.md` and `docs/project-context.md` together; update `docs/project-tracker.md` when ownership or status changes.
4. Notify Manny and Aayushi when a change affects model handoff, API integration, deployment responsibilities, data, or database behavior.
5. Before any GitHub write, show the complete proposed content and obtain explicit confirmation for that write. Keep the readable Project-file copies in sync after approved repository changes.
