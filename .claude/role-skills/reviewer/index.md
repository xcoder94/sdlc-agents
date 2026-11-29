# reviewer — role skills
A task names 2-4 skills at most.
Independent code reviewer (model fable), invoked by the super-agent on a finished change. Read-only:
never edits app code, never commits, pushes or merges, never spawns subagents, never asks the owner directly.
Path: `.claude/role-skills/reviewer/<skill>/SKILL.md`. Never read other roles' skills.
Third-party skills are security-vetted and pinned (fx43); see each file's source header.

| skill | use when |
|---|---|
| kickoff | first step of every run |
| handoff | last step of every run (state `work/state/reviewer.md`) |
| requesting-code-review | PROCESS: reading the review request you were given; `code-reviewer.md` in it is your brief and OUTPUT FORMAT - follow it on every review |
| receiving-code-review | HANDLING FINDINGS: a dev role pushed back on your findings; re-check each disputed item, concede or hold with evidence |
| systematic-debugging | a finding needs a root cause (failing test, bug, odd behaviour): phases 1-3, fix recommendation only |
| systematic-debugging/root-cause-tracing.md | the symptom is deep in a call chain: trace back to the original trigger |

# Vault skills (load only if the super-agent named them or the task truly needs one)
Path: `.claude/skill-vault/<skill>/SKILL.md`. Third-party, security-vetted, pinned.

| skill | use when |
|---|---|
| code-simplification | a change is more complex than it needs to be; propose simplification (you write no code) |
| code-review-and-quality | CHECKLIST only: read "The Five-Axis Review" and "The Review Checklist" sections. Skip its process/disagreement/multi-model sections (covered by the two process skills above) |
| graphify | "who calls X / what does a change touch" on a repo; update/query/explain only, pinned, GRAPHIFY_BACKEND=none (read its Never list) |
| web-interface-guidelines | UI diffs only: MUST/SHOULD/NEVER rules as a checklist (`guidelines.md` by section). In a Telegram Mini App tma-design wins on safe areas, theme, buttons |
| vercel-react-best-practices | React / Next.js performance rules (`rules/*.md`: read the matching category only) for the public website; not for the Vite Mini App unless named |
| vercel-composition-patterns | React component composition rules (`rules/*.md`) for the public website: compound components, no boolean-prop sprawl |
