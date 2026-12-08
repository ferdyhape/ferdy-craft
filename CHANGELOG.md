# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [Semantic Versioning](https://semver.org/).

Scope tags in entries (for example `design-principles:`) name the skill that changed.

## [Unreleased]

### Added
- design-principles: project-local overrides. A project records intentional deviations and project-specific extensions in `.design-principles/` (`profile.md`, `tokens.md`, `overrides.md`). Includes the precedence rules and agent protocol (`references/project-overrides.md`), project templates, `scripts/dp.py` (`init` and `check`), and stable `CORE-1..12` ids for the core rules.
- ADR 0005: project-local override records.

## [0.2.0] - 2026-12-08

### Added
- design-principles: archive/restore, irreversible-action and dependent-field patterns from a sixth sync.
- design-principles: automated audit checklist, button style signature and platform details (dvh, safe areas, local fonts, one h1) from a fifth sync.
- design-principles: forms, confirmation flows, auth and settings conventions, locale formatting and color helpers from a fourth sync (RecordSheet, ReminderGate, Settings, Auth, lib).
- design-principles: screen anatomy and component recipes (home layout order, hero card, charts, system pages, skeleton implementation, pull-to-refresh, toast) from a third sync of feature pages, CSS and components.
- design-principles: component-level patterns, testing aids and decisions from a deep sync of components, shell and revision log (whole-row taps, automatic success toasts, stack-safe sheets, bottom-anchored picker, amount expressions, context-aware primary action, realistic seed accounts).
- design-principles: rules synced from the Kantong Ajaib rule catalog (page title, switch, alert bar and badges, notifications pattern, auth skeleton hint, append-only detail actions, urgency sorting, offline caching).

### Changed
- design-principles: back-button rule notes the source project's hide-behind-flag experiment; notification badge cap is generic (9+ or 99+).
- design-principles: field errors show no extra icon (supersedes the older icon rule).

## [0.1.0] - 2026-12-08

### Added
- Plugin `ferdy-craft` with `plugin.json` and a single-plugin `marketplace.json`.
- Skill `design-principles`: 12 core rules, plus references for principles and tokens, mobile patterns, states and verification, an anti-slop checklist, and a decision log. Distilled from the Kantong Ajaib design system and UI/input/shortcut checklists.
- Repository docs: README, AGENTS.md, CLAUDE.md, CONTRIBUTING.md.
- Architecture decision records 0001-0004 in `docs/decisions/`.
- Skill and ADR templates in `templates/`.
- `scripts/validate.py` and a GitHub Actions workflow that runs it.

[Unreleased]: https://github.com/ferdyhape/ferdy-craft/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/ferdyhape/ferdy-craft/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/ferdyhape/ferdy-craft/releases/tag/v0.1.0
