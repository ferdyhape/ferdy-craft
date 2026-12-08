# Structure: pages, layout, navigation, rows, buttons

Read when laying out screens or lists. Rule ids are stable.

## Information architecture

- **[IA-1]** Priority order on every screen: (1) the main number or status, (2) the main action, (3) the 3-4 latest rows or one chart, (4) a "See all" link. Everything else moves to a detail page.
- **[IA-2]** Never cram a page or card until it feels cramped. The parent shows the important summary; the detail page shows everything.
- **[IA-3]** A dedicated list page (all rooms, all runs, full history) is exempt from the parent limits: it groups rows ([ROW-7]), offers filters, and paginates or virtualizes beyond about 50 rows. Parent limits: a browse list shows at most 4 rows (3 for log-like lists), at most one chart, one summary section of at most 6 rows. A parent may combine one chart and one short list; a page whose focus is the chart is its own report page. A list the user must act on (overdue, pending) shows the top 3 plus a count and "See all".
- **[IA-4]** One page, one purpose. Two different purposes (a chart and an unrelated table) become two pages. The same data in two views (chart and table toggle) stays on one page.
- **[IA-5]** Wide tables, reasons, references, technical markers and long lists live only on the detail page, inside a horizontal scroll container with a sticky first column.
- **[IA-6]** Every parent has a clear link to its detail. Every detail page has its own skeleton and carries its state (filter, period) in the URL so it can be linked.
- **[IA-7]** Links go to the relevant entity page, not to a filtered list. A link that opens a filtered list is labeled "See ...".
- **[IA-8]** Reduce text: counts become round badges (capped, for example 9+, so they never leave their frame); urgent states follow [ALR-1] and [ALR-2].
- **[IA-9]** A missing entity id renders an empty state with a way back, never a blank page.

## Layout and navigation

- **[LAY-1]** Design at 360px first. On wide screens use a side rail and cap the content width (example: 720px).
- **[LAY-2]** Phones get a bottom bar with only destinations that exist; the central quick-action button appears only once that action exists and may open its sheet with a preset that depends on the current page.
- **[LAY-3]** Distance from the last content to the bottom bar is uniform on every page, including pages with a floating action button, which must not cover the last content.
- **[LAY-4]** The distance from the topbar to the first content equals the main padding; invisible helper elements must not add a gap.
- **[LAY-5]** An odd item in a 2-column grid spans the full width. Grid columns use `minmax(0, 1fr)`; flex and grid children get `min-width: 0`.
- **[LAY-6]** A section title is never used twice on a page.
- **[LAY-7]** At most one sticky element at the top (the topbar). A transient bar lives in the content flow or takes the topbar's slot; sticky layers never stack on each other. Layers come from named z-index tokens.
- **[LAY-8]** Navigating to a page starts at the top. A change only in the query (filter, page) does not scroll; the pager scrolls to the top itself.
- **[LAY-9]** Sub-pages show a back control naming the page the user came from, with a fallback parent for direct links. Build it behind one flag so it can be turned off.
- **[LAY-10]** One title component for all pages: title plus optional description, a short accent line above it, no icon and no box (they read as content).

## Alerts

- **[ALR-1]** An informational alert (overdue summary, notice) is dismissible, the dismissal remembered per browser session, not forever. Use `role="status"`.
- **[ALR-2]** An action-required alert (a patient is being called, a payment failed, a security issue) is **not** dismissible. It stays until the condition resolves, uses `role="alert"`, and is marked by icon, text and shape (border, weight), with color only as reinforcement.
- **[ALR-4]** When the urgent state belongs to the hero's own subject (a queue number being called), the hero carries it (changed label and marker) and a non-dismissible alert bar is optional; never two full alert treatments saying the same thing.
- **[ALR-3]** Show at most one alert bar at a time: the most urgent, with a count if several. Give it real padding; do not make it tight.

## Rows, cards and lists

- **[ROW-1]** A row representing one data item has a primary line: name plus value on one line.
- **[ROW-11]** A state that changes what a row means (cancelled, reversed, late) may show one short word in the meta line, paired with the marker icon and the muted token; it is text, not a chip.
- **[ROW-12]** Key status text (for example "Overdue 70 days") is never ellipsized. Budget meta copy for 360px (about 28-32 characters): shorten the copy, move detail to the detail page, or let the row take a second line.
- **[ROW-2]** A second line of meta (time, category, pace) is allowed only when it is needed to tell rows apart: one line, small, secondary ink, ellipsis. No chips on rows; markers are icons ([ICO-4]).
- **[ROW-3]** Single-line rows: the left text truncates with an ellipsis, the right value never shrinks. A title may take 2 lines only inside the main cell. Layered values in a detail are stacked and right-aligned.
- **[ROW-4]** Every card or row with a related page is tappable across its whole area (stretch the title link with a pseudo-element); real buttons inside the row stay on top.
- **[ROW-5]** Do not stack decoration on a row: title, value and an optional bar are enough.
- **[ROW-6]** One style per role: reuse the existing button, row, chip and card variants; do not create a new one when one fits.
- **[ROW-7]** Group long lists per day (Today, Yesterday, date). Sort by urgency where urgency exists (overdue first) and show the count on the home screen.
- **[ROW-8]** The hero card of a detail page has no progress bar; percent or target is plain text. A list row may show a bar when a target exists.
- **[ROW-9]** Archive instead of delete when history depends on the record; archived rows are muted using the muted token (never opacity on text), collapsed in a `<details>` with a count chip.

## Buttons and links

- **[BTN-1]** A button looks like a button: a shape plus a short verb ("Pay", "Transfer"). Underlined text as an action is forbidden.
- **[BTN-2]** Hierarchy: one primary per view; secondary (soft: surface, shadow, accent text); danger (always with confirmation). A trailing chevron only when the button navigates to another page. Actions that save or cancel carry no icon.
- **[BTN-3]** One line, never wraps; touch target at least the minimum token.
- **[BTN-4]** Buttons and chips never touch the element above: at least the chip or button gap token.
- **[BTN-5]** Round icon buttons only when the icon plus a label makes the meaning clear; icon-only needs an `aria-label`.
- **[BTN-6]** Disabled secondary: reduced opacity and no shadow. A disabled action that could be enabled states why next to it.
- **[BTN-8]** A screen may have no primary button when its hero's round actions carry the actions. "One primary per view" counts filled primary buttons in the content. Round hero actions are secondary-level controls and are not counted. The central quick-action of the bottom bar is a navigation-level control, also not counted; it may open the same sheet as a page's primary button.
- **[ROW-10]** A row that opens a sheet shows no chevron (a chevron means navigation, [BTN-2]); its label states the action. A row that opens another page shows a chevron.
- **[BTN-7]** While processing a button is `aria-busy` and disabled, and its label may become a progressive verb.
- **[LNK-1]** Links inside text use the accent color without a long underline. A full-row link shows a chevron and no underline. A link-styled button has no underline and is centered.
- **[LNK-2]** Notification links and shortcuts must point to routes that exist; check this whenever a route is added.
