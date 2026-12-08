# Core principles

## 1. Philosophy

- **The core function leads.** Identify what the app is for (e.g. reading history, tracking a balance) and make that the easiest thing to open and read.
- **Structure from references, never their style.** Take hierarchy and structure from inspiration; do not copy gradients, frosted glass or uniform cards, which are exactly what make a look generic.
- **Clear markers for special states.** Unusual conditions (late, backdated, loan, extra, overdue) get a deliberate, consistent marker, not a generic badge.
- **Feels like an app.** Smooth navigation, instant feedback, no page-jump flashes.
- **Simple modern, not busy, not old.** "Too busy" and "simple but dated" are both failures.
- **Proportion over emphasis.** Do not enlarge or embolden everything to "look important".

## 2. Tokens (always first)

Define before any screen; components consume only tokens.

| Group | Rule |
| --- | --- |
| Color | Roles, not names: bg, surface, surface-2 (fields/chips), ink, ink-2, line, accent, good, bad, warn. Hex lives only in the token file. Light and dark considered together. |
| Type | One family. Small scale (about 6 sizes: 11, 12.5, 14, 17, 24, 30). Weights 400/500/600/700; 800 only for balance figures and the monogram. Role tokens (page, section, row, note, amount, balance, label, field, button, nav). Line-height body about 1.45, tight about 1.15 for numbers and big headings. Slight negative letter-spacing on large numbers. `tabular-nums` for all figures, `text-wrap: balance` for headings. |
| Spacing | Scale 4, 8, 10, 14, 20, 28, 48 (`sp-1..7`). Repeated gaps get semantic aliases (gap-list, gap-btn, gap-chips, field-gap). |
| Shape | One decision, used everywhere: card about 16, control about 12, highlight panel about 20, sheet about 24, pill for chips. |
| Elevation | Soft shadows tinted with the brand hue; separation mostly by tone difference between surfaces. No glow, no frosted glass. |
| Z-index | Named layers (fab, topbar, nav, sheet, toast, picker). Raw numbers forbidden. |
| Motion | Duration and easing tokens. Raw seconds forbidden. Everything off under `prefers-reduced-motion`. |
| Lines | Hairline, thick, focus-ring tokens. |
| Touch | `touch-min` 44px. Round icon buttons get the hit area via `::after`. |

Literal values are allowed only for true structure: 1px lines, switch knob inset, grid column widths, dynamic bar widths. If a repeated size has no token, add the token first, then use it.

## 3. Color

- Base is neutral plus one accent. Other colors only when they carry meaning.
- Semantic: good = income/success, bad = expense/overdue/danger, warn = caution. Never decorative.
- Category/entity icons may use a small fixed palette of about six pastel hues, picked stably (e.g. `id % 6`), with a tinted background mixed from the hue (about 16%). Never green or red there, so they do not collide with semantics.
- A subtle gradient is allowed only on the accent (primary button, brand, highlight panel). Nowhere else.
- Contrast at least 4.5:1 in every theme. Color is never the only indicator: pair with icon or text.
- Variety is wanted, noise is not: "need variety but not busy".

## 4. Typography and hierarchy

- Not all text is bold. At most 2-3 weights per view.
- Priority drives size: most important largest and strongest, supporting smaller and dimmer, meta smallest. Levels must be visibly different.
- One focal point per view (usually the hero number), then second level, then supporting.
- Values typed in fields and computed results use regular/medium, not bold.
- Numbers: large, tabular, right-aligned, never in decorative colored circles.
- Compact amounts (K, M) only for secondary figures, with the exact value in `title`/`aria-label` and on the destination page. A number stays exact if it is (1) paid/transferred/recorded, (2) the page's main answer, or (3) compared with another number on screen.

## 5. Buttons and links

- A button looks like a button: shape plus short verb text ("Pay", "Transfer"). Underlined-text actions are forbidden.
- Hierarchy: primary (one per view), secondary (soft: surface, shadow, accent text, trailing chevron only when it navigates), danger (always with confirmation).
- Single line, never wraps. Disabled: reduced opacity, no shadow.
- Round icon buttons only when the icon plus a label below makes the meaning clear. Icon-only needs `aria-label`.
- Buttons and chips never touch the element above (min `gap-chips` / `gap-btn`).
- Links in text use accent color without long underline. Entity links go to the entity page, not a filtered list. A link to a filtered list is labeled "See ...".
- Every card/row that has a related page is tappable.

## 6. Icons

- One set, one meaning per icon across the app, size and stroke from tokens.
- Use an icon instead of text on non-detail pages only when universally understood (bell, clock, calendar, arrow, check, exclamation). Detail pages keep full text.
- Never rely on an icon alone for critical info (amounts, danger).
- Small markers (e.g. "default") are an icon next to the title, not a text chip. Text chips belong on detail pages.

## 7. Information architecture

- Priority: (1) hero number/status, (2) main action, (3) 3-4 latest rows or one chart, (4) "See all".
- Parent limits: list of at most 4 rows (3 for log-like lists), one chart, one summary section with at most 6 rows. More than that: cut it and link.
- One page, one purpose. Two purposes (chart plus table) become two pages.
- A row representing one data item is one line of text (name plus amount). A second line only when forced.
- Reduce text: counts become round badges, urgent conditions become a dismissible alert bar.
- The hero card on a detail page has no progress bar; percent/target is plain text.
- Detail pages carry their state (filter, period) in the URL so they are linkable.
- Back button shows where the user came from, with a sensible fallback for direct links. (The source project later hid it behind a flag as an owner experiment; build it behind a single flag so it can be toggled.)
- Navigating to a page always starts at the top.

## 8. Vocabulary and copy

- Use the product's own terms; maintain a glossary per project.
- Short labels so they do not truncate at 360px. Short hint text; do not repeat a hint the label already makes clear.
- Avoid placeholder-ish copy ("Welcome back!", "Something went wrong") when a specific sentence is possible.

## 9. Accessibility baseline

- Contrast at least 4.5:1, visible focus, keyboard-operable controls, `prefers-reduced-motion`.
- Every control has a label or `aria-label`; Esc closes a sheet and focus returns to the trigger.
- Right `inputMode`, `enterKeyHint`, `autoComplete` on every field.

## 10. Additional rules (synced from the source project)

- **Page title:** every page uses one shared title component (title plus optional description) with a short accent line above it. No box and no icon around it, because that reads as content.
- **Action text on main cards** is medium-sized and unobtrusive; the button carries the action, not the sentence.
- **Switch:** one shared switch component for all toggles. The knob is vertically centered and slides fully to the edge; its size derives from tokens. Switch text is short; do not repeat a hint the label already makes clear.
- **No duplicate labels:** do not repeat a field label that equals the sheet title.
- **Calculated results** use medium weight, not semibold; short labels so they fit at 360px.
- **Layered values** in a detail row (for example frequency plus amount) are stacked and right-aligned.
- **Link-styled buttons** (`a.btn`) have no underline and are center-aligned; full-row links show a chevron, not a blue underline.
- **Onboarding** is a quiet card inside settings ("Complete N settings"), not a blocking tour.
- **Urgent state** (for example overdue) becomes a dismissible alert bar at the top of the home screen; counts become a round badge. Give the alert bar real padding; do not make it tight.
- **Notifications:** bell in the topbar with a count badge (cap the number, for example 9+ or 99+, so it never leaves its frame); list grouped per day in one card; row = icon per type, title (semibold only when unread), body up to 2 lines, time at top right, unread dot. Money amounts appear only inside text.
- **Service worker / offline:** never cache authenticated API routes. Decide offline behavior explicitly (online-first is acceptable) and design the offline page.
