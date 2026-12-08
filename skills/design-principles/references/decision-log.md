# Decision log (the "why")

Each entry: **rule**, **why** (Ferdy's reasoning or reaction), **origin**. Append new decisions here whenever Ferdy corrects a design or states a preference. Do not rewrite old entries; supersede them with a new dated one.

Format:

```
## YYYY-MM-DD · short title
Rule: ...
Why: ...
Origin: project / quote / feedback
```

---

## Seed entries (from Kantong Ajaib, 2026-12)

## No generic look
Rule: take structure and hierarchy from references, never their gradients, frosted glass or uniform cards.
Why: those are what make an interface look like AI slop.
Origin: Kantong Ajaib design system, decisions #95, #96.

## Never cram a page
Rule: parent shows only the important summary; everything else goes to a detail page.
Why: repeated feedback "too cramped" (settings icons, log rows, Savings rows at 360px). Owner made it a permanent principle.
Origin: #108, #137.

## Neutral base, limited accents
Rule: neutral plus one accent; six fixed pastel hues for entity icons; semantic colors only for meaning.
Why: "need variety but not busy".
Origin: #132.

## Simple modern, not simple dated
Rule: login and hero screens can be attractive but stay token-faithful; too busy is wrong, plain is also wrong.
Why: owner revised "too busy" to "simple modern, not simple old".
Origin: #119.

## Static first, options later
Rule: do not build appearance options (theme, font, density, radius, accent) until the base design matches the intended look.
Why: owner removed them to reach similarity with references first.
Origin: #101.

## Typing is the last resort
Rule: pick > tap > stepper > type. Choose the control by data type.
Why: owner audited 47 inputs and did not want everything forced into text boxes.
Origin: #145.

## Skeleton mirrors the page
Rule: per-page skeletons that imitate real layout; one skeleton per page; no double skeleton.
Why: generic skeleton frames looked wrong and flickered between layouts.
Origin: #119, #125.

## Back button shows origin
Rule: the back link names the page the user came from, with a fallback parent for direct links.
Why: owner decision; going to Notifications from Allotment shows "‹ Allotment".
Origin: #131. Note: #173 later hid the back button behind SHOW_BACK_LINK = false as an owner experiment; the rule stands whenever the button is shown.

## Shortcuts fill, never decide
Rule: a shortcut opens an existing sheet with initial values; money and destructive decisions stay with the user, always a confirmation.
Why: avoid silent money movement and double paths around business rules.
Origin: #161.

## Test by looking, report honestly
Rule: check at 360px with screenshots and extreme data; report only what was seen or tested.
Why: owner does not accept "done" without evidence.
Origin: design system "How to check", checklist protocols.

## Buttons look like buttons
Rule: shape plus short verb; underlined text actions are forbidden; buttons never touch the element above.
Why: owner feedback on cramped chips and link-style actions.
Origin: #124, #141, #144.

## Typography proportion
Rule: not everything bold; one focal point; at most 2-3 weights per view.
Why: "if everything is highlighted, nothing stands out".
Origin: #138.

## 2026-12-08 · Sync from Kantong Ajaib rule catalog
Rule: page title component with accent line (#173); one shared Switch (#128); alert bar for urgent state and count badges (#143); error shown without icon (#166, supersedes #126 icon); onboarding card in settings (#117); service worker never caches API routes (#133).
Why: gaps found when comparing this skill against the source project's UI compliance checklist rule catalog; source unchanged since 2026-12-04.
Origin: docs/development/ui-compliance-checklist.md section 3, docs/architecture/04-design-system.md sections 7.

## 2026-12-08 · Deep sync from Kantong Ajaib components and revision log
Rule: whole-row tap areas (#142), automatic success toasts and aria-busy buttons (#156), stack-safe sheets with scroll lock (#153, #170, #219), bottom-anchored searchable picker (#159, #169), search threshold constant (#171), amount fields with expressions and locale-aware paste (#167), context-aware central action, realistic plus stress seed accounts (#172), real-phone testing gaps stated explicitly.
Why: first sync only covered the design doc and checklists; reading ui.tsx, Shell.tsx, index.css and revision-log #125-#219 surfaced more rules. Also corrected: the back button is currently hidden by an owner experiment (#173); the notification badge cap differs between docs (99+) and code (9+), so the skill says "cap the number".
Origin: frontend/src/components/ui.tsx, frontend/src/app/Shell.tsx, docs/development/revision-log.md.

## 2026-12-08 · Third sync: feature pages, CSS and component internals
Rule: home screen anatomy (alert, hero with round actions, 3-row quick list, link rows, summaries); the hero is the only gradient surface; hero failure shows a dash not zero; alert dismissal lasts one session; charts read token colors at runtime and offer a table view; one shared system-page shell; skeletons reuse real layout classes; pull-to-refresh only at scroll top; single replacing toast with two actions.
Why: derived by reading HomePage, ReportsPage, SystemPage, Skeletons, Toast, PullToRefresh and the hero CSS; source still at 2e248f6 (2026-12-04), so these were gaps in coverage, not new decisions.
Origin: frontend/src features and components.

## 2026-12-08 · Fourth sync: forms, confirmations, settings, formatting
Rule: busy and disabled submit buttons with progressive labels; server-requested confirmation implemented once as a hook; in-place delete confirmation (no browser dialogs); live running-total status in allocation steps; auth screen conventions; settings as grouped link rows with one-field sheets; locale rules in one table; ISO storage with Intl display; tone() tints via color-mix.
Why: read RecordSheet, ReminderGate, SettingsPage, AuthPages, LoginPage, format.ts, theme.ts and Icon.tsx; source still at 2e248f6 (2026-12-04).
Origin: frontend/src features, lib and components.

## 2026-12-08 · Fifth sync: audit scripts and platform details
Rule: automated audit scans (overflow, small targets, missing names, text overflow, h1 count, console and API errors) across five widths and three seeded accounts; button style signature per page; dvh and safe-area insets; local fonts; one h1 per page.
Why: read e2e/ui-audit.mjs, e2e/btn-audit.mjs and the base of index.css. Source still at 2e248f6 (2026-12-04); this pass added little beyond what earlier passes covered.
Origin: frontend/e2e, frontend/src/styles/index.css.

## 2026-12-08 · Sixth sync: archive, irreversible actions, dependent fields
Rule: archive/restore icon pattern with collapsed archived list; irreversible action label and hint conventions; allocation forms recompute maxima; dependent selects fall back to a valid option; swap only when valid.
Why: read SavingsPage, PeriodClosePage, NeedsPage and NeedDetailPage. Source still at 2e248f6 (2026-12-04); only these small patterns were new.
Origin: frontend/src/features/pockets, period, needs.
