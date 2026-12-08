# .design-principles

Project-local design decisions for the `ferdy-craft:design-principles` skill.

The plugin holds general principles. This directory records what is **specific to this project** and, above all, which deviations from the plugin's rules are **intentional**. If something here conflicts with the plugin, this directory wins inside the stated scope.

| File | Purpose |
| --- | --- |
| [profile.md](profile.md) | Project facts: platform, stack, locales, widths, where tokens live |
| [tokens.md](tokens.md) | Token inventory: roles, names, values, allowed literals |
| [overrides.md](overrides.md) | Deliberate deviations and project-specific extensions (DP-001, ...) |

## Precedence

1. The user's explicit instruction in the current conversation.
2. Active entries in `overrides.md`, inside their scope.
3. The plugin's rules.

## Rules for agents and people

- Read `profile.md`, `tokens.md` and `overrides.md` before designing or reviewing UI.
- Use the token names in `tokens.md`; add a token there in the same change that introduces it.
- Do not deviate from a plugin rule without an override. Ask, then record.
- Never rewrite or renumber entries. To change a decision, add a new entry and mark the old one `superseded by DP-NNN`.
- Validate with `python3 <skill-dir>/scripts/dp.py check`.

See the plugin's `references/project-overrides.md` for the full protocol.
