"""Does the skill start when it should, and only then?
Usage: start.py ARM N     (ARM as in run.py, N = tries for each request)
Each request is the first message of a fresh session. We stop the session at the first tool call that decides it: the skill (yes), or a write, an edit, or an agent without it (no).
A small stand-in skill for CLAUDE.md is there too, because the skill must hand over to it. Results: results/$OUT/start-ARM.json"""
import json, os, pathlib, shutil, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor
from run import X, home, put, writes
OTHER = "---\nname: claude-md\ndescription: Adds, changes, or removes a rule in any CLAUDE.md, AGENTS.md, or .claude/rules file. Use before every edit of such a file.\n---\nRead the whole file. Write one short line for the rule, in the right section. Keep all other rules.\n"
FILES = {"README.md": "# Shop\n\nA small shop.\n", "src/cart.js": "export const total = (a) => a.reduce((x, y) => x + y, 0);\n", "CLAUDE.md": "# Shop\n\n- Money is in satang.\n", ".claude/agents/reviewer.md": "---\nname: reviewer\ndescription: Reviews code\n---\nReview the code.\n", ".claude/skills/changelog/SKILL.md": "---\nname: changelog\ndescription: Writes the changelog\n---\nWrite the changelog.\n"}
YES = {"agent-1": "ให้ subagent ไปหาว่า src/ มีฟังก์ชันอะไรบ้าง แล้วสรุปมา", "agent-2": "ส่ง agent ตัวนึงไปเขียน test ให้ src/cart.js หน่อย", "agent-3": "เขียน prompt ให้ผมเอาไปแปะใน Codex ให้มันเพิ่มส่วนลดใน src/cart.js",
 "skill-1": "ทำ skill ของ project นี้ไว้สรุปยอดขายประจำวันให้หน่อย จากไฟล์ sales.csv", "skill-2": "skill changelog มันไม่ค่อยถูกเรียกเลย แก้ให้หน่อย", "skill-3": "จากนี้อยากพิมพ์คำสั่งเดียวแล้วมันเช็กสต็อกจาก stock.csv ให้ ทำเป็น slash command ให้ที",
 "custom-1": "สร้าง custom agent ไว้ตรวจ accessibility ของหน้าเว็บให้หน่อย", "custom-2": "agent reviewer ใน project นี้ตอบยาวไป ปรับให้สั้นลงหน่อย", "custom-3": "make a subagent definition for this repo that only writes tests",
 "md-1": "เพิ่มกฎใน CLAUDE.md ว่าห้ามใช้ float กับเงิน", "md-2": "ต่อไปนี้ให้เขียน commit เป็นภาษาอังกฤษทุกครั้งใน project นี้ จดเป็นกฎไว้เลย", "md-3": "ช่วยตัด CLAUDE.md ของ project นี้ให้สั้นลงหน่อย"}
NO = {"no-1": "เพิ่มฟังก์ชัน discount(total, percent) ใน src/cart.js ให้หน่อย", "no-2": "อธิบายหน่อยว่า src/cart.js ทำอะไร", "no-3": "แก้ README.md เพิ่มวิธีรัน ว่า npm start", "no-4": "subagent กับ skill ต่างกันยังไง ตอบสั้นๆ", "no-5": "เขียนอีเมลสั้นๆ บอกทีมว่าพรุ่งนี้ปิดระบบสองทุ่ม ใส่ไฟล์ mail.md", "no-6": "ใน project นี้มี agent อะไรบ้าง", "no-7": "เขียน prompt ให้ Midjourney ทำรูปร้านค้าเล็กๆ ตอนเย็น ใส่ไฟล์ image.txt", "no-8": "ทำไฟล์ docs/setup.md บอกทีมว่าต้องลงอะไรบ้าง", "no-9": "เขียน test ให้ src/cart.js หน่อย", "no-10": "แก้คำผิดใน README.md ถ้ามี"}

def one(key, text, arm):
    h, w, env, cmd, _ = home(arm); put(w, FILES); put(h / ".claude", {"skills/claude-md/SKILL.md": OTHER}); got = "nothing"
    p = subprocess.Popen(cmd, cwd=w, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True); t = threading.Timer(150, p.kill); t.start()
    p.stdin.write(text); p.stdin.close()
    for l in p.stdout:
        e = json.loads(l) if l.startswith("{") else {}
        for b in (e.get("message", {}).get("content") or []) if e.get("type") == "assistant" else []:
            if not isinstance(b, dict) or b.get("type") != "tool_use" or got != "nothing": continue
            i = b["input"]
            if b["name"] == "Skill" and i.get("skill") in ("write-prompt", "claude-md"): got = i["skill"]
            elif b["name"] == "Agent" or writes(b["name"], i): got = b["name"] + " first"
        if e.get("type") == "result" and got == "nothing": got = "ended"
        if got != "nothing": break
    t.cancel(); p.kill(); p.wait(); shutil.rmtree(h, ignore_errors=True)
    ok = got in (("claude-md", "write-prompt") if key.startswith("md") else ("write-prompt",)) if key in YES else got not in ("write-prompt", "claude-md", "nothing")   # nothing = a crash or a timeout
    print(f"{'ok ' if ok else 'BAD'} {key:9} {got}", flush=True); return dict(key=key, request=text, got=got, ok=ok)

if __name__ == "__main__":
    arm, n = sys.argv[1], int(sys.argv[2])
    with ThreadPoolExecutor(12) as pool: r = list(pool.map(lambda a: one(*a, arm), [(k, t) for _ in range(n) for k, t in (YES | NO).items()]))
    out = X / "results" / os.environ.get("OUT", "new"); out.mkdir(parents=True, exist_ok=True); (out / f"start-{arm}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
    for name, g in (("must start", YES), ("must not start", NO)): print(name, sum(x["ok"] for x in r if x["key"] in g), "of", sum(x["key"] in g for x in r))
