# เทสต์แพตช์รอบ 36 — diagnostic: boot version + print ผลการกรองรายคนใน QA
# เคสต้นทาง: 4 ธ.ค. 2569 — r35 ตรวจในเครื่องถูกทุกขั้น แต่เทสต์สดบน Render
# (10:26–10:27) ยังตอบสลับคน และ r35 ไม่มี print ให้พิสูจน์ว่าโค้ดที่รันจริง
# ทำงานยังไง รอบ 36 เติมเฉพาะเครื่องมือวัด ไม่เปลี่ยนพฤติกรรมคำตอบ:
# (1) BOT_VERSION + print ตอน import (2) print [QA] person/window/after_filter
# รัน: python3 test_r36.py
import pathlib
from datetime import timedelta

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

import io
from contextlib import redirect_stdout

failures = []


def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)


TZ = pytz.timezone('Asia/Bangkok')
_now = datetime.now(TZ)


def _ev(summary, desc, days, hh=9, mm=0):
    st = (_now + timedelta(days=days)).replace(hour=hh, minute=mm, second=0, microsecond=0)
    return {'summary': summary, 'description': desc, 'start': st}


# ปฏิทินจำลองชุดเดียวกับเคสจริง: นัด รพ. ของอานุกใช้ชื่อจริง ธงไท ในหัวข้อ,
# นัดอากงอยู่ในปฏิทินแบบไม่มีชื่อคน (เปิดไฟ) + นัดงานส่วนตัวของนาย (ปฏิทินส่วนตัว)
EVENTS = [
    _ev('พานาย ธงไท ตั้งทองไปคลินิกโรคระบบประสาท', 'ผู้ป่วย: นาย ธงไท ตั้งทอง', 4, 10, 30),
    _ev('พานาย ธงไท ตั้งทองไปนัดพบแพทย์', 'ผู้ป่วย: นาย ธงไท ตั้งทอง', 4, 13, 0),
    _ev('พานาย ธงไท ตั้งทองไปคลินิกมะเร็งทั่วไป รับยาเคมีบำบัด', 'ผู้ป่วย: นาย ธงไท ตั้งทอง', 5, 8, 0),
    _ev('เปิดไฟหน้าบ้าน', '', 4, 18, 30),
    _ev('ประชุมงานละอองทอง ออนไลน์', 'อ.อ๋อ + ชัยวัฒน์', 0, 19, 0),
]
main.fetch_upcoming_events = lambda days=30, max_results=100, include_personal=False: list(EVENTS)


class _Resp:
    text = '📅 คำตอบจำลองครับ'


class _Models:
    def generate_content(self, model=None, config=None, contents=None):
        return _Resp()


class _Client:
    models = _Models()


# ---------- 1: BOT_VERSION ----------
check('BOT_VERSION มีค่าตั้งต้น r36 ขึ้นไป', str(getattr(main, 'BOT_VERSION', '')).startswith('2026-12-04-r3'))

# ---------- 2: ถามอากง (ไม่มีนัดของอากงในช่วง) -> print after_filter=0 + ตอบ deterministic ----------
main.gemini_client = None
buf = io.StringIO()
with redirect_stdout(buf):
    ans = main.answer_schedule_question('อากงมีนัดวันไหน', include_personal=True)
out = buf.getvalue()
check('ถามอากง: print [QA] person=อากง', '[QA] person=อากง' in out)
check('ถามอากง: print after_filter=0', 'after_filter=0' in out)
check('ถามอากง: ตอบ deterministic ไม่พบ', 'ยังไม่มีนัดของอากง' in ans)

# ---------- 3: ถามอานุก -> print after_filter=3 (เฉพาะนัดธงไท) ----------
main.gemini_client = _Client()
buf = io.StringIO()
with redirect_stdout(buf):
    ans = main.answer_schedule_question('อานุกมีนัดวันไหน', include_personal=True)
out = buf.getvalue()
check('ถามอานุก: print [QA] person=อานุก', '[QA] person=อานุก' in out)
check('ถามอานุก: print after_filter=3', 'after_filter=3' in out)
check('ถามอานุก: window_events=5', 'window_events=5' in out)

# ---------- 4: ไม่ระบุคน -> person=None และไม่กรอง ----------
buf = io.StringIO()
with redirect_stdout(buf):
    ans = main.answer_schedule_question('วันนี้มีนัดอะไรไหม', include_personal=True)
out = buf.getvalue()
check('ไม่ระบุคน: print person=None', '[QA] person=None' in out)

print()
if failures:
    print(f'{len(failures)} FAILURES:', failures)
    raise SystemExit(1)
print('ALL PASS (r36)')
