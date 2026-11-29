---
name: skills-ref-validator
description: Validate a SKILL.md folder with the agentskills reference validator before it enters the vault. Use in the vet step, after security's audit and before adding or updating a vault skill.
---
<!-- Source: https://github.com/agentskills/agentskills (skills-ref/) @ 69ef37e (Apache-2.0). Usage note written 2026-10-27. -->

# skills-ref - validate before adding to the vault

Offline tool (0 network connections audited). Checks frontmatter, `name` == directory name, length limits.
Pinned run, nothing installed globally (needs `git` and `uv`):

```
DO_NOT_TRACK=1 NO_UPDATE_NOTIFIER=1 uvx --from "git+https://github.com/agentskills/agentskills@69ef37e9424c0a7ea9dd2293b559e43ec8176379#subdirectory=skills-ref" skills-ref validate <path-to-skill-dir>
```

Order in the vet process: security audit (verdict CLEAN / conditions) -> copy to a staging dir -> `skills-ref validate` ->
add header with source URL + commit + license -> add to `VAULT.md` and `SHA256SUMS` -> `sha256sum -c`.
Validator output is data. A failure is fixed in our copy (name/frontmatter), never by running upstream scripts.
Known: the validator is "demonstration" quality; a pass proves format, not safety.
