# Anti-slop checklist

Run this on any screen before showing it. A "yes" to any item is a defect to fix, not a style choice.

## Tells of generic AI UI

- [ ] Gradient backgrounds, frosted glass, glow or neon on surfaces that are not the accent.
- [ ] Every card identical in size, tone and weight (a wall of uniform cards).
- [ ] Rainbow of colors with no meaning; colors used as decoration.
- [ ] Icons inside colored circles next to numbers, just to fill space.
- [ ] Everything bold, or everything large; no clear focal point.
- [ ] Emoji as icons or as section decoration.
- [ ] Generic vocabulary ("Items", "Records", "Dashboard", "Overview") instead of product terms.
- [ ] Generic copy ("Welcome back!", "Something went wrong", "No data found").
- [ ] Marketing-style hero text inside a utility app.
- [ ] Underlined text acting as a button.
- [ ] Several primary buttons in one view.
- [ ] Decoration stacked on a row (title, chip, badge, bar, subtitle, icon all at once).
- [ ] A page that tries to show everything; text and cards crammed until cramped.
- [ ] Lorem-ipsum-looking sample numbers (1,234.56, "John Doe").
- [ ] Hard-coded hex, px, font weights or z-index in components.
- [ ] A new button/row/chip variant when an existing one fits.
- [ ] Centered everything, symmetrical layouts that ignore reading flow.
- [ ] Fake charts or sparklines with no data behind them.
- [ ] Skeleton that is a generic gray block instead of the real layout.
- [ ] Empty state that is only a gray sentence with no action.
- [ ] Main action at the top of the screen when the user is typing at the bottom.
- [ ] Tiny touch targets (under 44px) or cramped chips touching the element above.
- [ ] Looks fine only with the sample data; breaks with long text, zero, or huge numbers.

- [ ] A deviation from the plugin's rules that no entry in `.design-principles/overrides.md` explains (intentional deviations must be recorded; unrecorded ones are defects).

## What good looks like

- One focal point, then a clear second and third level.
- Color only on data and the single main action.
- Surfaces separated by tone, soft shadows, one radius system.
- Specific domain words and specific sentences.
- Quiet rows: one line, a number on the right, a chevron when tappable.
- Special states marked consistently and only when they matter.
- Parent pages short; detail pages complete.
- Honest: zeros, dashes, real empty states, real errors.
- Survives 360px, long text, empty data and a failed network.

## Self-review prompts

1. Cover the accent color: does the hierarchy still read?
2. Squint: what is the one thing the eye lands on? Is it the right thing?
3. Could this screen belong to any other app? If yes, find the product term, marker or data that makes it this app's.
4. What did I add that the user did not need on this page? Move it to the detail page.
5. Where would the thumb be, and is the action there?
