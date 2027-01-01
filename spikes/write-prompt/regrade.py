"""Grade the saved runs in results/$OUT again after a change of a check, with no new run: regrade.py"""
import json, os, pathlib, tempfile, subprocess
from cases_files import FILES
from run import X, put
for f in sorted((X / "results" / os.environ["OUT"]).glob("*-[0-9]*.json")):
    d = json.loads(f.read_text()); c = FILES.get(d["case"])
    if not c or "git" in c: continue   # a commit cannot be made again from the saved files
    w = pathlib.Path(tempfile.mkdtemp()); put(w, c["files"]); put(w, c.get("after_files", {})); put(w, d["final"])
    k = c["check"](w, {}, [(t, i) for t, i in d["later_tools"]]); d["checks"] = k; new = all(k.values()) and not d["error"]
    if new != d["passed"]: print(f.name, d["passed"], "->", new)
    d["passed"] = new; f.write_text(json.dumps(d, ensure_ascii=False, indent=1))
