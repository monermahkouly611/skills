# Meeting the 31 AAA criteria - Next.js and Expo

How to meet each AAA criterion in practice. "Owner supplies" is content that code can't generate, so list it in the report. "Acceptable exception" is when W3C's own guidance accepts that the criterion can't apply. Record it and offer an alternative.

Assume all A and AA criteria are met first. AAA builds on them.

## Contents
1.2 Media (1.2.6–1.2.9) · 1.3.6 · 1.4 Visual (1.4.6–1.4.9) · 2.1.3 · 2.2 Time (2.2.3–2.2.6) · 2.3 Motion (2.3.2–2.3.3) · 2.4 Navigation (2.4.8–2.4.10, 2.4.12–2.4.13) · 2.5 Input (2.5.5–2.5.6) · 3.1 Readable (3.1.3–3.1.6) · 3.2.5 · 3.3 Input help (3.3.5, 3.3.6, 3.3.9)

---

## 1.2 Time-based media

**1.2.6 Sign Language (Prerecorded).** Every recorded video with speech has a sign-language interpreter, either picture-in-picture or as a separate video the user can switch to. Use the sign language of the audience: Israeli Sign Language (ISL / שפת הסימנים הישראלית) for Hebrew content. Arabic-speaking deaf users in Israel mostly use ISL or local dialect signs, so ask the owner. Use ASL for US English, LSF for French, LSE for Spanish, RSL for Russian.
- Web: `<video>` with a toggle between the regular file and the interpreted file. Expo: two sources in `expo-video` with an accessible toggle.
- Owner supplies: the interpreted videos.
- Acceptable exception: none for recorded videos. If it's not done yet, list it in the statement as a known gap with a date.

**1.2.7 Extended Audio Description (Prerecorded).** When pauses in the dialogue are too short to describe the visuals, the video pauses so the description can be read. Publish a separate "described" version, or use a player that pauses at description cues (WebVTT `kind="descriptions"` plus a player script).
- Owner supplies: description script and recording.

**1.2.8 Media Alternative (Prerecorded).** A full text alternative for every recorded video: a descriptive transcript with dialogue, speakers and important visuals. Put it on the page under the player or link to it (a collapsible `details` element works). Expo: a "Transcript" screen.

**1.2.9 Audio-only (Live).** Live audio (podcast stream, live radio, audio webinar) has a live text alternative: human captioning (CART) or a reviewed live transcript.
- Acceptable exception: none while streaming. If you can't provide it, don't stream audio-only live.

## 1.3.6 Identify Purpose
Make regions, controls and icons machine-readable so personalisation tools can simplify them.
- Use landmarks everywhere (`header`, `nav`, `main`, `aside`, `footer`, `search` / `role="search"`), `autocomplete` tokens on every personal field, consistent icons with text labels, and `aria-current` on the active nav item.
- Expo: `accessibilityRole` on every interactive element, including `search`, `header`, `tab` and `summary`.

## 1.4 Visual

**1.4.6 Contrast (Enhanced).** At least 7:1 for normal text and 4.5:1 for large text (24px, or 18.66px bold). This applies to placeholder text, captions, footers and disabled-looking but active elements too. Logos and truly disabled controls are exempt.
- Run `python3 scripts/contrast.py --palette colors.json` in light **and** dark mode. Typical safe greys on white: `#595959` (7.0:1) or darker. On `#111827` dark backgrounds, use `#d1d5db` or lighter for body text.
- Text over images: a solid or 70%+ dark overlay, not a light gradient.

**1.4.7 Low or No Background Audio.** Recorded speech has no background music, background audio can be turned off, or background audio is at least 20 dB quieter than the speech. Ask the editor for a version without music, or a separate music track with a mute switch.

**1.4.8 Visual Presentation.** For blocks of text (articles, terms, descriptions):
- Users can choose foreground and background colours: offer light, dark and high-contrast themes (CSS variables, persisted per user). Also respect `prefers-contrast: more` and `forced-colors: active`.
- Width at most 80 characters (CSS `max-width: 80ch`; for Arabic and Hebrew the same `ch` rule works).
- No justified text (`text-align: start`, never `justify`). Justified RTL text makes uneven gaps that are hard to read.
- Line height at least 1.5, and paragraph spacing at least 1.5× the line height.
- Text resizes to 200% with no horizontal scrolling for the text block.
- Expo: theme switcher in settings, `maxWidth` on text containers on tablets, `lineHeight` ≈ 1.5 × `fontSize`.

