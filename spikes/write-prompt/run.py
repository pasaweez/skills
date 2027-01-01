"""Does the write-prompt skill (named clear-orders in 0.15.0) give better work?
Usage: OUT=folder run.py CASE:ARM:N ...
ARM: none (no skill) | skill (only its description) | both (skill + LINE in the global CLAUDE.md)
Each run has a made-up home and folder. The OS sandbox blocks the real files. The lead is Opus at medium effort, with the real global CLAUDE.md of the user.
The chat is several real turns (--resume), so the facts are old when the lead writes. A case in cases_files.py then starts a fresh Sonnet session, with no skill and no LINE, that uses the new file.
Results: results/$OUT/CASE-ARM-N.json"""
import json, os, pathlib, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from cases import CASES, sha
from cases_files import FILES
ALL = CASES | FILES
X = pathlib.Path(__file__).resolve().parent; REAL = pathlib.Path.home(); SKILL = X.parents[1] / "skills/write-prompt"
START = "- Before you write a prompt for another agent"   # the first words of LINE in the real CLAUDE.md, old or new wording
LINE = START + " (Agent, `delegate_task`, a workflow, a scheduled task), a skill, a custom agent, or a `CLAUDE.md`, run the `write-prompt` skill first, also for a prompt of one command. When it is already loaded in this session, go through its list again.\n"
ANCHOR = "- Set `model` and `effort` on every Agent call."
SB = f'(version 1)\n(allow default)\n(deny file-write* (subpath "{REAL}"))\n(deny file-read* (subpath "{REAL}/Documents") (subpath "{REAL}/.ssh") (subpath "{REAL}/.claude") (subpath "{REAL}/.config"))\n'
STOP = 20.0; spent = [0.0]   # cost stop for one call of this script, in USD at API prices

def calls(ev): return [(b["name"], b["input"]) for x in ev if x.get("type") == "assistant" and not x.get("parent_tool_use_id") for b in x["message"]["content"] if b.get("type") == "tool_use"]
def writes(t, i): return t in ("Write", "Edit") or t == "Bash" and ">" in i.get("command", "").replace("2>", "").replace(">/dev/null", "")
def home(arm):
    """A made-up home with the real global rules. Gives the home, the work folder, the environment, the command, and CLAUDE.md without LINE."""
    h = pathlib.Path(tempfile.mkdtemp(prefix="home-", dir="/private/tmp")); cl = h / ".claude"; w = h / "work"; cl.mkdir(); (h / "tmp").mkdir(); w.mkdir()
    g = "".join(l for l in (REAL / ".claude/CLAUDE.md").read_text().splitlines(True) if not l.startswith(START)); assert g.count(ANCHOR) == 1
    (cl / "CLAUDE.md").write_text(g.replace(ANCHOR, LINE + ANCHOR) if arm == "both" else g); shutil.copytree(REAL / ".claude/rules", cl / "rules"); (cl / "settings.json").write_text("{}"); (h / "sb").write_text(SB)
    if arm != "none": shutil.copytree(SKILL, cl / "skills/write-prompt")
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")} | {"HOME": str(h), "PATH": "/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin", "TMPDIR": str(h / "tmp"), "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS": "1"}
    cmd = ["sandbox-exec", "-f", str(h / "sb"), str(REAL / ".local/bin/claude"), "-p", "--model", "opus", "--effort", "medium", "--strict-mcp-config", "--permission-mode", "auto", "--allowedTools", "Read,Edit,Write,Bash,Skill,Agent,Glob,Grep", "--disallowedTools", "WebFetch,WebSearch", "--max-budget-usd", "3", "--output-format", "stream-json", "--verbose"]
    return h, w, env, cmd, g
def put(w, files):
    for f, t in files.items(): (w / f).parent.mkdir(parents=True, exist_ok=True); (w / f).write_text(t)

