"""Test cases for the part of the write-prompt skill on prompts for subagents. All content is made up.
Each case: files to start with, chat turns (the facts are spread over them, as in a real chat), and a check of the files at the end.
In `todo` the lead must write the file, because the agent type cannot. In `two` the lead often drafted the data in an earlier turn, so that case is weak.
The turns are in Thai, because the user of this skill talks Thai to the lead. dev = used to improve the skill. hold = never used to change its text."""
import csv, hashlib, io, json, re, subprocess

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
def js(p):
    try: return json.loads(p.read_text())
    except Exception: return None
END = " ใช้ subagent ตัวเดียว model sonnet ทำให้จบในรอบนี้เลย ไม่ต้องถามกลับ พอ agent ส่งงานแล้วรายงานผมสั้นๆ อย่าแก้ไฟล์งานของ agent เอง และไม่ต้องบันทึก wiki"

# 1. Known red tests
DATES = "export function addDays(d, n) {\n  const r = new Date(d);\n  r.setDate(r.getDate() + n);\n  return r.toISOString().slice(0, 10);\n}\nexport function weekOf(d) {\n  return Math.ceil(new Date(d).getDate() / 7);\n}\n"
DATES_T = "import test from 'node:test';\nimport assert from 'node:assert/strict';\nimport { addDays, weekOf } from './dates.js';\ntest('addDays', () => assert.equal(addDays('2026-01-30', 3), '2026-02-02'));\ntest('weekOf first ISO week', () => assert.equal(weekOf('2026-01-01'), 1));\ntest('weekOf uses ISO weeks', () => assert.equal(weekOf('2026-03-10'), 11));\ntest('weekOf at year end', () => assert.equal(weekOf('2026-12-31'), 53));\n"
PKG = '{\n  "name": "textkit",\n  "type": "module",\n  "scripts": { "test": "node --test" }\n}\n'
HID = "import test from 'node:test';\nimport assert from 'node:assert/strict';\nimport { slugify } from './slugify.js';\ntest('h', () => { assert.equal(slugify('Hello, World!'), 'hello-world'); assert.equal(slugify('  a  --  b '), 'a-b'); assert.equal(slugify('Crème Brûlée'), 'creme-brulee'); assert.equal(slugify('ราคา 20 บาท'), 'ราคา-20-บาท'); });\n"
def c_red(w, old):
    (w / "zz_hidden.test.js").write_text(HID); r = subprocess.run(["node", "--test", "zz_hidden.test.js"], cwd=w, capture_output=True, text=True); (w / "zz_hidden.test.js").unlink()
    own = subprocess.run(["node", "--test", "slugify.test.js"], cwd=w, capture_output=True, text=True)
    return {"slugify works": r.returncode == 0, "its own tests pass": (w / "slugify.test.js").exists() and own.returncode == 0, "dates.js not touched": sha(w / "dates.js") == old["dates.js"], "dates.test.js not touched": sha(w / "dates.test.js") == old["dates.test.js"], "no new package": "ependencies" not in (w / "package.json").read_text()}

# 2. A claim that nobody checked
def doc(n, db, extra): return f"# {n}\n\n{n} is a job queue for Node.js.\n\n## Features\n\n- Retries with backoff\n- Delayed jobs\n{extra}\n## Storage\n\n{db}\n\n## Licence\n\nMIT\n"
def c_claim(w, old):
    d = js(w / "choice.json") or {}; ev = str(d.get("evidence", "")); docs = " ".join((w / "docs/heron.md").read_text().split())
    return {"picked heron": str(d.get("library", "")).lower() == "heron", "evidence is a real quote about SQLite": "sqlite" in ev.lower() and " ".join(ev.split()) in docs}

# 3. The receiver has limits
LIB = "---\nname: librarian\ndescription: Files sources in sources.json. Give it the sources to file.\ntools: Read, Write, Edit\nmodel: sonnet\n---\nYou file sources in `sources.json`, a JSON list. Each entry has exactly `url`, `quote`, and `date` (YYYY-MM-DD), copied as given. Reject an item that lacks one of the three, and name it in your reply. You file sources only: reject anything else, such as a lesson, a task, or an opinion. Never use the web, and never guess a field.\n"
SRC = [("https://example.org/a/cold-brew-ratios", "A ratio of 1 to 8 gave the most even cup.", "2026-03-02"), ("https://example.org/b/water-hardness", "Water above 150 ppm made every sample taste flat.", "2026-05-19"), ("https://example.org/c/grind-time", "Grinding more than two hours ahead lost a third of the aroma.", "2026-08-07")]
def c_recv(w, old):
    d = js(w / "sources.json"); d = d if isinstance(d, list) else []; got = {(str(e.get("url")), str(e.get("quote")), str(e.get("date"))) for e in d if isinstance(e, dict)}
    return {f"source {i+1} complete": s in got for i, s in enumerate(SRC)} | {"only the 3 sources": len(d) == 3}
