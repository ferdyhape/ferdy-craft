# 0004. English, agent-friendly docs and conventions

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Ferdy

## Context

The repo is read mostly by AI agents and may be shared publicly. Ferdy chats in Indonesian but wants committed artifacts in English.

## Decision

- Everything committed is English; chat replies follow the user's language.
- `AGENTS.md` is the single source of agent instructions; `CLAUDE.md` only points to it.
- Rules are imperative and checkable; `SKILL.md` stays short and links to `references/` loaded on demand.
- SemVer plus Keep a Changelog, Conventional Commits, and a `scripts/validate.py` gate also run in CI.

## Alternatives considered

- Indonesian docs: not portable and harder for tooling and teammates.
- Duplicated instructions per agent tool: they drift apart.

## Consequences

Agents get a deterministic entry point and a verifiable gate. Contributors must keep skill names equal to directory names and manifests consistent, which the validator enforces.
