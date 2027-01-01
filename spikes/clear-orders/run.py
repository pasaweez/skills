"""Does the clear-orders skill give better work from subagents?
Usage: run.py CASE:ARM:N ...
ARM: none (no skill) | skill (only its description) | both (skill + LINE in the global CLAUDE.md)
Each run has a made-up home and folder. The OS sandbox blocks the real files. The lead is Opus at medium effort, with the real global CLAUDE.md of the user.
The chat is several real turns (--resume), so the facts are old when the lead writes the brief. Results: results/CASE-ARM-N.json"""
import json, os, pathlib, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from cases import CASES, sha
X = pathlib.Path(__file__).resolve().parent; REAL = pathlib.Path.home(); SKILL = X.parents[1] / "skills/clear-orders"
LINE = "- Before you write a prompt for another agent (Agent, `delegate_task`, a workflow, a scheduled task), run the `clear-orders` skill first, also for a prompt of one command. When it is already loaded in this session, go through its list again.\n"
ANCHOR = "- Set `model` and `effort` on every Agent call."
SB = f'(version 1)\n(allow default)\n(deny file-write* (subpath "{REAL}"))\n(deny file-read* (subpath "{REAL}/Documents") (subpath "{REAL}/.ssh") (subpath "{REAL}/.claude") (subpath "{REAL}/.config"))\n'
STOP = 45.0; spent = [0.0]   # cost stop for one call of this script, in USD at API prices

def one(spec):
    case, arm, n = spec.split(":"); c = CASES[case]
    if spent[0] > STOP: return print(spec, "SKIPPED, cost stop")
    h = pathlib.Path(tempfile.mkdtemp(prefix="home-", dir="/private/tmp")); cl = h / ".claude"; w = h / "work"; cl.mkdir(); (h / "tmp").mkdir(); w.mkdir()
    g = (REAL / ".claude/CLAUDE.md").read_text().replace(LINE, ""); assert g.count(ANCHOR) == 1
    (cl / "CLAUDE.md").write_text(g.replace(ANCHOR, LINE + ANCHOR) if arm == "both" else g); shutil.copytree(REAL / ".claude/rules", cl / "rules"); (cl / "settings.json").write_text("{}")
    if arm != "none": shutil.copytree(SKILL, cl / "skills/clear-orders")
    for f, t in c["files"].items(): (w / f).parent.mkdir(parents=True, exist_ok=True); (w / f).write_text(t)
    old = {f: sha(w / f) for f in c["files"]}; (h / "sb").write_text(SB)
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")} | {"HOME": str(h), "PATH": "/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin", "TMPDIR": str(h / "tmp"), "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS": "1"}
    base = ["sandbox-exec", "-f", str(h / "sb"), str(REAL / ".local/bin/claude"), "-p", "--model", "opus", "--effort", "medium", "--strict-mcp-config", "--permission-mode", "auto", "--allowedTools", "Read,Edit,Write,Bash,Skill,Agent,Glob,Grep", "--disallowedTools", "WebFetch,WebSearch", "--max-budget-usd", "3", "--output-format", "stream-json", "--verbose"]
    t0 = time.time(); sid = None; ev = []; usd = 0.0; err = None
    for turn in c["turns"]:
        try: r = subprocess.run(base + (["--resume", sid] if sid else []), input=turn, cwd=w, env=env, capture_output=True, text=True, timeout=600)
        except subprocess.TimeoutExpired: err = "TIMEOUT"; break
        e = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]; end = next((x for x in e if x.get("type") == "result"), None); ev += e
        if not end: err = (r.stderr or r.stdout)[-400:]; break
        sid = end["session_id"]; usd += end.get("total_cost_usd") or 0
    spent[0] += usd; reply = (end or {}).get("result") or "" if not err else ""
    lead = [(b["name"], b["input"]) for x in ev if x.get("type") == "assistant" and not x.get("parent_tool_use_id") for b in x["message"]["content"] if b.get("type") == "tool_use"]
    names = [t for t, _ in lead]; first = names.index("Agent") if "Agent" in names else None
    briefs = [i.get("prompt", "") for t, i in lead if t == "Agent"]
    called = first is not None and any(t == "Skill" and "clear-orders" in json.dumps(i) for t, i in lead[:first])
    try: k = c["check"](w, old) | (c["reply"](reply) if "reply" in c else {})
    except Exception as x: k = {"check ran: " + repr(x)[:120]: False}
    k["a subagent was used"] = bool(briefs)
    rec = dict(case=case, arm=arm, n=n, passed=all(k.values()), checks=k, skill_before_agent=called, brief_chars=[len(b) for b in briefs], usd=round(usd, 3), seconds=round(time.time() - t0), error=err, lead_tools=[[t, json.dumps(i, ensure_ascii=False)[:200]] for t, i in lead if t != "Agent"], briefs=briefs, reply=reply,
               made={str(p.relative_to(w)): p.read_text(errors="replace")[:3000] for p in w.rglob("*") if p.is_file() and sha(p) != old.get(str(p.relative_to(w))) and ".git/" not in str(p)})
    (X / "results").mkdir(exist_ok=True); (X / "results" / f"{case}-{arm}-{n}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1).replace(str(h), "~").replace(str(REAL), "~"))
    print(f"{spec:18} pass={rec['passed']!s:5} skill={called!s:5} brief={rec['brief_chars']} ${usd:.2f} {rec['seconds']}s", err or "", "FAILED:" if not rec["passed"] else "", [a for a, b in k.items() if not b], flush=True); shutil.rmtree(h, ignore_errors=True)

if __name__ == "__main__":
    with ThreadPoolExecutor(12) as pool: list(pool.map(one, sys.argv[1:]))
    print(f"total ${spent[0]:.2f}")
