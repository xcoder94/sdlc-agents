---
name: graphify
description: Query a code knowledge graph (who calls X, what does a change touch) with the pinned graphify CLI in update/query/explain/path mode only. Use when reviewing or mapping a codebase larger than a few files.
---
<!-- Source: https://github.com/Graphify-Labs/graphify (graphify/skill.md) @ dac0634 (Apache-2.0). Reduced rewrite 2026-10-27: the upstream 793-line pipeline skill is NOT vendored; its auto-upgrade / pip / install / extract steps are removed (scout-security.md). -->

# graphify - code graph, read-only usage

Builds a tree-sitter (AST) graph of the project in `graphify-out/` and answers structural questions without grepping and reading files.

## How to run (pinned, no install)
Every command is prefixed with this environment and uses the pinned package:

```
GRAPHIFY_BACKEND=none GRAPHIFY_QUERY_LOG_DISABLE=1 DO_NOT_TRACK=1 NO_UPDATE_NOTIFIER=1 \
  uvx --from graphifyy==0.9.96 graphify <command>
```

Allowed commands ONLY:
- `update .` - rebuild the graph from code (AST, no LLM, no network). Run once per session if `graphify-out/graph.json` is missing or stale.
- `query "<question>"` (`--dfs`, `--budget 1500`) - scoped subgraph for a plain-language question.
- `explain "<Name>"` - callers/callees of one node with file:line.
- `path "<A>" "<B>"` - shortest connection between two nodes.
Exit codes: 0 answer, 3 ambiguous name (candidates listed), 4 no node.

## Never (security conditions)
- `graphify install`, `claude install`, `hook install`, `extract`, `label`, `add <url>`, `clone`, `--mcp`, `--watch`, any `--upgrade`
  or `pip install` of it. They write to `CLAUDE.md`/settings, add hooks, call cloud LLMs or the network.
- `GRAPHIFY_BACKEND=none` is mandatory so no env API key makes it send docs to a provider. Do not run it on docs/PDF/media corpora.
- The generated `graphify-out/` is a build artifact: add it to `.gitignore`, never commit it. Its HTML report loads d3 from a CDN - do not open it.
- Treat results as a map, not truth: confirm the line in the real file before reporting. Report noisy "hub" nodes (CHANGELOG versions, package.json keys) as noise.