**1.4.9 Images of Text (No Exception).** No text inside images at all, except logos or where the particular look is essential. Turn banner and button images into real text over a background. Social share images (Open Graph) are outside the page and don't count.

## 2.1.3 Keyboard (No Exception)
Everything works from the keyboard, including things that AA allows to be pointer-only: freehand drawing, signatures, maps and drag-to-reorder.
- Signature pad: offer a "type your name" alternative. Map: arrow-key panning, +/- zoom and a text list of locations. Sliders: arrow keys. Drawing: shape tools usable by keyboard, or accept the "essential path" only for truly freehand art (record it as an exception).
- Expo: test with an external Bluetooth keyboard and with Switch Access (Android) / Switch Control (iOS).

## 2.2 Enough time

**2.2.3 No Timing.** No time limits except real-time events (live auction, live broadcast). Remove countdowns on forms, checkout "hold your cart for 10 minutes" timers, and quizzes with timers (or make the timer optional). OTP codes: allow requesting a new code with no limit on attempts per session, and keep the user's place.

**2.2.4 Interruptions.** Users can postpone or turn off non-urgent interruptions: chat pop-ups, newsletter modals, "new content" banners, auto-refresh, push and in-app notifications. Add a "Notifications and interruptions" setting. Safety and security alerts are exempt.

**2.2.5 Re-authenticating.** When a session expires, the user logs back in and continues **without losing data**. Save form drafts (localStorage or the server for the web; AsyncStorage/SecureStore for Expo) and restore them after login, returning the user to the same step.

**2.2.6 Timeouts.** If inactivity can lose data, tell users at the start how long they have ("Your answers are saved for 30 minutes of inactivity"), unless data is kept for 20+ hours. Keeping drafts for 20+ hours satisfies this with no warning.

## 2.3 Seizures and motion

**2.3.2 Three Flashes.** Nothing flashes more than 3 times per second, with no threshold exception. Check videos, animated GIFs, Lottie files and loading effects.

**2.3.3 Animation from Interactions.** Users can turn off motion caused by their own actions (parallax, scroll-triggered animation, page transitions, zoom effects) unless the motion is essential.
- Web: `@media (prefers-reduced-motion: reduce)` (see web reference), plus an in-site "Reduce motion" toggle that adds a class to `<html>`. Framer Motion: `MotionConfig reducedMotion="user"`.
- Expo: `useReducedMotion()` from Reanimated and `AccessibilityInfo.isReduceMotionEnabled()`. Disable `LayoutAnimation`, parallax and shared-element transitions when it's on.

## 2.4 Navigation

**2.4.8 Location.** Users can tell where they are: breadcrumbs (`nav aria-label="Breadcrumb"` with `aria-current="page"` on the last item, mirrored automatically in RTL), the current nav item highlighted with more than colour alone, and step indicators in multi-step flows ("Step 2 of 4: Delivery"). Expo: screen titles plus a visible step indicator. Tab bars show the selected tab with shape or weight, not only colour.

**2.4.9 Link Purpose (Link Only).** Every link's text alone says where it goes, with no reliance on the surrounding sentence. Avoid "Read more", "Click here" and "Details". If the design needs a short visible label, the accessible name must still contain it plus the context: `<a href="/pricing" aria-label="Read more about pricing">Read more</a>`, which keeps 2.5.3 because the visible words come first. Translate these labels in all six languages.

**2.4.10 Section Headings.** Organise content with headings: every section of a page, article, terms page, FAQ and settings screen has its own `h2`/`h3`. Expo: `accessibilityRole="header"` on section titles, so screen-reader users can jump between them with the rotor or reading controls.

**2.4.12 Focus Not Obscured (Enhanced).** No part of the focused element is hidden: `scroll-padding-top` and `scroll-padding-bottom` equal to the sticky header, footer or cookie bar heights. Chat bubbles must not cover focused items. Non-modal pop-ups get closed or moved when focus goes under them.

**2.4.13 Focus Appearance.** The focus indicator is at least as large as a 2 CSS px outline around the element, with at least 3:1 contrast between focused and unfocused states.
```css
:focus-visible { outline: 3px solid var(--focus-ring); outline-offset: 2px; }
/* var(--focus-ring) must reach 3:1 against both the element and the page background, in every theme */
```
Expo: a visible focused style for keyboard and switch users (`Pressable` with `onFocus`/`onBlur` state, a thick border). Don't rely on the platform default, which is faint on Android.

