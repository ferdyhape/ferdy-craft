# Foundations

Read this first, before any design work. Every rule has a stable id like `[TOK-1]`; project overrides cite these ids. Examples use neutral values; they are examples, not mandates.

## Philosophy

- **[PHI-1]** Identify the product's core function (reading history, tracking a balance, following a queue) and make that the easiest thing to open and read.
- **[PHI-2]** Take structure and hierarchy from references, never their style. Gradients everywhere, frosted glass and uniform cards are what make a look generic.
- **[PHI-3]** Special states (late, backdated, pending, overdue, called) get one deliberate, consistent marker, used wherever the state appears.
- **[PHI-4]** The product feels like an app: instant feedback, no blank flashes, no layout jumps.
- **[PHI-5]** Simple modern. Too busy fails and plain-dated also fails. Keep proportion: do not enlarge or embolden everything to look important.
- **[PHI-6]** Do not build user appearance options (font picker, density, radius, accent) until the base design looks right. A dark theme is a project decision, see [TOK-6].

## Tokens

- **[TOK-1]** Define tokens before any screen. Components consume tokens only.
- **[TOK-2]** Raw values (hex, px, font weight numbers, z-index numbers, seconds) live only in the token file. Allowed literals outside it, each listed in the project's `tokens.md`: 1px lines, media-query breakpoints, switch knob inset, grid column widths, dynamic bar widths, and drawing or animation geometry (rotation and gradient angles, keyframe offsets, shimmer percentages, chart label offsets).
- **[TOK-7]** JS timings (polling interval, toast lifetime, debounce) and chart geometry are named constants at the top of the script or read from tokens, never inline magic numbers; chart label offsets and similar drawing geometry may stay literal and are listed in `tokens.md`. The focus ring width is a token.
- **[TOK-3]** If a repeated size has no token, add the token first, then use it. Record it in `tokens.md` in the same change.
- **[TOK-4]** Keep the body type scale small and add one **display** size token (about 40-56px) for the single hero number of a screen. Use it once per screen (on a system page, the large code is that screen's display use).
- **[TOK-5]** Muted and disabled states have their own tokens. Muted text uses a muted ink token that passes 4.5:1; never dim text with `opacity`. Disabled controls may use reduced opacity.
- **[TOK-6]** Whether the product supports a dark theme is a fact recorded in `profile.md` (field Themes), not an override. If yes: tokens exist for both themes, the default follows the system, and tinted backgrounds are derived with `color-mix` so they adapt. A manual theme switch is optional.

| Group | Rule |
| --- | --- |
| Color | Roles, not names: background, surface, surface-2 (fields, chips), ink, ink-2, muted, line, accent, on-accent, good, bad, warn |
| Type | One family; about six sizes (example: 11, 12.5, 14, 17, 24, 30) plus display; weights 400/500/600/700, 800 only for hero figures; role tokens (page, section, row, note, amount, label, field, button, nav); body line-height about 1.45, tight about 1.15 for numbers |
| Spacing | Scale (example: 4, 8, 10, 14, 20, 28, 48) plus semantic aliases (gap-list, gap-btn, gap-chips, field-gap) |
| Shape | One decision used everywhere (example: card 16, control 12, panel 20, sheet 24, pill) |
| Elevation | Soft shadows tinted with the brand hue; separate surfaces mostly by tone difference; no glow, no frosted glass |
| Layers | Named z-index layers (fab, topbar, nav, sheet, toast, picker) |
| Motion | Duration and easing tokens; everything off under `prefers-reduced-motion` |
| Touch | Minimum target token, default 44px |

## Color

- **[COL-1]** Neutral base plus one accent. Other colors only when they carry meaning.
- **[COL-2]** Semantic colors (good, bad, warn) are for meaning only, never decoration: good = success or income, bad = failure, overdue or expense, warn = caution.
- **[COL-3]** Entity or category icons may use a small fixed palette (about six muted hues) assigned stably (for example `id % 6`), with a pastel tint derived by mixing about 16% of the hue. That palette contains no green and no red so it never collides with semantics.
- **[COL-4]** A subtle gradient is allowed only on the accent: the primary button, the brand mark and the one hero card. Nowhere else.
- **[COL-5]** Text contrast is at least 4.5:1 (3:1 for text of 24px and above) in every theme. Color is never the only indicator of a state: pair it with an icon, text or shape.
- **[COL-9]** Check contrast by computing the WCAG ratio for each pair in each supported theme: ink and surface, muted and surface, on-accent at both gradient stops, semantic colors on their tints. A short script or devtools is enough; estimating by eye is not.
- **[COL-6]** On a gradient hero, secondary text, labels and the icons inside translucent circles or chips must also pass (text 4.5:1, non-text 3:1), measured with their final tint and re-measured after any tweak. Text on a gradient hero must pass the contrast ratio against the lightest and the darkest stop of the gradient. Use the `on-accent` token and check both stops.
- **[COL-7]** More or less of a neutral quantity (distance, count, duration) is not good or bad. Use ink or accent. Use good/bad only when the user defined a goal or target, or for a money sign.
- **[COL-8]** Variety is wanted, noise is not.

## Typography

- **[TYP-1]** Not all text is bold. At most 2-3 weights per view.
- **[TYP-2]** Size follows priority: most important largest and strongest, supporting smaller and dimmer, meta smallest. Levels must be visibly different.
- **[TYP-3]** One focal point per view (usually the hero number), then a second level, then a supporting level.
- **[TYP-4]** Numbers are typography: large, tabular figures (`tabular-nums`), right-aligned in lists, no decorative icons in colored circles. Headings use `text-wrap: balance`.
- **[TYP-5]** Values typed into fields and computed results use regular or medium weight, not bold.
- **[TYP-6]** Compact numbers (K, M) only for secondary figures, with the exact value in `title` and `aria-label` and on the destination page. A figure stays exact if it is (1) the amount paid, sent or recorded, (2) the main answer of the page, or (3) compared with another number on screen.

## Icons

- **[ICO-1]** One icon set, one meaning per icon across the app, size and stroke from tokens. Icons are decorative by default: a text label or `aria-label` always accompanies them.
- **[ICO-2]** On non-detail pages an icon may replace text only if universally understood (bell, clock, calendar, arrow, check, exclamation). Detail pages keep the full text.
- **[ICO-3]** Never rely on an icon alone for critical information (amounts, danger).
- **[ICO-5]** An ordinal scale (mood, effort, rating) may use faces or shapes, always with a text label, never color alone and no good/bad coloring ([COL-7]).
- **[ICO-4]** Small markers (for example "default") are an icon beside the title, not a text chip. Text chips belong on detail pages.

## Vocabulary and copy

- **[VOC-1]** Use the product's own terms, kept in a glossary in `profile.md`. Never generic words ("Items", "Records", "Data", "Dashboard").
- **[VOC-2]** Short labels that survive 360px. Do not repeat a hint that the label already makes clear.
- **[VOC-3]** Specific sentences beat generic ones ("Something went wrong", "No data found").
- **[VOC-4]** Compose strings from named parts, never by concatenating sentence fragments, so every language stays grammatical. UI text goes through the project's i18n; API error codes map to translated catalog keys.
- **[VOC-5]** Store dates as ISO (`YYYY-MM-DD`, `YYYY-MM`) and display them with `Intl` in the active locale. Compute "today" in local time. Keep one table of locale rules (separators, compact abbreviations, accepted input suffixes).

## Accessibility baseline

- **[ACC-1]** Visible focus on every control (one global `:focus-visible` outline in the accent color; never removed). Exception: a heading that receives focus programmatically after navigation may drop its outline.
- **[ACC-2]** Everything works with the keyboard; Esc closes overlays and returns focus to the trigger; sheets trap focus. If the trigger was re-rendered after a save, return focus to the equivalent element, or to the page title, never to the document body.
- **[ACC-3]** Every control has a label or `aria-label`; the right `inputMode`, `enterKeyHint` and `autoComplete` are set on fields.
- **[ACC-4]** `prefers-reduced-motion` is respected everywhere.
- **[ACC-5]** Exactly one `h1` per page, and it is the visible page title.
- **[ACC-6]** Use `100dvh` rather than `100vh`; respect safe-area insets on fixed bottom elements; bundle fonts locally or use the system stack.
