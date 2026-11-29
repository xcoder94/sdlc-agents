---
name: tma-design
description: Telegram Mini App platform rules for designer and frontend - theme colors, safe areas, viewport, native bottom/back buttons, haptics, graceful degradation by device class. Use when designing or building any screen that runs inside Telegram.
---
<!-- Our own skill, drafted by innovator 2026-10-27, facts checked against core.telegram.org/bots/webapps by security (scout-security-2.md). Colour note 6.9+ added in wave 2. -->
<!--
Source (only source): Telegram Bot API - Mini Apps documentation
  https://core.telegram.org/bots/webapps  (sections: Design Guidelines, Color Schemes, Hardware-specific Optimizations,
  Initializing Mini Apps / WebApp, ThemeParams, SafeAreaInset, ContentSafeAreaInset, BottomButton, BackButton, HapticFeedback, Events)
Retrieved: 2026-10-27 by innovator. No third-party code or text. Proposal - not installed.
Version numbers below are Bot API versions where the docs state them; check with WebApp.isVersionAtLeast() before use.
-->

# tma-design - Telegram Mini App platform rules

Project baseline (client, 2026-10-27): Android 2023+ and iPhone 13+ - design rich motion for them. Older devices must stay
functional, never designed around. Rules marked "Telegram:" come from the official docs; the rest is our project rule.

## 1. Official design guidelines (Telegram: Design Guidelines)
- Mobile-first, responsive layout.
- Interactive elements mimic the style, behaviour and intent of existing UI components.
- Animations smooth, ideally 60fps.
- All inputs and images carry labels (accessibility).
- Follow the dynamic theme colors from the API and react to theme changes.
- Respect the safe area and the content safe area, especially in fullscreen, so content never overlaps Telegram controls.
- Android: the User-Agent carries the device performance class; reduce animations and effects on low-performance devices.

## 2. Color - use the theme, do not fight it
- Telegram: ThemeParams -> CSS variables `--tg-theme-<name>` (hyphenated): bg-color, text-color, hint-color, link-color,
  button-color, button-text-color, secondary-bg-color (6.1+), header-bg-color, accent-text-color, section-bg-color,
  section-header-text-color, subtitle-text-color, destructive-text-color (7.0+), section-separator-color (7.6+),
  bottom-bar-bg-color (7.10+). Scheme: `--tg-color-scheme` (light/dark).
- Telegram: `themeChanged` event - re-read themeParams/colorScheme; the UI must switch live, without reload.
- Telegram: `setHeaderColor` (6.1+), `setBackgroundColor` (6.1+) - an arbitrary #RRGGBB colour needs Bot API / WebApp 6.9+ (before 6.9 only the keywords bg_color / secondary_bg_color) - check `WebApp.isVersionAtLeast("6.9")`, `setBottomBarColor` (7.10+, on Android also tints the
  system navigation bar) - set them so Telegram chrome blends with the first screen.
- Rule: brand accent colors are allowed for marketing surfaces (banners, promos), but body text, backgrounds, separators and
  hints map to theme variables, and every brand color is checked for contrast in both light and dark schemes.

## 3. Layout - viewport and safe areas
- Telegram: `--tg-viewport-height` = live height (changes while the user drags the sheet; too slow to pin elements to it).
  `--tg-viewport-stable-height` = height in the last settled state - use it for anything anchored to the bottom.
  `viewportChanged` reports `isStateStable`.
- Telegram: `--tg-safe-area-inset-{top,bottom,left,right}` (device notches/system bars) and
  `--tg-content-safe-area-inset-{top,bottom,left,right}` (Telegram's own UI); events `safeAreaChanged`,
  `contentSafeAreaChanged`, `fullscreenChanged` (8.0+). Fullscreen via `requestFullscreen()` (8.0+).
- Rule: padding = safe-area + content-safe-area on every edge-anchored element; test in fullscreen and in the compact sheet.
- Telegram: `disableVerticalSwipes()` (7.7+) when our own vertical gestures (carousels, bottom sheets, pull-to-refresh)
  conflict with the swipe that minimizes/closes the app. Use only on screens that need it.

## 4. Native controls before custom ones
- Telegram: BottomButton - main and secondary (`type`), fields text, color, textColor, isVisible, isActive,
  isProgressVisible; `hasShineEffect` (7.10+); secondary `position` left/right/top/bottom (7.10+); methods show/hide,
  enable/disable, showProgress/hideProgress, setParams.
  Rule: the one primary CTA of a screen (add to cart, checkout, confirm) is the main BottomButton; the secondary button
  is the alternative action. `showProgress` while the request runs. Shine effect only on the single most important CTA.
- Telegram: BackButton in the header - use it for in-app back navigation instead of a drawn back arrow.
- Telegram: `enableClosingConfirmation()` (6.2+) - only while unsaved input exists (e.g. checkout form half-filled).

## 5. Haptics (Telegram: HapticFeedback, 6.1+)
- `impactOccurred(light|medium|heavy|rigid|soft)` - physical feedback for a tap/collision. Our use: add to cart = light or medium.
- `notificationOccurred(success|warning|error)` - outcome of an action (order placed: success; validation fail: error).
- `selectionChanged()` - only when a selection changes (stepper, size/flavour picker), never on confirm.
- Rule: pair haptics with the visual microinteraction, never instead of it; do not fire on scroll.

## 6. Motion and graceful degradation
- Design target: rich transitions on the baseline devices (shared-element, list reorder, springs, scroll-linked effects).
- Telegram: Android User-Agent `Telegram-Android/{app_version} ({manufacturer} {model}; Android {android_version};
  SDK {sdk_version}; {performance_class})`, class = LOW | AVERAGE | HIGH (8.0+).
- Rule: the class is a degradation signal only, never a design target. LOW -> drop decorative motion (parallax, particles,
  looping Lottie/Rive, blur) and keep functional motion short; AVERAGE/HIGH -> full design. Missing class (iOS, desktop,
  old clients) -> full design, still gated by the checks below.
- Rule: `prefers-reduced-motion: reduce` always wins - replace movement with opacity/instant state, keep haptics.
- Rule: feature-detect (`@supports`, `'startViewTransition' in document`), never version-sniff; unsupported = static but correct UI.
- Rule: heavy motion runtimes and assets load lazily outside the main chunk, after first paint; the first screen never waits on them.

## 7. Review checklist (designer hand-off and QA)
- [ ] Light and dark scheme both screenshot-checked; live theme switch works.
- [ ] Safe-area + content-safe-area applied; fullscreen and compact sheet checked.
- [ ] One primary CTA per screen, on the native main BottomButton, with progress state.
- [ ] Back navigation via BackButton.
- [ ] Haptics map to section 5; none on scroll.
- [ ] Reduced-motion and LOW-class paths verified; nothing breaks without animation support.
- [ ] Every input and image labelled.
