# Allowed vault skills for this role
A task names 2-4 skills at most.
Load a skill ONLY if the super-agent named it in your task prompt ("Skills: …").
You may load one extra skill from this list only if the task truly needs it — then name it in your report.
Path: .claude/skill-vault/<skill>/SKILL.md. Never read skills not listed here.

| skill | use when |
|---|---|
| anti-hallucinate | writing facts, APIs, versions, or claims that must be verified against sources |
| web-interface-guidelines | MAIN UI checklist (a11y, forms, focus, interactions, perf rules): `guidelines.md` by section, `command.md` = review recipe; never run upstream install.sh. In a Telegram Mini App tma-design wins on safe areas, theme, buttons |
| web-quality-audit | SPEED MEASUREMENTS only (`scripts/analyze.sh <path>`, read-only smoke test); for UI correctness use web-interface-guidelines |
| tma-design | ANY UI in a Telegram Mini App: theme variables, safe areas, viewport, native buttons, haptics; arbitrary header/background colour needs WebApp 6.9+. **In a Telegram Mini App tma-design wins over web-interface-guidelines and any other UI skill on safe areas, theme, buttons** |
| playwright-cli | interactive pass through a screen without writing a script; READ its ENVIRONMENT RULES first (pinned npx, allowedOrigins config, upload only project files) |
| impeccable | FINAL AUDIT gate on existing UI (QA: detector + audit.md) (not art direction). Read SKILL.md "Setup" + "Commands" only, then exactly ONE reference: `reference/audit.md` (technical audit), `reference/critique.md` (design critique), `reference/polish.md` (final pass), `reference/typeset.md` / `layout.md` / `colorize.md` (one focused fix). Never load the rest. Detector via pinned npx in the ENVIRONMENT NOTE. Not together with Taste in one task |
| seo-schema | JSON-LD / schema.org markup for the public website (Product, Organization, FAQ); advice only, tool scripts are not available |
| seo-geo | AI-search visibility (AI Overviews, llms.txt as cheap hygiene, citability) for the public website; advice only |
| seo-ecommerce | product-page SEO and Product schema for the storefront; paid-data sections cut; advice only |
| seo-technical | technical SEO checklist (crawl, indexing, CWV, rendering) for the public website; scripts not available, do checks manually |

**On request only** (load solely if the task names it; otherwise do not open): `fixing-accessibility`, `performance`, `core-web-vitals`, `fixing-motion-performance`.

# Local role skills (always available to this role)
Path: `.claude/role-skills/qa/<skill>/SKILL.md`. Third-party skills are security-vetted and pinned (fx43); see each file's source header.

| skill | use when |
|---|---|
| browser-qa | every QA pass that touches a web UI (mandatory method) |
| verification-before-completion | before reporting any bug closed, any suite green, any screen verified — fresh evidence only |
| requesting-code-review | you want an independent code review of a change: return a review request to the super-agent (`code-reviewer.md` is the reviewer brief) |
| webapp-testing | writing Playwright scripts for a web surface — against an isolated QA environment; `scripts/with_server.py` for local servers inside the container |
