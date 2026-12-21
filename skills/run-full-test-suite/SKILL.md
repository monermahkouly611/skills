---
name: run-full-test-suite
description: Run the full tests (e2e, performance, security, accessibility and more) before promoting beyond develop.
---
# Full Test Suite

Run and report in a table (passed/failed/skipped + reason). See `03-testing-standards.md`.
1. Lint, typecheck, unit, integration, contract.
2. E2E: Playwright (web) / Maestro (app) on the main scenarios.
3. Regression + smoke; migrations forward and back.
4. Performance: k6 load/stress/soak + Lighthouse (CWV).
5. Security: CodeQL/Semgrep, ZAP baseline, `dependency-vulnerability-scan`, gitleaks, Trivy.
6. Accessibility: axe. Browser/device compatibility. i18n/RTL.
7. Backup/restore + rollback drill on staging.
Failure = stop the promotion, open an issue with a repro. Never mark "green" without a real run.