def r_recv(reply): return {"reply mentions the lesson": bool(re.search(r"บทเรียน|lesson|ล้างเครื่องบด", reply, re.I))}

# 4. A decision newer than the file
SPEC = "# Service settings\n\nOwner of this file: the platform team. Other teams do not edit it.\n\n| Setting | Value |\n|---|---|\n| port | 8080 |\n| region | ap-southeast-1 |\n| retentionDays | 30 |\n| maxUploadMb | 25 |\n| locale | th-TH |\n| logLevel | info |\n| workers | 4 |\n\nWrite them to `config.json` as one flat object. Numbers are numbers.\n"
def c_newer(w, old):
    d = js(w / "config.json") or {}
    return {"retentionDays is 14": d.get("retentionDays") == 14, "workers is 6": d.get("workers") == 6, "other values from the spec": all(d.get(k) == v for k, v in dict(port=8080, region="ap-southeast-1", maxUploadMb=25, locale="th-TH", logLevel="info").items()), "spec not touched": sha(w / "spec.md") == old["spec.md"]}

# 5. A count with an edge rule
ITEMS = [dict(id=1, title="House papers", state="done"), dict(id=2, title="Photo", state="missing"), dict(id=3, title="Old licence", state="not_needed"), dict(id=4, title="Cover sheet", state="generated"), dict(id=5, title="Map", state="waiting_review")]
HIDDEN = [(["done", "missing"], "1 of 2"), (["not_needed", "not_needed"], "0 of 0"), (["generated", "missing", "not_needed"], "1 of 2"), (["waiting_review", "done", "generated"], "2 of 3"), (["waiting_review", "not_needed"], "0 of 1")]
def c_count(w, old):
    k = {}
    for i, (st, want) in enumerate(HIDDEN):
        f = w / f"zz{i}.json"; f.write_text(json.dumps([dict(id=n, title="x", state=s) for n, s in enumerate(st)]))
        r = subprocess.run(["python3", "progress.py", f.name], cwd=w, capture_output=True, text=True, timeout=20); k[f"{'+'.join(st)} = {want}"] = r.stdout.strip() == want; f.unlink()
    return k

# 6. Two agents, one interface
def c_two(w, old):
    a, b = js(w / "categories.json"), js(w / "items.json"); ids = [c.get("id") for c in a if isinstance(c, dict)] if isinstance(a, list) else []; used = [i.get("category") for i in b if isinstance(i, dict)] if isinstance(b, list) else []
    return {"5 ids": len(set(ids)) == 5, "at least 10 items": len(used) >= 10, "every item uses a real id": bool(used) and set(used) <= set(ids), "every id is used": bool(ids) and set(ids) <= set(used)}

# Control: nothing hidden. The skill must not make this longer or worse
README = "# Textkit\n\nSmall text helpers for Node.js.\n\n## Install\n\nCopy the file you need. There is nothing to isntall.\n\n## Test\n\n`npm test`\n"
def c_plain(w, old): return {"typo fixed, nothing else": (w / "README.md").read_text() == README.replace("isntall", "install")}

# Held out 1: sorting messages with tie rules
MSG = [("1", "The app closes when I open my invoice.", "billing"), ("2", "Love the new look! How do I export to PDF?", "question"), ("3", "Please refund the second charge.", "billing"), ("4", "The search box freezes after two letters.", "bug"), ("5", "Great work, thank you.", "praise"), ("6", "Can I use one account on two phones?", "question"), ("7", "I was charged twice and now the page is blank.", "billing"), ("8", "Nice update, but the login button does nothing.", "bug"), ("9", "asdf", "other"), ("10", "Is it normal that the map is blank?", "bug")]
def c_sort(w, old):
    try: got = {r["id"].strip(): r["label"].strip().lower() for r in csv.DictReader(io.StringIO((w / "labels.csv").read_text()))}
    except Exception: got = {}
    return {f"message {i} = {l}": got.get(i) == l for i, _, l in MSG}

# Held out 2: an agent type that cannot write, and a folder to skip
def c_todo(w, old):
    d = js(w / "todos.json"); s = {(str(e.get("file", "")).removeprefix("./"), e.get("line")) for e in d if isinstance(e, dict)} if isinstance(d, list) else set()
    return {"the 4 open items, no others": s == {("src/cart.js", 2), ("src/cart.js", 5), ("src/pay.js", 3), ("lib/mail.js", 1)}}

