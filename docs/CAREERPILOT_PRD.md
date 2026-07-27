# CareerPilot AI — Product Requirements Document

## 1. Product summary

CareerPilot AI is a career-management and job-application platform for students, interns, fresh graduates, and early-career software candidates. It helps users build an evidence-backed professional profile, discover or import jobs, evaluate fit honestly, tailor application documents, prepare for interviews, track outcomes, and learn from real application results.

## 2. Problem

Entry-level candidates often face five connected problems:

1. Their experience is spread across CVs, GitHub repositories, university projects, internship work, and informal notes.
2. Job descriptions are difficult to compare consistently.
3. Generic AI tools create unsupported claims or repetitive application documents.
4. Application tracking is fragmented across spreadsheets, email, browser tabs, and memory.
5. Candidates rarely convert outcomes into a practical learning plan.

## 3. Initial target user

Nguyen Hoang Long:

- Software-development student at Swinburne Vietnam
- Primary target: Full-stack internships and fresher roles
- Secondary targets: Backend, Frontend, and AI Engineer roles
- Geography: Ho Chi Minh City, hybrid, remote, or realistically commutable roles
- Evidence sources: university projects, FoodStory, SmartFleet, IOC internship work, GitHub, CV, and future applications

## 4. Product principles

- Evidence before claims
- Honest gaps before keyword stuffing
- Human approval before outbound documents
- Local/manual fallback before fragile scraping
- Useful without a paid AI subscription
- Modular monolith before microservices
- Every AI output must be traceable to inputs and model configuration
- The system assists; it does not automatically submit applications

## 5. MVP scope

### Authentication and account

- Register, sign in, sign out
- Password reset or managed authentication provider
- User-owned data isolation
- Account export and deletion

### Candidate profile

- Identity and contact information
- Education
- Work and internship experience
- Projects
- Skills
- Certifications
- Languages
- Career preferences
- Availability and commute constraints
- Target role families

### Evidence records

Each skill or claim may be supported by a project, experience, document, GitHub repository, certificate, or a user-confirmed note.

### Job import

MVP supports pasted job descriptions, URL capture, manual metadata, raw posting storage, and duplicate detection.

### Eligibility gate

CareerPilot checks intern/fresher eligibility, student-status requirements, years of experience, schedule, duration, location, work mode, language, and work-right constraints where relevant.

### Job-fit evaluation

| Dimension | Weight |
|---|---:|
| Technical skills | 25% |
| Project evidence | 25% |
| Intern/fresher eligibility | 15% |
| Learning environment and mentorship | 15% |
| Career alignment | 10% |
| English and communication | 10% |

### Application tracker

Statuses: Saved, Evaluating, Preparing, Applied, HR contact, Assessment, Interview, Offer, Hired, Rejected, Withdrawn, No response.

### Application studio

- Select a job and candidate-profile version
- Generate a tailored CV draft
- Generate a cover-letter draft
- Show factual sources for important claims
- Run an independent reviewer pass
- Present suggested changes as structured edits
- Require user approval
- Save every document version

### ATS and document quality

- PDF generation
- Text extraction
- Contact-detail verification
- Reading-order verification
- Page-count policy
- Keyword coverage
- Unsupported-claim detection
- Final PDF export

### Interview preparation

- Generate likely HR and technical questions
- Map questions to verified experience and STAR evidence
- Identify missing examples
- Save notes by interview stage
- Never invent experience

### Outcomes and analytics

- Record interviews, offers, rejections, silence, and feedback
- Funnel analytics
- Response rate by role family and channel
- Common skill gaps
- Document version performance
- Time between stages

## 6. Later scope

- Legally suitable Vietnamese job-source adapters
- Gmail status-signal import with approval
- Calendar interview reminders
- GitHub evidence import
- Portfolio analysis
- Learning plans
- Bilingual interface
- Voice mock interviews

## 7. Explicit exclusions

- Automatic application submission
- Fabricated CV claims
- Bulk LinkedIn scraping
- Employer-facing candidate ranking
- Training shared models on private documents without explicit consent

## 8. MVP success criteria

The MVP succeeds when Long can build an evidence-backed profile, import a real job, receive a transparent fit evaluation, generate factual documents, pass ATS checks, track an outcome, and view analytics.

## 9. Portfolio evidence

The project should demonstrate domain modelling, auth, PostgreSQL, API design, file handling, AI orchestration, validation, security, testing, CI/CD, responsive frontend, deployment, and technical documentation.
