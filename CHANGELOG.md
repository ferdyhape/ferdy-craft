# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [Semantic Versioning](https://semver.org/).

Scope tags in entries (for example `design-principles:`) name the skill that changed.

## [Unreleased]

### Added
- design-principles: rules synced from the Kantong Ajaib rule catalog (page title, switch, alert bar and badges, notifications pattern, auth skeleton hint, append-only detail actions, urgency sorting, offline caching).

### Changed
- design-principles: field errors show no extra icon (supersedes the older icon rule).

## [0.1.0] - 2026-12-08

### Added
- Plugin `ferdy-craft` with `plugin.json` and a single-plugin `marketplace.json`.
- Skill `design-principles`: 12 core rules, plus references for principles and tokens, mobile patterns, states and verification, an anti-slop checklist, and a decision log. Distilled from the Kantong Ajaib design system and UI/input/shortcut checklists.
- Repository docs: README, AGENTS.md, CLAUDE.md, CONTRIBUTING.md.
- Architecture decision records 0001-0004 in `docs/decisions/`.
- Skill and ADR templates in `templates/`.
- `scripts/validate.py` and a GitHub Actions workflow that runs it.

[Unreleased]: https://github.com/ferdyhape/ferdy-craft/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/ferdyhape/ferdy-craft/releases/tag/v0.1.0
