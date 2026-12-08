# Mobile-first patterns

## Layout and navigation

- Design at about 360px first. Wide screens: left navigation rail and content capped around 720px.
- Bottom bar on phones (only destinations that exist), rounded top corners; side rail on desktop. A central quick-action "+" only once the action exists.
- Content distance to the bottom bar is uniform on every page, including pages with a FAB (the FAB must not cover the last content).
- Distance from the topbar to first content equals the main padding; invisible helper elements (pull-to-refresh) must not add a gap.
- Odd item in a 2-column grid spans full width; never leave one hanging alone.
- One section title is never used twice on a page.
- Grids use `minmax(0, 1fr)`; flex/grid children get `min-width: 0`.

## Thumb zone

Controls touched while typing or choosing go at the bottom: search field, close button, the sheet's main action. A searchable picker puts the list on top and search plus close at the bottom; it is full height until the search is tapped, then follows content and sticks above the keyboard.

## Sheets and the keyboard

- One shared `Sheet` component for everything; never build your own.
- It tracks the on-screen keyboard (visualViewport inset), raises above it, and scrolls the focused field to center.
- Max height is viewport minus keyboard. When content touches the top, the sheet becomes full-screen (no radius). A short sheet sticks to the bottom with rounded top corners.
- Provide a dev mock keyboard toggle (e.g. `?kb=1`), since DevTools emulation shows no keyboard.
- Select fields open as a choice sheet over a scrim with the close button in the thumb zone. Search appears only for more than 7 options.

## Choosing the input control

Principle: **pick > tap > stepper > type.**

| Data | Control |
| --- | --- |
| 2-4 short options | Segmented |
| 5-7 options | select or single-choice chips |
| More than 7, or needs search | picker sheet with search |
| Small bounded number (day 1-31, hour 0-23) | tap grid in a sheet |
| Small whole count | Stepper with min/max, typing still allowed |
| Percent / threshold | preset chips plus stepper |
| Money amount | prefixed field with thousands separators, quick chips, an "All / Remaining" button when a sensible limit exists, accepts k/m abbreviations |
| Date | Today/Yesterday chips plus picker, default today |
| Month | month stepper (‹ May 2026 ›) |
| Short free text | field with history suggestions; counter only near the limit |
| Yes/no | Switch (one shared component) |
| Password | show/hide button with `aria-pressed` |
| Search | `type=search` with clear button, same everywhere |

General: smart defaults (today, last value, the only choice auto-filled), limits visible in the control, common case in one tap. Values sent to the API stay plain; only the way of choosing changes.

## Fields

- Floating label: centered when empty, moves up and shrinks on focus or when filled. Date/select/prefix fields sit label-up always.
- Value uses the body size, regular weight. Focus: accent border plus soft ring. Error: red border plus message under the field, no extra icon. Disabled: dimmed.
- Validate locally before the server so users never see raw server messages like "items.0.tokens minimal 1".
- Spacing between fields uses one token.

## Rows, cards and lists

- One shared row/card pattern per role. Single-line rows: left text ellipsis, right number never shrinks, title may take 2 lines only inside the main cell.
- Do not stack decoration on a row. Title, amount plus percent, bar is enough.
- Group long lists per day (Today / Yesterday / date) with a day heading.
- Pagination buttons scroll to top. Filters live in the URL, shown as removable chips plus Reset.
- Wide tables live in a horizontal scroll container with a sticky first column, only on detail pages.

## Feedback and actions

- After a save: toast with Undo when reversible; transfers or irreversible actions get a toast without Undo.
- Destructive actions always confirm. Prefer reversal entries or archiving over deletion when data integrity matters.
- Disable buttons while processing; never allow double submit.
- Shortcuts (quick paths to the likely action) only fill in initial values and open an existing sheet; they never save by themselves, never make money/destructive decisions, and at most one per card.
- Notification links and shortcuts must point to existing routes.

## Login / hero screens

Brand on the accent gradient, large brand and tagline, form as a bottom sheet (floating card at 640px and up). Simple modern, not busy. Its skeleton mimics this structure.

## PWA / app shell

Standalone display, theme and background color matched to brand tokens, regular plus maskable icons. Changing brand color means updating these too. One pull-to-refresh, in the shell only.

## Additional patterns (synced from the source project)

- **Auth skeleton hint:** while the session loads, a small localStorage hint decides which skeleton to draw (app shell if previously signed in, auth layout otherwise), so the first paint is never the wrong frame.
- **History/log first:** if the product's core is history, every related page has a short path to it, and the log is easy to open and read.
- **Special-state markers** (late, backdated, loan, extra, covered) are visible and consistent everywhere they appear.
- **Append-only data:** when records cannot be edited, the detail page offers Share and Cancel (a reversing entry), not Edit.
- **Error on fields:** red border plus a message under the field, no extra icon (supersedes an older rule that added an icon).
- **Sort by urgency:** lists put overdue/unpaid first, and the home screen shows the count.
- **Day headings** on history lists (Today / Yesterday / date).