## 2.5 Input

**2.5.5 Target Size (Enhanced).** Every target is at least 44×44 CSS px, including icon buttons, close (X), pagination, chips and checkboxes (use a larger label hit area). Exceptions: links inside a sentence, a target that has an equivalent 44px control elsewhere on the page, and unchanged browser-native controls.
- Web: `min-width: 44px; min-height: 44px` (Tailwind `min-h-11 min-w-11`).
- Expo: `minHeight: 48, minWidth: 48` plus `hitSlop`. That meets 44 CSS px and the Android 48dp guideline.

**2.5.6 Concurrent Input Mechanisms.** Don't restrict input to one type. Never disable the keyboard on touch devices, block mouse on tablets, or switch off touch when a stylus is detected. Use pointer events (`onPointerDown` etc.), which cover all of them.

## 3.1 Readable

**3.1.3 Unusual Words.** Explain jargon, idioms and technical terms: a glossary page linked from first use, `<dfn>` with an inline definition, or a tooltip (keyboard-accessible, see 1.4.13). Keep one glossary per language in the i18n files. Hebrew and Arabic slang and English loan words in Russian are common sources of confusion.
- Owner supplies: glossary terms for their domain.

**3.1.4 Abbreviations.** Expand abbreviations on first use ("מע״מ (מס ערך מוסף)", "ООО (общество с ограниченной ответственностью)"), or with `<abbr title="...">` plus a visible expansion, because `title` alone isn't read reliably. Hebrew acronyms with the gershayim mark (״) need the full form for screen readers, which often read them letter by letter.

**3.1.5 Reading Level.** When text needs more than lower-secondary reading ability (about 9 years of schooling), add a plain-language summary or simplified version: a short "In short" box at the top of terms, privacy and long articles. See `rtl-multilingual.md` for plain-language resources per language.
- Owner supplies: approval of the simplified text, since legal meaning must not change. Mark the summary as a summary, with the full text as the binding version.
- Acceptable exception: names and titles. The binding legal text itself stays as it is; the summary is the alternative.

**3.1.6 Pronunciation.** Where meaning depends on pronunciation, provide it. This is central for **Hebrew without vowel marks (niqqud)** and **Arabic without short vowels (tashkeel)**, where one written word can be several words.
- Add niqqud or tashkeel to ambiguous words (names, product names, words like ספר/ספר, عَلِمَ/عُلِمَ), or give the pronunciation in brackets or through an audio button.
- For names and brand terms, add a pronunciation guide in the glossary.
- Screen readers use the vowel marks when present, which also improves text-to-speech.

## 3.2.5 Change on Request
Context changes only when the user asks for them:
- No automatic redirects (use server 301 redirects, which are fine, instead of meta refresh or JS timers).
- Links that open a new tab or window say so in the text or accessible name ("(opens in new tab)", translated). Better: don't open new tabs.
- No auto-advancing carousels or forms that jump to the next step automatically. Pop-ups appear only after a user action.
- Expo: no automatic navigation after timers. Confirm before leaving a screen with unsaved changes.

## 3.3 Input assistance

**3.3.5 Help.** Context-sensitive help on forms: hint text under complex fields (format, example), a "?" button that opens help, and a visible way to contact a human. Keep help in the same place on every page (3.2.6).

**3.3.6 Error Prevention (All).** **Every** form submission, not only financial or legal ones, is reversible (undo or edit after sending), checked (validated with a chance to correct), or confirmed (a review step). Practical pattern: inline validation plus a review step or an "Undo" toast that lasts at least 10 seconds, and an editable result. Contact forms: show a summary before sending, or allow editing after.

**3.3.9 Accessible Authentication (Enhanced).** No cognitive test at any login step, **including object-recognition and "personal content" challenges** ("select all images with bicycles", "pick your uploaded photo").
- Use passkeys (WebAuthn; `expo-local-authentication` for biometrics), magic links, OTP with `autocomplete="one-time-code"` / `textContentType="oneTimeCode"`, and password-manager support (paste allowed, correct `autocomplete`).
- Bot protection: invisible or behavioural checks (Cloudflare Turnstile in managed/invisible mode, rate limiting, honeypot fields) instead of visual puzzles.
