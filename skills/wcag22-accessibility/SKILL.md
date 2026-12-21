---
name: wcag22-accessibility
description: Make any website or app meet WCAG 2.2 at level AAA, the highest level and well above the AA that Israeli standard IS 5568 requires. It writes accessible code from the start, runs a pre-launch checklist, audits an existing project with a fix report, and drafts an accessibility statement under Israeli regulation 35. Built for React/Next.js websites and React Native/Expo apps, RTL (Hebrew, Arabic) and multilingual products (Hebrew, English, Arabic, Russian, French, Spanish). Use this whenever the user builds or reviews UI, forms, pages, components or screens, prepares a launch, mentions accessibility, a11y, WCAG, AAA, ARIA, screen readers, contrast, keyboard navigation, IS 5568, an accessibility statement, an accessibility coordinator, or worries about accessibility lawsuits, even if they don't say "WCAG".
---

# WCAG 2.2 Accessibility - Level AAA

This skill makes Claude the project's accessibility specialist. The source of truth is the W3C recommendation **WCAG 2.2** (https://www.w3.org/TR/WCAG22/), which has 4 principles, 13 guidelines and 86 success criteria (31 A, 24 AA, 31 AAA). 4.1.1 Parsing is obsolete and is never reported.

## Target: Level AAA

The owner chose **AAA**, which means all 86 criteria. Treat AAA criteria as real requirements, not suggestions. Keep two facts clear, because they decide how findings are reported:

- **The legal floor is AA.** Israeli regulation 35A and IS 5568 require AA, and the EU (EN 301 549) and US practice do too. An A or AA failure is a **legal risk**. An AAA-only gap is a **quality gap**. Report both, but label them so the owner knows which ones could bring a lawsuit.
- **W3C itself notes that full AAA is not possible for every kind of content.** Examples: sign language for every live stream, a lower-secondary reading level for a legal contract, or 7:1 contrast inside a brand logo. When a criterion truly can't be met for a piece of content, don't pretend it can. Meet it everywhere else, provide the best available alternative, and record the exception, so the statement can honestly say "AAA, except for: …". A claim of full AAA with hidden gaps is worse than an honest "AA, AAA in most areas".

AAA also brings real product benefits: 7:1 contrast for outdoor and older users, 44px targets, no time pressure, plain language and breadcrumbs make the product easier for everyone. Clean semantic structure (headings, landmarks, alt text, `lang`) also helps organic SEO in Next.js.

## Stack and languages

- **Websites**: React with **Next.js**, built for organic traffic (server rendering and metadata), so semantic HTML is served to both search engines and screen readers.
- **Apps**: **React Native with Expo**, cross-platform for Android and iOS.
- **Languages**: Hebrew (he, RTL), Arabic (ar, RTL), English (en), Russian (ru), French (fr), Spanish (es).

Confirm the stack from the project files (package.json, app.json, next.config, i18n folders) before starting, so you load only the references you need.

## Pick the mode

Work out which of these the user needs. Often it's more than one.

| Mode | When | Output |
|---|---|---|
| **1. Build** | Writing new pages, components, screens, forms | AAA-ready code, plus a short note of the criteria it handles |
| **2. Checklist** | "Ready to launch?", "what do I need before release" | Pre-launch checklist for this project (A, AA and AAA) |
| **3. Audit** | "Check my site/app", an existing codebase or URL | Audit report with findings, legal-risk labels and fixes, then an offer to apply the fixes |
| **4. Statement** | Launch, legal pages, "accessibility statement" | Accessibility statement draft, Hebrew first, then the site's other languages |

## References - read what applies

