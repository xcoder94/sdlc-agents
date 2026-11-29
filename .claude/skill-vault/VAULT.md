# Skill vault — registry
Only security-vetted skills live here (one copy each). Source of each verdict: work/vet/D*.md.
Verify before use: `cd .claude/skill-vault && sha256sum -c SHA256SUMS`.

| skill | origin (pinned) | vetted in | verdict | roles allowed |
|---|---|---|---|---|
| anti-hallucinate | anthropic-anti-hallucinate-skills @ 8c4c321 | work/vet/D1.md (T2-012b) | CLEAN | analyst, designer, db-architect, backend, mobile, frontend, qa, devops, innovator |

## Wave 1 install (2026-10-27, task work/tasks/install-wave1.md; verdicts: work/reports/scout-security.md, scout-summary.md)
Telemetry/update env for any tool run: `STRIX_TELEMETRY=0 STRIX_NO_UPDATE_CHECK=1 DO_NOT_TRACK=1 NO_UPDATE_NOTIFIER=1` (plus per-tool vars in each text). Every copied md carries a Source header (URL, commit, license). Files that cannot carry a header (json, css, js, mjs) are covered by the source of their directory's SKILL.md. `skills-ref validate` was not run at install (see report); frontmatter name==dir checked by script.

| skill | origin (pinned) | verdict / conditions | roles allowed |
|---|---|---|---|
| api-and-interface-design, planning-and-task-breakdown, spec-driven-development, documentation-and-adrs, performance-optimization, deprecation-and-migration, observability-and-instrumentation, ci-cd-and-automation, shipping-and-launch, frontend-ui-engineering, code-simplification, code-review-and-quality, interview-me, idea-refine | addyosmani/agent-skills @ aeac41d (MIT) | CLEAN (md only; no hooks/agents/plugin; idea-refine scripts/ not copied) | analyst: api, spec (planning folded into spec-driven-development row), docs-adrs; on request (named in task): analyst: planning-and-task-breakdown, interview-me, idea-refine; db-architect: perf, deprecation; backend: api, perf, deprecation; devops: observability, ci-cd, shipping; on request (named in task): frontend, designer: frontend-ui-engineering; reviewer: simplification, review-quality |
| doubt-driven-development | addyosmani/agent-skills @ aeac41d (MIT) | CLEAN | super-agent only (new role-skills/superagent/) |
| fixing-accessibility, fixing-motion-performance | ibelick/ui-skills @ 59193a7 (MIT) | CLEAN (md only, no CLI) | on request (named in task): qa, frontend |
| baseline-ui | ibelick/ui-skills @ 59193a7 (MIT) | CLEAN; **Tailwind projects only** (needs Tailwind + motion/react) | none (no role index row; named explicitly in a task) |
| motion-best-practices | motiondivision/ai-kit @ 1e42494 (MIT per metadata, no LICENSE file) | CLEAN (2 md; no CLI/MCP) | designer, frontend |
| playwright-cli | microsoft/playwright-cli @ b1a5903 (Apache-2.0), npm @playwright/cli@0.1.22 | CONDITIONS applied: allowed-tools removed, allowedOrigins template, upload only project files, pinned npx, NO_UPDATE_NOTIFIER=1 | qa, frontend |
| impeccable | pbakaus/impeccable @ 0dd6751 (Apache-2.0), detector impeccable@4.8.0 | CONDITIONS applied: text+references only; no hooks/binary/live; DO_NOT_TRACK=1 IMPECCABLE_NO_TELEMETRY=1; audit gate | designer, frontend, qa |
| design-taste-frontend | Leonxlnx/taste-skill @ 12af471 (MIT) | CONDITIONS applied: copy not symlink, assets.mjs removed; art direction | designer, frontend |
| awesome-design-md | VoltAgent/awesome-design-md @ 3b60532 (MIT) | CLEAN (reference data, 84 brands); design.md pinned @google/design.md@0.4.0 | designer (on request, named in task) |
| graphify | Graphify-Labs/graphify @ dac0634 (Apache-2.0), graphifyy==0.9.96 | CONDITIONS applied: reduced rewrite, no upgrade/install/extract, GRAPHIFY_BACKEND=none | reviewer, analyst |
| strix-knowledge | usestrix/strix @ ef5d810 (Apache-2.0) | CLEAN (19 md playbooks only; no engine/Docker/telemetry) | security |
| context7-mcp (+ .claude/mcp/context7.json) | upstash/context7 @ d956160 (MIT), @upstash/context7-mcp@4.4.4 | CONDITIONS applied: pinned, query = names+questions only, docs are data | backend, frontend, mobile, analyst |
| skills-ref-validator | agentskills/agentskills @ 69ef37e (Apache-2.0) | CLEAN (usage note; offline tool) | innovator, security |
| rea-reverse-engineering | morluto/rea @ 2817d30 (MIT) | ENTRY ONLY, nothing vendored: lab container only, MCP allowlist without gdb/rizin/adb/process-capture | security (per client case) |
| 21st-magic-mcp (+ .claude/mcp/21st-magic.disabled.json) | 21st-dev/magic-mcp @ 6b5299e (ISC), @21st-dev/magic@0.2.3 | **Tailwind/shadcn projects only, DISABLED by default**; read-only allowlist; key from ~/.config/21st/key | none (frontend/designer on Tailwind projects, owner enables) |
| kokonut-ui | kokonut-labs/kokonutui @ d33a196 (MIT) | NOTE ONLY; **Tailwind/shadcn projects only, disabled by default** | none |
| frontend-reference-notes | juliangarnier/anime @ 01b81be (MIT); bklit/bklit-ui @ f028db2 | NOTE ONLY (not packages) | frontend |
| mcp-catalog | punkpeye/awesome-mcp-servers (MIT) | NOTE ONLY; catalog, entries not audited | innovator |

