---
name: scaffold-nextjs-project
description: Create a Next.js + PostgreSQL skeleton for a website and an admin system in one project, with separate folders.
---
# Scaffold Next.js

1. `dependency-vulnerability-scan` for the Next/Node/Postgres versions.
2. Create Next.js (App Router, strict TS), ESLint, Prettier, Vitest, Playwright, husky.
3. Structure: `src/app/(site)`, `src/app/(admin)`, `src/modules`, `src/lib`, `src/db`, `src/ui` (see `08-stack-web-nextjs.md`).
4. Shared infrastructure once: auth + RBAC (protected admin, noindex), i18n/RTL, design tokens, SEO helpers (metadata, sitemap, robots), error handling, logging, env validation.
5. DB: Prisma/Drizzle + first migration, local Docker Compose for Postgres/Redis, synthetic seed.
6. `/healthz`, `/readyz`. Dockerfile/Nixpacks for deploying on Railway.
7. Run the build + light tests; commit to `develop`.
8. Design comes in only now: `design-from-stitch`.
