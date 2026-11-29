---
name: rea-reverse-engineering
description: Vault entry only - morluto/rea reverse-engineering toolkit. Lab container only, MCP with an allowlist. Not installed anywhere; do not run on the host.
---
<!-- Source: https://github.com/morluto/rea @ 2817d30 (MIT). Entry only, nothing vendored (scout-security.md, 2026-10-27). -->

# rea - NOT INSTALLED (lab container only)

One-off use for a concrete client question ("how does a competitor's app/site do X"), by security, inside the `skills-lab` container only.
- Pin the exact version; connect its MCP only with a tool allowlist. EXCLUDE: `debug-with-gdb`, `debug-with-rizin`, `install-adb-package`,
  any process-capture / runtime-capture tool (they run arbitrary commands or launch targets with user rights).
- `rea setup` rewrites agent configs - never run it. Env: `DO_NOT_TRACK=1 NO_UPDATE_NOTIFIER=1`.
- Reverse-engineering third-party apps may breach their EULA: the client decides, in writing, per case.
