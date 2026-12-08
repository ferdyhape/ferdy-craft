# Design overrides

Deliberate deviations from the `ferdy-craft:design-principles` plugin, and project-specific extensions. Newest at the bottom. Append only: never renumber, never rewrite; supersede instead.

Protocol and field rules: the plugin's `references/project-overrides.md`. Validate with `python3 <skill-dir>/scripts/dp.py check`.

- Status values: `proposed`, `active`, `expired`, `retired`, `superseded by DP-NNN`.
- Type values: `override` (deviates from a plugin rule), `extension` (adds a rule the plugin lacks).
- Required fields: Status, Type, Plugin rule, Decision, Reason, Scope, Decided by, Date. Optional: Tokens, Review, Evidence.
- `Plugin rule` cites rule ids (for example `COL-1`, `CORE-3`), or `none` for an extension.
- Only a person sets `active`. An agent with nobody to ask records `proposed`.

Entry shape (copy, then fill in; the example below is inside a code fence and is not parsed):

```
## DP-001 · Short title
- Status: proposed
- Type: override
- Plugin rule: COL-1
- Decision: what we do instead
- Reason: why, attributed
- Scope: global | screens, routes, components
- Tokens: affected tokens, or none
- Decided by: name or role
- Date: YYYY-MM-DD
- Review: YYYY-MM-DD or none
- Evidence: PR, file or screenshot, or none
```

---

<!-- Entries start below this line. -->
