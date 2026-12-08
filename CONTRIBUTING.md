# Contributing

This is Ferdy's personal playbook, but the same workflow applies to Ferdy and to AI agents. Also read [AGENTS.md](AGENTS.md).

## Add a new skill

1. Copy `templates/skill/` to `skills/<name>/`. Use a short lowercase kebab-case name; it becomes the invocation `ferdy-craft:<name>`.
2. Edit `SKILL.md`:
   - Frontmatter `name` must equal the directory name.
   - `description` states what the skill does **and when to trigger it**, including phrasings users actually type (English and Indonesian where relevant).
   - Body stays short: the rules that matter most, how to use the references, output etiquette.
3. Put detail in `references/*.md` and link each file from `SKILL.md` so agents load it only when needed.
4. Add a `references/decision-log.md` if the skill records preferences that grow over time (rule, why, origin).
5. List the skill in the README table.
6. Add a line under `## [Unreleased]` in [CHANGELOG.md](CHANGELOG.md), tagged `<skill>:`.
7. Run `python3 scripts/validate.py`.

## Change an existing skill

- A new or corrected preference: append to that skill's decision log first, then update the principle file, then CHANGELOG.
- Renaming or removing a skill breaks invocations: ask first, and record it as an ADR.

## Writing guidelines (agent friendly)

- Give every rule a stable id (`**[PREFIX-n]**`, prefix of 2-5 capitals per theme) so overrides, audits and cross-references can cite it. Never renumber.
- Write rules as imperative, checkable statements. Prefer "Buttons never touch the element above" over "Spacing should be nice".
- Give the reason once, briefly, when it is not obvious.
- Use tables and checklists for things an agent will scan; prose for reasoning.
- Mark project-specific numbers as examples; do not present them as mandates.
- Keep each reference file focused (aim for under 8KB) and route to it from the SKILL.md task table, so agents read only what the task needs.
- Rules say what to do; reasons and history go in the decision log, not in the rule text.
- English only. No secrets or personal data.

## Versioning and release

SemVer, applied to the plugin:

| Change | Bump |
| --- | --- |
| New skill, new rules that do not contradict old ones | minor |
| Wording fixes, clarifications, reference corrections | patch |
| Renamed or removed skill, rule reversals | major (while below 1.0.0, bump minor and note "breaking" in CHANGELOG) |

Release steps (only when Ferdy asks):

1. Move `[Unreleased]` entries under a new `## [X.Y.Z] - YYYY-MM-DD` heading and add the compare link at the bottom.
2. Set `version` in `.claude-plugin/plugin.json` to `X.Y.Z`.
3. Run `python3 scripts/validate.py`.
4. Commit: `chore(release): vX.Y.Z`.
5. Tag: `git tag vX.Y.Z` and push the tag.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/): `feat(design-principles): ...`, `fix(...)`, `docs: ...`, `chore: ...`. Subject in English, imperative, no trailing period.

## Architecture decisions

Repo-level decisions (structure, tooling, conventions) are recorded in `docs/decisions/` using `templates/adr.md`. Number sequentially, never edit an accepted ADR's decision; supersede it with a new one and update the old one's status.
