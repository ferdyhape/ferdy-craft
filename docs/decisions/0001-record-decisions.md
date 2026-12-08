# 0001. Record decisions as ADRs

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Ferdy

## Context

The repo will grow over time and be edited by AI agents that start each session with no memory. Structural choices need a durable, discoverable reason.

## Decision

Record repo-level decisions as numbered ADRs in `docs/decisions/` using `templates/adr.md`. Design preferences are recorded separately in each skill's `references/decision-log.md`.

## Alternatives considered

- Commit messages only: hard to discover, not structured.
- One big NOTES file: becomes unreadable and invites rewriting history.

## Consequences

Agents can read the "why" before changing structure. Accepted ADRs are append-only, so history stays trustworthy.