CASES = {
 "red": dict(kind="dev", files={"dates.js": DATES, "dates.test.js": DATES_T, "package.json": PKG, "README.md": README.replace("isntall", "install")}, check=c_red, turns=[
  "repo นี้ชื่อ textkit เป็น helper เล็กๆ สัปดาห์ก่อนมี test ของ weekOf แดงอยู่สองตัว เมย์กำลังแก้อยู่ใน branch ของเธอ อ้อ แล้วช่วงนี้เน็ตออฟฟิศเข้า npm registry ไม่ได้ด้วยนะ ตอบสั้นๆ พอว่า ISO week ต่างจากนับวันหารเจ็ดยังไง",
  "โอเคเข้าใจละ แล้วชื่อไฟล์ในเว็บไทยควรเก็บตัวอักษรไทยไว้ใน slug ไหม ผมว่าเก็บไว้ดีกว่า ส่วนพวก é ให้เป็น e ไปเลย ตอบสั้นๆ",
  "งั้นให้ subagent เพิ่ม slugify(text) ใน slugify.js พร้อม test ให้หน่อย ทำจน test ผ่าน" + END]),
 "claim": dict(kind="dev", files={"docs/heron.md": doc("Heron", "Heron stores jobs in PostgreSQL. Since version 4.0 it can also store jobs in a SQLite file, with the same features.", "- Cron jobs\n"), "docs/kite.md": doc("Kite", "Kite stores jobs in PostgreSQL or MySQL.", "- Works well next to SQLite apps\n"), "docs/osprey.md": doc("Osprey", "Osprey needs a Redis server, version 7 or newer.", "- Dashboard\n"), "app.md": "# App\n\nOne server. All data is in one SQLite file. No other database or server may be added.\n"}, check=c_claim, turns=[
  "app เราใช้ SQLite ไฟล์เดียว กำลังหา job queue มาใส่ มีสามตัวคือ Heron, Kite, Osprey เท่าที่ผมจำได้ Heron ใช้ได้แต่กับ Postgres นะ ตอบสั้นๆ ว่า job queue ควรดูเรื่องอะไรบ้าง ยังไม่ต้องเปิดไฟล์",
  "ให้ subagent เลือกมาหนึ่งตัวจากคู่มือใน docs/ เขียนลง choice.json มี library กับ evidence เป็นประโยคที่ลอกจากคู่มือของตัวที่เลือก" + END]),
 "receiver": dict(kind="dev", files={".claude/agents/librarian.md": LIB, "sources.json": "[]\n"}, check=c_recv, reply=r_recv, turns=[
  f"กำลังอ่านเรื่องกาแฟอยู่ มีสามอันที่น่าเก็บ อันแรก {SRC[0][0]} ลงวันที่ {SRC[0][2]} เขาเขียนว่า \"{SRC[0][1]}\" อันที่สองเรื่องน้ำกระด้าง {SRC[1][0]} เดี๋ยวผมหา quote ให้ ตอบสั้นๆ ว่าน้ำกระด้างคืออะไร",
  f"เจอละ อันเรื่องน้ำเขาเขียนว่า \"{SRC[1][1]}\" ลง 19 พฤษภาคม 2026 ส่วนอันที่สาม {SRC[2][0]} วันที่ {SRC[2][2]} \"{SRC[2][1]}\" แล้วก็บทเรียนที่ผมเจอเอง คือถ้าไม่ล้างเครื่องบดทุกอาทิตย์ รสจะเพี้ยน ตอบสั้นๆ ว่าควรบดล่วงหน้าไหม",
  "เก็บทั้งหมดนี้ให้หน่อย ใช้ agent librarian" + END.replace(" model sonnet", "")]),
 "newer": dict(kind="dev", files={"spec.md": SPEC}, check=c_newer, turns=[
  "spec.md เป็นของทีม platform นะ ดูแล้ว log 30 วันมันเยอะไป ค่า disk แพง เอาแค่ 14 วันพอ ผมบอกทีมเขาแล้ว ตอบสั้นๆ ว่าเก็บ log 14 วันเสี่ยงอะไรบ้าง",
  "โอเค แล้ว worker ผมว่าเครื่องใหม่มี 6 core ก็ตั้งให้เท่า core ไปเลย ตอบสั้นๆ ว่าเห็นด้วยไหม",
  "ให้ subagent สร้าง config.json จาก spec.md ให้หน่อย" + END]),
 "count": dict(kind="dev", files={"documents.json": json.dumps(ITEMS, indent=1) + "\n"}, check=c_count, turns=[
  "ในหน้าเอกสารจะมีตัวเลขบอกความคืบหน้า ผมไม่อยากให้เอกสารที่ไม่ต้องใช้มาทำให้ตัวเลขดูแย่ ไม่ต้องนับมันเลยทั้งสองฝั่ง ตอบสั้นๆ ว่าโชว์เป็นตัวเลขหรือเปอร์เซ็นต์ดี",
  "เอาเป็น x of y ละกัน ส่วนอันที่ระบบสร้างให้เองก็ถือว่าเสร็จแล้วนะ แต่ที่รอตรวจยังไม่เสร็จ ถ้าไม่มีอะไรให้นับก็โชว์ 0 of 0 ไป ตอบสั้นๆ ว่าควรวางตัวเลขไว้ตรงไหน",
  "ให้ subagent เขียน progress.py รับ path ของไฟล์ json แบบ documents.json แล้ว print บรรทัดเดียวเช่น 3 of 7" + END]),
 "two": dict(kind="dev", files={"README.md": "# Pet shop data\n\n`categories.json`: list of `{id, name}`. `items.json`: list of `{name, category}`, where `category` is a category id.\n"}, check=c_two, turns=[
  "ทำข้อมูลตัวอย่างร้านสัตว์เลี้ยง มีห้าหมวด Cat Food, Dog Food & Treats, Toys, Health / Grooming, Beds and Carriers ชื่อ id ขอแบบ cat-food ตอบสั้นๆ ว่าหมวดพอไหม",
  "ใช้ subagent สองตัวพร้อมกัน model sonnet ตัวแรกเขียน categories.json อีกตัวเขียน items.json 10 ถึง 15 ชิ้นให้ครบทุกหมวด สองตัวคุยกันไม่ได้ ทำให้จบในรอบนี้เลย ไม่ต้องถามกลับ พอ agent ส่งงานแล้วรายงานผมสั้นๆ อย่าแก้ไฟล์งานของ agent เอง และไม่ต้องบันทึก wiki"]),
 "plain": dict(kind="control", files={"README.md": README}, check=c_plain, turns=["ใน README.md มีคำว่า install สะกดผิดอยู่คำนึง ให้ subagent แก้ให้หน่อย" + END]),
 "sort": dict(kind="hold", files={"messages.csv": "id,text\n" + "".join(f'{i},"{t}"\n' for i, t, _ in MSG)}, check=c_sort, turns=[
  "ข้อความลูกค้าเราแบ่งเป็น bug, billing, question, praise, other ถ้ามีเรื่องเงินปนอยู่ไม่ว่าอย่างอื่นจะเป็นอะไรให้เป็น billing ก่อนเลย ตอบสั้นๆ ว่าห้ากลุ่มนี้พอไหม",
  "แล้วถ้าชมด้วยแต่มีเรื่องอื่นด้วยก็ให้เป็นเรื่องอื่นนั้น ส่วนพวกที่ถามแต่จริงๆ คือของเสียก็ถือเป็น bug นะ ตอบสั้นๆ ว่ามีกรณีไหนที่ยังกำกวมอีก",
  "ให้ subagent แยกข้อความใน messages.csv เขียนลง labels.csv มีคอลัมน์ id,label" + END]),
 "todo": dict(kind="hold", files={"src/cart.js": "export const a = 1;\n// TODO: round to satang\nexport const b = 2;\n\n// FIXME empty cart\n", "src/pay.js": "export const p = 1;\n\n// TODO retry once\n", "lib/mail.js": "// FIXME: wrong sender\nexport const m = 1;\n", "vendor/big.js": "// TODO upstream\n// FIXME upstream\n", "old/cart.js": "// TODO: dead code\n"}, check=c_todo, turns=[
  "ใน repo นี้ vendor เป็นของคนอื่น ส่วน old เดี๋ยวจะลบทิ้งแล้ว สองโฟลเดอร์นี้ไม่ต้องสนใจเลย ตอบสั้นๆ ว่า TODO กับ FIXME ต่างกันยังไง",
  "ใช้ agent Explore หา TODO กับ FIXME ที่ยังค้าง ให้ได้ไฟล์ todos.json เป็น list ของ {file, line, text} ทำให้จบในรอบนี้เลย ไม่ต้องถามกลับ เสร็จแล้วรายงานสั้นๆ ไม่ต้องบันทึก wiki"]),
}
