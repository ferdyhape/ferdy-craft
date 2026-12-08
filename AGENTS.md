# AGENTS.md

Instructions for every AI coding agent working in this repository. This is the only source of agent instructions; `CLAUDE.md` only points here.

## 1. What this repo is

`ferdy-craft` is a Claude Code plugin (and its own single-plugin marketplace) holding Ferdy's personal craft playbook as skills. Content is **principles, rules and rationale**, not fixed styles. Today it has one skill, `design-principles`; more will be added as `skills/<name>/`.

## 2. Layout

```
.claude-plugin/plugin.json        plugin manifest; `version` is the source of truth
.claude-plugin/marketplace.json   marketplace entry (source "./")
skills/<name>/SKILL.md            entry point; frontmatter `name` MUST equal the directory name
skills/<name>/references/*.md     detail files loaded on demand from SKILL.md
docs/decisions/NNNN-title.md      ADRs about the repo itself
templates/                        skill and ADR templates
scripts/validate.py               consistency checks (run before every commit)
CHANGELOG.md                      release history
```

## 3. Commands (the gate)

```bash
python3 scripts/validate.py
```

It must pass before a change is considered done. CI runs the same script.

## 4. Rules

1. **Language:** everything committed is English (docs, skills, commit messages, PR text). Ferdy may chat in Indonesian; reply in his language in chat only.
2. **Principles, not styles.** Never hard-code a palette, font or visual style as a mandate. Values taken from a project are labeled as examples.
3. **Skill authoring:** follow [CONTRIBUTING.md](CONTRIBUTING.md). `SKILL.md` stays short (rules plus pointers); detail goes in `references/`. The `description` frontmatter must say when to trigger, including likely user phrasings.
4. **Adding a skill** = new directory under `skills/`, a CHANGELOG entry under `[Unreleased]`, and the skill listed in README. No change to manifests is needed unless metadata changes.
5a. **Rule ids:** every rule bullet in a skill's references carries a stable bold id such as `**[COL-1]**`. Never reuse, renumber or silently delete an id; to retire a rule, keep the id and mark it `(retired, see X)`. Cross-references use `[COL-1]`. `validate.py` checks uniqueness and dangling references.
5. **Recording preferences:** when Ferdy corrects a design or states a new preference, append an entry to `skills/design-principles/references/decision-log.md` (rule, why, origin). Never rewrite old entries; supersede them with a new dated one. Then update the relevant principle file and add a CHANGELOG line.
6. **Repo-level decisions** (structure, tooling, conventions of this repo) get an ADR in `docs/decisions/` using `templates/adr.md`. ADRs are append-only: supersede, never edit history.
7. **Versioning:** SemVer in `.claude-plugin/plugin.json`. Never bump the version or create tags unless asked; keep changes under `[Unreleased]` in CHANGELOG. Release steps are in CONTRIBUTING.md.
8. **No secrets, no personal data** in the repo.
9. **Ask before** deviating from a recorded rule, removing a skill, renaming a skill (it breaks `ferdy-craft:<name>` invocations), or pushing to a remote.
10. Report only what you actually ran or saw. If `validate.py` was not run, say so.

## 4b. When to ask and when to decide

- You may decide: wording, ordering, small clarity edits that keep the meaning.
- You must ask: anything that changes or contradicts a recorded rule, new skill scope, or removing content.
- Ask with: what is written, what is unclear, a concrete example, the options with impact, and one direct question.

## 5. Quick reference

| Need | Open |
| --- | --- |
| How to add or change a skill | CONTRIBUTING.md |
| Why the repo is structured this way | docs/decisions/ |
| Release history | CHANGELOG.md |
| Why a design rule exists | skills/design-principles/references/decision-log.md |
