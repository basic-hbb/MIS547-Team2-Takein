# MIS 547 Team 2 Project Tracker

**Proposed revision: September 29, 2026.** Track concrete artifacts and tests, not assumed progress. This tracker records Ismail's approved switch to his existing local contingency for the active integration path. Use only public model-training data and fictional Takein assessments. It does not claim the current repository or Project-file copy has been updated.

## Where we are

**Scenario and use case:** Fictional Takein, a 25-person local food-delivery application. The proof of concept uses a general public-data task-exposure model and a separate fictional-business ranking step to identify one to three first-90-day AI-assistance opportunities. Human review is required. Support-request and technical-incident triage is a leading example, not the entire product.

**Established technical decisions:** O*NET 29.1 task text plus U.S. Global Automation Atlas labels joined on aligned task IDs; Atlas `exposure_level` target; TF-IDF and multiclass logistic regression baseline; PostgreSQL serving database; minimum DigitalOcean inference endpoint. A separately downloaded Atlas task-metadata file was not shown in Ismail's local fallback run; inspect code and explain the direct join correctly.

**Deadline recorded in prior tracker:** October 10, 2026, 11:59 p.m. Arizona time. Verify against the course schedule for any change.

## Active work

| Owner | Next artifact or test | Status as of September 29 | Evidence or precise gap |
|---|---|---|---|
| Ismail, contingency model handoff | Package local `takein_download_and_prepare.py`, `takein_model_contingency_runner.py`, `takein_model_adapter.py`, `artifacts/model_pipeline.joblib`, dependency versions, source/audit records, and a repeatable new-task inference example; supply safe run instructions and a shared PR/path | Approved primary model integration path; local run evidenced; shared handoff and portability not verified | September 23 terminal record in MIS547 Project File `takein-local-backup-model-record.md`: 18,776 joined rows, 0.5950 accuracy, 0.5559 macro F1, saved model and adapter prediction. The run was on Ismail's Mac, not DigitalOcean. Do not upload `.venv`, secrets, or unnecessarily large raw files. |
| Aayushi, FastAPI and PostgreSQL | Load Ismail's fitted pipeline and adapter as appropriate, replace `stub_pending_model`, keep fictional priority logic separate, test valid/invalid API requests and linked database records | Foundation merged; model integration not yet verified | PR #1 merged September 25: https://github.com/basic-hbb/MIS547-Team2-Takein/pull/1 . Reported earlier local request and matching PostgreSQL record used a temporary stub. Use current code/schema, not an assumed guide example. |
| Ismail, integration and final evidence | Agree with Aayushi on task-text input, exposure-label output, model path, dependencies and failure behavior; help with integration code/test as needed; coordinate cloud/network diagram, security/log/cost evidence | In progress; now use contingency as the active model path | Actual integrated test, cloud training and deployed URL are not yet documented. Instructor advice to use the contingency was reported by Ismail September 29. |
| Manny, earlier assigned model work | If a reviewable notebook, counts, metrics and saved pipeline exist, share exact PR/path and status; do not block the active integration path | No reviewable handoff reported to Ismail as of September 29; private work unknown | Manny relayed an instructor reply about VM/training design but no artifact link. No motive or unobserved work is inferred. |
| Ismail and Aayushi, local integration | Run one new task text through the fitted pipeline, separate fictional prioritization, FastAPI response and PostgreSQL storage; test one invalid input | Not verified end-to-end | Record sanitized curl input/output, model artifact/version, error behavior and linked fictional database record. One responsible integrator test is enough; no group-wide review of each intermediate step. |
| Ismail and Aayushi, cloud proof of concept | Decide and document training location/cadence; run on DigitalOcean if used, then deploy smallest viable API/PostgreSQL service and test from outside hosting environment | Not yet verified | Do not call the Mac run cloud training. Record actual resources, network/security controls, secrets, logs, live URL, valid/invalid curl outputs, stored record and costs. |
| Ismail, final report with team contributions | Preserve process-flow diagram; add cloud-resource/network diagram; document model limitations, TF-IDF at inference, OOV behavior, training location, security, observability, spend comparison, README/access, endpoint and citations | Pending integration/deployment evidence | Distinguish proposed resources from deployed ones and public training data from fictional Takein inputs. |

## Why the critical path changed

**Established decision, September 29:** Ismail reports instructor advice to proceed with his contingency and approves it. The model backup already had a reported successful local run on September 23; no reviewable Manny handoff had been supplied as of Ismail's September 29 update. Adopting the available artifact protects the remaining integration and deployment time. This is not a personal assessment of Manny and does not silently credit or erase anyone's work. Changes to active model-handoff ownership are recorded in the decision log and project context.

## Lean status rules

- **Awaiting artifact:** Work may exist privately but no runnable path/PR is available.
- **Local evidence:** Owner supplied a command and output, but portability and shared use are not verified.
- **Ready for integration:** Code/artifact path, requirements, one input/output example and run instructions are available.
- **Integrated:** A real saved model, separate fictional prioritization, API and PostgreSQL completed one recorded local request.
- **Cloud verified:** A live endpoint was called from outside hosting and returned documented output with appropriate stored-record/log evidence.
- **Blocked:** Record exact error, owner and smallest next action.

## Minimal update format

```text
Date and owner:
PR/file path or local-only location:
Command and actual result:
What remains unverified:
Blocker and next action:
```

## Decision and privacy rules

Use `docs/project-context.md` and `docs/decision-log.md` for approved decision/ownership changes. Do not claim a local run is a live cloud endpoint or invent instructor requirements. Never put credentials, real Takein data, or private personnel assessments in shared files. Before any GitHub create/update/push, Ismail must review the complete proposed content and explicitly confirm that specific write.
