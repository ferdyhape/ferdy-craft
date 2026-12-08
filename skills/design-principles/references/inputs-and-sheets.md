# Inputs, forms, sheets and feedback

Read when a screen takes input, opens a sheet, or confirms an action. Rule ids are stable.

## Choosing the control

- **[INP-1]** Choose the control by data type. Order: **pick > tap > stepper > type**. Typing is the last resort.
- **[INP-2]** Smart defaults (today, the last value, the only choice filled in), limits visible in the control (min/max, not only an error message), the common case in one tap. An ordinal value (mood, effort) may be prefilled only with a truly neutral midpoint; otherwise leave it empty and validate.
- **[INP-3]** Values sent to the API stay plain (numbers, ISO dates, ids). Only the way of choosing changes.

| Data | Control |
| --- | --- |
| 2-4 short options | Segmented |
| 5-7 options | native select or single-choice chips |
| More than 7 options, or needs search | picker sheet with search |
| Small bounded number (day 1-31, hour 0-23) | tap grid in a sheet |
| Small whole count | Stepper with min and max; typing still allowed |
| Measured quantity (distance, duration, weight) | see [INP-5] |
| Percent or threshold | preset chips plus stepper |
| Currency amount | see [AMT-1] |
| Date | "Today / Yesterday" chips plus picker, default today |
| Month | month stepper with a "This month" chip when another month is selected |
| Short free text | field with history suggestions; counter only near the limit |
| Yes / no | the single shared Switch component |
| Password | show/hide button with `aria-pressed` |
| Search | `type=search` with a clear button, identical everywhere |

- **[INP-4]** Use `inputMode` deliberately: `numeric` for integers, `decimal` for decimals, `text` for fields that accept expressions or abbreviations (add a live preview line). Set `enterKeyHint` (`next`, `go`, `search`) and `autoComplete`.
- **[INP-5]** Measured quantities that are not money: a Stepper with a sensible step and a visible unit suffix, typing allowed; preset chips from recent values; compound values: duration in whole minutes is a single minutes Stepper, duration where seconds matter is a two-part `mm:ss` field; derived values (pace, total) shown as a hint line under the field. Units are always visible.

## Fields

- **[FLD-1]** One label style per form. Floating labels only when every field in the form is a plain text or amount field. If the form mixes steppers, chips, segmented controls, selects or date fields, use always-up labels everywhere.
- **[FLD-2]** The typed value uses the body size, regular weight. Focus: accent border plus soft ring. Error: red border plus a message under the field, no extra icon. Disabled: dimmed.
- **[FLD-3]** Validate locally before the server so users never see raw server messages. Errors name the field, say what is wrong, and appear under it.
- **[FLD-4]** Do not repeat a field label that equals the sheet title. Spacing between fields uses one token.
- **[FLD-5]** A select opens a choice sheet over a scrim (same style everywhere), close button in the thumb zone. Search appears only above a single named threshold (example: 7 options) with an explicit per-field override.
- **[FLD-6]** Dependent selects: when the source changes, the dependent field falls back to the first valid option instead of keeping a stale value. Offer a "Swap" chip only when the reverse move is valid.

## Amount fields

- **[AMT-1]** Show thousands separators, send a plain number. Prefix with the currency symbol.
- **[AMT-2]** Accept expressions (`25000+15000`) and locale abbreviations (k, m, locale variants); show the result under the field (`= 40,000`), reject negative results. Pasting a formatted amount parses correctly (`1.250.000,00`). Do not add a separate Paste button.
- **[AMT-3]** Quick chips live in a reserved row so showing them never shifts the layout ([PHI-4]); hide them with `visibility`, not `display`. They are shown while the field or the chips are in use, and tapping a chip must not hide them (a tap blurs the input). When a sensible limit exists add an "All" or "Remaining" fill button and cap the value at the limit.
- **[AMT-4]** Allocation forms: each field's maximum is recomputed from what is still unallocated; show a live "filled X of Y" status that is a hint when exact and an error when not; offer "All left" and "Split evenly" (only with more than one target and something to split).

