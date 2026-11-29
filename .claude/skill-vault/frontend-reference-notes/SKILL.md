---
name: frontend-reference-notes
description: Short notes on anime.js and Bklit UI (when to use, bundle cost). Use when a frontend task asks for complex animation or charts and you must decide whether to add a library.
---
<!-- Sources: https://github.com/juliangarnier/anime @ 01b81be (MIT), https://github.com/bklit/bklit-ui @ f028db2 (MIT; packages/studio proprietary). Notes written 2026-10-27 from scout-innovator-B.md. Not packages. -->

# Frontend library notes (decide before adding any dependency)

| lib | use only when | cost | note |
|---|---|---|---|
| anime.js v4 | complex SVG / timeline / stagger animation CSS cannot do | `animate` 12.7 KB gzip (+11% on a 114 KB main chunk); package 44 KB | imperative; in React via ref/useEffect (unidiomatic); no official skill/MCP |
| Bklit UI | a web admin/dashboard with charts exists AND the project uses Tailwind 4 | visx + d3 + Motion + Tailwind: heavy | never in a customer Mini App; `packages/studio` is proprietary - do not copy |
Default: CSS transitions first (see motion-best-practices). Adding a package needs the owner's approval (AGENTS.md rules).
