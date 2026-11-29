#!/usr/bin/env python3
"""PreToolUse(Bash): deny destructive/unsafe shell commands. Fail-closed on parse errors.
Release flag: a push to main/master is allowed only if the command carries RELEASE_APPROVED=1
(the orchestrator adds it only after the client's word)."""
import json, os, re, shlex, sys, tempfile

HOME = os.path.expanduser("~")
MAIN = {"main", "master"}
SAFE_RM_DIRS = {"node_modules", "__pycache__", ".venv", "dist", "build", ".pytest_cache", ".mypy_cache", "scratch"}
WRITE_CMDS = {"cp", "mv", "rm", "tee", "touch", "mkdir", "rmdir", "ln", "chmod", "chown", "install",
              "rsync", "truncate", "dd", "sed", "perl", "unlink", "tar", "unzip", "patch", "git"}
READ_CMDS = {"cat", "ls", "grep", "rg", "head", "tail", "wc", "stat", "diff", "find", "jq", "less", "file", "du", "cd", "echo", "test"}


def _exp(p):
    p = p.strip("'\"")
    tmp = os.environ.get("TMPDIR")
    if tmp:
        p = p.replace("${TMPDIR}", tmp).replace("$TMPDIR", tmp)
    if p.startswith("~"):
        p = HOME + p[1:]
    return p.replace("${HOME}", HOME).replace("$HOME", HOME)


def _segments(cmd):
    out = []
    for part in re.split(r"\n|;|&&|\|\||\|(?!\|)|&(?!&)", cmd):
        part = re.sub(r"<\(", "", part)
        part = part.strip()
        if part:
            try:
                out.append(shlex.split(part, comments=True))
            except ValueError:
                out.append(part.split())
    return out


def _branch(cwd, cdir=None):
    d = cdir or cwd or "."
    try:
        head = open(os.path.join(_exp(d), ".git", "HEAD")).read().strip()
        return head.rsplit("/", 1)[-1] if head.startswith("ref:") else ""
    except Exception:
        return ""


WRAP = {"sudo", "env", "command", "nohup", "time", "exec", "nice"}


def _norm(toks):
    """Strip leading ( { wrapper words and VAR=val; return (assignments, remaining tokens)."""
    toks = list(toks)
    if toks:
        toks[0] = toks[0].lstrip("({")
        if not toks[0]:
            toks = toks[1:]
    if toks:
        toks[-1] = toks[-1].rstrip(")")
    assigns = []
    while toks:
        t = toks[0]
        if re.fullmatch(r"[A-Za-z_]\w*=.*", t):
            assigns.append(t)
        elif os.path.basename(t) in WRAP:
            toks = toks[1:]
            while toks and toks[0].startswith("-"):
                toks = toks[1:]
            continue
        else:
            break
        toks = toks[1:]
    return assigns, toks


def _git(toks):
    """Return (args_after_subcommand_incl_sub, -C dir) for a git invocation, else None."""
    if not toks or os.path.basename(toks[0]) != "git":
        return None
    j, cdir = 1, None
    while j < len(toks) and toks[j].startswith("-"):
        if toks[j] == "-C" and j + 1 < len(toks):
            cdir = toks[j + 1]; j += 1
        elif toks[j] in ("-c", "--git-dir", "--work-tree") and j + 1 < len(toks):
            j += 1
        j += 1
    return (toks[j:], cdir) if j < len(toks) else None


def _rm_ok(target, cwd):
    t = _exp(target)
    if "$" in t or "`" in t:
        return False
    if t in ("", "/", "*", ".", ".."):
        return False
    p = os.path.normpath(os.path.join(cwd or os.getcwd(), t))
    roots = [tempfile.gettempdir(), os.environ.get("TMPDIR") or "", "/tmp/claude", "/tmp/claude-1000"]
    work = os.path.join(cwd or "", "work")
    roots = [os.path.normpath(r) for r in roots if r] + ([os.path.normpath(work)] if cwd else [])
    for r in roots:
        if r not in ("/", "/tmp") and p.startswith(r + os.sep):
            return True
    parts = p.split(os.sep)
    if parts[-1] in SAFE_RM_DIRS or "scratch" in parts or "scratchpad" in parts:
        return True
    return False