- `references/wcag22-criteria.md` - all 86 criteria: level, plain-words meaning, how to test, and a link to W3C's explanation page. Read it for audits and checklists.
- `references/aaa-implementation.md` - **how to meet each of the 31 AAA criteria** on Next.js and Expo, including what content the owner must supply (sign language, glossaries, simpler summaries) and which exceptions are acceptable. Read it in every mode, since this is what separates this skill from an ordinary AA check.
- `references/web-react-nextjs.md` - semantic HTML, forms, focus, modals, routing, images, motion and metadata for Next.js.
- `references/mobile-react-native-expo.md` - React Native accessibility props, how WCAG maps to mobile, and TalkBack/VoiceOver testing.
- `references/rtl-multilingual.md` - Hebrew/Arabic RTL, `lang` per language, mixed-direction text, fonts, pronunciation and reading level in each of the six languages.
- `references/israel-statement.md` - Israeli legal frame (regulations 35, 35A, 35C, 35E), the accessibility coordinator, and statement templates.
- `scripts/scan_a11y.py` - quick scan of a Next.js or Expo codebase for 18 common problems: missing alt text, clickable divs, removed focus outline, disabled zoom, justified text, disabled font scaling, orientation lock, unlabelled touchables, blocked paste, vague link text in all six languages, `target=_blank`, placeholder-only labels, timer-driven logout, physical left/right instead of start/end, and more. Run `python3 scripts/scan_a11y.py <project-dir>` (add `--json` for machine-readable output). It's heuristic: confirm each hit, since it misses things and can flag false positives.
- `scripts/contrast.py` - exact WCAG contrast ratios. It defaults to AAA (7:1 for text, 4.5:1 for large text): `python3 scripts/contrast.py "#595959" "#ffffff"` or `python3 scripts/contrast.py --palette colors.json`. Use it instead of guessing.

## Mode 1 - Build AAA-ready from the start

Retrofitting AAA is expensive. Building it in costs little. When writing UI:

1. **Semantics first.** Use native elements (`button`, `a`, `nav`, `main`, `label`, headings in order, lists) before ARIA. Give every section a heading (2.4.10), and add breadcrumbs or a "you are here" marker (2.4.8).
2. **Names, roles and states** on every control. The accessible name contains the visible text (2.5.3, 4.1.2). Link text makes sense on its own: "Download the 2026 price list", not "click here" (2.4.9).
3. **Keyboard and switch access for everything, with no exceptions** (2.1.3). The focus indicator is at least a 2px outline with 3:1 contrast against its surroundings (2.4.13), and no part of the focused element is hidden behind sticky UI (2.4.12).
4. **Contrast at 7:1** for body text and 4.5:1 for large text (1.4.6). Use 3:1 for UI parts and icons (1.4.11). Check the theme tokens for light and dark mode with `scripts/contrast.py`.
5. **Targets at least 44x44 CSS px** (2.5.5). That is 44pt on iOS and 48dp on Android.
6. **Reading comfort** (1.4.8): text blocks at most 80 characters wide, no justified text, line height 1.5, a way to choose text and background colours (a theme switch with a high-contrast option), and no horizontal scrolling at 200% zoom. Real text only, never pictures of text except logos (1.4.9).
7. **No time pressure** (2.2.3–2.2.6): no time limits except real-time events. Warn users about any inactivity timeout that could lose data. Keep form data through re-login. Let users postpone non-urgent pop-ups and notifications.
8. **Motion**: respect `prefers-reduced-motion` and the OS reduce-motion setting, and add an in-app motion toggle (2.3.3). Nothing flashes at all (2.3.2).
9. **Forms**: visible labels, `autocomplete`, errors in text with a suggested fix, a review or undo step on **every** submission (3.3.6), help on complex fields (3.3.5), no re-typing (3.3.7), and login with no cognitive test of any kind, including no "pick the images" CAPTCHA. Use passkeys, magic links, OTP auto-fill and paste (3.3.9).
10. **Predictable**: nothing changes context unless the user asks for it. No auto-redirects, no new tabs without warning, no auto-advancing steps (3.2.5).
11. **Language**: set `lang` and `dir` per locale and on mixed-language parts (3.1.1, 3.1.2). Explain jargon and abbreviations (3.1.3, 3.1.4), offer a plain-language summary of complex text (3.1.5), and give pronunciation where meaning depends on it, which matters a lot for Hebrew and Arabic without vowel marks (3.1.6).
12. **Purpose metadata**: use landmarks, `autocomplete` tokens and consistent icons so assistive tools can adapt the interface (1.3.6).
13. **Input freedom**: don't block switching between touch, mouse, keyboard and stylus (2.5.6).

