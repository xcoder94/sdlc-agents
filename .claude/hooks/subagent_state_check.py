#!/usr/bin/env python3
"""SubagentStop: block once (stop_hook_active respected) if work/state/<role>.md was not touched during the run (CLAUDE.md rule 10)."""
import json, os, sys, time, datetime

def _start(ev):
    tp = ev.get("agent_transcript_path") or ""
    try:
        with open(tp) as f:
            ts = json.loads(f.readline()).get("timestamp")
        return datetime.datetime.fromisoformat(ts.replace("Z", "+00:00")).timestamp()
    except Exception:
        return time.time() - 3600  # fallback: last hour

def _root(cwd):
    d = os.environ.get("CLAUDE_PROJECT_DIR") or cwd
    while d and d != "/":
        if os.path.isdir(os.path.join(d, "work", "state")):
            return d
        d = os.path.dirname(d)
    return None

def check(ev):
    if ev.get("stop_hook_active"):
        return None  # already blocked once in this run: never loop
    role = ev.get("agent_type") or ""
    if not role or "/" in role:
        return None
    root = _root(ev.get("cwd") or os.getcwd())
    if not root:
        return None
    agents = os.path.join(root, ".claude", "agents", role + ".md")
    if not os.path.exists(agents):
        return None  # not one of our roles (general-purpose, Explore...)
    st = os.path.join(root, "work", "state", role + ".md")
    if not os.path.exists(st):
        return f"role '{role}': work/state/{role}.md is missing. Run your handoff skill now and write work/state/{role}.md, then finish."
    if os.path.getmtime(st) < _start(ev):
        return f"role '{role}': work/state/{role}.md was not updated in this run. Run your handoff skill now and update it, then finish."
    return None

def main():
    try:
        msg = check(json.load(sys.stdin))
    except Exception:
        sys.exit(0)  # non-blocking by design
    if msg:
        print(json.dumps({"decision": "block", "reason": msg}))

if __name__ == "__main__":
    main()
