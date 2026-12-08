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

## Component-level patterns (synced from the source code and revision log)

- **Whole row is tappable:** a title link inside a row stretches its hit area over the entire row (pseudo-element), while real buttons or links inside the row stay on top.
- **Touch targets without visual change:** small links, chips and round buttons reach 44px through a pseudo-element hit area; do not enlarge the visual. Small text uses a size token, never the browser default.
- **Success feedback is automatic:** every mutation declares a success message once; a central toast provider shows it. Buttons that are processing set `aria-busy` and show a spinner. A toast may carry a second action next to Undo (for example "+1 again").
- **Sheets:** content columns use `minmax(0, 1fr)` and no horizontal overflow (test many sheets at 360px). Stacked sheets are allowed; Esc closes only the topmost. Open sheets lock page scroll (counted, safe for stacking) and use `overscroll-behavior: contain`.
- **Searchable picker:** fixed height so it does not shrink as results narrow; list, title and search anchor to the bottom; on a phone it follows the visual viewport when the keyboard opens and does not auto-scroll the search field. Search appears above a single named threshold constant (for example 7 options), with an explicit override per field.
- **Amount fields do the math:** accept expressions (`25000+15000`) and unit abbreviations (k, m, locale variants), show the result under the field (`= Rp 40.000`) while sending a plain integer, reject negative results. Pasting a formatted amount (`Rp 1.250.000,00`) parses to the right integer. Quick chips appear on focus. Do not add a separate Paste button.
- **Context-aware primary action:** the central "+" opens the same sheet with a preset that depends on the current page (for example a transfer on the savings page). It remains one component, not several forms.
- **Search page:** a dedicated read-only search reached from the topbar; one field, grouped results with a capped count and "See all".
- **Month stepper** shows a "This month" chip whenever the selected month is not the current one.
- **Entity creation shortcut:** creating a related entity from inside a sheet opens the existing form in a stacked sheet and selects the result on return; the entity stays managed on its own page.
- **PWA shortcuts:** the manifest can expose shortcuts (for example "Record token"); they require reinstalling the PWA to appear.
- **Encoding:** check that symbols such as the multiplication sign and middle dot render correctly (a past commit shipped mojibake).

## Testing aids

- Keep **two seeded accounts**: a stress account (extreme data) and a realistic account (months of plausible data) so layouts are judged on believable content, not only on extremes. Never run seeders against production.
- Keep a repeatable **browser audit script** (for example Playwright) that scans for small touch targets, inconsistent buttons and row lines.
- State explicitly what was **not** tested on a real phone (keyboard behavior, PWA shortcuts, scroll lock); the source project records this per change.
- Iterate visibly: the source topbar went through eight versions. Record why a version was kept or dropped in the decision log instead of silently overwriting.

## Screen anatomy and component recipes (synced from feature pages, CSS and components)

**Home / parent screen order**
1. Page title.
2. Dismissible alert bar for the most urgent state (dismissal remembered per browser session via sessionStorage, not forever).
3. One hero card: label, big number, and up to three round labeled actions (icon in a translucent circle, label below). This hero is the one place the accent gradient and a colored shadow are allowed.
4. A short quick-action list (at most 3 rows) with a one-tap action per row.
5. Link rows to the main destinations, with count badges (cap the number) and a trailing chevron.
6. Grouped summary cards (for example pocket groups), then a few recent rows with "See all".

**Hero number states:** loading shows an inline skeleton bar for the number only; failed shows a dash, never 0; the hero itself can be tappable and smooth-scroll to the section it summarizes.

**Charts**
- Read colors from CSS tokens at runtime; no hex in chart code. Categorical series use the fixed palette; good/bad bars follow the sign of the value.
- Legend at the bottom with point-style markers; hide the legend when there are many series (for example more than 8). Grid lines only on the value axis. Bars get a small corner radius.
- Tooltips show the exact formatted value. Every chart has an `aria-label` and a toggle to a table view (the table lives on the detail page).
- Chart box has `min-width: 0` and a token height. An unknown section or empty data shows an empty state with a way back, not a blank chart.

**System pages (404, 403, 500, offline):** one shared shell with a large code, a title, one sentence and the actions. Never one-off layouts per error. Wrap the app in an error boundary that renders the same shell.

