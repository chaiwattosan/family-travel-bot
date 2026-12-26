# เทสต์แพตช์รอบ 48 — เคสจริงเย็น 26 ธ.ค. 2569 อาหนุ่ยประกาศนัดเดี่ยว
# กินข้าวซอยบ้านม้ง ดอยปุย 29 ธ.ค. ล้อหมุน 10 โมงเช้า แต่บอทไม่ทวนร่าง
# เพราะประกาศตารางเดิมต้องมีรายการมีเวลาอย่างน้อย 3 รายการ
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
now = pytz.timezone('Asia/Bangkok').localize(datetime(2026,12,26,18,50))
text = """29 ธ.ค. 69
กินข้าวซอยบ้านม้ง ดอยปุย
@เชฟเทียน @อานุก @อาหนุ่ย
ล้อหมุน 10 โมงเช้า
ร้านเปิด 10 โมง แต่คนเยอะช่วงเที่ยง"""
items = main.parse_announcement_items(text, now=now)
check('BOT_VERSION เป็น r48', main.BOT_VERSION == '2026-12-26-r48')
check('จับนัดเดี่ยวได้ 1 รายการ', bool(items) and len(items)==1)
check('วันเป้าหมาย 29 ธ.ค. 2026', bool(items) and items[0]['target_date']=='2026-12-29')
check('เวลาล้อหมุน 10:00', bool(items) and (items[0]['hh'],items[0]['mm'])==(10,0))
check('ชื่อรายการมีกิจกรรม', bool(items) and 'กินข้าวซอยบ้านม้ง' in items[0]['summary'])
check('จับคนในประกาศ', bool(items) and set(items[0]['header_assignees']) >= {'อากง','อานุก','อาหนุ่ย'})
check('คุยทั่วไปไม่มีวัน+ล้อหมุนไม่โดนจับ', main.parse_announcement_items('พรุ่งนี้กินข้าวกันไหม\nล้อหมุนสิบโมงดีไหม', now=now) is None)
print('FAILURES', failures)
raise SystemExit(1 if failures else 0)
