# Noavaran project notes

- Stack: Next.js App Router, TypeScript, Tailwind and server-side JSON persistence.
- Production deployment branch: redblack; deployment workflow: .github/workflows/deploy-server.yml.
- Seed content data/*.json; admin edits persist in ignored data/runtime/content/*.json and must survive deploys.
- Admin-managed articles and services must render dynamically. Confirm pnpm build outputs dynamic routes, not SSG.
- Do not stage unrelated assets, secrets, credentials or runtime data.
- Record verified changes in docs/change-log-*.md; use typecheck, production build, browser verification.
