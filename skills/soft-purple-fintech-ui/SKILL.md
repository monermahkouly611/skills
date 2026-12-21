---
name: soft-purple-fintech-ui
description: Design system skill for building mobile and web UI in one fixed "soft purple fintech" style (violet hero header, white rounded cards, lavender-tinted surfaces, mono-font amounts, bottom nav with a centre FAB). Use for ANY project when the user asks for screens, mockups, prototypes, HTML/CSS, React Native or Tailwind UI "in the same style", "like the reference", "same design as before", or wants a finance, budget, tracker, wallet, bills or dashboard app to look consistent. Also use to restyle or audit existing screens against the style. Use it even when the user does not name the style but wants the established look.
---

# Soft Purple Fintech UI

One style, applied the same way every time. The value of this skill is consistency: a new screen should look like it came from the same design system as the last one, so the user never has to ask for "the same style" twice. That is why every visual value comes from a token file, and nothing is invented.

## Use of the reference
The style was derived from a reference design plus the user's own Stitch design file. Reproduce the *system* (tokens, component specs, spacing, tone), never the reference's content: no copied text, names, avatars, logos or exact screen layouts. Every screen you build is original content in this style. If the user asks for an exact copy of a third party's screen, build the same system with their own content instead and say so in one line.

## Workflow
1. **Load the tokens.** Read `assets/tokens.css` (variables) and, for the app's stack, use `assets/tokens.json` (React Native theme object or Tailwind config). Never retype values from memory.
2. **Pick components** from `references/components.md`. Each screen is built from those components only. If a needed component is missing, compose it from tokens (card + chip + row) and tell the user it is new, so it can be added to the spec.
3. **Build** with the tokens as variables (`var(--primary)`, `theme.colors.primary`), never raw hex in components.
4. **Check** by running `python3 scripts/check_design.py <your files>`. Fix every ERROR. Warnings (4 px grid, left/right instead of logical properties) should be fixed unless there is a reason.
5. **Compare to the checklist** below, then look at the render (screenshot) before saying you are done.

## Non-negotiables (and why)
- **Colors**: only tokens. One purple (`--primary` #7055E8, `--primary-strong` #5738CE). A second purple or an off-palette color is what makes a screen look "not the same".
- **Type**: Plus Jakarta Sans for text, JetBrains Mono for every amount, percent and date-number. Only the sizes in the type scale. For Hebrew and Arabic the fallback is Heebo, because Plus Jakarta Sans has no glyphs for them and the browser would otherwise pick a random serif.
- **Shape**: cards radius 20, buttons and inputs 16, chips and pills full. Radius scale is 4, 8, 12, 16, 20, 24, full.
- **Space**: 4 px grid (4, 8, 16, 24, 32, 48), page margin 16, card gap 16.
- **Depth**: one card shadow (`--shadow-card`), one float shadow for the FAB. No borders on cards, no other shadows.
- **Hierarchy**: one hero number per main screen, one primary button per section.
- **Icons**: Material Symbols Outlined only, filled for active states.
- **Direction**: build RTL-ready from the start (logical CSS properties, mirrored chevrons, numbers stay LTR) so Hebrew and Arabic need no rework.
- **Accessibility**: text contrast at least 4.5:1, touch targets at least 44 px. White text only on `--primary`, `--primary-strong`, the hero gradient and `--inverse-surface`.
- **Copy**: use the user's real labels and currency; no lorem ipsum and no invented brand names.

## Screen skeleton (mobile, 390 px wide)
status bar, then hero header (main screen only; inner screens use a plain top bar: back arrow, title t-h3, optional action), then scrolling content of cards, then bottom nav with centre FAB. Inner screens hide the hero and keep the nav. Modals use the dialog spec.

## Output formats
- **HTML/CSS**: link `tokens.css`, write components with the `.t-*` type classes and the variables.
- **Tailwind**: map `tokens.json` into `theme.extend` (colors, borderRadius, spacing, fontFamily); do not use arbitrary values like `bg-[#...]`.
- **React Native**: create `theme.ts` from `tokens.json`; shadows become platform elevation values that visually match `--shadow-card`; fonts loaded with expo-font.
- **Design tools** (Stitch, Figma prompts): paste the token list and the component names; ask the tool to use "only these values".

## Final checklist (all must be yes)
1. Every color traces to a token. 2. Fonts and sizes are from the scale; amounts are mono. 3. Radii are from the scale. 4. Spacing is on the 4 px grid. 5. Exactly one hero number and one primary button per section. 6. Bottom nav has the centre FAB where the screen is a main tab. 7. Works right-to-left. 8. `check_design.py` reports 0 errors. 9. Nothing copied from the reference's content.

## Extending the style
New component needed often? Add it to `references/components.md` with the same structure (tokens, size, states) so later screens match it. Changing a token means editing `assets/tokens.css` and `tokens.json` together, then re-running the checker on existing screens.
