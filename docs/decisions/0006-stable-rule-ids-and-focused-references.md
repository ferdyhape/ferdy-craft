# 0006. Stable rule ids and focused reference files

- **Status:** Accepted
- **Date:** 2026-12-09
- **Deciders:** Ferdy

## Context

Four agents built sample apps from the skill alone. All four reported that the references were long, mixed rules with sync history, and could not be checked rule by rule; two recorded the same override for a rule that was ambiguous. Overrides also had no precise way to name the rule they deviate from.

## Decision

Split the references into focused files (foundations, structure, inputs-and-sheets, states-and-verification, recipes, anti-slop) routed from a task table in SKILL.md, so a task reads two or three files. Every rule carries a stable id (`**[COL-1]**`); overrides and the anti-slop checklist cite ids; ids are never reused or renumbered. History and reasons live in the decision log. `dp.py check` verifies that overrides cite existing ids, and `validate.py` verifies id uniqueness and dangling references.

## Alternatives considered

- Keep two large files and trim them: still not citable, still mixed content.
- Number rules sequentially per file: breaks on every insertion.

## Consequences

Overrides, audits and reviews can name exact rules. Adding or retiring a rule has a defined procedure. Contributors must assign ids and keep files focused.
