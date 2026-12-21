# Web: HTML, React, Next.js

Base patterns that satisfy WCAG 2.2 A and AA. This skill targets AAA, so also apply `aaa-implementation.md`: 7:1 contrast, 44px targets, a stronger focus ring, no time limits, breadcrumbs, link text that works on its own, and the rest. They apply to plain HTML too - just drop the JSX syntax (`className` → `class`, `htmlFor` → `for`).

## Tooling
- `eslint-plugin-jsx-a11y` (Next.js `next/core-web-vitals` includes part of it; enable `plugin:jsx-a11y/recommended` for the rest).
- `@axe-core/react` in development, or `npx @axe-core/cli https://site` for a page scan; Playwright + `@axe-core/playwright` for CI.
- Lighthouse accessibility score is a smoke test, not an audit.

## AAA design tokens - put these in globals.css first
```css
:root {
  --text: #1a1a1a; --bg: #ffffff;          /* 17.4:1. Check every pair with scripts/contrast.py (≥7:1) [1.4.6] */
  --focus: #0050b3;                         /* ≥3:1 against the background and the component [1.4.11, 2.4.13] */
  --target-min: 44px;                       /* [2.5.5] */
  --sticky-header-h: 64px;
}
html { scroll-padding-block-start: calc(var(--sticky-header-h) + 8px); } /* focus never hidden under the header [2.4.11, 2.4.12] */
body { font-size: 1rem; line-height: 1.6; }                  /* rem units, so 200% zoom works [1.4.4] */
p, li { max-inline-size: 70ch; text-align: start; }          /* at most 80 characters, never justified [1.4.8] */
p + p { margin-block-start: 1.6em; }                          /* paragraph spacing ≥1.5× line height [1.4.8] */
:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; } /* [2.4.7, 2.4.13] */
button, a.button, [role="button"], .icon-button {
  min-block-size: var(--target-min); min-inline-size: var(--target-min);
}
.skip-link { position: absolute; inset-inline-start: 0; transform: translateY(-120%); }
.skip-link:focus { transform: none; }
@media (forced-colors: active) { :focus-visible { outline-color: Highlight; } }
```
- Theme switcher (light, dark, high-contrast) saved in a cookie and applied on the server, so the page doesn't flash the wrong theme [1.4.8]. Every theme must pass 7:1.
- Never set a fixed `height` on boxes that contain text; use `min-height` [1.4.12].

## Document and layout (Next.js App Router)
```tsx
// app/[locale]/layout.tsx
export default function RootLayout({ children, params: { locale } }) {
  const dir = ['he', 'ar'].includes(locale) ? 'rtl' : 'ltr';
  return (
    <html lang={locale} dir={dir}>{/* 3.1.1 */}
      <body>
        <a href="#main" className="skip-link">{t('skipToContent')}</a>{/* 2.4.1 */}
        <Header />{/* <header><nav aria-label=...> */}
        <main id="main" tabIndex={-1}>{children}</main>
        <Footer />
      </body>
    </html>
  );
}
export const metadata = { title: { template: '%s | Brand', default: 'Brand' } }; // 2.4.2
```
- Never set `maximumScale: 1` or `userScalable: false` in the `viewport` export (1.4.4).
- Skip link CSS: visually hidden until `:focus`, then shown on top.
- Client-side route changes: Next.js announces the new page title through its route announcer; make sure every route has a unique `title`. After navigation, move focus to `h1` or `main` if focus would otherwise be lost.
- `scroll-padding-top` equal to the sticky header height so focused elements aren't hidden (2.4.11).

## Semantics
- One `h1` per page, then `h2`, `h3` in order - never pick a heading level for its size.
- Use `button` for actions and `a href` (Next `Link`) for navigation. A clickable `div` needs role, tabIndex, key handlers - so just use `button`.
- Landmarks: `header`, `nav` (with `aria-label` if more than one), `main`, `aside`, `footer`.
- Data tables: `table`, `caption`, `th scope="col"`. Never use tables for layout.

