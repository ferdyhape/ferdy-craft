# Anti-slop checklist

Run this on any screen before showing it. A "yes" to any item is a defect to fix, not a style choice. Ids point to the rule that explains it.

## Tells of generic AI UI

- [ ] Gradients, frosted glass or glow on anything except the accent and the one hero card. ([COL-4])
- [ ] Every card identical in size, tone and weight, a wall of uniform cards. ([PHI-2])
- [ ] A rainbow of colors with no meaning, or semantic colors used as decoration. ([COL-1], [COL-2])
- [ ] Good/bad colors on a neutral metric. ([COL-7])
- [ ] Icons in colored circles next to numbers just to fill space. ([TYP-4])
- [ ] Everything bold, or everything large; no clear focal point. ([TYP-1], [TYP-3])
- [ ] Emoji as icons or section decoration. ([ICO-1])
- [ ] Generic vocabulary ("Items", "Records", "Dashboard") or generic copy ("Something went wrong"). ([VOC-1], [VOC-3])
- [ ] Marketing-style hero text inside a utility app.
- [ ] Underlined text acting as a button, or several primary buttons in one view. ([BTN-1], [BTN-2])
- [ ] Decoration stacked on a row (title, chip, badge, bar, subtitle, icon at once). ([ROW-5])
- [ ] A page that shows everything, with text and cards crammed until cramped. ([IA-2])
- [ ] Placeholder-looking data (1,234.56, "John Doe").
- [ ] Hard-coded hex, px, font weights or z-index in components. ([TOK-2])
- [ ] A new button, row or chip variant when an existing one fits. ([ROW-6])
- [ ] Fake charts or sparklines with no data behind them.
- [ ] A skeleton that is a generic gray block instead of the real layout. ([SKL-1])
- [ ] An empty state with no action, or an action that leads nowhere. ([STA-1], [STA-2])
- [ ] The main action at the top of the screen while the user is typing at the bottom. ([SHT-4])
- [ ] Touch targets under 44px, especially toggles and segmented buttons; chips touching the element above. ([BTN-3], [BTN-4])
- [ ] An action-required alert that can be dismissed, or an informational one that cannot. ([ALR-1], [ALR-2])
- [ ] Muted text made with `opacity`, or gradient hero text that fails contrast on one stop. ([TOK-5], [COL-6])
- [ ] A form that mixes floating labels with steppers, chips or selects. ([FLD-1])
- [ ] Looks fine only with sample data; breaks with long text, zero, huge numbers or a failed network. ([TXT-1], [STA-5])
- [ ] A deviation from these rules that no entry in `.design-principles/overrides.md` explains. Intentional deviations must be recorded; unrecorded ones are defects.

## What good looks like

- One focal point, then a clear second and third level.
- Color only on data and the single main action.
- Surfaces separated by tone, soft shadows, one radius system.
- Specific domain words and specific sentences.
- Quiet rows: one line, a value on the right, a chevron when tappable.
- Special states marked consistently and only when they matter.
- Short parent pages; complete detail pages.
- Honest: zeros, dashes, real empty states, real errors.
- Survives 360px, long text, empty data and a failed network.

## Self-review prompts

1. Cover the accent color: does the hierarchy still read?
2. Squint: what does the eye land on? Is it the right thing?
3. Could this screen belong to any other app? If yes, find the product term, marker or data that makes it this app's.
4. What did I add that the user did not need on this page? Move it to the detail page.
5. Where would the thumb be, and is the action there?
