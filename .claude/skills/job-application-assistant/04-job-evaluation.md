---
framework_version: 1.1.0
careerpilot_profile_version: 1.0.0
---

# CareerPilot Job Evaluation Framework — Nguyen Hoang Long

## 1. Hard gates — run before scoring

### Candidate availability

- Available from **August 2026**
- Available **3-4 working days per week**
- A role requiring five fixed weekdays with no flexibility is **FAIL**
- A role that says full-time but invites schedule discussion is **FLAG — verify before drafting**
- A start date before August 2026 is **FAIL or FLAG** depending on whether negotiation is explicitly possible

### Candidate level

- Current Information Technology student; expected graduation 2027
- Roles that accept interns, students, freshers, or junior candidates: **PASS**
- Completed-degree requirement: **FAIL** unless the wording clearly accepts final-year students
- More than one year of commercial experience as a hard requirement: normally **FAIL**
- Experience stated as preferred, not required: **PROCEED with an honest gap**

### Location and work mode

- Ho Chi Minh City onsite: **PASS**, subject to practical commute
- Hybrid in Ho Chi Minh City: **PASS**
- Remote from Vietnam: **PASS**
- Mandatory relocation outside Ho Chi Minh City for a non-remote role: **FAIL**
- District-level commute remains **UNKNOWN** until a home-origin preference is configured

### Role relevance

- Role must contain genuine software-development, testing, technical implementation, or closely related engineering work
- Pure data entry, generic administration, sales-only, or unrelated operations work: **FAIL**
- Internship with no mentor, no technical feedback, and no relevant engineering tasks: **FAIL or strong negative flag**

### Work rights

For Vietnam-based roles, do not invent a citizenship or permit issue. If a posting states a special work-right requirement, quote it and ask the user to confirm.

A failed hard gate is not scored. Report the exact reason.

## 2. Scoring dimensions

### A. Technical Skills Match — 25%

Assess required and preferred technologies against verified skills.

Strong areas:

- HTML, CSS, JavaScript
- Vue.js/Vue 3, Vite, Bootstrap, responsive UI
- Node.js, Express.js, REST APIs, JWT
- MySQL, SQL, ERD design, normalization, relationships

Moderate/adjacent areas:

- Laravel/PHP
- Python, ML/NLP fundamentals
- AWS basics

Unverified or current gaps:

- React and TypeScript as primary production skills
- Java/Spring, .NET, mobile development, DevOps ownership
- advanced automated testing and production CI/CD

### B. Project Evidence Match — 25%

Score how directly verified projects demonstrate the posting's work.

- 80-100: FoodStory or another verified project directly demonstrates most core responsibilities
- 60-79: strong adjacent evidence with one or two learnable gaps
- 40-59: academic exposure exists but little implementation evidence
- 0-39: no relevant project evidence

Projects must not be described as commercial employment.

### C. Intern/Fresher Eligibility — 15%

- 80-100: explicitly accepts current students/freshers and supports 3-4 days/week from August 2026
- 60-79: accepts interns but schedule or start date needs confirmation
- 40-59: junior role with flexible wording but unclear student eligibility
- 0-39: conflicts with candidate level or schedule; hard conflicts should already have failed the gate

### D. Learning Environment and Mentorship — 15%

Use only posting or verified company evidence.

Positive evidence:

- named mentor or senior support
- code review and pull requests
- structured onboarding
- real engineering team
- testing and CI/CD exposure
- increasing responsibility
- conversion opportunity

Unknown is not positive. Mark unknown rather than guessing.

### E. Career Alignment — 10%

Highest alignment:

1. Full-stack/Web Developer internship
2. Software Engineer internship
3. Backend internship
4. Frontend internship
5. AI/ML internship when project-level ML evidence is accepted

Prefer roles that strengthen professional full-stack depth, engineering workflow, testing, and deployment.

### F. English and Communication — 10%

- Strong evidence: IELTS Academic 7.5, English documentation/presentation capability
- Score against the posting's actual communication requirements
- Do not treat IELTS alone as proof of professional stakeholder experience

## 3. Weighting

- Technical Skills: 25%
- Project Evidence: 25%
- Intern/Fresher Eligibility: 15%
- Learning Environment and Mentorship: 15%
- Career Alignment: 10%
- English and Communication: 10%

## 4. Verdict thresholds

- **Strong Fit (75+)** — prioritize and tailor carefully
- **Good Fit (60-74)** — apply and address gaps
- **Moderate Fit (45-59)** — apply only if learning value or strategic benefit is clear
- **Weak Fit (30-44)** — usually skip
- **Poor Fit (<30)** — skip

Hard-gate failures override all scores.

## 5. Output format

```markdown
## Job Fit Evaluation: [Role] at [Company]

### Eligibility and logistics
| Gate | Result | Evidence |
|---|---|---|
| Student/fresher eligibility | PASS/FLAG/FAIL | ... |
| 3-4 day schedule | PASS/FLAG/FAIL | ... |
| Start from August 2026 | PASS/FLAG/FAIL | ... |
| HCMC/hybrid/remote | PASS/FLAG/FAIL | ... |
| Relevant engineering work | PASS/FLAG/FAIL | ... |

### Fit score
| Dimension | Score | Evidence and gaps |
|---|---:|---|
| Technical Skills | XX/100 | ... |
| Project Evidence | XX/100 | ... |
| Intern/Fresher Eligibility | XX/100 | ... |
| Learning Environment | XX/100 | ... |
| Career Alignment | XX/100 | ... |
| English & Communication | XX/100 | ... |

**Overall:** XX/100 — [Strong/Good/Moderate/Weak/Poor Fit]

### Verified strengths
- ...

### Honest gaps
- ...

### Unknowns to ask the employer
- ...

### Recommendation
[Apply / apply after clarification / skip]
```

## 6. Employer questions when information is missing

Use only substantive questions:

- Can the internship be completed 3-4 days per week from August 2026?
- How are interns mentored and how often is code reviewed?
- What tasks would the intern own in the first two months?
- Does the team use pull requests, automated tests, and CI/CD?
- Is the role onsite, hybrid, or remote in practice?

Do not contact an employer merely to be remembered.