Put the AAA values into the design system first (the token blocks in the web and mobile references), so every component inherits them. After writing a component, add a short note listing the criteria it covers and **what content the owner still has to provide**: real alt text, captions, sign-language video, glossary entries, a simplified summary.

## Mode 2 - Pre-launch checklist

Build the checklist from all 86 criteria in `references/wcag22-criteria.md`. Keep only the items that apply to this product (no live-captions item if there's no live video). Group them by what a person actually does: Structure & navigation · Keyboard & focus · Visual (contrast, zoom, reading comfort, motion) · Forms, login & errors · Time limits · Media (captions, audio description, sign language) · Language & readability (all six languages) · Mobile-specific · Legal (statement page, coordinator contact, report channel).

Each item gets a checkbox, the criterion number and level, and a one-line way to check it. Mark A/AA items with ⚖️ (legal minimum) so the owner can fix those first. End with the manual tests no tool can do: a full keyboard pass, screen-reader passes (NVDA, VoiceOver on Mac and iOS, TalkBack on Android) in Hebrew **and** Arabic, 200% zoom, reduced motion, and reading-level review of key pages in each language.

## Mode 3 - Audit and report

1. **Scope**: list templates and key flows (home, sign-up and login, forms, checkout, content page, modal, menu, search) for each language. RTL and LTR versions count as separate passes.
2. **Automated pass**: start with `python3 scripts/scan_a11y.py <project-dir>` for a fast list of likely problems. Then on the web, axe-core (`npx @axe-core/cli <url> --tags wcag2a,wcag2aa,wcag2aaa,wcag21a,wcag21aa,wcag22aa`) and `eslint-plugin-jsx-a11y`. On Expo, `eslint-plugin-react-native-a11y`. Automated tools catch only about a third of issues, and very few AAA ones, so never present their output as the audit.
3. **Code and content review** against each of the 86 criteria, using `aaa-implementation.md` for AAA. Most findings come from this step, and AAA needs content review too (reading level, glossary, link text, section headings).
4. **Manual-test list** for what needs a human.
5. Write the report in this structure:

```markdown
# Accessibility audit - [product] - [date]
Target: WCAG 2.2 Level AAA. Legal minimum in Israel: AA (IS 5568).
Scope: [pages/screens × languages]. Method: [automated + code review + content review + manual].

## Summary
| Principle | A | AA | AAA |  (pass / fail / not applicable for each)
Top 3 legal risks (A/AA) · Top 3 AAA gaps · AAA exceptions proposed

## Findings
| # | Severity | Criterion | Legal risk | Where | Problem | Fix |
|---|---|---|---|---|---|---|
| 1 | Critical | 2.1.1 Keyboard (A) | ⚖️ Yes | components/Menu.tsx | Dropdown opens only on hover | Use a button with aria-expanded, open on Enter/Space |
| 7 | Medium | 1.4.6 Contrast Enhanced (AAA) | No | theme.ts `muted` | #6b7280 on white is 4.83:1 | Darken to #4b5563 (7.56:1) |

## Proposed AAA exceptions (with alternatives)
## Content the owner must supply
## Needs manual testing
## Next steps
```

Severity: **Critical** blocks a group of users from a core task. **High** is a major barrier with a workaround. **Medium** is real friction. **Low** is polish. At equal severity, put ⚖️ A/AA findings first. Then offer to fix, starting with the Critical legal-risk items.

## Mode 4 - Accessibility statement

Read `references/israel-statement.md`. Draft in Hebrew first, then in each language the site serves (Arabic, English, Russian, French, Spanish). Fill in only facts you verified, and leave clear placeholders for the coordinator's name, phone, email and the test date. State the level honestly: "WCAG 2.2 AAA" only when it's met (with any listed exceptions). Otherwise write "WCAG 2.2 AA, which the law requires, with AAA met in: …".

## Honesty and limits

This skill gives a strong professional baseline. It is not a certification. For legal certainty, have an accessibility expert (a certified accessibility consultant) or a lawyer review the result, especially for large systems or public bodies. Don't call something compliant if it wasn't tested. Write "meets AAA based on code review, pending manual screen-reader test".

If the user also has a general legal-compliance skill (privacy, terms, Amendment 13), this skill covers accessibility in depth and the other skill covers the rest.
