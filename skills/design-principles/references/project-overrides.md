# Project overrides (`.design-principles/`)

The plugin holds Ferdy's general principles. A real project will sometimes need to deviate, or add rules of its own. Those deliberate choices live **in the project repository**, in a `.design-principles/` directory, so that every agent (and every person) can tell an *intentional* deviation from a *mistake*.

The plugin never changes. The project records its exceptions next to its code.

## Directory layout

```
<project>/.design-principles/
├── README.md       what this directory is and the precedence rules (short)
├── profile.md      project facts: platform, stack, token source of truth, locales, supported widths
├── tokens.md       token inventory: roles, token names, values, where defined, allowed literals
└── overrides.md    deliberate deviations and project-specific extensions, one entry each (DP-001, ...)
```

Templates are in [../templates/project/](../templates/project/). Scaffold and validate with the bundled script:

```bash
python3 <skill-dir>/scripts/dp.py init     # create .design-principles/ from templates, never overwrites
python3 <skill-dir>/scripts/dp.py check    # validate overrides.md (format, ids, supersede links, review dates)
```

## Precedence (highest wins)

1. **The user's explicit instruction in the current conversation.**
2. **Active entries in `.design-principles/overrides.md`.**
3. **The plugin's rules** (`SKILL.md` and `references/`).

An override only beats a plugin rule inside its stated **Scope**. Outside that scope the plugin rule still applies.

## Agent protocol

### Before designing, building or reviewing UI in a project

1. Look for `.design-principles/` at the project root (or the nearest parent that has it).
2. If it exists, read `profile.md`, `tokens.md` and `overrides.md` **before** the plugin references. Use the project's token names, never invent parallel ones.
3. If it does not exist, continue with the plugin rules. On the first substantial design task, offer once to scaffold it (`dp.py init`). Do not create it without the user's yes.

### While working

- Follow active overrides inside their scope as if they were the plugin rule.
- If you must deviate from a plugin rule and no override covers it, **stop and ask** (see "Proposing an override"). Do not deviate silently and do not silently refuse an explicit user request.
- When you add a token, record it in `tokens.md` in the same change.

### Proposing an override

Trigger: the user explicitly asks for something that contradicts a plugin rule, or corrects a design in a way that contradicts it, or a project constraint makes a rule impossible.

1. Do what the user asked (their instruction is highest precedence), unless it is unsafe.
2. Tell them in one or two sentences which plugin rule it deviates from.
3. Ask once whether to record it as an override. If yes, append an entry to `overrides.md` with status `active`. If the answer is unclear, record it as `proposed`.
4. Never write an override on your own initiative as `active`.

### Writing an entry

Append to the end of `overrides.md`. Never renumber and never rewrite history: to change a decision, add a new entry and set the old one to `superseded by DP-NNN`. Required fields are listed below; `dp.py check` enforces them.

```
## DP-007 · Dark theme is required
- Status: active
- Type: override
- Plugin rule: principles.md §3 Color (neutral base, one accent)
- Decision: Support light and dark; dark surfaces use the --surface-dark-* tokens.
- Reason: Users read mostly at night; client requirement.
- Scope: global
- Tokens: --surface-dark-1, --surface-dark-2
- Decided by: Ferdy
- Date: 2026-12-08
- Review: 2027-06-01
- Evidence: PR #42
```

Fields: `Status` (`proposed`, `active`, `expired`, `retired`, or `superseded by DP-NNN`), `Type` (`override` deviates from a plugin rule, `extension` adds a rule the plugin does not have), `Plugin rule` (file and section or `CORE-n`; `none` for an extension), `Decision`, `Reason`, `Scope` (`global` or screens, routes, components, globs), `Decided by`, `Date` (YYYY-MM-DD). Optional: `Tokens`, `Review` (date or condition), `Evidence`.

### Reviewing and auditing

- A deviation covered by an active override in scope is reported as **intentional (DP-NNN)**, not as a defect.
- Report separately: deviations with **no** override (real findings), overrides that are `expired` or past their `Review` date, and overrides the code no longer matches (stale).
- An audit never edits `overrides.md` to make a finding disappear.

### Token-based projects

If the project uses design tokens, `tokens.md` is the inventory. Roles come from the plugin (background, surface, ink, accent, good, bad, warn, spacing scale, radii, type roles, z-layers, motion). The project maps each role to its own token name and value, and states where the source of truth file is. Hex, px and raw numbers outside that file are findings unless `tokens.md` lists them as allowed literals.

## What belongs where

| Kind of statement | Put it in |
| --- | --- |
| "Our accent is indigo, radius 16, font Poppins" | `tokens.md` (facts, not deviations) |
| "We target 360px minimum, EN and ID, Android PWA" | `profile.md` |
| "We use a bottom tab bar with 5 items although the rule says fewer" | `overrides.md`, type override |
| "Every amount uses the Rp prefix and k/rb/jt abbreviations" | `overrides.md`, type extension |
| A general preference that should apply to all projects | not here: add it to the plugin's decision log |

## Keeping the plugin and the project honest

- If the same override appears in several projects, it is a candidate for the plugin's own rules: propose adding it to the plugin decision log.
- An override that has no reason is invalid. "Because the designer said so" is a valid reason when attributed; "just because" is not.
- Prefer narrow scopes. A global override should be rare.
