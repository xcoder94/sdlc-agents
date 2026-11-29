# Allowed vault skills for this role
A task names 2-4 skills at most.
Load a skill ONLY if the super-agent named it in your task prompt ("Skills: …").
You may load one extra skill from this list only if the task truly needs it — then name it in your report.
Path: .claude/skill-vault/<skill>/SKILL.md. Never read skills not listed here.

| skill | use when |
|---|---|
| anti-hallucinate | writing facts, APIs, versions, or claims that must be verified against sources |
| ux-heuristics | UX audit: Nielsen heuristics, Krug, WCAG checklist, dark patterns (reference/audit-template) |
| cro-methodology | conversion work: funnel analysis, A/B methodology, objections, copy (no affiliate links) |
| microinteractions | designing/implementing triggers, feedback, loops of small interactions |
| tma-design | ANY UI in a Telegram Mini App: theme variables, safe areas, viewport, native buttons, haptics; arbitrary header/background colour needs WebApp 6.9+. **In a Telegram Mini App tma-design wins over web-interface-guidelines and any other UI skill on safe areas, theme, buttons** |
| motion-best-practices | choosing CSS vs the Motion library, Motion-for-React rules |
| impeccable | FINAL AUDIT of a finished design (not art direction). Read SKILL.md "Setup" + "Commands" only, then exactly ONE reference: `reference/audit.md` (technical audit), `reference/critique.md` (design critique), `reference/polish.md` (final pass), `reference/typeset.md` / `layout.md` / `colorize.md` (one focused fix). Never load the rest. Detector via pinned npx in the ENVIRONMENT NOTE. Not together with Taste in one task |
| design-taste-frontend | ART DIRECTION for a new/redesigned look (not an audit). Read SKILL.md sections "The run" steps 1-4 and 7-8 only, then only the matching `references/`: `type.md` (fonts), `colour.md`, `layout.md`, `motion.md`, `copy.md`, `tells.md` (anti-slop list), `app-screens.md` (app/Mini App screens - use this one, not the landing-page parts), `critique.md` (look-and-fix). Never load all references. Run scripts with `TASTE_SKILL_HISTORY=.taste-skill/history.json`. Not together with Impeccable in one task |
| frontend-design | ART DIRECTION brief for a public website (anti-"AI tells", plan then critique); SKILL.md only. One of frontend-design / design-taste-frontend per task, not both |
| gsap-core, gsap-scrolltrigger, gsap-performance, gsap-react | KNOWLEDGE ONLY on GSAP technique for the public website. The GSAP library is NOT approved (weight); CSS scroll-driven animation first; never `npm install gsap` without the owner |
| anatomy | ONE editorial isometric SVG explainer section, on request only (task must name it). Authoring is heavy; verify scripts open LOCAL pages only; no publish flow (cut) |
**On request only** (load solely if the task names it; otherwise do not open): `awesome-design-md (when a concrete brand reference is needed: open ONE brand DESIGN.md)`, `frontend-ui-engineering`.
