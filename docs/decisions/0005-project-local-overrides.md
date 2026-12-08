# 0005. Project-local override records

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Ferdy

## Context

The plugin encodes general principles. Real projects need to deviate sometimes (a required dark theme, a platform constraint, a client brand) and to add project-specific rules (tokens, vocabulary). Without a record, an agent cannot tell an intentional deviation from a mistake, and either "fixes" it or lets real defects pass as intentional.

## Decision

Each project records its own decisions in `.design-principles/` at its repo root: `profile.md` (facts), `tokens.md` (token inventory), `overrides.md` (deviations and extensions, entries `DP-NNN`). Precedence is: the user's explicit instruction, then active overrides inside their scope, then the plugin. The plugin never changes per project. Agents propose overrides only after an explicit user instruction and ask once before recording; they never write an `active` override on their own. The core rules carry stable ids (`CORE-1..12`) so overrides can reference them. The skill ships templates and `scripts/dp.py` (`init`, `check`).

## Alternatives considered

- Editing the plugin per project: forks the playbook and loses a single source of truth.
- Free-form notes in AGENTS.md or CLAUDE.md: unstructured, hard to audit, not discoverable by the skill.
- A JSON or YAML config: machine friendly but poor for reasons and review; Markdown with required fields is readable by people and checkable by script.

## Consequences

Audits can classify findings as intentional, unexplained, expired or stale. Projects pay a small cost to write entries. Overrides repeated across projects become candidates for the plugin's own rules. Entries are append-only, so history stays trustworthy.
