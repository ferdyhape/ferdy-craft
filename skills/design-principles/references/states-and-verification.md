# States, long text and verification

## Page states

- **Empty:** `EmptyState` with icon, one sentence, and an action button (compact variant inside a section). Never just a hint line. Never NaN/undefined.
- **Error:** `ErrorState` with a "Try again" button. A 404 detail gives a clear message, 401 leads to sign-in.
- **Empty filter result:** a dedicated message plus "Reset filters".
- **Honest values:** zero shows 0, unknown shows a dash, an empty section keeps its frame.

## Skeletons

- A skeleton follows the real content's shape: columns, icons, buttons, thickness.
- One page = one skeleton. Hold it until all queries that form the layout are done. No skeleton A then skeleton B, no empty sections that fill later, no generic frame before the page's own frame.
- If the real title/section is already shown, the skeleton does not draw its own. A data-dependent title ("N items") uses neutral text while loading.
- Every new page ships its own skeleton; every layout change updates it. Do not lazy-load pages that have their own skeleton.

## Animation

- Stagger at most 6 steps so lower rows are never left looking transparent.
- Animated elements never cover the navbar (respect the z-index layers).
- All animation off under `prefers-reduced-motion`.

## Long and hostile text

Every user-supplied string must survive 100+ characters and unbroken words:

- `overflow-wrap: anywhere`, `min-width: 0` on flex/grid children.
- Titles at most 2 lines with ellipsis; hero title and detail values limited to 2 lines, full text available in a detail section that may wrap.
- Amounts `white-space: nowrap`, right-aligned, never overlapping the label.
- Charts with many series: truncate or hide the legend.
- HTML in user text renders as text.

## Stress scenarios (run on every page)

| ID | Scenario |
| --- | --- |
| S1 | 200-300 character text in every user-text field |
| S2 | 120+ char word without spaces, URL, emoji, RTL, accents, HTML tags |
| S3 | Huge amount, Rp 1, zero, negative |
| S4 | 600+ records, 50+ entities, 100+ notifications; parent still summarizes, pager works |
| S5 | Brand-new empty account |
| S6 | 1, 3, 5 items in grids |
| S7 | 320, 360, 412, 768, 1280+ px; no clipping or horizontal scroll |
| S8 | Large font size, other density/radius if user settings exist |
| S9 | Dark theme and contrast |
| S10 | Slow/failed network, 401/403/404/422/500 |
| S11 | Invalid ids and query params in the URL |
| S12 | Double click, double submit, back/forward spam, refresh mid-action |
| S13 | Extreme form input: empty, spaces, 1000 chars, letters in number fields, bad dates, pasted text |
| S14 | Filters/search with special characters and no results |
| S15 | Notification badge at its cap (9+ / 99+) stays in its frame |
| S16 | Keyboard-only and screen reader; Esc closes sheet, focus returns |
| S17 | Boundary dates: month/year change, 29-31, timezones |
| S18 | Long history (12+ periods) stays compact on the parent |

Seed a dedicated stress account/dataset so these are repeatable.

## Verification routine (required before saying done)

1. Open in a browser at about 360px width and look at a screenshot.
2. Check skeletons by holding the fetch and navigating to the route.
3. Type check, lint and tests pass.
4. Run the applicable stress scenarios; note which ones in the report.
5. **Report only what was actually seen or tested.** Mark anything unverified as unverified.
6. Do not commit unless asked.

## Audit protocol (when auditing many pages)

Status per cell: not done, in progress, passed with evidence (grep result, file:line, or "screenshot 360px /route"), n/a with reason, violated. Never mark passed without evidence. Re-read the source rule before checking it; do not rely on a summary.

## Automated audit (what the source project's scripts actually check)

Keep two small Playwright scripts and run them before declaring a UI change done. Run them per seeded account (realistic, stress, empty) and per width (320, 360, 412, 768, 1280). Crawl from seed routes by following internal links, one visit per route pattern (ids normalized), capped at about 40 routes, with a screenshot each.

Per page, flag:
- Horizontal overflow of the document, and any element outside the viewport that is not inside a scroll container.
- Interactive elements smaller than 44px that have no pseudo-element hit area.
- Interactive elements with no accessible name (no text, `aria-label`, label, `aria-labelledby` or title).
- Leaf text that overflows without an ellipsis.
- The number of `h1` elements (exactly one per page).
- Console errors and any API response with status 400 or above.

A second script prints a **style signature of every button per page** (height, full-width or auto, font size and weight, radius, colors, shadow, padding, gap to the previous element, icon presence) so inconsistent variants are visible side by side. Diff the output by role: all primary buttons should match, all soft buttons should match.

Do not hard-code machine paths or credentials in these scripts; take base URL and account from arguments or environment.

## Platform details worth checking

- Use dynamic viewport units (`100dvh`), not `100vh`, for full-height layouts.
- Respect safe areas: bottom nav, FAB, bottom sheets and the auth card add `env(safe-area-inset-bottom)` padding.
- Bundle fonts locally (for example with a font package) rather than loading from a CDN, so the first paint and offline PWA behave.
- One global `:focus-visible` outline in the accent color; components do not remove it.
- Exactly one `h1` per page; the visible page title is that `h1`.