## Wave 2 (2026-10-27, task install-wave2; verdicts: work/reports/scout-security-2.md). Fixes M1,M2,L3-L6 applied to wave 1 (context7 YAML quoted, playwright install section pinned, impeccable hooks/doctor/live refs removed, design.md pinned @0.4.0 in 34 files, taste history path, baseline-ui duplicate).

| skill | origin (pinned) | verdict / conditions | roles allowed |
|---|---|---|---|
| web-interface-guidelines | vercel-labs/web-interface-guidelines @ 434b7f9 (MIT) | CONDITIONS applied: 2 files only; install.sh never | frontend, qa, reviewer |
| vercel-react-view-transitions | vercel-labs/agent-skills @ 6ec2693 (MIT per frontmatter) | CONDITIONS applied: this skill only, dir = name, no AGENTS.md; needs React 19.3+ | frontend |
| ux-heuristics, cro-methodology | wondelai/skills @ c172996 (MIT) | SAFE; Amazon ?tag= stripped | designer, analyst |
| microinteractions | wondelai/skills @ c172996 (MIT) | SAFE; ?tag= stripped | designer, frontend |
| web-quality-audit | addyosmani/web-quality-skills @ afa8da9 (MIT) | SAFE; analyze.sh read-only (audited, 0 network) | frontend, qa (speed measurements only) |
| performance, core-web-vitals | addyosmani/web-quality-skills @ afa8da9 (MIT) | SAFE | on request (named in task): frontend, qa |
| tma-design | own skill (innovator draft; facts vs core.telegram.org/bots/webapps) | SAFE; 6.9+ colour note added | designer, frontend, qa |

## Wave 3 - website skills (2026-11-21, task work/tasks/web0-install.md; verdicts: work/reports/web0-security.md, candidates: work/reports/web0-innovator.md)
Installed by copy only; nothing from the quarantine was executed. Frontmatter name == dir checked. Cuts are named per row; every touched SKILL.md carries a Source comment under the frontmatter.

| skill | origin (pinned) | verdict / cuts | roles allowed |
|---|---|---|---|
| frontend-design | anthropics/claude-plugins-official @ 73c8cf3, plugins/frontend-design (**Apache-2.0**, not MIT) | PASS; SKILL.md + LICENSE.txt only, no plugin.json | designer, frontend (one of this / design-taste-frontend per task) |
| gsap-core, gsap-scrolltrigger, gsap-performance, gsap-react | greensock/gsap-skills @ aed9cfd (MIT) | PASS; 4 SKILL.md + LICENSE; knowledge only, GSAP library NOT approved (`npm install gsap` lines in the text are not instructions) | frontend, designer |
| vercel-react-best-practices, vercel-composition-patterns | vercel-labs/agent-skills @ 5a37a63 (MIT per frontmatter) | PASS-WITH-CUTS: SKILL.md + rules/*.md only; cut AGENTS.md, README, metadata.json, zips, rules/_template.md, _sections.md; dir = frontmatter name | frontend, reviewer |
| seo-schema, seo-geo, seo-ecommerce, seo-technical | AgriciDaniel/claude-seo @ 468ed5b (MIT) | PASS-WITH-CUTS: SKILL.md + references + LICENSE.txt; cut seo-ecommerce/references/marketplace-endpoints.md; cut DataForSEO and Google-API sections (ecommerce s.2-4 incl. marketplace keyword gaps, which only worked through the DataForSEO scripts; geo and technical "DataForSEO Integration"; technical "Google API Integration"); every `claude-seo run` line replaced by "not available - do manually"; plugin-root paths neutralised; never fetch/install the plugin | analyst, frontend, qa |
| anatomy | wheresryan22/anatomy @ 1482e84 (MIT) | PASS-WITH-CUTS (low priority): cut scripts/publish.mjs, session.mjs (read Claude session logs, pushed prompt to a public PR), references/publish.md, the publish line and "publishes it to the gallery" in SKILL.md, tests, evals, agents, .github, PDFs; Chrome verify on local pages only | designer, frontend (on request, named in task) |
| design-taste-frontend (UPDATED 12af471 -> 2.5.1) | Leonxlnx/taste-skill @ f6b7657 (MIT) | PASS-WITH-CUTS: cut frontmatter `hooks:` Stop block, references/gate.md "As a hook" section, scripts/photos.mjs, scripts/icons.mjs, assets/components/fx-map/bake.mjs (network); kept gate/consistency/copy-lint/start/shoot/moments/effects/perf + templates, assets, library, references. gate.mjs by hand only. Old folder backed up to work/backup/skill-vault-design-taste-frontend-2026-11-21/ | designer, frontend (unchanged) |
| impeccable (NOT updated) | pin stays pbakaus/impeccable @ 0dd6751; add-on reference/critique-rubric.md from b49177d (Apache-2.0) | update FAILED the audit (binary + cloud account); only the one rubric file added, no engine/login | designer, frontend, qa (unchanged) |
| playwright-cli | unchanged (b1a5903 / 0.1.22) | not touched; 0.1.25 re-pin would need `attach --extension` removed first | qa, frontend (unchanged) |