**Skeleton implementation:** skeleton pieces reuse the real layout classes (hero, section head, row list with options for icon, sub-line, amount, trailing button, link) so shape matches exactly. The root is `role="status"` with `aria-busy` and a label.

**Pull-to-refresh:** only active when the page is scrolled to the very top, passive touch listeners, a distance threshold (about 70px), states pull / ready / busy announced through an `aria-live` label, one instance in the shell.

**Toast:** one toast at a time (a new one replaces the old), auto-dismiss after about 6 seconds, `role="status"`, up to two actions (extra plus Undo), actions close the toast.

**Quick links row:** a navigation block of shortcut links on the home screen, labeled for assistive tech.

## Forms, confirmation flows, formatting and settings (fourth sync)

**Submit buttons**
- While pending: `aria-busy` plus `disabled`, and the label may change to a progressive verb ("Checking...").
- Also disabled while the form is known-invalid (password mismatch, OTP not 6 digits). Show the mismatch message under the field, not only a disabled button.

**Confirmation flows**
- **Server-requested confirmation:** when the server answers that a decision needs confirming (conflict status with a payload), show a dialog sheet summarizing the numbers (before, after, affected items), then repeat the same action with a confirm flag. Primary "Proceed", soft "Change". Implement once as a hook, not per page.
- **Delete / destructive:** the sheet content swaps in place to a confirmation view with a danger-styled wide button; no separate browser `confirm()` dialogs.
- **Multi-step sheet:** step 2 may demand an exact allocation (for example covering a shortfall). Show a live "filled X of Y" status that stays a hint when exact and turns into an error when not; each row has a max and an "All" fill button; side effects (borrowing) are announced in a status line before saving.

**Auth screens**
- Branded hero (brand, language switch, tagline) above a form card. Correct `autoComplete` (`username`, `current-password`, `new-password`), `enterKeyHint` (next on the email field, go on the last), password reveal, errors with `role="alert"`.
- Verification code flow: resend button replaced by a countdown ("Resend in 42s"), unverified login redirects to the code screen.

**Settings screen**
- Grouped cards of link rows (icon tile, one-line title, chevron), each group with a short note. A row for a single value opens a sheet containing just that field. Language is a Segmented control. Data export is a plain download link row. A quiet onboarding hint tells how many settings remain.

**Formatting and locale**
- One table of locale rules (thousands and decimal separators, compact-number abbreviations, multiplier suffixes accepted in input). Adding a language means one table entry plus one translation file.
- Store dates as ISO (`YYYY-MM-DD`, `YYYY-MM`), display through `Intl` with the active locale. "Today" is computed in local time, not UTC.
- Labels are composed from named parts, never concatenated sentences, so both languages stay grammatical. Error codes from the API map to translated catalog keys.

**Color and icons in code**
- A `tone(color)` helper sets a CSS variable for the accent and derives the pastel tint with `color-mix` (about 16%), so tints stay correct in dark mode automatically.
- Icons are one simple line-icon set (stroke style), decorative by default; a text label or `aria-label` always accompanies them.

## Archive, irreversible actions and dependent fields (sixth sync)

- **Archive / restore:** an icon button per row whose `aria-label` names the item ("Archive Coffee"); archived rows are dimmed and live in a collapsed `<details>` at the bottom with a count chip. Restore uses the same position and the symmetric icon. Nothing is permanently deleted when history depends on it.
- **Irreversible actions:** the button label includes what it acts on ("Close December 2026"), a plain hint under it says it cannot be undone, and when the action is not yet allowed a hint says why and when it becomes possible (with the date). The button is disabled while blocked or processing.
- **Allocation forms:** each field's maximum is recomputed from what is still unallocated (remaining plus its own current value); an "All left" fill button and a "Split evenly" chip (only when there is more than one target and something to split); an over-allocation error appears on the fields.
- **Dependent selects:** destination options are filtered by what the source allows (the UI mirrors the rules for convenience, the server remains the guard). When the source changes, the destination falls back to the first valid option instead of keeping a stale value. A "Swap" chip appears only when the reverse move is valid.
- **Not-found detail:** a missing entity id renders an empty state with a clear way back, never a blank page.
