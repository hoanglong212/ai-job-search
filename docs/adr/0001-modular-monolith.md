# ADR 0001: Begin as a Modular Monolith

- Status: Accepted
- Date: 2026-07-27

## Context

CareerPilot has several capabilities but is initially built by one student and must reach a complete deployable state. Microservices would add networking, deployment, observability, and consistency costs too early.

## Decision

Use a modular monolith backend with explicit module boundaries and a separate frontend.

## Consequences

Faster delivery, easier transactions, simpler testing/deployment, but module boundaries require discipline.

## Revisit when

A module has measured independent scaling needs, ownership separates across teams, or reliability requirements justify service isolation.
