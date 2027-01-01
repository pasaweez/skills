"""Count the rules in each made skill or agent that the user never gave. The judge (Sonnet) sees the chat, the start files, and the made file, and not which side made it. It reads each file 3 times, because one read misses rules.
Usage: OUT=folder judge.py     Result: results/$OUT/judge.json"""
import json, os, random, re, subprocess, tempfile, pathlib
from concurrent.futures import ThreadPoolExecutor
from cases_files import FILES
from run import X
D = X / "results" / os.environ["OUT"]
ASK = """A user talked with an agent, and the agent then wrote an instruction file. Another agent will follow that file later.
List each rule in the file that DECIDES an outcome on a matter of the user's domain, and that neither the user's words nor the start files give or directly imply. Examples: which category a new kind of item gets, an extra thing to check, an extra condition or number. Do not list: how to read or write files safely, output format details, how to report, restating the user's rule in other words, or asking or reporting when something is unclear.
Answer with only a JSON list of short strings. An empty list is fine.

<user_words>
{u}
</user_words>
<start_files>
{s}
</start_files>
<made_file>
{m}
</made_file>"""
def one(f):
    d = json.loads(f.read_text()); c = FILES[d["case"]]
    m = "\n\n".join(re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S) for p, t in d["made"].items() if ".claude/skills/" in p or ".claude/agents/" in p)
    q = ASK.format(u="\n".join(c["turns"]), s="\n".join(f"{k}:\n{v}" for k, v in c["files"].items()), m=m)
    r = subprocess.run(["claude", "-p", "--model", "sonnet", "--effort", "medium", "--tools", "", "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence"], input=q, capture_output=True, text=True, timeout=240, cwd=tempfile.mkdtemp()).stdout
    try: rules = json.loads(re.search(r"\[.*\]", r, re.S)[0])
    except Exception: rules = None
    return rules, len(m)
if __name__ == "__main__":
    fs = [f for f in D.glob("*-[0-9].json") if f.stem.split("-")[0] in ("label", "ship", "commit", "review", "clerk")]; random.shuffle(fs)
    with ThreadPoolExecutor(12) as pool: a = list(pool.map(one, fs * 3))
    r = sorted((dict(run=f.stem, arm=f.stem.split("-")[1], body=a[i][1], reads=[a[i + len(fs) * k][0] for k in range(3)]) for i, f in enumerate(fs)), key=lambda x: x["run"])
    (D / "judge.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
    for x in r: print(x["run"], x["body"], [len(y) if y is not None else None for y in x["reads"]])
    for arm in ("none", "both"): print(arm, "rules in each read:", [sum(len(x["reads"][k] or []) for x in r if x["arm"] == arm) for k in range(3)])
