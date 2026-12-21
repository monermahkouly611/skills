# Mobile: React Native + Expo

WCAG applies to native apps through W3C's guidance "Applying WCAG to Mobile" and the EU standard EN 301 549. In Israel, apps are covered by regulation 35C. Most criteria transfer directly. This skill targets AAA, so also apply `aaa-implementation.md`, which has an Expo note under each AAA criterion. "Page" means "screen", and "keyboard" means switch access and external keyboards. The screen readers are **TalkBack** on Android and **VoiceOver** on iOS.

## Tooling
- `eslint-plugin-react-native-a11y` in the lint config.
- Android: Accessibility Scanner app (Google). iOS: Accessibility Inspector (Xcode).
- `@testing-library/react-native` queries by role/label (`getByRole('button', { name: 'Save' })`), which tests a11y for free.
- Manual: TalkBack swipe-through and VoiceOver swipe-through of every screen, plus maximum system font size.

## AAA design tokens - put these in the theme first
```ts
import { Platform } from 'react-native';
export const a11y = {
  minTarget: Platform.select({ ios: 44, android: 48, default: 44 }), // [2.5.5]
  focusRingWidth: 3,                                                 // [2.4.13] keyboard and switch focus state
  lineHeight: (fontSize: number) => Math.round(fontSize * 1.5),     // [1.4.8]
};
// Every text/background pair ≥ 7:1 (≥ 4.5:1 for large text) in light, dark and high-contrast themes [1.4.6].
```
- Respect OS settings: `useColorScheme()`, `AccessibilityInfo.isBoldTextEnabled()` (iOS), `isGrayscaleEnabled`, `isInvertColorsEnabled`, `isReduceTransparencyEnabled`. Offer an in-app theme picker with a high-contrast option [1.4.8].
- Test at the largest OS text size, including iOS "Larger Accessibility Sizes".

## Core props
| Need | Prop | WCAG |
|---|---|---|
| Group element as one focus stop | `accessible={true}` | 1.3.1 |
| Name | `accessibilityLabel="Delete message"` (contain visible text, 2.5.3) | 1.1.1, 4.1.2 |
| Extra info | `accessibilityHint="Removes it permanently"` (short; users can turn hints off) | 3.3.2 |
| Role | `accessibilityRole="button" / "link" / "header" / "checkbox" / "switch" / "tab" / "image" / "search" / "adjustable"` | 4.1.2, 1.3.1 |
| State | `accessibilityState={{ selected, checked, disabled, expanded, busy }}` | 4.1.2 |
| Value | `accessibilityValue={{ min, max, now, text }}` for sliders/progress | 4.1.2 |
| Hide decoration | `accessibilityElementsHidden` (iOS) + `importantForAccessibility="no-hide-descendants"` (Android) | 1.1.1 |
| Modal focus containment | `accessibilityViewIsModal` (iOS); RN `Modal` handles Android | 2.4.3 |
| Live updates | `accessibilityLiveRegion="polite"` (Android) or `AccessibilityInfo.announceForAccessibility(msg)` | 4.1.3 |
| Custom actions | `accessibilityActions` + `onAccessibilityAction` (alternative to swipe/drag gestures) | 2.5.1, 2.5.7 |

Newer RN versions also accept the ARIA-style aliases (`role`, `aria-label`, `aria-checked`, ...). Use one style consistently.

```tsx
<Pressable
  onPress={toggleFav}                       // fires on release: 2.5.2 (don't use onPressIn for actions)
  accessibilityRole="button"
  accessibilityLabel={t('favorite')}
  accessibilityState={{ selected: isFav }}
  hitSlop={8}
  style={{ minWidth: 48, minHeight: 48, alignItems: 'center', justifyContent: 'center' }}  // 2.5.8
>
  <Ionicons name={isFav ? 'heart' : 'heart-outline'} size={24} accessibilityElementsHidden importantForAccessibility="no" />
</Pressable>
```

## Screens and navigation
- Set a title on every screen (`options={{ title }}` in React Navigation / expo-router `Stack.Screen`). VoiceOver/TalkBack announce it (2.4.2).
- Screen headings: `accessibilityRole="header"` on the main title (1.3.1, 2.4.6).
- After navigation or opening a sheet, move focus with `AccessibilityInfo.setAccessibilityFocus(findNodeHandle(ref.current))` when the default focus lands somewhere unhelpful.
- Reading order follows the view tree. Make sure the tree order matches the visual order, especially with RTL and `position: absolute` (1.3.2).
- Tab bars: `accessibilityRole="tab"` with `selected` state. React Navigation does this for you.

## Text and visuals
- Let text scale: don't set `allowFontScaling={false}`. Test at the largest system font and with Android "Display size". Use `maxFontSizeMultiplier` (around 2) only where layout truly breaks, never 1 (1.4.4).
- Avoid fixed heights on text containers. Use `flexWrap` and scroll views (1.4.10, 1.4.12).
- Contrast: 7:1 for text at AAA. Check the theme with `scripts/contrast.py`, in **both** light and dark mode (1.4.3, 1.4.11).
- Targets: Apple recommends 44x44 pt and Android 48x48 dp. Use these, since they are above the 24px AA minimum (2.5.8).
- Reduce motion: `AccessibilityInfo.isReduceMotionEnabled()`, and with Reanimated `useReducedMotion()`. Disable parallax and big transitions (2.3.3, a good idea at AA too).
- Orientation: in `app.json` use `"orientation": "default"` unless one orientation is essential (1.3.4).

## Forms
- A visible `Text` label above each `TextInput`, with `accessibilityLabel` matching the visible label. iOS `accessibilityLabelledBy` is not reliable, so prefer an explicit label.
- `autoComplete="email" | "name" | "tel" | "postal-code" | "password" | "one-time-code"` and iOS `textContentType` (1.3.5, 3.3.8).
- Don't block paste. Support password managers and SMS OTP auto-fill (3.3.8).
- On errors: show the error text next to the field, announce it with `announceForAccessibility`, and move focus to the first invalid field (3.3.1, 4.1.3).
- Correct `keyboardType` and `returnKeyType`. Use `onSubmitEditing` to move to the next field.

## Gestures
- Every swipe action (swipe-to-delete, swipe between cards) needs a visible button **or** an `accessibilityActions` entry (2.5.1, 2.5.7).
- Shake-to-undo or tilt features need a UI alternative and a way to turn them off (2.5.4).

## Media
- `expo-video` / `expo-av`: provide caption tracks (VTT) and a transcript screen (1.2.x).
- No autoplay with sound (1.4.2).

## Build and test before release
1. TalkBack pass on Android: swipe through each screen. Every element should be announced with name, role and state, in a sensible order.
2. VoiceOver pass on iOS (TestFlight build).
3. Largest font size and Display size: nothing cut off or overlapping.
4. External Bluetooth keyboard or Switch Access: every action can be reached.
5. Dark mode contrast.
