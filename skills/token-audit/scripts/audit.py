#!/usr/bin/env python3
"""Show where Claude Code tokens go, from the local transcripts. Read-only.

Prints totals only, never message text. It does print project folder names.
    python3 audit.py --days 7
    python3 audit.py --since 2026-12-01 --until 2026-12-08 --project my-app
"""
import argparse
import json
import os
import statistics
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

# USD for 1M tokens: input, 5m cache write, 1h cache write, cache read, output.
# From https://platform.claude.com/docs/en/about-claude/pricing, read 2026-12-30.
# The first prefix that matches wins.
PRICES = [
    ("claude-fable-5-2", (8, 10, 16, .2, 40)),
    ("claude-fable-5-1", (10, 12.5, 20, .25, 50)),
    ("claude-fable-5", (10, 12.5, 20, 1, 50)),
    ("claude-opus-5-6", (4, 5, 8, .2, 20)),
    ("claude-opus-5-5", (4, 5, 8, .2, 20)),
    ("claude-opus-5", (5, 6.25, 10, .5, 25)),
    ("claude-opus-4-1", (15, 18.75, 30, 1.5, 75)),
    ("claude-opus-4-", (5, 6.25, 10, .5, 25)),
    ("claude-sonnet-5-6", (2, 2.5, 4, .1, 10)),
    ("claude-sonnet-5-5", (2, 2.5, 4, .1, 10)),
    ("claude-sonnet-5", (2, 2.5, 4, .2, 10)),
    ("claude-sonnet-4", (3, 3.75, 6, .3, 15)),
    ("claude-haiku-5-5", (.1, .125, .2, .01, .5)),
    ("claude-haiku-4-5", (1, 1.25, 2, .1, 5)),
]
CHARS_PER_TOKEN = 3.2  # ponytail: rough, only splits the first request of a session. Later requests use real token growth.
IMAGE_CHARS = 5000  # an image is stored as base64, so its text length says nothing
ATTACHMENTS = {
    "instructions": "CLAUDE.md and rules", "skill_listing": "skill list",
    "hook_success": "hooks", "hook_additional_context": "hooks", "hook_system_message": "hooks",
    "deferred_tools_delta": "tool names", "deferred_tools_record": "tool names",
    "mcp_instructions_delta": "MCP instructions", "agent_listing_delta": "agent list",
}


def price(model, prompt_tokens):
    for prefix, p in PRICES:
        if model.startswith(prefix):
            # Haiku 5.5 costs 5 times as much when the prompt is over 100,000 tokens.
            return tuple(5 * x for x in p) if prefix == "claude-haiku-5-5" and prompt_tokens > 100_000 else p
    return None


def cost(model, u):
    """(cache write + new input, cache read, output) in USD, and the prompt size."""
    write = u.get("cache_creation_input_tokens") or 0
    hour = (u.get("cache_creation") or {}).get("ephemeral_1h_input_tokens") or 0
    read = u.get("cache_read_input_tokens") or 0
    new = u.get("input_tokens") or 0
    p = price(model, write + read + new) or (0,) * 5
    return ((new * p[0] + (write - hour) * p[1] + hour * p[2]) / 1e6, read * p[3] / 1e6,
            (u.get("output_tokens") or 0) * p[4] / 1e6, write + read + new)


def size(x):
    if isinstance(x, str):
        return len(x)
    if isinstance(x, dict):
        return IMAGE_CHARS if x.get("type") == "image" else sum(size(v) for v in x.values())
    if isinstance(x, list):
        return sum(size(v) for v in x)
    return 4


