---
name: project-kickoff
description: Start a new project from scratch - repo, branches, CI, Railway, docs. Run at the start of every project.
---
# Project Kickoff

1. **Brief:** ask (in one message): name, type (app/website+admin/landing page), target market and languages, AI provider (Claude/OpenAI), whether WhatsApp is needed. Don't start before the type is clear.
2. **Repo:** `git init`, README, `.gitignore`, `.env.example`, LICENSE, `docs/` (ADR, runbook, business, marketing), `CODEOWNERS`, PR template, issue templates.
3. **Branches:** create `develop`, `staging`, `main` in the cloud; locally only `develop` (`git checkout develop`). See `01-git-branching-workflow.md`.
4. **Branch protection** for the 3 branches: run `templates/branch-protection.sh` (needs `gh`).
5. **CI:** copy the workflows from `templates/github-workflows/` and adapt them. The `setup-github-railway-pipeline` skill.
6. **Skeleton** by type: `scaffold-nextjs-project` or `scaffold-expo-app`.
7. **Dependency scan** before locking versions: `dependency-vulnerability-scan`.
8. **Railway:** 3 environments + services (website, landing page, API, Postgres, Redis, agent).
9. **First ADR:** record the stack choices. Definition of Done in the README.
10. Report to the user what was set up and what is needed from them (permissions, keys).
