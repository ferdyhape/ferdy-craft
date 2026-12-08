# States, long text and verification

Read when handling loading, empty, error, live or offline conditions, and before declaring a screen done. Rule ids are stable.

## Page states

- **[STA-1]** Empty: an empty-state component with icon, one sentence and an action (compact variant inside a section). Never just a hint line, never NaN or undefined.
- **[STA-2]** The empty-state action must lead somewhere real: create flow if one exists; otherwise a link to where the data comes from, a refresh, or a clear explanation with a route. Never a dead button.
- **[STA-3]** Error: an error component with a "Try again" button. A 404 detail shows a clear message, a 401 leads to sign-in.
- **[STA-4]** An empty filter result gets its own message plus "Reset filters".
- **[STA-5]** Honest values: zero shows 0, unknown shows a dash, a failed hero number shows a dash (never 0), an empty section keeps its frame.
- **[STA-6]** System pages (404, 403, 500, offline) share one shell: large code, title, one sentence, actions. Wrap the app in an error boundary that renders the same shell.

## Skeletons

- **[SKL-1]** A skeleton follows the real content's shape (columns, icons, buttons, thickness), built from the real layout classes. The root is `role="status"` with `aria-busy` and a label.
- **[SKL-2]** One page, one skeleton. Hold it until every query that forms the layout is done. No skeleton A then skeleton B, no sections that fill in later, no generic frame before the page's own frame.
- **[SKL-3]** If the real title is already shown, the skeleton does not draw its own. A data-dependent title uses neutral text while loading.
- **[SKL-7]** A page with no asynchronous data (static settings, about) renders immediately with no skeleton.
- **[SKL-4]** First boot: resolve the route from the URL synchronously and render that page's own skeleton inside the shell at first paint. Content that data decides (hero or empty state) may differ from the skeleton; that is accepted. The boot must never leave a blank screen.
- **[SKL-5]** Every new page ships its own skeleton; every layout change updates it. Do not lazy-load pages that have their own skeleton.
- **[SKL-6]** Stagger animation limited to 6 steps; animated elements never cover the navigation; everything off under reduced motion.

## Live and offline states

- **[LIV-1]** A live value (queue position, status) shows when it was last updated and updates in place without moving focus or scrolling. Announce meaningful changes politely (`aria-live="polite"`); only action-required changes use [ALR-2].
- **[LIV-2]** Pause polling when the page is hidden. Back off after failures (double the interval up to a maximum). Show a quiet "reconnecting" marker after 2 consecutive failures and the error state only when it persists (example: about 30 seconds or 5 failures). Name these as constants ([TOK-7]).
- **[LIV-3]** Offline with cached data: show the cached content with a "last updated" time and an offline marker; disable actions that need the network and say why. Offline with nothing cached shows the offline system page.
- **[LIV-4]** A multi-stage status (waiting, called, in progress, done) uses a status stepper: the current step is marked by shape and text, past steps are checked, future steps are muted; never color alone.

## Long and hostile text

- **[TXT-1]** Every user-supplied string must survive 100+ characters and unbroken words: `overflow-wrap: anywhere`, `min-width: 0` on flex and grid children.
- **[TXT-2]** Titles at most 2 lines with an ellipsis; hero titles and detail values are limited to 2 lines with the full text in a detail section that may wrap.
- **[TXT-3]** Amounts are `white-space: nowrap`, right-aligned, never overlapping the label.
- **[TXT-4]** A chart legend with many series is truncated or hidden. HTML inside user text renders as text.

## Stress scenarios

Run the applicable ones on every page. Seed a dedicated stress dataset and a realistic dataset (months of plausible data) and an empty account; never run seeders against production.

| ID | Scenario |
| --- | --- |
| S1 | 200-300 character text in every user-text field |
| S2 | 120+ character word, URL, emoji, RTL, accents, HTML tags |
| S3 | Huge value, 1, zero, negative |
| S4 | 600+ records, 50+ entities, 100+ notifications; the parent still summarizes |
| S5 | Brand-new empty account |
| S6 | 1, 3, 5 items in grids |
| S7 | 320, 360, 412, 768, 1280+ px with no clipping or horizontal scroll |
| S8 | Large font size |
| S9 | Dark theme and contrast, when supported |
| S10 | Slow or failed network, 401/403/404/422/500 |
| S11 | Invalid ids and query params in the URL |
| S12 | Double click, double submit, back/forward spam, refresh mid-action |
| S13 | Extreme form input: empty, spaces, 1000 characters, letters in number fields, bad dates, pasted text |
| S14 | Filters and search with special characters and no results |
| S15 | Notification badge at its cap stays in its frame |
| S16 | Keyboard only and screen reader; Esc closes, focus returns |
| S17 | Boundary dates: month and year change, 29-31, time zones |
| S18 | Long history (12+ periods) stays compact on the parent |

## Verification

- **[VER-1]** Open at about 360px and look at a screenshot. Check skeletons by holding the fetch. Run type check, lint and tests. Report only what was actually seen or tested; list what was not verified (real-phone keyboard, focus return, screen reader, dark mode).
- **[VER-2]** If the preview browser cannot open `file://`, serve the folder with a local static server (`python3 -m http.server`) or use headless Chromium screenshots.
- **[VER-3]** Dev and demo state switches (`?state=empty|error|loading|...`) are allowed only in dev or demo builds, hidden in production, and listed in `profile.md` under Dev tools. They are not an override.
- **[VER-4]** Keep an automated audit script (for example Playwright) and run it per seeded account and per width (320, 360, 412, 768, 1280). Crawl from seed routes through internal links, one visit per route pattern, capped around 40. Flag per page: horizontal overflow; interactive elements under the minimum touch size with no pseudo-element hit area (toggle and segmented buttons are the common offenders); controls with no accessible name; text overflowing without an ellipsis; the `h1` count; console errors and API responses of 400 or above.
- **[VER-5]** A second script prints a style signature of every button per page (height, full or auto width, font, radius, colors, shadow, padding, gap to the previous element, icon) so inconsistent variants show side by side. All primary buttons should match; all soft buttons should match.
- **[VER-6]** Audit scripts take base URL and account from arguments or environment; never hard-code machine paths or credentials.
- **[VER-7]** When auditing, give each cell a status with evidence (grep result, file and line, or "screenshot 360px /route"). Never mark passed without evidence. Re-read the source rule before checking it.
