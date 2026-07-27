# Search Queries — Nguyen Hoang Long

## Candidate constraints

- Primary role: Full-stack Developer Intern / Web Developer Intern
- Secondary roles: Software Engineer Intern, Backend Intern, Frontend Intern
- Conditional role: AI/ML Intern where project-level evidence is accepted
- Location: Ho Chi Minh City, Vietnam
- Work modes: onsite HCMC, hybrid, remote from Vietnam
- Availability: 3-4 days per week from August 2026
- Recency: normally last 14 days

## Installed portal tools

Keep `linkedin-search` and `freehire-search` enabled for low-volume personal use. Disable the Danish portal examples in this fork. Manual import remains the primary reliable fallback.

## Primary public search sites

- ITviec
- LinkedIn Jobs
- TopCV
- CareerViet
- Glints Vietnam
- Official company career pages

These are search targets, not blanket permission to scrape. Use WebSearch/manual import unless a reviewed adapter explicitly allows access.

## Priority 1 — Full-stack internship

```text
site:itviec.com "Full Stack" intern "Ho Chi Minh"
site:itviec.com "Web Developer" intern "Ho Chi Minh"
site:linkedin.com/jobs "Full Stack Developer Intern" "Ho Chi Minh City"
site:linkedin.com/jobs "Web Developer Intern" "Ho Chi Minh City"
site:topcv.vn "thực tập sinh fullstack" "Hồ Chí Minh"
site:careerviet.vn "Full Stack Intern" "Ho Chi Minh"
site:glints.com/vn "Full Stack" intern "Ho Chi Minh"
```

LinkedIn CLI examples:

```bash
bun run .agents/skills/linkedin-search/cli/src/cli.ts search -q "full stack developer intern" -l "Ho Chi Minh City, Vietnam" --jobage 14 --limit 20 --format json
bun run .agents/skills/linkedin-search/cli/src/cli.ts search -q "web developer intern" -l "Ho Chi Minh City, Vietnam" --jobage 14 --limit 20 --format json
```

## Priority 2 — Software engineering internship

```text
site:itviec.com "Software Engineer Intern" "Ho Chi Minh"
site:linkedin.com/jobs "Software Engineer Intern" "Ho Chi Minh City"
site:topcv.vn "thực tập sinh lập trình" "Hồ Chí Minh"
site:careerviet.vn "Software Intern" "Ho Chi Minh"
```

## Priority 3 — Backend and Frontend

```text
site:itviec.com "Backend Intern" Node.js "Ho Chi Minh"
site:itviec.com "Frontend Intern" Vue "Ho Chi Minh"
site:linkedin.com/jobs "Backend Developer Intern" Node.js "Ho Chi Minh City"
site:linkedin.com/jobs "Frontend Developer Intern" Vue "Ho Chi Minh City"
site:topcv.vn "thực tập sinh NodeJS" "Hồ Chí Minh"
site:topcv.vn "thực tập sinh VueJS" "Hồ Chí Minh"
```

## Priority 4 — Conditional AI/ML internship

```text
site:linkedin.com/jobs "AI Engineer Intern" Python "Ho Chi Minh City"
site:itviec.com "AI Intern" Python "Ho Chi Minh"
site:topcv.vn "thực tập sinh AI" Python "Hồ Chí Minh"
```

Only prioritize postings that accept student projects as evidence and do not require advanced research or production ML experience.

## Part-time and flexible variants

For each promising category, also search:

```text
"part-time" intern developer "Ho Chi Minh"
"3 days" internship developer Vietnam
"4 days" internship software Vietnam
hybrid intern developer "Ho Chi Minh"
remote intern developer Vietnam
"bán thời gian" "thực tập sinh lập trình" "Hồ Chí Minh"
```

## Company-career search

```text
site:boards.greenhouse.io intern software Vietnam
site:jobs.lever.co intern developer Vietnam
site:careers.* "software intern" Vietnam
```

Use official company pages when a portal result is unclear or expired.

## Filtering rules

Reject or heavily flag:

- five fixed weekdays with no flexibility
- start before August 2026 with no negotiation
- completed degree required
- more than one year commercial experience required
- relocation outside HCMC for non-remote work
- non-development or data-entry internship

Prefer:

- clear mentor/code-review arrangements
- real frontend/backend/API/database work
- current-student eligibility
- hybrid or remote flexibility
- testing, Git, pull requests, and CI/CD exposure

## Result presentation

Every result must show:

- posting date or `date unknown`
- role, company, and location
- onsite/hybrid/remote
- schedule compatibility: pass/flag/fail
- student eligibility: pass/flag/fail
- quick fit
- source URL
- unknowns to clarify
