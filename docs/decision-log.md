# MIS 547 Team 2: Decision Log

## Current checkpoint

Verified October 6: PR #2 is ready for review and unmerged at 379bf354b429e99ca0b29d7a378b7b1b4fdc4ac6. Its approved description was updated. This documentation replacement remains a Proposal until its exact publication is approved and verified.

## Historical decisions and milestones

| Date | Decision or evidence | Status and boundary |
|---|---|---|
| 2026-09-09 | Fictional SMB prioritization; up to three first-90-day opportunities | Established decision |
| 2026-09-09 | Separate public exposure and fictional business rules | Established decision; fictional ratings do not train model |
| 2026-09-09 | Disclose fictional assumptions | Established decision; independent review of specific ratings not inferred |
| 2026-09-09 | O*NET 29.1 and Atlas USA aligned by task ID | Established decision; actual direct join, no separate metadata step shown |
| 2026-09-09 | exposure_level target | Established decision; not routing, layoffs or ROI |
| 2026-09-10 | TF-IDF plus multiclass logistic regression | Established decision; saved fitted Pipeline |
| 2026-09-10 | PostgreSQL serving database | Established decision; raw training files outside it |
| 2026-09-10 | Fictional 25-person Takein food-delivery scenario | Established decision |
| 2026-09-10 | Human-reviewed support/incident triage example | Established decision; not the entire product |
| 2026-09-18 | Align canonical records with submitted midterm | Established decision |
| 2026-09-29 | Adopt Ismail's Mac-trained contingency | Approved by Ismail; instructor advice reported, no private-work inference |
| 2026-09-29 | Ismail active model/integration; Aayushi foundation/support | Approved ownership; active integration does not depend on Manny's missing handoff |
| 2026-09-30 | Local real-model API/SQL tests and a506171 publication | Verified supplied evidence; health/valid 200, blank 422, linked SQL |
| 2026-10-01 | Demo-v1 weights/gates and single-host serving | Reviewed artifacts and approved publication; human review unchanged |
| 2026-10-01 | Public prioritization and independent cloud SQL | Verified supplied evidence; scores 80.00/62.50/58.75; risk 6 = 422 |
| 2026-10-01 | Final-project date correction | Course fact: October 11, 11:59 PM AZ; survey October 10; recheck live assignment |
| 2026-10-01 | Publish 12-file batch at 23cbe0b; Mac scoring suite OK | Verified artifact; no merge or live redeployment |
| 2026-10-01 | Inspect patched scripts and original Mac audits | Verified supplied artifacts/internal consistency, not new training |
| 2026-10-01 | Serving resource snapshot | Verified supplied output; not training duration/memory or price evidence |
| 2026-10-01 | Isolated cloud-training helper not started | Supplied user report; cloud training deferred, not waived |
| 2026-10-02 | Training/evidence and current READMEs published at 20631e8 | Verified repository artifact; corrects earlier pending-publication wording |
| 2026-10-05 | Process/network diagrams published | Verified artifacts; proposed network replacement below records later firewall evidence |
| 2026-10-05 | Trivy workflow published at 379bf35; scan reports supplied | Verified artifacts; non-blocking jobs, five HIGH image findings and HIGH DS-0002 remain open |
| 2026-10-05 | Attach provider firewall; health check successful | Ismail's supplied screenshot/report; public HTTP, single-IP SSH, other inbound blocked; no external blocking test |
| 2026-10-05 | Masked current-container password comparison | Supplied output: API and DB values differ from old README example; no stored-DB-password or historical-use audit |
| 2026-10-05 | Retain scan findings as recommended fixes, leave Git history unchanged | Approved by Ismail; no image remediation, rotation or rewrite performed |
| 2026-10-05 | Correct AI assistance disclosure | User-specified Claude Sonnet 5.5 and GPT-6.1 Sol through Perplexity for coding; Perplexity for research/documentation |
| 2026-10-06 | Update PR description and mark ready for review | Approved and verified; still unmerged, unchanged branch head |
| 2026-10-06 | Record Manny's undelivered assigned artifacts | Ismail reports no assigned model/data artifacts supplied and no implementation contribution available for review or integration; not a claim about private activity |

## Remaining work and proposals

Documentation checkpoint publication and merge require separate exact approval. Final report/Aayushi's paragraph and accepted instructor GitHub access remain open. Ismail reports the invitation pending and instructor DigitalOcean access separately.

No scenario, source, target, model family, serving database, ownership or human-review boundary change. Mac-trained, DigitalOcean-served; no new model, cloud training, automatic deployment or scheduled retraining. Proposed future maintenance is event/quality review followed by a separate candidate and approved promotion.

Public HTTP, no verified auth/rate limits, root container, inactive host ufw, root SSH by key, limited local logs and untested recovery remain documented limits. Provider firewall evidence does not make the app production-secure. Scan success is not a vulnerability-free result.

## Approval procedure

Show complete proposed content and resolve exact targets before each write. Update context and decision log together; update tracker for status/ownership. Notify affected teammates accurately. GitHub publication, PR edits/readiness, merge and runtime changes each need their own approval. Preserve existing configuration/data; omit real secrets, private keys, virtual environments, raw datasets and private personnel notes. Synchronize Project copies after publication.