## Sheets and the keyboard

- **[SHT-1]** One shared Sheet component; never build your own. Stacked sheets are allowed; Esc closes only the topmost.
- **[SHT-2]** (Minimum implementation: a full-screen class when content touches the top, plus a keyboard inset variable.) The sheet follows the on-screen keyboard (visual viewport inset), raises above it and scrolls the focused field to the center. Maximum height is the viewport minus the keyboard; when content touches the top the sheet becomes full-screen (no radius). A short sheet sticks to the bottom with rounded top corners.
- **[SHT-3]** Open sheets lock page scroll (counted, safe for stacking) and use `overscroll-behavior: contain`. Sheet content uses `minmax(0, 1fr)` columns with no horizontal overflow.
- **[SHT-4]** Thumb zone: controls touched while typing or choosing (search, close, the main action) sit at the bottom. If a sheet holds both a choice list and a text field, the main action stays at the very bottom, the search sits directly above it, and the list scrolls above both.
- **[SHT-5]** Searchable picker: fixed height so it does not shrink as results narrow; list, title and search anchored to the bottom; on a phone it follows the visual viewport when the keyboard opens and does not auto-scroll the search field.
- **[SHT-8]** In a stacked sheet a picker follows [SHT-4] and [SHT-5], has its own close button, and Esc closes only the topmost layer.
- **[SHT-6]** Provide a dev mock keyboard (for example `?kb=1`) because browser device emulation shows no keyboard.
- **[SHT-7]** Creating a related entity from inside a sheet opens the existing form in a stacked sheet and selects the result on return.

## Feedback and confirmation

- **[FDB-1]** Every mutation declares its success message once; a central toast shows it. One toast at a time (a new one replaces the old), auto-dismiss around 6 seconds, `role="status"`, up to two actions (for example an extra action plus Undo).
- **[FDB-2]** Reversible saves offer Undo. For append-only data, Undo (right after saving, inside the toast window) and Cancel (later, from the detail page) both create a reversing entry; they differ only in timing, never in mechanism. Irreversible Irreversible or balance-moving actions use a toast without Undo.
- **[FDB-3]** Never allow double submit; disable while processing ([BTN-7]).
- **[CNF-1]** Delete: the sheet swaps in place to a confirmation view with a danger-styled button. No browser `confirm()` dialogs.
- **[CNF-6]** Archiving is reversible: when an Undo toast is offered it needs no confirmation; if you confirm in place anyway, use the primary style, never danger. Danger styling is for destroying data ([CNF-1]).
- **[CNF-2]** An irreversible action that is not a delete (closing a period, publishing, sending): confirm in place, the button label names the object and consequence ("Close December 2026"), a plain hint says it cannot be undone, the button uses the primary style (danger only if data is destroyed). If it is not yet allowed, show why and when it becomes possible, using a precondition the domain defines (for example a period can close only after it has ended) and its date; if the product defines no precondition, do not invent one.
- **[CNF-3]** When the server asks for confirmation (a conflict status with a payload), show a dialog summarizing the numbers (before, after, affected items) and repeat the same action with a confirm flag. Implement this once as a shared hook. Primary "Proceed", soft "Change".
- **[CNF-4]** A multi-step sheet that demands an exact allocation announces side effects (for example borrowing) in a status line before saving.
- **[CNF-5]** Shortcuts (a short path to the likely action) only fill initial values and open an existing sheet. They never save by themselves, never make money or destructive decisions, and at most one per card.

## Auth screens

- **[AUT-1]** Branded hero (brand, language switch, tagline) above a form card; bottom sheet style on phones, floating card at 640px and up.
- **[AUT-2]** Correct `autoComplete` (`username`, `current-password`, `new-password`), `enterKeyHint` (`next` then `go`), password reveal, errors with `role="alert"`. Mismatch messages appear under the field, not only as a disabled button.
- **[AUT-3]** Code verification: the resend button becomes a countdown ("Resend in 42s"); an unverified login redirects to the code screen.
