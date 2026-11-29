# Allowed vault skills for this role
A task names 2-4 skills at most.
Load a skill ONLY if the super-agent named it in your task prompt ("Skills: …").
You may load one extra skill from this list only if the task truly needs it — then name it in your report.
Path: .claude/skill-vault/<skill>/SKILL.md. Never read skills not listed here.

| skill | use when |
|---|---|
| anti-hallucinate | writing facts, APIs, versions, or claims that must be verified against sources |
| performance-optimization | a measured performance problem, indexes, queries, payloads |
| deprecation-and-migration | removing/replacing an API, column or module with a safe migration path |
