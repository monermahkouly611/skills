# WCAG 2.2 - all success criteria

Source: W3C Recommendation WCAG 2.2 (https://www.w3.org/TR/WCAG22/), scanned December 2026. Plain-language summaries below are written for this skill; the normative wording is in the W3C document. Each criterion's detailed explanation and techniques: `https://www.w3.org/WAI/WCAG22/Understanding/<id>.html` (id in the last column).

Counts: 86 active criteria - 31 A, 24 AA, 31 AAA. **This skill targets AAA = all 86.** A and AA (55) are the legal minimum in Israel (IS 5568), so label failures there as legal risk (⚖️). For how to meet and test each AAA criterion, see `aaa-implementation.md`. 4.1.1 Parsing is obsolete in 2.2 - never report it.

★ = new in WCAG 2.2.

## Contents
1. Perceivable - 1.1 Text alternatives · 1.2 Time-based media · 1.3 Adaptable · 1.4 Distinguishable
2. Operable - 2.1 Keyboard · 2.2 Enough time · 2.3 Seizures · 2.4 Navigable · 2.5 Input modalities
3. Understandable - 3.1 Readable · 3.2 Predictable · 3.3 Input assistance
4. Robust - 4.1 Compatible

---

## 1. Perceivable - users must be able to perceive the content

### 1.1 Text alternatives
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 1.1.1 | Non-text Content | A | Images, icons, charts, controls and CAPTCHAs have a text alternative with the same purpose; decorative images are hidden from assistive tech (`alt=""`). | Every `img` has meaningful or empty alt; icon buttons have a name; charts have a text summary. | non-text-content |

### 1.2 Time-based media
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 1.2.1 | Audio-only and Video-only (Prerecorded) | A | Recorded audio has a transcript; silent video has a transcript or audio track describing it. | Check each media file for a transcript. | audio-only-and-video-only-prerecorded |
| 1.2.2 | Captions (Prerecorded) | A | Recorded videos with sound have synchronized captions. | Captions exist, are accurate and in sync (auto-captions need review). | captions-prerecorded |
| 1.2.3 | Audio Description or Media Alternative (Prerecorded) | A | Visual information in video is available via audio description or a full text alternative. | Important on-screen info is spoken or in the transcript. | audio-description-or-media-alternative-prerecorded |
| 1.2.4 | Captions (Live) | AA | Live video with sound has live captions. | Live streams offer captions. | captions-live |
| 1.2.5 | Audio Description (Prerecorded) | AA | Recorded video has audio description of important visuals. | Description track or narration covers visuals. | audio-description-prerecorded |
| 1.2.6 | Sign Language (Prerecorded) | AAA | Sign language interpretation for recorded audio. | Sign interpreter present. | sign-language-prerecorded |
| 1.2.7 | Extended Audio Description (Prerecorded) | AAA | Video pauses to allow longer descriptions when gaps are too short. | Extended description available. | extended-audio-description-prerecorded |
| 1.2.8 | Media Alternative (Prerecorded) | AAA | Full text alternative for all recorded synchronized/video media. | Full transcript including visuals. | media-alternative-prerecorded |
| 1.2.9 | Audio-only (Live) | AAA | Live audio has a text alternative. | Live transcript/captions. | audio-only-live |

### 1.3 Adaptable
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 1.3.1 | Info and Relationships | A | Structure shown visually (headings, lists, tables, labels, groups) is also in the code. | Headings are `h1-h6` in order, lists are lists, data tables have `th`, inputs have labels, groups use `fieldset/legend`. | info-and-relationships |
| 1.3.2 | Meaningful Sequence | A | Reading order in code matches the meaningful visual order. | Disable CSS / use screen reader; order still makes sense (watch RTL + CSS order/flex-reverse). | meaningful-sequence |
| 1.3.3 | Sensory Characteristics | A | Instructions don't rely only on shape, colour, size, position or sound ("press the round button on the right"). | Search copy for such instructions. | sensory-characteristics |
| 1.3.4 | Orientation | AA | Content works in portrait and landscape unless one is essential. | Rotate device; no lock. In Expo, `orientation: "default"` unless essential. | orientation |
| 1.3.5 | Identify Input Purpose | AA | Fields asking for the user's own data declare their purpose (`autocomplete="email"`, `name`, `tel`...). | Personal fields have correct autocomplete / `textContentType` / `autoComplete`. | identify-input-purpose |
| 1.3.6 | Identify Purpose | AAA | Purpose of UI components, icons and regions can be programmatically determined. | Landmarks and personalisation semantics. | identify-purpose |

### 1.4 Distinguishable
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 1.4.1 | Use of Color | A | Colour is never the only way to convey meaning (errors, links in text, chart series, required fields). | Greyscale view: still understandable; links in body text underlined or 3:1 vs text plus another cue. | use-of-color |
| 1.4.2 | Audio Control | A | Audio that plays automatically for more than 3 seconds can be paused/stopped or volume-controlled. | No autoplay sound, or controls at top. | audio-control |
| 1.4.3 | Contrast (Minimum) | AA | Text 4.5:1; large text (24px, or 18.66px bold) 3:1. Logos and disabled controls exempt. | `scripts/contrast.py` on every text/background pair, including placeholder and text on images. | contrast-minimum |
| 1.4.4 | Resize Text | AA | Text can be zoomed to 200% without losing content or function. | Browser zoom 200%; mobile large font settings; no `maximum-scale=1`/`user-scalable=no`. | resize-text |
| 1.4.5 | Images of Text | AA | Use real text, not pictures of text (except logos or where essential). | Check banners/buttons for baked-in text. | images-of-text |
| 1.4.6 | Contrast (Enhanced) | AAA | Text 7:1; large text 4.5:1. | contrast.py. | contrast-enhanced |
| 1.4.7 | Low or No Background Audio | AAA | Speech has little or no background sound. | Listen. | low-or-no-background-audio |
| 1.4.8 | Visual Presentation | AAA | User-selectable colours, line width ≤80 chars, no justified text, line spacing 1.5, resize without horizontal scroll. | Inspect text blocks. | visual-presentation |
| 1.4.9 | Images of Text (No Exception) | AAA | Images of text only for decoration or where essential. | Same as 1.4.5, stricter. | images-of-text-no-exception |
| 1.4.10 | Reflow | AA | At 320 CSS px width (= 400% zoom on 1280px) content fits without two-way scrolling (except maps, tables, etc.). | Resize to 320px; no horizontal scroll for text. | reflow |
| 1.4.11 | Non-text Contrast | AA | Boundaries of inputs/buttons, focus indicators, icons and meaningful graphics have 3:1 against adjacent colours. | contrast.py on borders, icons, chart lines. | non-text-contrast |
| 1.4.12 | Text Spacing | AA | Nothing breaks when users set line-height 1.5, paragraph spacing 2x, letter spacing 0.12em, word spacing 0.16em. | Apply a text-spacing bookmarklet; no clipping (avoid fixed heights). | text-spacing |
| 1.4.13 | Content on Hover or Focus | AA | Tooltips/popovers on hover or focus can be dismissed (Esc) without moving the pointer, can be hovered themselves, and stay until dismissed. | Test tooltips with mouse and keyboard. | content-on-hover-or-focus |

## 2. Operable - users must be able to operate the interface

### 2.1 Keyboard accessible
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 2.1.1 | Keyboard | A | Everything works with a keyboard alone (no timing-dependent keystrokes). | Unplug the mouse: Tab, Shift+Tab, Enter, Space, arrows, Esc. | keyboard |
| 2.1.2 | No Keyboard Trap | A | Focus can always move away from any component (or the way out is explained). | Tab through embeds, modals, editors, maps. | no-keyboard-trap |
| 2.1.3 | Keyboard (No Exception) | AAA | Everything by keyboard with no exceptions. | See aaa-implementation.md | keyboard-no-exception |
| 2.1.4 | Character Key Shortcuts | A | Single-letter shortcuts can be turned off, remapped, or only work when the component has focus. | Check custom hotkeys. | character-key-shortcuts |

### 2.2 Enough time
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 2.2.1 | Timing Adjustable | A | Time limits can be turned off, adjusted or extended (warn and allow at least 20 s to extend), with exceptions for real-time events. | Session timeouts, OTP timers, quizzes. | timing-adjustable |
| 2.2.2 | Pause, Stop, Hide | A | Moving, blinking, scrolling or auto-updating content (carousels, tickers, animations >5 s) can be paused, stopped or hidden. | Carousels have pause; auto-play stops. | pause-stop-hide |
| 2.2.3 | No Timing | AAA | No time limits except real-time events. | See aaa-implementation.md | no-timing |
| 2.2.4 | Interruptions | AAA | Users can postpone or suppress interruptions (except emergencies). | See aaa-implementation.md | interruptions |
| 2.2.5 | Re-authenticating | AAA | After session expiry, users continue without losing data. | See aaa-implementation.md | re-authenticating |
| 2.2.6 | Timeouts | AAA | Users are warned how long inactivity can cause data loss (unless kept 20 h+). | See aaa-implementation.md | timeouts |

### 2.3 Seizures and physical reactions
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 2.3.1 | Three Flashes or Below Threshold | A | Nothing flashes more than 3 times per second (unless below flash thresholds). | Review videos/animations. | three-flashes-or-below-threshold |
| 2.3.2 | Three Flashes | AAA | Nothing flashes more than 3 times per second, at all. | See aaa-implementation.md | three-flashes |
| 2.3.3 | Animation from Interactions | AAA | Motion triggered by interaction can be disabled. | Honour `prefers-reduced-motion` (recommended even for AA). | animation-from-interactions |

### 2.4 Navigable
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 2.4.1 | Bypass Blocks | A | A way to skip repeated blocks: "skip to main content" link and/or landmarks and headings. | First Tab shows a skip link; `main`, `nav`, `header`, `footer` used. | bypass-blocks |
| 2.4.2 | Page Titled | A | Each page/screen has a unique, descriptive title. | `<title>`/Next.js `metadata.title` per route; screen titles in navigators. | page-titled |
| 2.4.3 | Focus Order | A | Focus moves in an order that preserves meaning; modals take and return focus. | Tab through; no positive `tabindex`. | focus-order |
| 2.4.4 | Link Purpose (In Context) | A | Link purpose is clear from its text plus context ("Read more" alone fails if ambiguous). | List all links; each makes sense. | link-purpose-in-context |
| 2.4.5 | Multiple Ways | AA | More than one way to find a page (menu + search, or sitemap) except steps in a process. | Check nav, search, sitemap. | multiple-ways |
| 2.4.6 | Headings and Labels | AA | Headings and labels describe topic or purpose. | Read headings outline. | headings-and-labels |
| 2.4.7 | Focus Visible | AA | Keyboard focus indicator is visible. | Never `outline: none` without a replacement; use `:focus-visible`. | focus-visible |
| 2.4.8 | Location | AAA | Users can tell where they are (breadcrumbs, current page marked). | See aaa-implementation.md | location |
| 2.4.9 | Link Purpose (Link Only) | AAA | Link text alone describes the purpose. | See aaa-implementation.md | link-purpose-link-only |
| 2.4.10 | Section Headings | AAA | Sections are organised with headings. | See aaa-implementation.md | section-headings |
| 2.4.11 ★ | Focus Not Obscured (Minimum) | AA | The focused element is not completely hidden by sticky headers, footers, cookie banners or chat widgets. | Tab with sticky UI present; use `scroll-padding-top`. | focus-not-obscured-minimum |
| 2.4.12 ★ | Focus Not Obscured (Enhanced) | AAA | No part of the focused element is hidden. | See aaa-implementation.md | focus-not-obscured-enhanced |
| 2.4.13 ★ | Focus Appearance | AAA | Focus indicator at least 2px perimeter-sized area with 3:1 change. | See aaa-implementation.md | focus-appearance |

### 2.5 Input modalities
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 2.5.1 | Pointer Gestures | A | Multi-point or path gestures (pinch, swipe paths) have a single-pointer alternative (buttons). | Carousels have arrows; maps have +/- buttons. | pointer-gestures |
| 2.5.2 | Pointer Cancellation | A | Actions fire on release (up event), so users can slide away to cancel. | Don't trigger actions on `mousedown`/`onPressIn`. | pointer-cancellation |
| 2.5.3 | Label in Name | A | The accessible name contains the visible label text (voice control users say what they see). | aria-label starts with/contains visible text. | label-in-name |
| 2.5.4 | Motion Actuation | A | Shake/tilt functions have a UI alternative and can be disabled. | Check device-motion features. | motion-actuation |
| 2.5.5 | Target Size (Enhanced) | AAA | Targets at least 44x44 CSS px. | See aaa-implementation.md | target-size-enhanced |
| 2.5.6 | Concurrent Input Mechanisms | AAA | Don't restrict input to one modality. | See aaa-implementation.md | concurrent-input-mechanisms |
| 2.5.7 ★ | Dragging Movements | AA | Anything done by dragging can also be done with single taps/clicks (sortable lists, sliders, kanban). | Each drag action has a button/menu alternative. | dragging-movements |
| 2.5.8 ★ | Target Size (Minimum) | AA | Click/tap targets are at least 24x24 CSS px, or have enough spacing (exceptions: inline text links, native controls). | Measure icon buttons, close (X) buttons, pagination. | target-size-minimum |

## 3. Understandable - content and operation must be understandable

### 3.1 Readable
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 3.1.1 | Language of Page | A | Default language is set (`<html lang="he" dir="rtl">`). | Inspect root element per locale. | language-of-page |
| 3.1.2 | Language of Parts | AA | Passages in another language are marked (`<span lang="en">`). | Check mixed-language content. | language-of-parts |
| 3.1.3 | Unusual Words | AAA | Definitions for jargon/idioms. | See aaa-implementation.md | unusual-words |
| 3.1.4 | Abbreviations | AAA | Expansions for abbreviations. | See aaa-implementation.md | abbreviations |
| 3.1.5 | Reading Level | AAA | Simpler version if text needs more than lower secondary reading level. | See aaa-implementation.md | reading-level |
| 3.1.6 | Pronunciation | AAA | Pronunciation provided where meaning depends on it (relevant for unvowelled Hebrew/Arabic). | See aaa-implementation.md | pronunciation |

### 3.2 Predictable
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 3.2.1 | On Focus | A | Focusing an element does not trigger a change of context (no auto-submit, no navigation). | Tab through; nothing jumps. | on-focus |
| 3.2.2 | On Input | A | Changing a setting (select, checkbox) does not change context unless users were told beforehand. | Selects don't navigate on change. | on-input |
| 3.2.3 | Consistent Navigation | AA | Repeated navigation appears in the same order across pages. | Compare header/menu across pages. | consistent-navigation |
| 3.2.4 | Consistent Identification | AA | Same function = same label/icon everywhere. | Compare icons and labels. | consistent-identification |
| 3.2.5 | Change on Request | AAA | Context changes only on user request. | See aaa-implementation.md | change-on-request |
| 3.2.6 ★ | Consistent Help | A | Help mechanisms (contact details, chat, FAQ link) appear in the same relative place on every page where offered. | Contact/help link in the same spot site-wide. | consistent-help |

### 3.3 Input assistance
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 3.3.1 | Error Identification | A | Errors are identified and described in text. | Submit empty/invalid form; error text names the field. | error-identification |
| 3.3.2 | Labels or Instructions | A | Inputs have labels or instructions (format, required). | Visible labels, not placeholder-only. | labels-or-instructions |
| 3.3.3 | Error Suggestion | AA | When a fix is known, suggest it ("Enter a date like 21/12/2026"). | Error messages say how to fix. | error-suggestion |
| 3.3.4 | Error Prevention (Legal, Financial, Data) | AA | For legal/financial/data-changing submissions: reversible, checked, or confirmable. | Purchases/deletes have a review or confirm step. | error-prevention-legal-financial-data |
| 3.3.5 | Help | AAA | Context-sensitive help available. | See aaa-implementation.md | help |
| 3.3.6 | Error Prevention (All) | AAA | Same as 3.3.4 for all submissions. | See aaa-implementation.md | error-prevention-all |
| 3.3.7 ★ | Redundant Entry | A | Don't ask for information the user already gave in the same process; auto-fill or offer to select it ("billing same as shipping"). | Walk multi-step flows. | redundant-entry |
| 3.3.8 ★ | Accessible Authentication (Minimum) | AA | Login does not require a cognitive test (remembering, transcribing, puzzles) unless there's an alternative: allow paste and password managers, email links, passkeys, OTP auto-fill. Object-recognition CAPTCHAs are allowed at AA. | Paste works in password/OTP fields; no "type the characters" CAPTCHA without alternative. | accessible-authentication-minimum |
| 3.3.9 ★ | Accessible Authentication (Enhanced) | AAA | As 3.3.8 without the object-recognition exception. | See aaa-implementation.md | accessible-authentication-enhanced |

## 4. Robust - works with current and future assistive technologies

### 4.1 Compatible
| # | Criterion | Lvl | What it means | How to test | id |
|---|---|---|---|---|---|
| 4.1.1 | Parsing | See aaa-implementation.md | Obsolete and removed in WCAG 2.2. Do not report. | See aaa-implementation.md | parsing |
| 4.1.2 | Name, Role, Value | A | Every custom control exposes name, role, state and value to assistive tech (and updates them). | Screen reader announces "Menu, button, collapsed"; custom toggles use `aria-pressed`/`aria-checked`/`accessibilityState`. | name-role-value |
| 4.1.3 | Status Messages | AA | Status messages (added to cart, 3 results, saved, errors after submit) are announced without moving focus. | `role="status"`/`aria-live="polite"`; RN `AccessibilityInfo.announceForAccessibility` or `accessibilityLiveRegion`. | status-messages |
