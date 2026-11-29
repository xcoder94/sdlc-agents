# Allowed vault skills for the super-agent (orchestrator)
A task names 2-4 skills at most.
Only the skills listed here. Path: .claude/skill-vault/<skill>/SKILL.md.
The orchestrator does not read other roles' skills and does not pass its own to other roles.

| skill | use when |
|---|---|
| doubt-driven-development | CHALLENGE a decision, plan or design before committing to it (fresh-context doubt). Not evidence of "done": proving a result needs the command run (verification-before-completion, role-side). Never inside subagents |
