# Screen recipes

Read when building a specific screen. These are patterns to adapt, not templates to copy. Rule ids are stable.

## Home / parent screen

- **[REC-1]** Order: page title; one alert bar if needed ([ALR-1], [ALR-2]); one hero card; a short quick-action list (at most 3 rows, one tap per row); link rows to the main destinations with capped count badges and trailing chevrons; grouped summary cards; a few recent rows with "See all".
- **[REC-2]** The hero card: label, one big number (display token), up to three round labeled actions (icon in a translucent circle, label below). It is the one place the accent gradient and a colored shadow are allowed, and it must pass [COL-6]. Loading shows an inline skeleton bar for the number only; failure shows a dash and the hero may fall back to a flat surface for unknown or error states, where its actions keep their contrast on that surface; the hero may be tappable and smooth-scroll to the section it summarizes.
- **[REC-3]** A home with an urgent, user-addressed state (a queue call) puts that state in the hero or the top alert and demotes everything else.

## Charts

- **[REC-4]** Colors come from tokens at runtime (no hex in chart code). Categorical series use the fixed palette ([COL-3]); good/bad bars follow the sign of the value only when [COL-7] allows it.
- **[REC-5]** Legend at the bottom with point-style markers, hidden when there are many series; grid lines only on the value axis; small bar corner radius; values are readable without hover: tap shows the exact formatted value on touch, and series of about 12 points or fewer show value labels.
- **[REC-6]** Every chart has an `aria-label` and a toggle to a table view on the same page. The chart box has `min-width: 0` and a token height. Empty or unknown data shows an empty state with a way back.

## Detail, history and search

- **[REC-7]** History is per-day grouped, filters live in the URL as removable chips plus Reset. A detail page of append-only data offers Share and Cancel (a reversing entry), not Edit.
- **[REC-8]** Search is a dedicated read-only page reached from the topbar: one field, grouped results with a capped count and "See all".
- **[REC-9]** Special-state markers are visible and consistent everywhere the state appears; a status stepper ([LIV-4]) shows multi-stage progress.

## Settings

- **[REC-10]** Grouped cards of link rows (icon tile, one-line title, chevron), each group with a short note. A row for a single value opens a sheet with just that field. Language is a Segmented control. Data export is a plain download link row. A quiet onboarding hint says how many settings remain; it never blocks.
- **[REC-11]** Settings may include a theme switch (system, light, dark) only when the project supports dark ([TOK-6]).

## Notifications

- **[REC-12]** A bell in the topbar with a capped count badge. The list is grouped per day in one card; each row has a type icon, a title (semibold only when unread), a body of up to 2 lines, the time at the top right and an unread dot. Money or values appear only inside the text.

## Period and closing flows

- **[REC-13]** A closing or committing page shows a full summary first, then the action ([CNF-2]). Allocation steps follow [AMT-4].
- **[REC-14]** A closed period is read-only; late items are recorded in the current period with their original date and a "late" marker.

## Platform and shell

- **[REC-15]** One pull-to-refresh, in the shell only: active when scrolled to the very top, passive touch listeners, a distance threshold (about 70px), states pull, ready and busy announced through an `aria-live` label.
- **[REC-16]** A small localStorage hint decides which skeleton to draw while the session loads (shell if previously signed in, auth layout otherwise).
- **[REC-17]** PWA: standalone display, theme and background colors matched to brand tokens, regular and maskable icons, manifest shortcuts for the top actions. Never cache authenticated API routes. A brand color change updates the manifest too.
- **[REC-18]** Symbols such as the multiplication sign and the middle dot must render correctly; check the file encoding.
