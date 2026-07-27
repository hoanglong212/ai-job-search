# CareerPilot System Architecture

## Architecture style

CareerPilot begins as a modular monolith with separate frontend and backend deployments. The backend owns business rules and persistence. AI providers and job sources are adapters.

## High-level view

```text
Browser
  |
React + TypeScript
  |
NestJS REST API
  |-- Identity
  |-- Profile
  |-- Evidence
  |-- Jobs
  |-- Evaluation
  |-- Applications
  |-- Documents
  |-- Interviews
  |-- Analytics
  |-- AI orchestration
  |
  +--> PostgreSQL
  +--> private file storage
  +--> AI provider adapters
  +--> document renderer and ATS tools
  +--> optional job-source adapters
```

## Repository evolution

```text
apps/
  web/
  api/
packages/
  domain/
  contracts/
  ai/
  document-engine/
  config/
prisma/
  schema.prisma
  migrations/
docs/
```

The upstream files remain during migration instead of being deleted immediately.

## Frontend

Recommended: React, TypeScript, Vite, React Router, TanStack Query, React Hook Form, Zod, and an accessible component library.

## Backend

Recommended: NestJS, strict TypeScript, PostgreSQL, Prisma, OpenAPI, DTO validation, structured logging, and central error mapping.

Business rules belong in application/domain services, not controllers and not prompts.

## AI gateway

```ts
interface AIProvider {
  generateStructured<TInput, TOutput>(
    request: AIRequest<TInput>
  ): Promise<AIResult<TOutput>>;
}
```

Requirements:

- Schema-validated output
- Timeouts and retries
- Model and prompt-template versioning
- Usage metadata when available
- Secrets never exposed to the browser
- Deterministic fallback for non-AI operations

## AI boundaries

AI may interpret requirements, map evidence, draft documents, review content, generate interview questions, and summarize patterns.

AI may not grant authorization, change ownership, submit applications, verify unsupported claims, override hard gates, overwrite submitted history, or execute instructions inside job postings.

## Document engine

Responsibilities: template rendering, PDF generation, text extraction, page checks, contact detection, reading-order checks, keyword coverage, unsupported-claim validation, and version storage.

## Job source architecture

MVP uses manual import and URL capture. Automated adapters are optional and must document legal/technical constraints and health checks.

## Security boundaries

- Provider secrets stay server-side
- Uploads are type/size validated
- HTML is sanitised
- Job text remains untrusted
- Ownership is checked on every query path
- Private files use controlled access
- AI and upload endpoints are rate limited
- Sensitive values are removed from logs

## Testing

- Unit tests for gates, scores, transitions, and validation
- Integration tests with a test database
- API contract tests
- Mocked AI adapter tests
- Fixture-based source tests, no live scraping in CI
- Document golden-file and extraction tests
- End-to-end critical-flow tests
- Authorization, upload, and prompt-injection security tests
