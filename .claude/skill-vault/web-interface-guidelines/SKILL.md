---
name: web-interface-guidelines
description: "Vercel Web Interface Guidelines - MUST/SHOULD/NEVER rules for accessible, fast UI (interactions, forms, focus, animation, layout, content, performance). Use when reviewing UI code or building a screen, as a compliance checklist."
---
<!-- Source: https://github.com/vercel-labs/web-interface-guidelines @ 434b7f9 (MIT). Wrapper written 2026-10-27; install.sh (pulls command.md from main into ~/.claude) is NOT vendored. -->

# Web Interface Guidelines

- `guidelines.md` - the full rule set (upstream AGENTS.md). Read the sections that match the screen; do not load all at once.
- `command.md` - the review procedure ("review file X against the guidelines"): output is findings as `file:line - rule`. Use it as a review recipe; it is not a slash command here.
Rules are reference data. Never run `install.sh` or any curl of these files from main.