## Images and icons
```tsx
<Image src={hero} alt="Volunteer handing a food basket to an elderly woman" />   // informative
<Image src={divider} alt="" />                                                   // decorative
<button aria-label={t('closeDialog')}><XIcon aria-hidden="true" focusable="false" /></button>
```
- Alt text describes the purpose, not "image of". Linked images: alt describes the destination.
- SVG icons beside visible text: `aria-hidden="true"`.

## Forms
```tsx
<label htmlFor="email">{t('email')} <span aria-hidden="true">*</span></label>
<input id="email" name="email" type="email" autoComplete="email" required
       aria-invalid={!!errors.email} aria-describedby={errors.email ? 'email-err' : 'email-hint'} />
<p id="email-hint">{t('emailHint')}</p>
{errors.email && <p id="email-err" className="error">{t('emailError')}</p>}
```
- Visible label always; placeholder is not a label (3.3.2).
- `autoComplete` on name, email, tel, address, cc fields (1.3.5).
- Required: `required` attribute plus visible marker explained once at the top of the form.
- On submit with errors: show an error summary at the top with links to fields, move focus to it, and mark fields (3.3.1, 3.3.3).
- Radio/checkbox groups inside `fieldset` + `legend`.
- Don't block paste in password or OTP fields; use `autoComplete="one-time-code"` and `autoComplete="current-password"` (3.3.8).
- Multi-step flows: prefill data already given (3.3.7); review step before payment (3.3.4).
- Selects must not navigate on change (3.2.2) - add a "Go" button.

## Focus
```css
:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }   /* 2.4.7, 1.4.11 */
```
- Never remove outlines without a replacement. Never use positive `tabIndex`.
- Modals: use native `<dialog>` with `showModal()` or a tested library (Radix UI, React Aria, Headless UI). Requirements: focus moves into the dialog, Tab is trapped inside, Esc closes, focus returns to the trigger, background is inert, `aria-labelledby` points to its title.
- Menus/dropdowns: trigger is a `button` with `aria-expanded` and `aria-controls`; opens on click/Enter/Space, not hover only; Esc closes.

## Dynamic content
- Status messages: a persistent `<div role="status" aria-live="polite">` that you fill with text ("Item added", "12 results") (4.1.3). Use `role="alert"` only for urgent errors.
- Loading: `aria-busy="true"` on the region, and announce completion.
- Toasts: don't auto-dismiss in under ~5 s for important info; make them reachable or also log them.

## Visual
- Check design tokens with `scripts/contrast.py` (AAA by default: 7:1 for text) - including placeholder text, disabled-looking but enabled buttons, text over images (add an overlay).
- Links inside body text: underline them (1.4.1).
- Layout with flex/grid and relative units (`rem`), no fixed heights on text containers (1.4.4, 1.4.12). Test at 320px width (1.4.10).
- Targets: at least 44x44px (2.5.5 AAA; AA needs only 24px, 2.5.8).
- Motion:
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important;
    transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```
- Carousels: no autoplay, or a visible pause button; arrow buttons for swipe (2.2.2, 2.5.1).
- Drag-and-drop: add "move up/down" buttons or a menu (2.5.7).

## Media
- `<video>` with `<track kind="captions" srclang="he" label="עברית" default>`; transcripts linked under the player.
- No autoplay with sound (1.4.2).

## Third-party widgets
Chat widgets, cookie banners, maps, payment iframes and accessibility toolbars are part of the page. Check that they are keyboard reachable, don't trap focus and don't cover focused content. An overlay/toolbar does not fix code-level issues.

## Next.js organic (SEO) and accessibility together
The same semantic structure serves screen readers and search engines. Use server-rendered headings in order, descriptive `metadata.title` and `description` per route and locale, `alternates.languages` (hreflang) for the six locales, alt text on every meaningful image, descriptive link text (2.4.9) and breadcrumbs with `BreadcrumbList` structured data (2.4.8). Never hide content from assistive technology that is shown to search engines, or the reverse.
