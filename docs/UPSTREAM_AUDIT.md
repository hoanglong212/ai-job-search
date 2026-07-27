# Upstream Audit: `MadsLorentzen/ai-job-search`

## Purpose

This document records what CareerPilot inherits from the upstream project, what must be adapted for Nguyen Hoang Long's portfolio and internship goals, and what should not become part of the long-term product architecture.

## What the upstream project is

The upstream repository is a local-first, AI-assisted job application workspace. Its reference runtime is Claude Code. It uses Markdown-based agent workflows, TypeScript/Bun portal tools, compile-to-PDF templates, CSV/JSON state, and local application archives.

It is not currently a conventional multi-user SaaS product, a REST backend, or a database-driven web application.

## Strengths to preserve

### Closed-loop job-search workflow

The lifecycle is the strongest product idea:

`setup -> scrape -> rank -> apply -> interview -> outcome -> recalibrate`

CareerPilot will preserve this flow while exposing it through deterministic services and a real web interface.

### Candidate profile as factual source of truth

Generated claims must be supported by the candidate profile or attached evidence. CareerPilot will strengthen this with structured evidence records, audit history, confidence levels, and explicit human approval.

### Drafter-reviewer separation

The upstream workflow separates document drafting from independent review. CareerPilot will retain this pattern through provider-independent AI orchestration and schema-validated outputs.

### Honest job-fit scoring

The upstream system reports gaps instead of inventing experience. CareerPilot will preserve that rule and add intern/fresher eligibility, project evidence, mentorship quality, learning environment, availability, and commute constraints.

### PDF and ATS verification

The upstream workflow compiles documents, checks layout, extracts the PDF text layer, verifies contact details and reading order, and measures supported keyword coverage. CareerPilot will keep this as a dedicated document-quality module.

### Outcome feedback loop

The upstream repository archives submitted materials and application results. CareerPilot will convert this into versioned application records and analytics.

### Privacy and prompt-injection awareness

Job postings are untrusted input. Personal documents must never be committed publicly. CareerPilot will preserve these controls and add sanitisation, audit logs, domain policies, structured tool permissions, and approval gates.

## Constraints that must not be copied blindly

### Agent instructions are not business logic

Markdown workflows are useful specifications, but they must not remain the only implementation of authorization, deduplication, scoring arithmetic, application state transitions, file versioning, or persistence.

### File-based persistence is single-user oriented

CSV, Markdown, JSON, and local folders are suitable for a personal workspace. The web product will require PostgreSQL, migrations, access controls, transactions, and export/import compatibility.

### Portal adapters are fragile and market-specific

Each Vietnamese source must be reviewed separately for terms, robots rules, rate limits, data structure, and available APIs. Manual job-description import remains a first-class feature.

### LinkedIn access must remain low-volume and personal-use only

CareerPilot will not offer commercial-scale LinkedIn scraping, automated bulk collection, or automatic application submission.

### The upstream dashboard is not the final UI

CareerPilot requires a responsive onboarding flow, profile evidence editor, job tracker, application studio, document versions, interview workspace, and analytics.

## Initial target user

The first real user is Nguyen Hoang Long, a Swinburne Vietnam software-development student targeting:

1. Full-stack internship/fresher roles
2. Backend and Frontend internship/fresher roles
3. AI Engineer roles as a secondary direction
4. Ho Chi Minh City, hybrid, remote, or realistically commutable opportunities

## Product direction

CareerPilot will preserve the upstream project's workflow intelligence while replacing file-only orchestration with a modular product architecture.

Planned modules:

1. Candidate Profile and Evidence
2. Job Discovery and Import
3. Job Ranking and Eligibility Gates
4. Application Studio
5. Document Generation and ATS Validation
6. Application Pipeline and Kanban
7. Interview Preparation
8. Outcomes, Follow-ups, and Analytics
9. Skill Gap and Learning Plan
10. AI Provider Gateway

## Architecture decision

CareerPilot starts as a modular monolith.

- Frontend: React + TypeScript
- Backend: NestJS + TypeScript
- Database: PostgreSQL
- ORM: Prisma
- AI: provider abstraction for local and hosted models
- Documents: provider-neutral compile-to-PDF pipeline with text extraction
- Deployment: free or low-cost services during development

Redis, queues, and microservices are deferred until a measured workload requires them.

## Incremental migration

1. Validate the upstream local workflow with Long's real profile.
2. Extract domain concepts and schemas.
3. Implement deterministic application services.
4. Move persistence into PostgreSQL while retaining import/export.
5. Build the web interface around those services.
6. Retain selected upstream workflows as specifications and optional local tools.

## First-milestone non-goals

- Automatic job application submission
- Commercial-scale scraping
- Voice/video interviews
- Salary prediction without reliable data
- Enterprise administration
- Microservices
- Paid infrastructure as a requirement

## Licensing

The upstream project uses the MIT License. CareerPilot must retain the required copyright and license notice for substantial reused code and clearly acknowledge the upstream project.

## Conclusion

CareerPilot is not a cosmetic rename. It is a Vietnam-adapted, evidence-based career platform that retains the upstream workflow's strongest ideas while rebuilding persistence, product logic, interface, validation, and deployment as a portfolio-quality full-stack system.
