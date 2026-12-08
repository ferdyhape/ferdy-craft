# 0002. One umbrella plugin with many skills

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Ferdy

## Context

The first draft was a plugin named for one skill (`ferdy-design-principles`). Ferdy wants to add new skills over time and keep them together.

## Decision

Ship a single plugin, `ferdy-craft`, whose skills live under `skills/<name>/`. The repo also carries a `marketplace.json` with one entry so it installs straight from GitHub. Skills are invoked as `ferdy-craft:<name>`.

## Alternatives considered

- One plugin per skill: more manifests, version drift, and install friction for a personal playbook.
- Loose skill folders without a plugin: no versioning, no one-command install or update.

## Consequences

Adding a skill is "add a directory, update README and CHANGELOG"; no manifest edits. All skills share one version number, so a release may contain unrelated skill changes. Renaming a skill is a breaking change.
