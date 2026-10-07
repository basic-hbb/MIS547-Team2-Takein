# MIS 547 Team 2 Project Tracker

## October 6 checkpoint

Verified artifact: documentation checkpoint 6bc256aaaf15fb769893687b2357bf475b500158 is published. PR #2 is merged and closed at 432b70eaa0a67535cb83119a7f66bed4e92abcf2. Eight branch commits were preserved; the PR changed 32 files overall. The implementation is on main. No live redeployment, retraining or Git-history rewrite occurred.

October 7 contribution update: Aayushi supplied two writeups. Edited option 2 is in docs/aayushi-api-contribution-2026-10-07.md; Ismail reports her agreement to the changes. Her contribution is ready to incorporate, not missing. This does not complete the final report or change ownership.

Established decision: fictional 25-person Takein; public exposure plus separate fictional prioritization; O*NET 29.1/Atlas USA task-ID join; exposure_level; TF-IDF/logistic regression; PostgreSQL; human review. No real Takein data or autonomous action.

| Owner | Work | Current evidence/status | Remaining action |
|---|---|---|---|
| Ismail | Active model/provenance | Serving artifact and original Mac scripts/evidence published; 18,776 rows, accuracy 0.5950, macro F1 0.5559 | No replacement or rerun proposed |
| Aayushi foundation; Ismail integration | API/PostgreSQL | Foundation PR #1; integrated local/cloud smoke tests supplied | Preserve attribution and working deployment |
| Ismail with Aayushi support | Demo-v1 prioritization | Published; cloud response/SQL match, risk 6 = 422; offline tests passed | No new scoring changes |
| Ismail with Aayushi support | Cloud serving | Team2-Project; public API and internal PostgreSQL; current health evidence October 5 | Final near-submission availability check; persistence/recovery not exhaustively tested |
| Ismail | Security/scans | Trivy workflow published and completed; firewall screenshot supplied; masked example-password check different | Findings documented, not fixed; no history rewrite |
| Ismail | Logs/resources/cost | Container logs, reported Droplet $24/month and resource snapshot | Keep limitations; no central alerts or measured cloud training |
| Ismail | Documentation/PR | Seven-file checkpoint published at 6bc256a; PR #2 merged into main at 432b70e; pre-merge checks completed successfully | Use main and merged status in the final report; further changes need separate approval |
| Ismail | Instructor access | Pending GitHub invitation reported; accepted collaborator absent at latest check; DO access separately reported | Verify accepted GitHub access |
| Aayushi | Report contribution | Supplied two drafts October 7; option 2 edited, agreement reported by Ismail; contribution ready | No further paragraph required for current assembly |
| Ismail with contributions | Final report | Short draft exists; password and AI wording agreed; Aayushi's edited paragraph available | Incorporate the paragraph; finalize wording/layout/references; submit |
| Ismail | Cloud training/retraining | Mac-trained; isolated helper never started, no waiver verified | Disclose actual location; no new run or calendar cadence proposed |
| Manny | Assigned model/data artifacts | None supplied as of October 6, according to Ismail; no implementation contribution available for review or integration | Active integration proceeded with Ismail's artifact; no dependency on Manny's handoff |

## Evidence and boundaries

Local September 30: health/valid POST 200, exposure 2, blank 422, linked SQL and zero blank rows. Public October 1: batch c6fb6376-4e4c-48af-b27d-d1d74b9a7d3b, scores 80.00/62.50/58.75, first two shortlist, complaint deferred; SQL matches. No invalid-request before/after cloud count, load/recovery/penetration test or new training reproduction claimed.

Five HIGH image findings and one HIGH Dockerfile root-user finding remain open; CI uses exit code 0. The password check reads current container configuration, not historical usage or PostgreSQL's stored password. History unchanged. Firewall permits HTTP to all and SSH from one admin IP; host ufw inactive at supplied check. No TLS/auth/rate limit/central log store or verified recovery.

Course fact: uploaded schedule final project October 11, 2026, 11:59 PM AZ; survey October 10. Recheck live course changes. Report completion and peer evaluation remain separate from PR merge.

## Safety and approvals

Live app /opt/Team2-Project; Compose project team2-project. Local development container mis547-team2-postgres and port 127.0.0.1:5433 are separate resources. Never blindly recreate containers/volumes, replace private api/.env or server .env, or promote another model.

Use context/log as authoritative decisions. Label Established decision, Verified artifact, Proposal and Unknown. Show full contents and obtain approval before publication; separate approval for merge/runtime changes. Keep canonical records and Project copies aligned. Do not commit real credentials, keys, .venv, unnecessary raw data or private personnel notes.
