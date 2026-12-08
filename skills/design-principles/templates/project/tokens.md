# Token inventory

The project's mapping from design **roles** (defined by the plugin) to **token names and values**. If the project does not use tokens, say so here and describe how values are centralized.

Source of truth: `TODO path` (hex and raw values live only there).

## Color roles

| Role | Token | Light | Dark | Notes |
| --- | --- | --- | --- | --- |
| Background | TODO | TODO | n/a | |
| Surface (card) | TODO | TODO | n/a | |
| Surface 2 (fields, chips) | TODO | TODO | n/a | |
| Ink | TODO | TODO | n/a | |
| Ink secondary | TODO | TODO | n/a | |
| Line | TODO | TODO | n/a | |
| Accent | TODO | TODO | n/a | |
| Good | TODO | TODO | n/a | semantic only |
| Bad | TODO | TODO | n/a | semantic only |
| Warn | TODO | TODO | n/a | semantic only |

## Type

| Role | Token | Value |
| --- | --- | --- |
| Family | TODO | TODO |
| Sizes (xs to xxl) | TODO | TODO |
| Weights | TODO | TODO |
| Line height (body, tight) | TODO | TODO |

## Spacing, shape, elevation, layers, motion

| Group | Tokens and values |
| --- | --- |
| Spacing scale | TODO |
| Radius (card, control, panel, sheet, pill) | TODO |
| Shadows | TODO |
| Z-index layers | TODO |
| Motion (durations, easing) | TODO |
| Touch target minimum | TODO (plugin default 44px) |

## Aliases

Semantic aliases of the scale (for example `gap-list`, `gap-btn`). Add a row whenever one is introduced.

| Alias | Value | Used by |
| --- | --- | --- |
| TODO | TODO | TODO |

## Allowed literals

Raw values permitted outside the token file, with the reason. Anything not listed is a finding.

| Literal | Where | Reason |
| --- | --- | --- |
| 1px lines | borders | structure |
