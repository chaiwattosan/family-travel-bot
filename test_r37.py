# เทสต์แพตช์รอบ 37 — ล้างอักขระล่องหน (zero-width) ใน split_bot_mention
# เคสต้นทาง: 4 ธ.ค. 2569 — คำถามในกลุ่มที่ใช้ @mention ถูก LINE แถม U+200B
# แทรกกลางชื่อ "อานุก" ทำให้ตัวตรวจชื่อคนทั้งสองฟังก์ชันคืน None (log รอบ 36
# ยืนยัน: ข้อความหน้าตาเดียวกัน ใน 1:1 จับได้ ในกลุ่มจับไม่ได้) ส่วนข้อความ
# 1:1 ไม่มีอักขระนี้จึงปกติ — รอบ 37 ล้างอักขระล่องหน + NBSP ตั้งแต่ด่านแรก
# รัน: python3 test_r37.py
import pathlib
from types import SimpleNamespace

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

failures = []


def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)


def ev(text):
    return SimpleNamespace(message=SimpleNamespace(text=text, mention=None))


def split(text):
    return main.split_bot_mention(ev(text), text)


ZW = '\u200b'

# ---------- 1: เวอร์ชัน ----------
check('BOT_VERSION มีค่าตั้งต้น r37 ขึ้นไป', str(getattr(main, 'BOT_VERSION', '')).startswith('2026-12-04-r3'))

# ---------- 2: เคสจริง — ZWSP กลางชื่ออานุกในข้อความกลุ่ม ----------
addressed, cleaned = split(f'@Bot A บ้านตั้งทอง อา{ZW}นุกมีนัดทั้งหมดวันไหนบ้าง')
check('กลุ่ม+mention: addressed=True', addressed is True)
check('กลุ่ม+mention: ZWSP ถูกตัดออก', ZW not in cleaned)
check('กลุ่ม+mention: ชื่ออานุกกลับมาติดกัน', 'อานุก' in cleaned)
check('กลุ่ม+mention: detect สรุปรายคนจับอานุกได้', main.detect_person_summary_request(cleaned) == 'อานุก')
check('กลุ่ม+mention: detect QA จับอานุกได้', main.detect_person_in_schedule_question(cleaned) == 'อานุก')

# ---------- 3: ZWSP กลางคำว่า ทั้งหมด (แชต 1:1 ไม่ผ่าน mention) ----------
addressed, cleaned = split(f'อานุกมีนัดทั้ง{ZW}หมดวันไหนบ้าง')
check('1:1: addressed=False', addressed is False)
check('1:1: detect สรุปรายคนจับอานุกได้หลังล้าง', main.detect_person_summary_request(cleaned) == 'อานุก')

# ---------- 4: NBSP คั่นชื่อบอทใน mention -> marker ตัดได้ครบ ไม่เหลือ "บ้านตั้งทอง" ----------
addressed, cleaned = split('@Bot A\u00a0บ้านตั้งทอง อานุกมีนัดวันไหน')
check('NBSP mention: addressed=True', addressed is True)
check('NBSP mention: ไม่เหลือคำว่า บ้านตั้งทอง นำหน้า', not cleaned.startswith('บ้านตั้งทอง'))
check('NBSP mention: detect QA จับอานุกได้', main.detect_person_in_schedule_question(cleaned) == 'อานุก')

# ---------- 5: ข้อความปกติไม่เปลี่ยนพฤติกรรม ----------
addressed, cleaned = split('วันนี้มีนัดอะไรไหม')
check('ข้อความปกติ: คงเดิม', cleaned == 'วันนี้มีนัดอะไรไหม' and addressed is False)
check('ข้อความปกติ: ไม่ระบุคนเหมือนเดิม', main.detect_person_in_schedule_question(cleaned) is None)

print()
if failures:
    print(f'{len(failures)} FAILURES:', failures)
    raise SystemExit(1)
print('ALL PASS (r37)')
