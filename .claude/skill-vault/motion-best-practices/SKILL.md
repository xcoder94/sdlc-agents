---
name: motion-best-practices
description: Motion (ex Framer Motion) animation guidance - when CSS is enough vs when to use the Motion library, and Motion for React rules. Use when designing or implementing UI transitions and animations.
---
<!-- Source: https://github.com/motiondivision/ai-kit (best-practices/) @ 1e42494 (MIT per package metadata). Only css-or-motion.md and react.md vendored; no CLI, no MCP, no Motion+ upsell. -->

# Motion best practices

- `css-or-motion.md` - decide FIRST. For a Telegram Mini App the `motion/react` package is about +46 KB gzip; prefer CSS transitions / `@starting-style` unless the decision table says otherwise.
- `react.md` - rules if the project already depends on Motion.
Do not run `npx motion-ai` (writes agent config into cwd/HOME). Do not add the Motion package without the owner's approval.