def check(ev):
    if ev.get("tool_name") != "Bash":
        return None
    cmd = (ev.get("tool_input") or {}).get("command", "")
    cwd = ev.get("cwd") or os.getcwd()

    if re.search(r"\b(curl|wget)\b[^|;&\n]*\|\s*(sudo\s+)?(env\s+)?\S*(sh|bash|zsh|dash|python3?)\b", cmd) or \
       re.search(r"\b(sh|bash|zsh)\s+-c\s+[\"']?\$\(\s*(curl|wget)\b", cmd) or \
       re.search(r"\b(sh|bash|zsh|source|\.)\s+<\(\s*(curl|wget)\b", cmd):
        return "curl|wget piped into a shell/interpreter"

    curdir = cwd
    for raw in _segments(cmd.replace("<(", " (")):
        assigns, toks = _norm(raw)
        if not toks:
            continue
        released = "RELEASE_APPROVED=1" in assigns
        name = os.path.basename(toks[0])
        if name == "cd" and len(toks) > 1:
            curdir = os.path.normpath(os.path.join(curdir, _exp(toks[1])))
            continue
        g = _git(toks)
        if g:
            args, cdir = g
            sub, rest = args[0], args[1:]
            if sub == "push":
                if any(a in ("-f", "--force") or a.startswith("--force") or (a.startswith("+") and len(a) > 1)
                       or re.fullmatch(r"-[a-zA-Z]*f[a-zA-Z]*", a) for a in rest):
                    return "git push --force"
                pos = [a for a in rest if not a.startswith("-")]
                to_main = any(a.split(":")[-1].replace("refs/heads/", "") in MAIN for a in pos[1:]) \
                    or any(a in ("--all", "--mirror") for a in rest)
                bare = len(pos) <= 1 and _branch(curdir, cdir) in MAIN
                if (to_main or bare) and not released:
                    return "git push to main/master without RELEASE_APPROVED=1 (only on the client's word)"
            if sub == "reset" and "--hard" in rest:
                tgt = [a for a in rest if not a.startswith("-")]
                if _branch(curdir, cdir) in MAIN or any(a.split("/")[-1] in MAIN for a in tgt):
                    return "git reset --hard on main/master"
        if name == "rm":
            flags = "".join(t.lstrip("-") for t in toks[1:] if t.startswith("-") and not t.startswith("--"))
            long_ = [t for t in toks[1:] if t.startswith("--")]
            rec = "r" in flags.lower() or "--recursive" in long_
            frc = "f" in flags or "--force" in long_
            if rec and frc:
                for t in [t for t in toks[1:] if not t.startswith("-")]:
                    if not _rm_ok(t, curdir):
                        return f"rm -rf outside tmp/scratch/work: {t}"
        # writes into ~/.claude
        claude = os.path.normpath(os.path.join(HOME, ".claude"))
        touches, redirect = False, False
        for k, t in enumerate(toks):
            m = re.match(r"^(>>?)(.*)$", t)
            tp = m.group(2) if m and m.group(2) else (toks[k + 1] if m and k + 1 < len(toks) else t)
            p = os.path.normpath(_exp(tp)) if tp else ""
            if p == claude or p.startswith(claude + os.sep):
                touches = True
                redirect = redirect or bool(m)
        if touches and (redirect or name not in READ_CMDS):
            if not (name == "git" and g and g[0][0] in ("status", "log", "diff", "show")):
                return "write into ~/.claude"
    return None


def main():
    try:
        ev = json.load(sys.stdin)
        reason = check(ev)
    except Exception as e:  # fail closed
        print(f"guard_bash: cannot parse event, denied ({e})", file=sys.stderr)
        sys.exit(2)
    if reason:
        print(f"BLOCKED by guard_bash: {reason}. If the client explicitly asked for it, he runs it himself.", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
