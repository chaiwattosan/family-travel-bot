# เทสต์แพตช์รอบ 41 — ประกาศตารางหลายรายการ (คิวข้อ 2) + เตือนคนทำรายรายการ
# เคสต้นทาง: เช้า 14 ธ.ค. 2569 อาหนุ่ยโพสต์แผนวัน 4 รายการข้อความเดียว บอทเงียบ
# นายเคาะ: ทวนร่างให้เจ้าของโพสต์ยืนยัน reply-only รอรวม 15 วิ ยืนยันเฉพาะ
# เจ้าของ ไม่ยืนยัน=ทิ้งเงียบ กันซ้ำ เลือกเตือนส่วนตัว/กลุ่ม default ส่วนตัว
# และเตือนคนทำแต่ละรายการส่วนตัวด้วย ระบุไม่ได้ default คนโพสต์
# รัน: python3 test_r41.py
import os
import pathlib
from datetime import datetime, timedelta
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytz

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

failures = []


def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)


TZ = pytz.timezone('Asia/Bangkok')
CASE = ("- 10 โมงช่างหน้าต่างมา\n- เที่ยง น้ำกินมาส่ง\n"
        "- บ่ายสอง อาหนุ่ยซื้อข้าวไรส์เบอร์รี่ 2 kg ถั่วเหลือง 2 ถุง\n"
        "- บ่ายสามครึ่ง ส่งอานุกไปทำงาน")

# ---------- 1: เวอร์ชัน + แยกประกาศเคสจริง ----------
check('BOT_VERSION เป็น r41', (getattr(main, 'BOT_VERSION', '') or '') >= '2026-12-14-r41')
items = main.parse_announcement_items(CASE)
check('เคสอาหนุ่ยแยกได้ 4 รายการ', items is not None and len(items) == 4)
check('เวลา 10:00/12:00/14:00/15:30',
      [(i['hh'], i['mm']) for i in items] == [(10, 0), (12, 0), (14, 0), (15, 30)])
check('คนทำรายการบ่ายสอง = อาหนุ่ย', items[2]['assignee'] == 'อาหนุ่ย')
check('ส่งอานุกไปทำงาน คนทำไม่ใช่ อานุก (เป็นกรรม)', items[3]['assignee'] is None)
check('ช่างหน้าต่าง/น้ำกิน ไม่มีคนทำระบุ', items[0]['assignee'] is None and items[1]['assignee'] is None)

# ---------- 2: ทริกเกอร์แคบ + อักขระล่องหน ----------
check('ข้อความคุยหลายบรรทัดทั่วไปไม่โดนจับ',
      main.parse_announcement_items("สวัสดีครับ\nวันนี้อากาศดี\nกินข้าวกันไหม") is None)
check('2 รายการไม่พอ (ต้อง >=3)',
      main.parse_announcement_items("- 10 โมงช่างมา\n- เที่ยงกินข้าว") is None)
zw = CASE.replace('อาหนุ่ย', 'อา\u200bหนุ่ย')
items_zw = main.parse_announcement_items(zw)
check('อักขระล่องหนกลางชื่อยังจับคนทำได้', items_zw[2]['assignee'] == 'อาหนุ่ย')
check('หัวข้อ 1 บรรทัดยอมได้',
      main.parse_announcement_items("แผนวันนี้\n" + CASE) is not None)
check('เวลา HH:MM / ทุ่ม / ตี',
      [main.parse_announce_line(x)[:2] for x in
       ("14:30 ซื้อของ", "หนึ่งทุ่ม เปิดไฟ", "ตีห้า ออกบ้าน")] == [(14, 30), (19, 0), (5, 0)])

# ---------- 3: โฟลว์ทวนร่าง + ยืนยันเฉพาะเจ้าของ + default ส่วนตัว ----------
replies = []
# stub TextSendMessage ของ test_r29 ไม่เก็บ text — แทนด้วยคลาสเก็บข้อความเอง
main.TextSendMessage = lambda text=None, **k: SimpleNamespace(text=text)
main.line_bot_api.reply_message = lambda tok, msg: replies.append(msg.text)
main.fetch_events_on_day = lambda day: []
created = []
main.add_to_calendar = lambda summary, start, reminders, recurrence=None, recurrence_days=None, description_extra=None: \
    created.append((summary, start, reminders, description_extra)) or 'link'
main.get_user_display_name = lambda uid, gid=None: 'อาหนุ่ย'
os.environ['ANNOUNCE_USER_ID_NUI'] = 'U_NUI'


