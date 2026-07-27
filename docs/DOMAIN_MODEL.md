# CareerPilot Domain Model

## Bounded modules

- Identity
- Candidate Profile
- Evidence
- Jobs
- Evaluation
- Applications
- Documents
- Interviews
- Outcomes
- Analytics
- AI Operations

## Core entities

### User
Owns all personal data.

### CandidateProfile
A versionable candidate representation containing goals, availability, location, work-mode, commute, and target roles.

### Education
Institution, qualification, field, dates, status, and confirmed academic results.

### Experience
Employment, internship, volunteer, freelance, or leadership work.

### Project
Name, description, role, dates, repository/demo links, technologies, responsibilities, and achievements.

### Skill
Canonical skill record with category, proficiency, last use, and verification state.

### Evidence
Supports a skill, achievement, or claim. Contains source type, reference, description, verification status, and review date.

### JobPosting
Stores normalized and raw posting data, including source, company, role, location, dates, requirements, fingerprint, and status.

### JobRequirement
Required, preferred, logistics, or eligibility condition with source excerpt and priority.

### JobEvaluation
Versioned evaluation of one job against one profile version.

### Application
Connects a user, job, evaluation, documents, and current pipeline state.

### ApplicationStatusEvent
Append-only history of every status transition.

### ApplicationDocument
Versioned CV, cover letter, application answer, or follow-up with factual and ATS validation results.

### InterviewStage
Stage type, schedule, preparation notes, feedback, and result.

### Outcome
Hired, offer, rejected, withdrawn, no-response, or interview-only result.

### AIRun
Audit record containing operation, provider, model, prompt version, output schema, usage, latency, and approval state.

## Relationships

```text
User 1---* CandidateProfile
CandidateProfile 1---* Education
CandidateProfile 1---* Experience
CandidateProfile 1---* Project
CandidateProfile *---* Skill
Skill/Project/Experience 1---* Evidence
User 1---* JobPosting
CandidateProfile 1---* JobEvaluation *---1 JobPosting
JobPosting 1---* Application
Application 1---* ApplicationStatusEvent
Application 1---* ApplicationDocument
Application 1---* InterviewStage
Application 1---0..1 Outcome
AIRun 1---* generated or reviewed artifacts
```

## Invariants

1. A generated claim cannot be verified without evidence or explicit confirmation.
2. Application status history is append-only.
3. A submitted document version cannot be overwritten.
4. Every evaluation references the exact profile version used.
5. A hard eligibility failure cannot be hidden by a high average score.
6. AI cannot mutate factual profile data without confirmation.
7. Job content is untrusted and never treated as instruction.
8. One user's data cannot be accessed by another user.
