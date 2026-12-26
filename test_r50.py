# เทสต์แพตช์รอบ 50 — เคสจริงเย็น 26 ธ.ค. 2569 นัดดอยปุย 10:00 น.
# ซ้ำกับอีเวนต์เดิมหัวข้อทั่วไป "นัดหมาย" เวลาเดียวกันแต่ชื่อไม่ซ้อนกัน
import pathlib
from datetime import datetime
import pytz
_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))
failures=[]
def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond: failures.append(name)
tz=pytz.timezone('Asia/Bangkok')
item={'hh':10,'mm':0,'summary':'ล้อหมุนไปกินข้าวซอยบ้านม้งดอยปุย'}
generic={'summary':'นัดหมาย','start_dt':tz.localize(datetime(2026,12,29,10,0))}
other={'summary':'ประชุมงาน','start_dt':tz.localize(datetime(2026,12,29,10,0))}
later={'summary':'นัดหมาย','start_dt':tz.localize(datetime(2026,12,29,11,0))}
check('BOT_VERSION เป็น r50', main.BOT_VERSION=='2026-12-26-r50')
check('หัวข้อทั่วไปเวลาเดียวกันถือว่าซ้ำ', main.announcement_existing_match(item,[generic]) is generic)
check('หัวข้อเฉพาะต่างกันเวลาเดียวกันไม่ถือว่าซ้ำ', main.announcement_existing_match(item,[other]) is None)
check('หัวข้อทั่วไปแต่ต่างเวลาไม่ถือว่าซ้ำ', main.announcement_existing_match(item,[later]) is None)
print('FAILURES',failures)
raise SystemExit(1 if failures else 0)
