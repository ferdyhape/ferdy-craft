# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [Semantic Versioning](https://semver.org/).

Scope tags in entries (for example `design-principles:`) name the skill that changed.

## [Unreleased]

## [0.3.1] - 2026-12-09

### Changed
- design-principles: quick chips live in a reserved row (AMT-3); Undo and Cancel on append-only data are one mechanism at different times (FDB-2); precondition for irreversible actions comes from the domain (CNF-2); contrast also covers secondary hero text and translucent circles (COL-6); more allowed literals for drawing and animation geometry (TOK-2); dedicated list pages are exempt from parent limits (IA-3); a screen may have no primary button (BTN-8); hero actions keep contrast in the flat fallback (REC-2).

### Added
- Rules CNF-6 (archive confirmation), ROW-11 (state word in the meta line), ROW-12 (key status text never ellipsized), SKL-7 (static pages have no skeleton); minimum sheet implementation note (SHT-2); focus after a re-render (ACC-2).
- SKILL.md: which references a full app reads; dark theme and dev state switches are facts, not deviations.

## [0.3.0] - 2026-12-09

### Changed
- design-principles: references restructured into `foundations`, `structure`, `inputs-and-sheets`, `states-and-verification` and `recipes`, routed by a task table in SKILL.md. The old `principles.md` and `mobile-patterns.md` are removed. (breaking for anything linking to them)
- design-principles: every rule now has a stable id (for example `[COL-1]`); the anti-slop checklist and core rules cite them.
- design-principles: resolved contradictions found in testing: informational alerts are dismissible, action-required alerts are not; a row may carry one meta line; chart and table toggle stays on one page; one label style per form; muted text uses a token, not opacity.
- design-principles: dark theme support is a profile fact, not an override; dev state switches are not an override.
- design-principles: examples made neutral (no money bias); history and sync wording moved out of the rules into the decision log.

### Added
- design-principles: display size token, sticky layering, status stepper, live and offline states, non-money numeric inputs, contrast on gradient heroes, semantic color on neutral metrics, irreversible non-delete confirmation, empty-state action rule, first-boot skeleton, `inputMode` guidance, allowed literals, verification without `file://`.
- Override protocol: nobody-to-ask rule (`proposed`), bootstrap when scaffolding is requested.
- `dp.py check`: validates cited rule ids, ignores fenced examples, warns on leftover TODO and `proposed` entries, `--strict` option. Project template no longer ships an example entry.
- Second-round clarifications from retesting: named JS timing constants and focus ring token (TOK-7), computed contrast method (COL-9), ordinal scales (ICO-5), single alert treatment (ALR-4), primary-button counting (BTN-8), sheet-opening rows (ROW-10), pickers in stacked sheets (SHT-8), first-paint skeleton from the URL, polling backoff numbers, touch-readable chart values, and a quick path in the override protocol.
- `dp.py`: `init` creates the project folder; `--dir` accepts the project root or the `.design-principles` directory.
- ADR 0006: stable rule ids and focused reference files.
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

[Unreleased]: https://github.com/ferdyhape/ferdy-craft/compare/v0.3.1...HEAD
[0.3.1]: https://github.com/ferdyhape/ferdy-craft/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/ferdyhape/ferdy-craft/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/ferdyhape/ferdy-craft/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/ferdyhape/ferdy-craft/releases/tag/v0.1.0
