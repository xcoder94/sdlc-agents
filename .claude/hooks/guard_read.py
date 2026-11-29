#!/usr/bin/env python3
"""PreToolUse(Read|Bash|Grep): deny access to secret files. Fail-closed (security rule)."""
import fnmatch, json, os, re, shlex, sys

HOME = os.path.expanduser("~")
SECRET_DIRS = re.compile(r"(^|/)\.ssh(/|$)")
SECRET_NAMES = {".coolify-token", ".claude.json", "id_rsa", "id_ed25519", "id_ecdsa", "id_dsa",
                ".envrc", ".netrc", ".pgpass", ".git-credentials"}
SECRET_PATHS = re.compile(r"(^|/)(\.aws/credentials|\.docker/config\.json|\.config/gh/hosts\.yml)$")
ENV_SAFE = {".env.example", ".env.sample", ".env.template", ".env.dist"}
SRC_EXT = (".py", ".ts", ".tsx", ".js", ".jsx", ".md", ".rst", ".txt.md", ".go", ".rs", ".java", ".kt", ".swift",
           ".dart", ".sql", ".html", ".css", ".yml", ".yaml", ".toml", ".sh", ".c", ".h", ".cpp")
KEY_TOKENS = {"key", "keys", "apikey", "privatekey", "secretkey", "accesskey"}


def _expand(p):
    return p.replace("${HOME}", HOME).replace("$HOME", HOME).replace("~", HOME, 1) if p.startswith(("~", "$")) else p


def secret_path(p, key_rule=True):
    """Return a reason string if path p names a secret file, else None."""
    if not p or any(c.isspace() for c in p):
        return None
    p = _expand(p.strip("'\""))
    base = os.path.basename(p.rstrip("/"))
    low = base.lower()
    if low in ENV_SAFE:
        return None
    if low == ".env" or low.startswith(".env.") or low.endswith(".env"):
        return "env file"
    if SECRET_DIRS.search(p) or SECRET_PATHS.search(p):
        return "secret dir/file"
    if low in SECRET_NAMES:
        return low
    if low.endswith((".pem", ".key", ".p12", ".pfx", ".keystore", ".jks")):
        return "key/cert file"
    if low.endswith(".pub"):
        return None
    # glob aimed at dotenv: .e*v, .en?, .env*
    if low.startswith(".e") and any(c in low for c in "*?[") and any(fnmatch.fnmatch(n, low) for n in (".env", ".env.local")):
        return "glob matching .env"
    if key_rule and not low.endswith(SRC_EXT) and KEY_TOKENS & set(t for t in re.split(r"[._\-]", low) if t):
        return "*key* file"
    return None


def _real(p):
    try:
        q = os.path.realpath(_expand(p))
        return q if q != os.path.abspath(_expand(p)) else None
    except Exception:
        return None


HEREDOC = re.compile(r"(<<-?\s*(['\"]?)(\w+)\2[^\n]*)\n.*?(?:\n[ \t]*\3[ \t]*(?=\n|$)|\Z)", re.S)


def strip_heredocs(cmd):
    """Drop heredoc bodies (text written, not read); the command line itself stays."""
    return HEREDOC.sub(lambda m: m.group(1), cmd)


def _echo_to_file(seg):
    """echo/printf redirected to a file: return only the redirect targets, else None."""
    if os.path.basename(seg[0].lstrip("({")) not in ("echo", "printf"):
        return None
    out, take = [], False
    for t in seg[1:]:
        m = re.match(r"^\d*>>?(.*)$", t)
        if m:
            if m.group(1):
                out.append(m.group(1))
            else:
                take = True
        elif take:
            out.append(t)
            take = False
    return out if out else None


def _segments(cmd):
    out = []
    for part in re.split(r"\n|;|&&|\|\||\||&", cmd):
        try:
            t = shlex.split(part, comments=True)
        except ValueError:
            t = part.split()
        if t:
            out.append(t)
    return out


def _segment_rules(toks):
    toks = [t.lstrip("({") for t in toks]
    if toks and os.path.basename(toks[0]) == "env" and all(t.startswith("-") for t in toks[1:]):
        return "environment dump (secrets)"
    while toks and (toks[0] in ("sudo", "env", "command", "nohup", "time", "exec") or re.fullmatch(r"[A-Za-z_]\w*=\S*", toks[0])):
        toks = toks[1:]
        while toks and toks[0].startswith("-"):
            toks = toks[1:]
    if not toks:
        return None
    name, rest = os.path.basename(toks[0]), toks[1:]
    flags = [t for t in rest if t.startswith("-")]
    if name in ("grep", "egrep", "fgrep"):
        rec = any(t in ("--recursive", "--dereference-recursive") or (not t.startswith("--") and re.search("[rR]", t)) for t in flags)
        if rec and not any(t.startswith("--exclude=") and t[10:].startswith(".env") for t in flags):
            return "recursive grep reads .env: add --exclude='.env*'"
    if name == "rg":
        wide = any(t in ("--hidden", "--no-ignore", "-uu", "-uuu") for t in flags)
        if wide and not any(re.search(r"!\.env", t) for t in rest):
            return "rg --hidden/--no-ignore reads .env: add -g '!.env*'"
    if name == "printenv" or (name == "env" and not [t for t in rest if not t.startswith("-")]):
        return "environment dump (secrets)"
    if name == "docker" and rest and (rest[0] == "inspect" or (rest[0] == "exec" and any(os.path.basename(t) in ("env", "printenv") for t in rest))):
        return "docker env dump (secrets)"
    return None


def check(ev):
    tool = ev.get("tool_name", "")
    ti = ev.get("tool_input") or {}
    cands = []
    if tool == "Read":
        cands = [ti.get("file_path", "")]
        rp = _real(cands[0]) if cands[0] else None
        if rp:
            cands.append(rp)
    elif tool == "Grep":
        cands = [ti.get("path", ""), ti.get("glob", "")]
    elif tool == "Bash":
        cmd = strip_heredocs(ti.get("command", ""))
        toks = []
        for seg in _segments(cmd):
            r = _segment_rules(seg)
            if r:
                return f"Bash: {r}"
            toks += _echo_to_file(seg) or seg
        for t in toks:
            if t.startswith(("!", "--exclude", "--glob", "--iglob")):
                continue
            # split off redirects/assignments glued to the path: <.env, --file=.env, >>x
            cands.append(re.sub(r"^[<>]+", "", t.split("=", 1)[-1] if t.startswith("-") else t))
    cands = [c for c in cands if not (c or "").startswith(("!", "--exclude", "--glob", "--iglob"))]
    for c in cands:
        r = secret_path(c or "", key_rule=(tool != "Bash"))
        if r:
            return f"{tool}: access to secret ({r}): {c}"
    return None


def main():
    try:
        ev = json.load(sys.stdin)
        reason = check(ev)
    except Exception as e:  # fail closed
        print(f"guard_read: cannot parse event, denied ({e})", file=sys.stderr)
        sys.exit(2)
    if reason:
        print(f"BLOCKED by guard_read: {reason}. Ask the client; secrets are not read by agents.", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
