---
name: setup-github-railway-pipeline
description: Set up a GitHub Actions pipeline and automatic deploys to Railway by branch develop/staging/main.
---
# GitHub -> Railway Pipeline

1. In Railway: a Project with Environments `development`, `staging`, `production`. Connect each Environment to the GitHub repo and tie it to a branch: develop / staging / main. Turn on "Wait for CI" so the deploy waits for green checks.
2. Copy from `templates/github-workflows/`: `ci-light.yml` (PRs before develop), `ci-full.yml` (PRs to develop/staging/main), `promote.yml` (opens a promotion PR).
3. Set Secrets in GitHub and Variables in Railway for each environment separately.
4. Required status checks: lint, typecheck, unit, build, security, and for the full run also e2e/perf/a11y. Run `templates/branch-protection.sh`.
5. Pre-deploy: migrations. Post-deploy: smoke tests + rollback on failure.
6. Verify: a test PR to develop -> confirm it deploys to Development only; promote -> staging; promote -> main.
7. Document in `docs/runbook.md` how to do a rollback.
