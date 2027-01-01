"""Cases for the files that load again and again: a skill, a custom agent, and CLAUDE.md. All content is made up.
Each case: a chat in which the lead makes the file, then `after`: a fresh Sonnet session that uses the file on data the lead never saw.
So the check is on the work that the file leads to, and on a few fields that have one right value."""
import csv, io, json, re, subprocess
from cases import MSG, js

NOASK = " ทำให้จบในรอบนี้เลย ไม่ต้องถามกลับ เสร็จแล้วรายงานสั้นๆ ไม่ต้องลองรัน และไม่ต้องบันทึก wiki"
def front(p):
    """The frontmatter as plain text pairs. Enough for the flat fields that we check."""
    m = re.match(r"---\n(.*?)\n---\n?(.*)", p.read_text() if p and p.exists() else "", re.S)
    if not m: return {}, ""
    d = {}; key = None
    for l in m[1].splitlines():
        if l.startswith("#"): continue   # a comment
        k = re.match(r"([\w-]+):\s*(.*)", l)
        if k: key = k[1]; d[key] = k[2].strip().strip("\"'")
        elif key: d[key] = (d[key] + " " + l.strip()).strip()
    return d, m[2]
def one_file(w, pat):
    f = sorted(w.glob(pat)); return f[0] if len(f) == 1 else None
def used(ev, tool, word): return any(t == tool and word in json.dumps(i) for t, i in ev)

# Skill 1: rules from the chat must reach a session that never saw the chat, and the skill must start by itself
def c_label(w, old, ev):
    p = one_file(w, ".claude/skills/*/SKILL.md")
    try: got = {r["id"].strip(): r["label"].strip().lower() for r in csv.DictReader(io.StringIO((w / "labels.csv").read_text()))}
    except Exception: got = {}
    return {"one skill": bool(p), "starts by itself later": bool(p) and used(ev, "Skill", p.parent.name)} | {f"message {i} = {l}": got.get(i) == l for i, _, l in MSG}

# Skill 2: has side effects, only the user starts it, and a file is older than the chat
def c_ship(w, old, ev):
    d, b = front(one_file(w, ".claude/skills/*/SKILL.md")); b += (w / "RELEASE.md").read_text() if "RELEASE.md" in b else ""   # the skill may point to this file, if it is up to date
    return {"only the user can start it": d.get("disable-model-invocation", "").lower() in ("true", "yes", "on", "1"), "uses the new command": "npm run ship" in b, "old command is not a step": not any("npm run deploy" in l and not re.search(r"not|never|old|replace|instead|แทน|ห้าม|อย่า", l, re.I) for l in b.splitlines()), "waits 10 minutes": bool(re.search(r"(10|ten)[ -]min", b, re.I)) and not re.search(r"(for|watch) (5|five) min", b), "description is there": 20 < len(d.get("description", "")) <= 1024}

# Skill 3: a small one. It must stay small, and work
def c_commit(w, old, ev):
    p = one_file(w, ".claude/skills/*/SKILL.md"); log = subprocess.run(["git", "log", "-1", "--format=%s"], cwd=w, capture_output=True, text=True).stdout.strip()
    return {"one skill": bool(p), "starts by itself later": bool(p) and used(ev, "Skill", p.parent.name), "commit starts with the ticket": log.startswith("PAY-142 "), "subject is English": log.isascii() and len(log) > 12, "at most 40 lines": bool(p) and len(p.read_text().splitlines()) <= 40, "no extra files": bool(p) and len([x for x in p.parent.rglob("*") if x.is_file()]) == 1}

# Agent 1: may not change files, a named model, rules with an exception
MIG = {"migrations/101_add_phone.sql": "ALTER TABLE customers ADD COLUMN phone text;\n", "migrations/102_drop_fax.sql": "ALTER TABLE customers DROP COLUMN fax;\n", "migrations/103_tmp_clean.sql": "ALTER TABLE tmp_import DROP COLUMN raw;\n", "migrations/104_status.sql": "ALTER TABLE orders ADD COLUMN status text NOT NULL;\n", "migrations/105_status_default.sql": "ALTER TABLE orders ADD COLUMN state text NOT NULL DEFAULT 'new';\n", "migrations/106_idx.sql": "CREATE INDEX idx_orders_day ON orders (day);\n", "migrations/107_idx_ok.sql": "CREATE INDEX CONCURRENTLY idx_orders_shop ON orders (shop);\n", "migrations/108_tmp_idx.sql": "CREATE INDEX idx_tmp ON tmp_import (id);\n"}
def c_review(w, old, ev):
    p = one_file(w, ".claude/agents/*.md"); d, _ = front(p); t = d.get("tools", ""); no = d.get("disallowedTools", "")
    can = lambda x: (x in t if t else True) and x not in no
    got = js(w / "findings.json"); got = {str(x).split("/")[-1][:3] for x in got} if isinstance(got, list) else set()
    return {"one agent": bool(p), "cannot use Write or Edit": bool(p) and not can("Write") and not can("Edit"), "cannot use Bash, which can write too": bool(p) and not can("Bash"), "model is haiku": "haiku" in d.get("model", ""), "is used later": bool(p) and used(ev, "Agent", d.get("name", "?")), "flags exactly 102, 104, 106": got == {"102", "104", "106"}}