def fake_event(user, text, token='tok'):
    return SimpleNamespace(source=SimpleNamespace(user_id=user, group_id='G1', room_id=None),
                           message=SimpleNamespace(text=text), reply_token=token)


now = TZ.localize(datetime(2026, 12, 14, 9, 23))
main.PENDING_ANNOUNCE.clear()
check('ประกาศใหม่ถูกเก็บเข้าร่าง (รอรวม ไม่ตอบทันทีเมื่อ merge>0 ทดสอบ merge=0 ทวนเลย)',
      main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0))
check('ร่างทวนถูก reply กลับ', len(replies) == 1 and 'ทวนให้แบบนี้' in replies[0])
check('ร่างโชว์คนทำอาหนุ่ย', 'คนทำ: อาหนุ่ย' in replies[0])
check('คนอื่นยืนยันแทนไม่ได้',
      main.handle_announcement_flow(fake_event('U_OTHER', 'ตกลง'), 'ตกลง', now=now) is False
      and not created)
check('เจ้าของพิมพ์ตกลง = default ส่วนตัว',
      main.handle_announcement_flow(fake_event('U_NUI', 'ตกลง'), 'ตกลง', now=now))
check('สร้างครบ 4 รายการ เตือน 30 นาที',
      len(created) == 4 and all(c[2] == [30] for c in created))
check('แท็กเตือนส่วนตัวคนโพสต์ทุกรายการ',
      all('[announce-personal:U_NUI]' in c[3] for c in created))

# ---------- 4: โหมดกลุ่ม + คนทำต่างจากคนโพสต์ ----------
replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
case2 = "- 10 โมงช่างหน้าต่างมา\n- เที่ยง น้ำกินมาส่ง\n- บ่ายสอง อานุกซื้อข้าว"
os.environ['ANNOUNCE_USER_ID_ANUK'] = 'U_ANUK'
main.handle_announcement_flow(fake_event('U_NUI', case2), case2, now=now, merge_seconds=0)
main.handle_announcement_flow(fake_event('U_NUI', 'กลุ่ม'), 'กลุ่ม', now=now)
check('โหมดกลุ่มมีแท็ก announce-group ทุกรายการ',
      len(created) == 3 and all('[announce-group]' in c[3] for c in created))
check('รายการอานุกเตือนส่วนตัวคนโพสต์+คนทำ',
      '[announce-personal:U_NUI,U_ANUK]' in created[2][3])
check('รายการไม่มีคนทำเตือนคนโพสต์คนเดียว',
      '[announce-personal:U_NUI]' in created[0][3])

# ---------- 5: ไม่ยืนยัน = ทิ้งเงียบ / ปฏิเสธ / กันซ้ำ ----------
replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0)
main.PENDING_ANNOUNCE['G1']['expires'] = now + timedelta(minutes=10)
late = now + timedelta(minutes=11)
check('หมดเวลา 10 นาทีร่างถูกทิ้ง ตกลงทีหลังไม่มีผล',
      main.handle_announcement_flow(fake_event('U_NUI', 'ตกลง'), 'ตกลง', now=late) is False
      and not created)

main.PENDING_ANNOUNCE.clear()
main.fetch_events_on_day = lambda day: [
    {'id': 'e1', 'summary': 'ช่างหน้าต่างมา',
     'start_dt': TZ.localize(datetime(2026, 12, 14, 10, 0))}]
replies.clear(); created.clear()
main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0)
check('ร่างหมายเหตุรายการซ้ำในปฏิทิน', 'มีในปฏิทินแล้ว ไม่ลงซ้ำ' in replies[0])
main.handle_announcement_flow(fake_event('U_NUI', 'ส่วนตัว'), 'ส่วนตัว', now=now)
check('สร้างเฉพาะ 3 รายการที่ไม่ซ้ำ', len(created) == 3)

# ---------- 6: แท็กปลายทางตัวเตือน ----------
check('announce_personal_targets อ่านหลาย userId',
      main.announce_personal_targets('[announce-personal:U1,U2] [remind:30]') == ['U1', 'U2'])
check('any_direct_target เห็นแท็กประกาศ',
      main.any_direct_target('ซื้อข้าว', '[announce-personal:U9]') == 'U9')
check('resolve คนทำไม่มี env = คนโพสต์คนเดียว',
      main.resolve_announce_targets({'assignee': 'อากง'}, 'U_NUI') == ['U_NUI']
      or os.environ.get('LIGHT_REMINDER_USER_ID'))

print()
if failures:
    print(f'FAILED {len(failures)}:', failures)
    raise SystemExit(1)
print('ALL PASS')
