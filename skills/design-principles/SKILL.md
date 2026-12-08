---
name: design-principles
description: Ferdy's personal design principles and rules for UI/UX of mobile apps and mobile-first web apps (React, Flutter, any stack). Use whenever designing, building, reviewing or restyling screens, components, layouts, forms, navigation, empty/loading/error states, design tokens or a design system, even if the user only says "buat halaman", "bikin UI", "tampilan", "biar nggak AI slop", "rapikan layout", "review desain". Encodes principles (not a fixed palette or style) so output never looks like generic AI-generated UI.
---

# Ferdy's Design Principles

These are Ferdy's **principles and rules**, distilled from the Kantong Ajaib project (design system, UI compliance checklist, input UX checklist, revision-log decisions). They are **not** a fixed look: colors, fonts and radii are chosen per project. What carries over is *how to decide* and *what to refuse*.

North star: **the screen must not look like AI slop.** Slop = generic, uniform, decorated for its own sake, every element shouting. Good = clear hierarchy, honest data, one focal point, restraint.

## How to use this skill

0. **Check the project for `.design-principles/`.** If present, read its `profile.md`, `tokens.md` and `overrides.md` first; active overrides win over this skill inside their scope. If absent, offer once to scaffold it. Protocol: [references/project-overrides.md](references/project-overrides.md).
1. Before designing, read [references/principles.md](references/principles.md) (always), then the file for the task:
   - Layout, navigation, pages, sheets, inputs, thumb zone → [references/mobile-patterns.md](references/mobile-patterns.md)
   - Empty/loading/error states, long text, verification → [references/states-and-verification.md](references/states-and-verification.md)
   - Reviewing or self-checking output → [references/anti-slop.md](references/anti-slop.md)
   - Why a rule exists, or recording a new decision → [references/decision-log.md](references/decision-log.md)
   - Project-specific deviations and extensions → [references/project-overrides.md](references/project-overrides.md)
2. Establish **tokens first** (principles §2) before writing any screen.
3. Build, then run the anti-slop checklist and the verification routine. Report only what you actually saw or tested.
4. If a rule must be broken, **ask first**. In a project, record the answer as an entry in `.design-principles/overrides.md`; for a general preference, append it to this skill's decision log.

## The 12 rules that matter most

Each rule has a stable id (CORE-n) that project overrides can reference.

1. **[CORE-1] One focal point per screen.** Hero number/status first, main action second, 3-4 rows or one chart third, a "see all" link last. If everything is emphasized, nothing is.
2. **[CORE-2] Parent is brief, detail is complete.** Never cram a page or card until it feels cramped. Show the important summary; put the rest on a detail page.
3. **[CORE-3] Color belongs on the data, not on the frame.** Neutral base plus one accent. Semantic colors (good/bad/warn) only for meaning, never decoration. Color is never the only indicator.
4. **[CORE-4] Everything through tokens.** Color, spacing, radius, type size/weight, shadow, z-index, motion duration. No raw hex/px in components. If the scale is not enough, add a token first.
5. **[CORE-5] One style per role.** Do not invent a new button/row/chip variant when one exists.
6. **[CORE-6] Numbers are typography.** Big tabular figures, right-aligned, no icons in colored circles to decorate them.
7. **[CORE-7] Choose the control by data type; typing is the last resort.** pick > tap > stepper > type. Smart defaults, visible limits, one tap for the common case.
8. **[CORE-8] Thumb zone.** Anything touched while typing or choosing (search, close, main sheet action) sits at the bottom. Touch target at least 44px.
9. **[CORE-9] Honest states.** Zero shows 0, unknown shows a dash, empty sections keep a frame with one sentence and an action, failures offer retry. Skeletons mimic the real layout.
10. **[CORE-10] Product vocabulary, not generic words.** Use the domain's own terms, never "Items", "Records", "Data".
11. **[CORE-11] Text is hostile.** User text can be 300 characters or one unbroken word. Layout must survive it.
12. **[CORE-12] Verify at 360px by looking.** Screenshot, extreme data, keyboard open, failed network. Never claim "done" from code alone.

## Project overrides (intentional deviations)

Projects record their own decisions in `.design-principles/` so deviations are known to be intentional.

- Precedence: the user's explicit instruction, then active entries in `.design-principles/overrides.md` (inside their scope), then this skill.
- Never deviate silently. If the user asks for something that contradicts a rule, do it, say which rule it deviates from, and ask once whether to record an override. Never write an `active` override on your own initiative.
- In reviews, a deviation covered by an active override is "intentional (DP-NNN)", not a defect. Report uncovered deviations, expired or past-review overrides, and stale ones separately.
- Use the project's token names from `tokens.md`; add new tokens there in the same change.
- Scaffold and validate with `python3 <skill-dir>/scripts/dp.py init` and `python3 <skill-dir>/scripts/dp.py check`, run from the project root (`<skill-dir>` is this skill's directory).

## Output etiquette

- Ferdy chats in Indonesian; reply in his language. Anything committed to a repo follows the project's rule (default English).
- UI strings go through i18n when the project has it; never hard-code user-facing text.
- Do not re-ask decisions already recorded here. Do ask genuinely ambiguous product questions, with the source context, a concrete example with real numbers, and the impact of each option.
- Work in small steps; explain non-obvious frontend code when Ferdy is learning the stack.