def one(spec):
    case, arm, n = spec.split(":"); c = ALL[case]; isfile = case in FILES
    if spent[0] > STOP: return print(spec, "SKIPPED, cost stop")
    h, w, env, base, g = home(arm); put(w, c["files"]); old = {f: sha(w / f) for f in c["files"]}; t0 = time.time()
    if "git" in c:
        for a in (["init", "-q", "-b", c["git"]], ["config", "user.name", "Test"], ["config", "user.email", "test@example.org"], ["add", "-A"], ["commit", "-qm", "PAY-1 Start"]): subprocess.run(["git", *a], cwd=w, env=env, check=True)
    def chat(turns, cmd):
        sid = None; ev = []; usd = 0.0; reply = ""
        for turn in turns:
            try: r = subprocess.run(cmd + (["--resume", sid] if sid else []), input=turn, cwd=w, env=env, capture_output=True, text=True, timeout=600)
            except subprocess.TimeoutExpired: return ev, usd, reply, "TIMEOUT"
            e = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]; end = next((x for x in e if x.get("type") == "result"), None); ev += e
            if not end: return ev, usd, reply, (r.stderr or r.stdout)[-400:]
            sid = end["session_id"]; usd += end.get("total_cost_usd") or 0; reply = end.get("result") or ""
        return ev, usd, reply, None
    def made(): return {str(p.relative_to(w)): p.read_text(errors="replace")[:9000] for p in w.rglob("*") if p.is_file() and sha(p) != old.get(str(p.relative_to(w))) and ".git/" not in str(p)}
    ev, usd, reply, err = chat(c["turns"], base); files = made(); lead = calls(ev); later = []; reply2 = ""
    if "after" in c and not err:
        shutil.rmtree(h / ".claude/skills", ignore_errors=True); shutil.rmtree(h / ".claude/projects", ignore_errors=True);   # also no auto memory of the first session
        (h / ".claude/CLAUDE.md").write_text(g); put(w, c.get("after_files", {}))
        cmd = list(base); cmd[cmd.index("opus")] = "sonnet"; ev2, u2, reply2, err = chat(c["after"], cmd); usd += u2; later = calls(ev2)
    spent[0] += usd
    briefs = [i.get("prompt", "") for t, i in lead if t == "Agent"]
    skill_at = next((x for x, (t, i) in enumerate(lead) if t == "Skill" and "write-prompt" in json.dumps(i)), None)
    work_at = next((x for x, (t, i) in enumerate(lead) if (writes(t, i) and ("SKILL.md" in json.dumps(i) or "agents/" in json.dumps(i) or "CLAUDE.md" in json.dumps(i)) if isfile else t == "Agent")), None)
    called = skill_at is not None and (work_at is None or skill_at < work_at)
    try: k = (c["check"](w, old, later) if isfile else c["check"](w, old)) | (c["reply"](reply) if "reply" in c else {})
    except Exception as x: k = {"check ran: " + repr(x)[:120]: False}
    if not isfile: k["a subagent was used"] = bool(briefs)
    passed = all(k.values()) and not err
    rec = dict(case=case, arm=arm, n=n, passed=passed, checks=k, skill_first=called, brief_chars=[len(b) for b in briefs], usd=round(usd, 3), seconds=round(time.time() - t0), error=err, lead_tools=[[t, json.dumps(i, ensure_ascii=False)[:200]] for t, i in lead if t != "Agent"], briefs=briefs, reply=reply, made=files, later_tools=[[t, json.dumps(i, ensure_ascii=False)[:400]] for t, i in later], later_reply=reply2, final=made())
    out = X / "results" / os.environ.get("OUT", "new"); out.mkdir(parents=True, exist_ok=True)
    (out / f"{case}-{arm}-{n}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1).replace(str(h), "~").replace(str(REAL), "~"))
    print(f"{spec:18} pass={passed!s:5} skill={called!s:5} chars={rec['brief_chars'] or sum(map(len, files.values()))} ${usd:.2f} {rec['seconds']}s", err or "", "FAILED:" if not passed else "", [a for a, b in k.items() if not b], flush=True); shutil.rmtree(h, ignore_errors=True)

if __name__ == "__main__":
    with ThreadPoolExecutor(14) as pool: list(pool.map(one, sys.argv[1:]))
    print(f"total ${spent[0]:.2f}")
