# ferdy-craft

Ferdy's personal craft playbook, packaged as a [Claude Code](https://claude.com/claude-code) plugin. It records **principles, rules and the reasoning behind them** so AI agents produce work that matches Ferdy's judgment instead of generic output.

It deliberately does **not** lock in a palette, font or visual style. It records how to decide and what to refuse.

## Skills

| Skill | Invoke as | What it covers |
| --- | --- | --- |
| [design-principles](skills/design-principles/SKILL.md) | `ferdy-craft:design-principles` | UI/UX for mobile apps and mobile-first web: hierarchy, tokens, thumb zone, inputs, honest states, anti "AI slop". |

New skills are added as `skills/<name>/`; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Project overrides

A project that uses a skill can record its own deliberate deviations in a `.design-principles/` directory in its repo, so agents and people know a mismatch is intentional. Scaffold it with `python3 <skill-dir>/scripts/dp.py init`; the protocol is in [references/project-overrides.md](skills/design-principles/references/project-overrides.md).

## Install

```
/plugin marketplace add ferdyhape/ferdy-craft
/plugin install ferdy-craft@ferdy-craft
```

Update later with `/plugin marketplace update ferdy-craft`.

## Repository map

```
.claude-plugin/        plugin.json (version source of truth) and marketplace.json
skills/<name>/         one directory per skill: SKILL.md plus references/
docs/decisions/        ADRs: why this repo is built the way it is
templates/             skill and ADR templates
scripts/validate.py    structure and consistency checks (also run in CI)
CHANGELOG.md           release history (Keep a Changelog, SemVer)
AGENTS.md              instructions for AI agents working in this repo
CONTRIBUTING.md        how to add or change a skill, how to release
```

## Versioning

[Semantic Versioning](https://semver.org/) at the plugin level. Release history is in [CHANGELOG.md](CHANGELOG.md); each release is a git tag `vX.Y.Z`.

## License

[MIT](LICENSE)
