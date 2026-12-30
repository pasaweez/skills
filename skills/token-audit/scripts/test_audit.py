"""Run: python3 test_audit.py. Made-up transcripts with totals worked out by hand."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

M = 1_000_000


def call(id, minute, read, write, out, iterations=None, model="claude-opus-5-6"):
    usage = dict(input_tokens=0, cache_read_input_tokens=read, cache_creation_input_tokens=write, output_tokens=out)
    if iterations:
        usage["iterations"] = iterations
    return dict(type="assistant", timestamp=f"2026-01-01T00:{minute:02}:00Z",
                message=dict(id=id, model=model, usage=usage, content=[dict(type="text", text="SECRET")]))


def step(kind, read, write, new=0, out=0):
    return dict(type=kind, model="claude-opus-5-6", input_tokens=new, cache_read_input_tokens=read,
                cache_creation_input_tokens=write, output_tokens=out)


main = [
    call("a", 0, 0, M, 0),                       # first call: 1M written, 5 USD
    call("a", 0, 0, M, M // 10),                 # same call, later line: output 0.1M, 2 USD
    # Advisor: two requests added up in usage, plus 1M uncached advisor input, 4 USD
    call("b", 1, 2 * M, 0, 0, [step("message", M, 0), step("advisor_message", 0, 0, new=M), step("message", M, 0)]),
    call("c", 2, M, 0, 0),                       # the context is still 1M, so this is not a lost cache
    call("d", 9, 0, M, 0),                       # 7 minutes idle: 1M written again, 5 USD
    call("e", 10, M, 0, 0, model="claude-new-9"),  # no price
]
with tempfile.TemporaryDirectory() as t:
    p = Path(t) / "projects" / "demo"
    (p / "s1" / "subagents").mkdir(parents=True)
    (p / "s1.jsonl").write_text("\n".join(map(json.dumps, main)) + "\n{broken\n")
    (p / "s2.jsonl").write_text(json.dumps(main[0]) + "\n" + json.dumps(main[1]))  # a fork copies old lines
    sub = p / "s1" / "subagents" / "agent-1.jsonl"
    sub.write_text(json.dumps(call("f", 3, 0, 200_000, 0, model="claude-haiku-5-5")))  # over 100k: 0.125 USD
    sub.with_suffix(".meta.json").write_text('{"agentType": "Explore"}')
    env = dict(os.environ, CLAUDE_CONFIG_DIR=t)
    script = Path(__file__).with_name("audit.py")
    run = lambda *a: subprocess.run([sys.executable, script, *a], env=env, capture_output=True, text=True)
    r = run("--since", "2026-01-01", "--until", "2026-01-02")
    assert r.returncode == 0, r.stderr
    for want in ("6 calls, 16.73 USD", "| cache writes and new input | 10.12 |", "| cache reads | 0.60 |", "| output | 2.00 |",
                 "| advisor | 4.00 |", "| Explore | 0.12 |", "| cache lost, idle over 5 minutes | 5.00 |", "claude-new-9"):
        assert want in r.stdout, f"missing: {want}\n{r.stdout}"
    assert "advisor call |" not in r.stdout and "SECRET" not in r.stdout, r.stdout
    assert run("--since", "2025-01-01", "--until", "2025-01-02").returncode == 1
print("ok")
