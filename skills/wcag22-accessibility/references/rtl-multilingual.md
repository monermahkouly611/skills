# RTL and multilingual accessibility

The user's products may use six languages: Hebrew, Arabic, English, Russian, French and Spanish. Language and direction affect 3.1.1, 3.1.2, 1.3.2 (reading order) and 2.4.3 (focus order). At AAA they also affect 3.1.3–3.1.6 (glossary, abbreviations, reading level, pronunciation) - see the end of this file.

## Language codes and direction
| Language | lang | dir |
|---|---|---|
| Hebrew | `he` | rtl |
| Arabic | `ar` | rtl |
| English | `en` | ltr |
| Russian | `ru` | ltr |
| French | `fr` | ltr |
| Spanish | `es` | ltr |

- Use `he`, not the deprecated `iw`. A region code is optional (`he-IL`, `ar-IL`, `en-US`).
- Set `lang` and `dir` on `<html>` for each locale (3.1.1). Screen readers switch voice and pronunciation based on `lang`, so Hebrew read with an English voice is gibberish.
- Phrases in another language inside a page need `lang` on their element: `<span lang="en">Next.js</span>` inside Hebrew text (3.1.2). Proper names and technical terms everyone knows are exempt.
- Language switcher: show each language in its own language and script (עברית · العربية · English · Русский · Français · Español), mark each option with its `lang`, and use `hreflang` on links. Never use flags alone, since flags are countries, not languages (1.4.1, 2.4.4).

## RTL layout
- Use CSS logical properties (`margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`) so one stylesheet works in both directions. Tailwind: `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, and `rtl:`/`ltr:` variants.
- **Reading and focus order**: in RTL, DOM order should go from right to left visually. Don't fake RTL with `flex-direction: row-reverse` or `order`, because screen readers and Tab follow the DOM, not the visual order. Set `dir="rtl"` and keep a natural DOM order (1.3.2, 2.4.3).
- Mirror directional icons (back/next arrows, chevrons, progress) in RTL. Don't mirror logos, media play buttons, clocks or checkmarks.
- Numbers, phone numbers, emails, URLs and code stay LTR inside RTL text: wrap them in `<bdi>` or `<span dir="ltr">` so they aren't scrambled visually or by the screen reader.
- Form inputs: `dir="auto"` for free text where users may type either direction. Fields for email, URL, phone and card numbers stay `dir="ltr"`.
- React Native: `I18nManager.allowRTL(true)` / `forceRTL` for RTL locales (requires an app reload), with `start`/`end` style props. In Expo, set `"supportsRTL": true` under `extra` / the expo-localization config.

## Text and fonts
- Choose fonts with full Hebrew, Arabic and Cyrillic coverage. Missing glyphs fall back to other fonts and break the layout.
- Arabic and Hebrew with diacritics need more line height. Don't fix heights (1.4.12).
- Arabic letters connect: never add `letter-spacing` to Arabic.
- Russian, French and Spanish strings are often 20–40% longer than English. Buttons and labels must wrap, not get cut off (1.4.4, 1.4.10).
- Uppercase transforms mean nothing in Hebrew or Arabic, so never rely on case or italics for meaning. Hebrew has no italics tradition (1.4.1).

## Translating accessibility text
Everything invisible must be translated too: `alt`, `aria-label`, `accessibilityLabel`/`Hint`, `<title>`, skip links, live-region messages, error messages, `<track>` captions with the matching `srclang`. Keep them in the same i18n files as visible strings so they never stay in English.

## Accessibility statement per language
Publish the statement in each language the site serves (at least Hebrew in Israel, plus Arabic when there's an Arabic version). See `israel-statement.md`.

## AAA language criteria in each of the six languages

**Sign language for 1.2.6** - Hebrew content: Israeli Sign Language (ISL). Arabic content in Israel: usually ISL (ask the owner). English: ASL in the US, BSL in the UK. Russian: RSL. French: LSF. Spanish: LSE in Spain, or the local sign language in Latin America.

**Reading level for 3.1.5** - aim for text a 14–15-year-old can read, and add an "In short" summary when the full text is harder.
- Hebrew: שפה פשוטה. Short sentences, active verbs, everyday words, one idea per sentence. Israel has plain-language guidelines for government services that are useful as a model.
- Arabic: use Modern Standard Arabic that people can read, and avoid heavy classical vocabulary. Spoken dialect can help in audio and video, but keep written text in MSA.
- English: plain language (plainlanguage.gov style).
- Russian: ясный язык. Avoid long bureaucratic noun phrases (канцелярит).
- French: FALC (Facile à lire et à comprendre) for an easy-read version.
- Spanish: Lectura Fácil (with the UNE 153101 EX guideline) for an easy-read version.

**Pronunciation for 3.1.6** - Hebrew: add niqqud (vowel marks) on ambiguous words and names. Arabic: add tashkeel on ambiguous words. Russian: mark stress with an acute accent (за́мок / замо́к) where meaning changes. French and Spanish rarely need it, mainly for foreign names. Vowel marks also make screen readers pronounce words correctly.

**Abbreviations for 3.1.4** - Hebrew acronyms with gershayim (״), such as בע״מ and ת״א, and Arabic and Russian abbreviations (ООО, РФ) are often read letter by letter, so expand them on first use in each language.

**Glossary for 3.1.3** - keep one glossary per language in the i18n files, translated together with the UI strings.

## Testing in each language
- Do a screen-reader pass in at least Hebrew, Arabic and one LTR language. The VoiceOver/TalkBack voice must switch to the right language, and reading order must follow the RTL layout.
- Run axe or the React Native tests in every language, because translated strings can be empty, too long (cut off at 200% zoom) or lose their `lang`.
- Check 320px reflow in Russian and Spanish (the longest strings) and in Arabic (the tallest letters).
