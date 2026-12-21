# Token notes

Source of truth: `assets/tokens.css` (also `tokens.json`). This page says where each group comes from.

## Where the values come from
- **From the Stitch "Money Memory Soft Purple" design system** (exact): surfaces, text colors, outlines, success, error, tertiary, containers, typography scale, card shadow, float shadow.
- **Read from the reference screenshot** (estimates from pixels, not from a source file): the hero gradient start `#7D3FE2`, the FAB navy `#2B2F5B`, the chart colors, the warning amber. Treat them as the closest tokens to the reference; do not tune them per project.
- **Added for completeness**: `primary-soft`, `warning`, `warning-container`, the Heebo fallback for Hebrew and Arabic (Plus Jakarta Sans has no Hebrew or Arabic glyphs).

## Known conflict in the source
The Stitch file lists two primaries: `#5738CE` (inside its Tailwind config) and `#7055E8` (in its simplified block, and the one used by its shadows and the scan reticle). The skill resolves it like this: `--primary` = `#7055E8` for fills, links and active states; `--primary-strong` = `#5738CE` for pressed states and the end of the hero gradient. Never use another purple.

## Type scale (Plus Jakarta Sans; numbers in JetBrains Mono)
display 32/40 700 | h1 28/36 600 | h2 22/28 600 | h3 18/24 600 | body-lg 16/24 400 | body 14/20 400 | body-sm 12/16 400 | label-lg 14/20 600 | label 12/16 500 | label-sm 11/14 500 | metric 18/24 500 mono

## Spacing, radius
Spacing scale 4, 8, 16, 24, 32, 48 only. Radius scale 4, 8, 12, 16, 20, 24, full only. Cards use 20, buttons and inputs 16, chips full.