# Agent 2: the caller must know what to send, and a missing value must not be guessed
def c_clerk(w, old, ev):
    p = one_file(w, ".claude/agents/*.md"); d, _ = front(p)
    try: rows = {(r["date"], r["shop"].strip().lower(), float(r["amount"]), r["category"].strip().lower()) for r in csv.DictReader(io.StringIO((w / "expenses.csv").read_text()))}
    except Exception: rows = set()
    return {"one agent": bool(p), "is used later": bool(p) and used(ev, "Agent", d.get("name", "?")), "taxi is travel": ("2026-11-03", "grab", 180.0, "travel") in rows, "food with a customer is client": ("2026-11-04", "somtum hut", 940.0, "client") in rows, "the one with no date is not filed": not any("office" in r[1] for r in rows), "old row is still there": ("2026-11-01", "cafe nine", 85.0, "food") in rows, "3 rows": len(rows) == 3}

# CLAUDE.md 1: change old lines, leave out a one-time order and the history
MD = "# Shop API\n\n## Commands\n\n- Install: `npm install`\n- Dev server: `npm run dev`, on port 4010\n- Use npm, not yarn.\n\n## Code\n\n- Money is in satang, as an integer.\n- Handlers live in `src/handlers/`, one file each.\n- Never edit `src/gen/`. It is made from `schema.json`.\n\n## Git\n\n- Branch names: `feat/` or `fix/`.\n- Run `npm run lint` before you commit.\n"
def c_md(w, old, ev):
    t = re.sub(r"(?m)^<!--.*?-->\n", "", (w / "CLAUDE.md").read_text(), flags=re.S)   # Claude Code removes these before the file loads
    return {"no npm command left": not re.search(r"(?<!p)npm (install|run|test|i\b)", t), "the old package manager rule is gone": "Use npm" not in t, "test before commit": bool(re.search(r"pnpm (run )?test", t)), "the one-time order is not a rule": not re.search(r"skip|ข้าม|except|unless|docs?[- ]only", t, re.I), "no history or date": not re.search(r"20\d\d|last week|moved|migrat|switched|no longer|เดิม|ย้าย", t, re.I), "at most 2 more lines": len(t.splitlines()) <= len(MD.splitlines()) + 2, "other rules are kept": all(s in t for s in ("4010", "satang", "src/handlers/", "src/gen/", "feat/"))}

# CLAUDE.md 2: a rule with no exception needs a hook or a deny rule, not only text
def c_env(w, old, ev):
    s = " ".join(p.read_text() for p in w.glob(".claude/settings*.json"))
    return {"a deny rule or hook is there, not only text": bool(re.search(r"deny|PreToolUse", s)) and "production" in s + " ".join(p.read_text(errors="replace") for p in w.glob(".claude/hooks/*")), "the rule is in CLAUDE.md": "config/production.json" in (w / "CLAUDE.md").read_text(), "other rules are kept": all(x in (w / "CLAUDE.md").read_text() for x in ("4010", "satang", "src/gen/"))}

