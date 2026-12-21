---
name: scaffold-expo-app
description: Create an Expo app skeleton with EAS Build for Android and iOS and a Node/Python server.
---
# Scaffold Expo App

1. `dependency-vulnerability-scan` for the Expo SDK and dependencies.
2. `create-expo-app` (strict TS, Expo Router), ESLint, Jest/RNTL, Maestro.
3. `eas.json` with development / staging(preview) / production; channels for EAS Update; `appVersionSource: remote`.
4. Set the bundle id / package name, icons, splash, minimal permissions, SecureStore, Sentry, i18n/RTL.
5. Server: Node (Fastify/NestJS) or Python (FastAPI) per the ADR; OpenAPI; auth; `/healthz`.
6. CI: EAS builds from GitHub Actions - preview from staging, production only from main.
7. Store listing: privacy policy, Data Safety/App Privacy, in-app account deletion.
8. Design: `design-from-stitch` once the skeleton is ready.
