# 0003. Encode principles, not fixed styles

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Ferdy

## Context

The goal is output that matches Ferdy's judgment and never looks like generic AI output. Freezing a palette or visual style would make every project look the same and age badly.

## Decision

Skills record principles, rules, decision procedures and the reasoning behind them. Concrete values (colors, sizes, radii) appear only as labeled examples from a source project.

## Alternatives considered

- A fixed design system as a skill: fast to apply, but couples every project to one look.
- Rules without rationale: agents cannot judge edge cases or know when to ask.

## Consequences

Each skill keeps a decision log with the "why". Agents must establish tokens per project before designing. Review relies on checklists rather than pixel values.