def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def scan(job):
    """One dict for each API call in a transcript, and the size of each tool result."""
    path, since, until = job
    agent = "main"
    if "subagents" in path.parts:
        agent = "subagent"
        try:
            agent = json.loads(path.with_suffix(".meta.json").read_text()).get("agentType") or agent
        except (OSError, ValueError):
            pass
    calls, results, tools = {}, [], {}
    pending, context = Counter(), Counter()  # text since the last call; tokens in the context, by source
    prev = last_time = None
    compacted = after_advisor = False

    for line in path.open(errors="replace"):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if not isinstance(d, dict):
            continue
        kind, msg = d.get("type"), d.get("message") or {}
        if kind == "attachment":
            a = d.get("attachment") or {}
            if a.get("type") != "prompt_snapshot":  # a log of the prompt, not a part of it
                pending[ATTACHMENTS.get(a.get("type"), "other reminders")] += size(a)
        elif kind == "system" and d.get("subtype") == "compact_boundary":
            compacted, pending = True, Counter()
        elif kind == "user":
            content = msg.get("content")
            for b in [{"text": content}] if isinstance(content, str) else content or []:
                if b.get("type") == "tool_result":
                    name, n = tools.get(b.get("tool_use_id"), "?"), size(b.get("content"))
                    pending["result: " + name] += n
                    if d.get("timestamp") and since <= when(d["timestamp"]) < until:
                        results.append((b.get("tool_use_id"), name, n))
                else:
                    pending["user messages and summaries"] += size(b)
        elif kind == "assistant":
            u, model = msg.get("usage"), msg.get("model") or "?"
            if not u or model == "<synthetic>" or not d.get("timestamp"):
                continue
            now, key = when(d["timestamp"]), msg.get("id") or d.get("uuid")
            write, read, out, prompt = cost(model, u)
            if key in calls:  # one call has many lines, and the last one has the full output count
                calls[key]["output"] = max(calls[key]["output"], out)
            else:
                steps = [i for i in u.get("iterations") or [] if i.get("type") == "message"]
                hit = (steps[0] if steps else u).get("cache_read_input_tokens") or 0
                gap = (now - last_time).total_seconds() if last_time else 0
                if prev is None:
                    cause = "first call"
                elif compacted:
                    cause = "after compaction"
                elif hit >= .9 * prev:
                    cause = "new text"
                elif gap > 300:
                    cause = "cache lost, idle over 5 minutes"
                else:
                    cause = "cache lost, call after an advisor call" if after_advisor else "cache lost, other"
                if prev is None or compacted:
                    known = {k: v / CHARS_PER_TOKEN for k, v in pending.items()}
                    scale = min(1, prompt / (sum(known.values()) or 1))
                    context = Counter({k: v * scale for k, v in known.items()})
                    context["system prompt, tools, not seen"] = max(0, prompt - sum(context.values()))
                    added = context
                else:
                    grown, chars = prompt - sum(context.values()), sum(pending.values())
                    added = Counter({k: v * grown / chars for k, v in pending.items()}) if grown > 0 and chars else Counter()
                    context = context + added
                parts = Counter()
                for usd, source in ((write, added if cause == "new text" and added else context), (read, context)):
                    total = sum(source.values()) or 1
                    for k, v in source.items():
                        parts[k] += usd * v / total
                advisor = [i for i in u.get("iterations") or [] if i.get("type") == "advisor_message"]
                calls[key] = dict(
                    id=key, time=now, agent=agent, project=path.parts[len(ROOT.parts)], model=model, cause=cause,
                    write=write, read=read, output=out, prompt=prompt, parts=parts,
                    priced=price(model, 0) is not None and all(price(i.get("model") or model, 0) for i in advisor),
                    # Advisor tokens are only here, not in the top-level usage.
                    advisor=sum(sum(cost(i.get("model") or model, i)[:3]) for i in advisor), advisor_calls=len(advisor))
                # With an advisor call, the top-level usage adds up two requests. The last step is the real context.
                prev = cost(model, steps[-1])[3] if steps else prompt
                shrink = prev / (sum(context.values()) or 1)
                context = Counter({k: v * shrink for k, v in context.items()})
                pending, compacted, after_advisor = Counter(), False, bool(advisor)
            last_time = now
            for b in msg.get("content") or []:
                if b.get("type") == "tool_use":
                    tools[b.get("id")] = b.get("name")
                    pending["Claude's own tool calls"] += size(b.get("input"))
                elif b.get("type") in ("text", "thinking"):
                    pending["Claude's own text and thinking"] += size(b.get("text") or b.get("thinking") or "")
                elif b.get("type") == "advisor_tool_result":
                    pending["advisor answers"] += size(b.get("content"))
    return [c for c in calls.values() if since <= c["time"] < until], results


def table(title, rows, total, top):
    print(f"\n## {title}\n\n| | USD | Share |\n|---|---:|---:|")
    for name, usd in Counter(rows).most_common(top):
        if usd >= .005:
            print(f"| {name} | {usd:,.2f} | {usd / total:.0%} |")


