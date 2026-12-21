# Component specs

All values are tokens from `assets/tokens.css` (CSS variable names in brackets). Phone frame is 390 px wide.
Cards sit on `--surface`; the screen scrolls, the bottom nav stays fixed. Page margin 16 px, gap between cards 16 px.

## 1. Hero header (top of the main screen only)
- Full-width block, background `linear-gradient(160deg, var(--hero-from), var(--hero-to))`, text white.
- Bottom corners rounded `--r-3xl`. Height about 170 px including the status bar.
- Row 1: avatar circle 32 px + title (label-lg white) + subtitle (label-sm white at 70%), and on the end a month pill.
- Month pill: `rgba(255,255,255,.18)` background, `--r-full`, label 12/500, chevrons on both sides.
- Row 2: the key number in display (32/700 white) and a caption below (body-sm white 80%).
- One soft decorative blob (white at 10-15%) is allowed behind the number. No other decoration.

## 2. Stat cards (horizontal scroll row, overlapping the hero by 40 px)
- Card: white, `--r-2xl`, padding 16, `--shadow-card`, width 140, gap 12, snap scroll, next card peeks.
- Content: label-lg title, metric-style number (mono-metric, or t-h2 for the big one), a delta line in label-sm.
- Delta text: green (`--success`) up, red (`--error`) down, with a tiny arrow.

## 3. Alert / action row
- Soft tinted row: `--error-container` for a problem, `--primary-container` for a suggestion, `--success-container` for a good result.
- `--r-xl`, padding 12, icon chip 36 px (`--r-lg`, white at 70%), title label-lg, sub body-sm secondary.
- Two round 36 px icon buttons at the end: reject (red tint) and confirm (`--primary` fill, white check).
- Pager dots below (6 px, active `--primary`, others `--outline`).

## 4. Content card
- White, `--r-2xl`, padding 16, `--shadow-card`. Title t-h3, optional "see all" link in label-lg `--primary` with a chevron.
- Card title row: title on the start, action on the end. 12 px under the title.

## 5. Progress bar (budget style)
- Track 8 px high, `--r-full`, `--surface-high`. Fill `--primary`, same radius. Never gradient.
- Above the bar: 3 columns (Budgeted / Spent / Left): label-sm secondary on top, metric value below, the "Spent" value in `--primary`.
- Under the bar: success note ("You are on track!") with a 14 px check icon in a green circle, label-sm `--success`.

## 6. Segmented control
- Container `--surface-low`, `--r-full`, padding 4, two or three equal segments.
- Active segment: white, `--r-full`, `--shadow-card`, label-lg `--text-primary`. Inactive: label-lg `--text-secondary`.

## 7. Chart cards
- Line/area chart: stroke 3 px with a horizontal gradient `--primary` to `--tertiary`, smooth curve, one highlighted point (white fill, 3 px primary stroke), faint vertical bars behind (`--surface-low`), x labels label-sm secondary, the selected x label in a `--primary-container` pill.
- Donut chart: ring thickness about 22% of the diameter, rounded segment ends, 3 px gaps, segment colors in order `--chart-1` ... `--chart-6`, the total in the centre (t-h2 plus a label-sm caption).
- Category rows under a chart: percent + name (label-lg), a 6 px bar in the same segment color on a 20% tint track, and a caption "Spent X of Y" (body-sm secondary).

## 8. Transaction / list row
- Row height 56-64, no card of its own; rows live in a content card, separated by `--outline-variant` 1 px lines or 12 px gaps.
- Start: icon chip 40 px, `--r-lg`, tinted container color of its category. Middle: title label-lg, sub body-sm secondary. End: amount (metric, right aligned) and a caption (label-sm secondary).
- Expense amounts `--text-primary` with a minus sign, income amounts `--success` with a plus sign. Amounts always use the mono font.

## 9. Chips and status badges
- `--r-full`, padding 4 x 10, label-sm. Success: `--success-container` + `--success` text. Error: `--error-container` + `--on-error-container`. Info: `--primary-container` + `--on-primary-container`. Neutral: `--secondary-container` + `--text-secondary`.

## 10. Buttons
- Primary: height 48, `--r-xl`, `--primary` fill, white label-lg. Pressed: `--primary-strong`. Disabled: `--surface-high` fill, `--text-tertiary` text.
- Secondary: height 48, `--r-xl`, `--primary-container` fill, `--on-primary-container` text.
- Destructive: `--error-container` fill, `--on-error-container` text. Text button: `--primary` label-lg, no fill.
- Minimum touch target 44 px. One primary button per screen section.

## 11. Inputs
- Height 48, `--surface-low` fill, `--r-xl`, 1 px `--outline` border, label above (label-lg), helper text below (body-sm secondary).
- Focus: 2 px `--primary` border. Error: 2 px `--error` border and helper text in `--error`.
- OTP boxes: 6 boxes 48 x 56, `--r-lg`, same style, gap 8.

## 12. Bottom navigation
- Fixed, white, top corners `--r-3xl`, height 72 plus safe area, `--shadow-card` pointing up.
- 4 tabs with a free centre slot: icon 24 px over a label-sm label. Active tab `--primary` (icon filled, label 600); inactive `--text-tertiary`.
- Centre FAB: 56 px circle, `--fab` fill, white plus icon, raised 20 px above the bar, 4 px white ring, `--shadow-float`.

## 13. Toast and dialog
- Toast: `--inverse-surface` fill, `--inverse-on-surface` text, `--r-full`, 12 x 16 padding, slides in 8 px from the top.
- Dialog: white, `--r-3xl`, padding 24, scrim `rgba(36,34,54,.45)`, two buttons stacked (primary then text button).

## 14. Icons
- One family only: Material Symbols Outlined (weight 400, 24 px, filled variant for the active state). Icon colors come from tokens.

## Right-to-left
- Set `dir="rtl"` on the root for Hebrew and Arabic. Use logical properties (margin-inline-start, padding-inline-end, inset-inline-start), never left/right.
- Mirror chevrons and back arrows. Do not mirror the chart axes, numbers or the FAB.
- Hebrew and Arabic text use the `--font-sans` fallback (Heebo). Numbers and currency stay in the mono font, left-to-right.
