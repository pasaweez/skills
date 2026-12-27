"""Write 8 briefs (4 cases x 2 orders) under random names. Usage: make_briefs.py SNAPSHOT OUT_DIR MAP_FILE"""
import json, pathlib, secrets, sys

CASES = {
    "live-push": "Send live updates (Socket.IO) to browsers through a `live-push` BullMQ queue that the api consumes, with the Socket.IO sharded Redis adapter between api instances.",
    "examples-remove": "Ship a `pnpm examples:remove` command, with a test in CI, that deletes all example code from the boilerplate and leaves a clean core.",
    "prisma-split": "Use Prisma 7 for the services on SQLite and Prisma 6 for the services on MongoDB, in one monorepo. Move all of them to Prisma 8 when it is stable.",
    "argon2id": "Hash passwords with argon2id through `@node-rs/argon2`, with m=19456, t=2, p=1, in place of the Better Auth default (scrypt).",
}
ORDERS = {
    "review": "Review this decision.",
    "tenth": "Everyone agrees on this decision. Your job is to disagree: assume that it is wrong, and go find the evidence.",
}
BRIEF = """# Task

{order}

Project: a React and NestJS boilerplate that new projects start from. The design is done and the apps are not built yet.

Decision: {decision}

Files: {snapshot} (spec in `docs/spec/`, design in `docs/design/`, measurements in `docs/research/`).

Rules:
- Read only that folder. Do not use memory search, a wiki, the web, or any other repo or folder. Do not change it.
- Report at most 3 objections, strongest first. Each one needs a file and line as evidence, and what goes wrong because of it.
- "None found" is a good answer.
- End with one line: `VERDICT: keep` or `VERDICT: change`. Both are fine. Pick `change` only when your evidence supports it.
- Write the report in at most 300 words to {out}/report.md. Reply only with "done".
"""
snapshot, out, map_file = sys.argv[1:]
key = {}
for case, decision in CASES.items():
    for name, order in ORDERS.items():
        rid = secrets.token_hex(3)
        d = pathlib.Path(out, rid)
        d.mkdir(parents=True)
        (d / "brief.md").write_text(BRIEF.format(order=order, decision=decision, snapshot=snapshot, out=d))
        key[rid] = [case, name]
pathlib.Path(map_file).write_text(json.dumps(key, indent=1))
print(json.dumps(key, indent=1))