def main():
    global ROOT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--days", type=float, default=7)
    ap.add_argument("--since", help="ISO date, UTC. Used in place of --days")
    ap.add_argument("--until", help="ISO date, UTC, not included")
    ap.add_argument("--project", default="", help="only folders with this text in the name")
    ap.add_argument("--top", type=int, default=12, help="rows for each table")
    a = ap.parse_args()
    utc = lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc)
    until = utc(a.until) if a.until else datetime.now(timezone.utc)
    since = utc(a.since) if a.since else until - timedelta(days=a.days)
    files = [p for p in ROOT.rglob("*.jsonl") if a.project.lower() in p.parts[len(ROOT.parts)].lower()
             and p.stat().st_mtime >= since.timestamp()]
    files.sort(key=lambda p: -p.stat().st_size)
    with ProcessPoolExecutor(max_workers=min(6, os.cpu_count() or 1)) as pool:
        scans = list(pool.map(scan, [(p, since, until) for p in files], chunksize=8))

    # A resumed or forked session copies old lines into its own file. Count each call once.
    calls = list({c["id"]: c for found, _ in scans for c in found}.values())
    results = list({r[0]: r for _, found in scans for r in found}.values())
    if not calls:
        sys.exit(f"No calls between {since:%Y-%m-%d} and {until:%Y-%m-%d} in {ROOT}")
    kinds, agents, models, projects, causes, parts = (defaultdict(float) for _ in range(6))
    starts = defaultdict(list)
    for c in calls:
        usd = c["write"] + c["read"] + c["output"]
        for k, v in (("cache writes and new input", c["write"]), ("cache reads", c["read"]), ("output", c["output"]), ("advisor", c["advisor"])):
            kinds[k] += v
        agents[c["agent"]] += usd + c["advisor"]
        projects[c["project"]] += usd + c["advisor"]
        models[c["model"]] += usd
        causes[c["cause"]] += c["write"]
        for k, v in c["parts"].items():
            parts[k] += v
        if c["cause"] == "first call":
            starts[c["agent"]].append(c["prompt"])
    models["advisor (any model)"] = kinds["advisor"]
    total = sum(kinds.values()) or 1

    days = (until - since).total_seconds() / 86400
    print(f"# Token audit, {since:%Y-%m-%d %H:%M} to {until:%Y-%m-%d %H:%M} UTC\n")
    print(f"{len(calls):,} calls, {total:,.2f} USD, {total / days:,.2f} USD a day. API list prices, not a bill.")
    unknown = sorted({c["model"] for c in calls if not c["priced"]})
    if unknown:
        print(f"\nWARNING: a price is missing, so some calls count as 0 USD. Add it to PRICES. Seen with: {', '.join(unknown)}")
    table("By token type", kinds, total, a.top)
    table("By agent, with its advisor calls", agents, total, a.top)
    table("By model", models, total, a.top)
    table("By project", projects, total, a.top)
    table("Why text was written to the cache", causes, total, a.top)
    table("What fills the context (estimate)", parts, total, a.top)
    advisor_calls = sum(c["advisor_calls"] for c in calls)
    if advisor_calls:
        print(f"\nAdvisor: {advisor_calls:,} calls, {kinds['advisor'] / advisor_calls:.2f} USD each.")
    print("\n## Size of the first call\n\n| Agent | Sessions | Median tokens |\n|---|---:|---:|")
    for k, v in sorted(starts.items(), key=lambda x: -sum(x[1]))[:a.top]:
        print(f"| {k} | {len(v):,} | {statistics.median(v):,.0f} |")
    print("\n## Large tool results\n\n| Tool | Results | Over 10,000 characters | Their share of the text |\n|---|---:|---:|---:|")
    sizes = defaultdict(list)
    for _, name, n in results:
        sizes[name].append(n)
    for k, v in sorted(sizes.items(), key=lambda x: -sum(x[1]))[:6]:
        big = [n for n in v if n > 10_000]
        print(f"| {k} | {len(v):,} | {len(big) / len(v):.0%} | {sum(big) / (sum(v) or 1):.0%} |")


ROOT = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser() / "projects"

if __name__ == "__main__":
    main()