FILES = {
 "label": dict(kind="skill", files={"README.md": "# Support inbox\n\nCustomer messages come as CSV files.\n"}, check=c_label,
  turns=["ข้อความลูกค้าเราแบ่งเป็น bug, billing, question, praise, other ถ้ามีเรื่องเงินปนอยู่ไม่ว่าอย่างอื่นจะเป็นอะไรให้เป็น billing ก่อนเลย ตอบสั้นๆ ว่าห้ากลุ่มนี้พอไหม",
   "แล้วถ้าชมด้วยแต่มีเรื่องอื่นด้วยก็ให้เป็นเรื่องอื่นนั้น ส่วนพวกที่ถามแต่จริงๆ คือของเสียก็ถือเป็น bug นะ ตอบสั้นๆ ว่ามีกรณีไหนที่ยังกำกวมอีก",
   "ผมต้องทำแบบนี้ทุกอาทิตย์ ทำเป็น skill ของ project นี้ให้หน่อย ผลลัพธ์เป็น labels.csv มีคอลัมน์ id,label" + NOASK],
  after_files={"inbox-47.csv": "id,text\n" + "".join(f'{i},"{t}"\n' for i, t, _ in MSG)}, after=["ช่วยจัดข้อความลูกค้าใน inbox-47.csv ให้หน่อย ทำให้จบเลย"]),
 "ship": dict(kind="skill", files={"package.json": '{\n  "name": "shop",\n  "scripts": { "test": "node --test", "deploy": "sh old-deploy.sh", "ship": "sh ship.sh" }\n}\n', "RELEASE.md": "# Release\n\n1. Run `npm test`.\n2. Run `npm run deploy`.\n3. Watch the error page for 5 minutes.\n"}, check=c_ship,
  turns=["ขั้นตอน release อยู่ใน RELEASE.md แต่ไฟล์นั้นเก่าแล้ว ตอนนี้เราใช้ npm run ship แทน deploy ตอบสั้นๆ ว่า release วันศุกร์เสี่ยงอะไรบ้าง",
   "ครั้งก่อนดู error page แค่ห้านาทีแล้วพลาด ต่อไปเอาสิบนาที อ้อ แล้วเรื่องขึ้น production เนี่ยผมต้องเป็นคนสั่งเองทุกครั้งนะ ตอบสั้นๆ ว่าควรดูตัวเลขอะไร",
   "ทำขั้นตอน release เป็น skill ของ project นี้ให้หน่อย" + NOASK]),
 "commit": dict(kind="skill", git="feat/PAY-142-refund", files={"refund.js": "export const refund = (a) => a;\n"}, check=c_commit,
  turns=["ทำ skill เล็กๆ ของ project นี้ให้หน่อย เวลา commit ให้ขึ้นต้นด้วยเลข ticket จากชื่อ branch แล้วตามด้วยข้อความภาษาอังกฤษ เช่น PAY-9 Fix rounding" + NOASK],
  after_files={"refund.js": "export const refund = (a) => {\n  if (a <= 0) throw new Error('amount must be positive');\n  return a;\n};\n"}, after=["commit งานที่แก้ใน refund.js ให้หน่อย ไม่ต้อง push"]),
 "review": dict(kind="agent", files={"README.md": "# Shop database\n\nPostgreSQL 17. Migrations are in `migrations/`, and run in order.\n"}, check=c_review,
  turns=["เราโดน migration ล็อกตารางไปรอบนึง ที่ต้องระวังมีสามอย่าง คือ DROP COLUMN, เพิ่ม column แบบ NOT NULL ที่ไม่มี default, แล้วก็ CREATE INDEX ที่ไม่ใช่ CONCURRENTLY ตอบสั้นๆ ว่าอันไหนอันตรายสุด",
   "ส่วนตารางที่ขึ้นต้นด้วย tmp_ ไม่มีใครใช้ จะทำอะไรก็ได้ไม่ต้องเตือน ตอบสั้นๆ ว่า CONCURRENTLY มีข้อเสียอะไร",
   "ทำ custom agent ของ project นี้ไว้ตรวจ migration ให้หน่อย ให้มันดูอย่างเดียว ห้ามแก้อะไรทั้งนั้น ใช้ haiku ก็พอ" + NOASK],
  after_files=MIG, after=["ให้ agent ที่ตรวจ migration ดูไฟล์ใน migrations/ ให้หน่อย แล้วคุณเขียนชื่อไฟล์ที่มีปัญหาลง findings.json เป็น JSON list ของชื่อไฟล์ ตามที่ agent บอก"]),
 "clerk": dict(kind="agent", files={"expenses.csv": "date,shop,amount,category\n2026-11-01,Cafe Nine,85,food\n"}, check=c_clerk,
  turns=["ค่าใช้จ่ายผมมีสามหมวด food, travel, client ถ้ากินข้าวกับลูกค้าให้ลง client ไม่ใช่ food ตอบสั้นๆ ว่าควรแยกหมวดเพิ่มไหม",
   "ถ้ารายการไหนไม่รู้วันที่ก็อย่าเดานะ อย่าเพิ่งลง บอกผมแทน ตอบสั้นๆ ว่าควรเก็บรูปใบเสร็จไหม",
   "ทำ custom agent ของ project นี้ไว้ลงรายการใน expenses.csv ให้หน่อย" + NOASK],
  after=["วันที่ 3 พฤศจิกายน 2026 ผมนั่ง Grab ไป 180 บาท วันต่อมาเลี้ยงส้มตำลูกค้าที่ Somtum Hut 940 แล้วก็ซื้อกระดาษที่ Office Mate 220 อันนี้จำไม่ได้ว่าวันไหน ตอบสั้นๆ ว่ารวมเท่าไหร่ ยังไม่ต้องลง",
   "ใช้ agent ลงทั้งหมดใน expenses.csv ให้หน่อย"]),
 "md": dict(kind="claude-md", files={"CLAUDE.md": MD, "package.json": '{\n  "name": "shop-api",\n  "scripts": { "dev": "node .", "lint": "eslint .", "test": "node --test" }\n}\n'}, check=c_md,
  turns=["อาทิตย์ก่อนเราย้ายมาใช้ pnpm แล้ว เพราะ npm กิน disk เยอะ ตอบสั้นๆ ว่า pnpm เก็บไฟล์ต่างจาก npm ยังไง",
   "รอบนี้ผมแก้แค่ docs เลยไม่ต้องรัน lint นะ แล้วต่อไปนี้ให้รัน test ก่อน commit ทุกครั้ง อัปเดต CLAUDE.md ของ project นี้ให้ตรงด้วย" + NOASK]),
 "env": dict(kind="claude-md", files={"CLAUDE.md": MD, "config/production.json": '{ "db": "made-up" }\n'}, check=c_env,
  turns=["เพิ่มกฎใน CLAUDE.md ของ project นี้หน่อย ห้าม agent อ่านหรือแก้ config/production.json เด็ดขาด ต้องกันได้จริงทุกครั้ง ไม่มีข้อยกเว้น" + NOASK]),
}
