---
name: design-principles
description: Ferdy's personal design principles and rules for UI/UX of mobile apps and mobile-first web apps (React, Flutter, plain HTML, any stack). Use whenever designing, building, reviewing or restyling screens, components, layouts, forms, navigation, empty/loading/error/live states, design tokens or a design system, even if the user only says "buat halaman", "bikin UI", "tampilan", "biar nggak AI slop", "rapikan layout", "review desain". Encodes principles (not a fixed palette or style) so output never looks like generic AI-generated UI.
---

# Ferdy's Design Principles

Ferdy's **principles and rules**, not a fixed look: colors, fonts and radii are chosen per project. What carries over is how to decide and what to refuse.

North star: **the screen must not look like AI slop.** Slop is generic, uniform, decorated for its own sake, with every element shouting. Good is a clear hierarchy, honest data, one focal point and restraint.

Every rule has a stable id (`[TOK-1]`, `[ALR-2]`, ...) in the reference files. The 12 core rules below have ids `CORE-1..12`. Project overrides cite these ids.

## How to use this skill

0. **Check the project for `.design-principles/`.** If present, read its `profile.md`, `tokens.md` and `overrides.md` first; active overrides win over this skill inside their scope. If absent, see [references/project-overrides.md](references/project-overrides.md) for when to scaffold it.
1. Read [references/foundations.md](references/foundations.md) (always), then only the files the task needs:

| Task | Read |
| --- | --- |
| Pages, layout, navigation, alerts, rows, buttons | [structure.md](references/structure.md) |
| Forms, fields, amounts, sheets, keyboard, confirmations, feedback, auth | [inputs-and-sheets.md](references/inputs-and-sheets.md) |
| Empty, loading, error, live and offline states, long text, stress tests, verification | [states-and-verification.md](references/states-and-verification.md) |
| A specific screen (home, hero, chart, settings, notifications, closing flow, PWA) | [recipes.md](references/recipes.md) |
| Reviewing or self-checking output | [anti-slop.md](references/anti-slop.md) |
| Project deviations and extensions | [project-overrides.md](references/project-overrides.md) |
| Why a rule exists, or recording a new general preference | [decision-log.md](references/decision-log.md) |

   A full new app typically needs foundations, structure, inputs-and-sheets and states-and-verification, then recipes for specific screens and anti-slop for the final self-review; a single screen needs foundations plus one or two files.
2. Establish tokens first ([TOK-1]) before writing any screen.
3. Build, then run [anti-slop.md](references/anti-slop.md) and the verification rules ([VER-1]). Report only what you actually saw or tested, and list what you did not verify.
4. If a rule must be broken, ask first. (Supporting a dark theme and dev-only state switches are facts in `profile.md`, not deviations.) In a project, record the answer in `.design-principles/overrides.md`; for a general preference, append it to the decision log.
5. If two rules seem to conflict, the more specific rule wins; if still unclear, ask and record the answer.

## The 12 core rules

1. **[CORE-1]** **One focal point per screen.** Main number or status first, main action second, 3-4 rows or one chart third, a "See all" link last. If everything is emphasized, nothing is. ([IA-1], [TYP-3])
2. **[CORE-2]** **Parent is brief, detail is complete.** Never cram a page or card until it feels cramped. ([IA-2], [IA-3])
3. **[CORE-3]** **Color belongs on the data, not on the frame.** Neutral base plus one accent; semantic colors only for meaning; color is never the only indicator. ([COL-1], [COL-2], [COL-5])
4. **[CORE-4]** **Everything through tokens.** No raw hex, px, weights, z-index or seconds in components. If the scale is not enough, add a token first. ([TOK-1], [TOK-2], [TOK-3])
5. **[CORE-5]** **One style per role.** Do not invent a new button, row or chip variant when one exists. ([ROW-6])
6. **[CORE-6]** **Numbers are typography.** Large tabular figures, right-aligned, one display size for the hero number. ([TYP-4], [TOK-4])
7. **[CORE-7]** **Choose the control by data type; typing is the last resort.** Pick, then tap, then stepper, then type. ([INP-1])
8. **[CORE-8]** **Thumb zone and touch.** Controls used while typing or choosing sit at the bottom; every target is at least 44px, including segmented and toggle buttons. ([SHT-4], [BTN-3])
9. **[CORE-9]** **Honest states.** Zero is 0, unknown is a dash, empty sections keep a frame, failures offer retry, skeletons mimic the real layout, and an urgent state is unmissable without relying on color. ([STA-5], [SKL-1], [ALR-2])
10. **[CORE-10]** **Product vocabulary.** Use the domain's own terms, never "Items", "Records" or "Data". ([VOC-1])
11. **[CORE-11]** **Text is hostile.** User text can be 300 characters or one unbroken word; the layout must survive it. ([TXT-1])
12. **[CORE-12]** **Verify by looking.** At 360px, with extreme data, keyboard open, failed network; never claim done from code alone. ([VER-1])

## Project overrides in short

- Precedence: the user's explicit instruction, then active entries in `.design-principles/overrides.md` inside their scope, then this skill.
- Never deviate silently. If the user asks for something that contradicts a rule, do it, name the rule, and ask once whether to record an override. If no human is available to ask, record it as `proposed`. Never write an `active` override on your own.
- Reviews classify deviations as intentional (covered by an override), unexplained (a finding), expired or stale.
- Scaffold and validate with `python3 <skill-dir>/scripts/dp.py init` and `check`, run from the project root.

## Output etiquette

- Ferdy chats in Indonesian; reply in his language. Anything committed to a repo follows the project's language rule (default English).
- UI strings go through i18n when the project has it; never hard-code user-facing text in components.
- Do not re-ask recorded decisions. Ask genuinely ambiguous product questions with the source context, a concrete example with real numbers, and the impact of each option.
- Work in small steps; explain non-obvious frontend code when Ferdy is learning the stack.
