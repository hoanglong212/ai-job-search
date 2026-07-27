# Migration Plan

## Phase 0 — Foundation

Create the audit, PRD, domain model, architecture, security baseline, Vietnam adaptation, roadmap, and ADRs.

## Phase 1 — Validate the personal local workflow

Configure Long's target roles and HCMC constraints, disable irrelevant portals, import real profile data locally, and test one real import/rank/apply/outcome journey.

## Phase 2 — Domain and persistence extraction

Scaffold API/database, add identity and ownership, implement profile/evidence/jobs/applications, and retain import/export compatibility.

## Phase 3 — Evaluation engine

Implement hard gates, weighted scoring, structured AI interpretation, profile/job version references, strengths, gaps, and evidence links.

## Phase 4 — Web MVP

Authentication, onboarding, profile editor, manual job import, evaluation screen, Kanban, timeline, and basic analytics.

## Phase 5 — Application studio

Document templates, drafter-reviewer pipeline, evidence links, PDF generation, ATS extraction, version comparison, and approval.

## Phase 6 — Interviews and outcomes

Interview stages, STAR mapping, follow-up drafts, outcomes, and feedback-driven analytics.

## Phase 7 — Job-source adapters

Investigate Vietnamese sources one by one. Add only permitted and stable adapters. Use fixtures in CI and retain manual import.

## Phase 8 — Deployment and portfolio

Production-like deployment, CI/CD, synthetic demo account, architecture docs, security/test reports, and demo video.

## Upstream update policy

Keep `upstream`, prefer tagged releases, review before merging, and never overwrite CareerPilot domain code with raw upstream changes.

## Data policy

Personal files remain private, imports are previewed, source files are not deleted without confirmation, submitted documents are immutable, and export remains available.
