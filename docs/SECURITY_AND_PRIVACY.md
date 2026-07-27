# Security and Privacy Baseline

## Threat model

CareerPilot combines sensitive candidate data, untrusted job content, and AI services. Main risks are broken authorization, document leakage, prompt injection, fabricated claims, malicious uploads, secret leakage, and excessive scraping.

## Mandatory controls

### Ownership
Every private record belongs to a user. Backend services enforce ownership.

### Personal files
Private by default, never committed, stored with controlled access, and export/delete capable.

### Upload validation
Allowlisted types, size limits, filename normalization, content sniffing, and malware scanning when available.

### Untrusted postings
HTML sanitised, embedded instructions ignored, internal links not auto-fetched, and job data separated from system instructions.

### AI operations
Structured outputs, timeouts, retries, rate limits, prompt/model versioning, minimal sensitive data, and human approval before final documents.

### Claims
Generated claims require evidence, user confirmation, or an unresolved-suggestion label.

### Logging
Never log passwords, access tokens, full CV contents, uploaded documents, or provider secrets.

### Secrets
Use environment variables or managed secrets. Ignore `.env`. Never expose secrets in frontend bundles.

## Privacy principles

Collect only useful data, explain usage, support deletion/export, avoid shared-model training without consent, allow local models where feasible, and use synthetic demo data.

## External sources

Each adapter documents its constraints. CI uses fixtures. LinkedIn stays low-volume and personal-use only. Automatic submission is excluded.

## Minimum security tests

- Cross-user access is denied
- ID enumeration fails
- Invalid and oversized uploads are rejected
- Script payloads are sanitised
- Prompt-injection fixtures cannot alter workflow
- Invalid AI schemas are rejected
- Submitted document versions cannot be overwritten
- Secrets are absent from builds and logs
