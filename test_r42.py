# เทสต์แพตช์รอบ 42 — หัวข้อประกาศระบุชื่อคน เตือนคนโพสต์+คนในหัวข้อทุกรายการ
# เคสต้นทาง 14 ธ.ค. 2569: นายถามว่าโพสต์ "แผนงานอาหนุ่ยวันนี้" + 4 รายการ
# บอทเตือนอาหนุ่ยทั้งสี่ไหม r41 ตอบไม่ (จับเฉพาะชื่อต้นรายการบ่ายสอง)
# นายเคาะทั้งสองแบบ: ไม่ระบุชื่อ = คนโพสต์ / หัวข้อระบุชื่อ = เตือนทั้ง
# คนโพสต์และคนในหัวข้อทุกรายการ ชื่อต้นรายการบวกเพิ่มได้ ตัดซ้ำไม่เปลือง push
# รัน: python3 test_r42.py
import os
import pathlib
from datetime import datetime
from types import SimpleNamespace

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
# ข้อความที่นายจะโพสต์จริง (นายเป็นคนโพสต์ อาหนุ่ยอยู่ในหัวข้อ)
CASE = ("แผนงานอาหนุ่ยวันนี้\n"
        "- 10 โมงช่างหน้าต่างมา\n- เที่ยง น้ำกิ๋นมาส่ง\n"
        "- บ่ายสอง อาหนุ่ยซื้อ ข้าวไรส์เบอร์รี่ 2 kg ถั่วเหลือง 2 ถุง\n"
        "- บ่ายสามครึ่ง ส่งอานุกไปทำงาน")
NO_HEADER = CASE.split('\n', 1)[1]

# ---------- 1: เวอร์ชัน + จับชื่อในหัวข้อ ----------
check('BOT_VERSION เป็น r42', (getattr(main, 'BOT_VERSION', '') or '') >= '2026-12-14-r42')
items = main.parse_announcement_items(CASE)
check('แยกได้ 4 รายการ', items is not None and len(items) == 4)
check('หัวข้ออาหนุ่ยผูกทุกรายการ',
      all(i['header_assignees'] == ['อาหนุ่ย'] for i in items))
check('คนทำต้นรายการบ่ายสองยังเป็นอาหนุ่ย', items[2]['assignee'] == 'อาหนุ่ย')
check('ส่งอานุกไปทำงาน คนทำยังไม่ใช่ อานุก (กรรม)', items[3]['assignee'] is None)

items_nh = main.parse_announcement_items(NO_HEADER)
check('ไม่มีหัวข้อ = ไม่มีคนในหัวข้อ (พฤติกรรม r41)',
      all(i['header_assignees'] == [] for i in items_nh))
check('หัวข้อแผนวันนี้ไม่มีชื่อคน',
      main.detect_announce_header_people(['แผนวันนี้']) == [])
check('หัวข้อแผนหนึ่งวันไม่จับนายจากคำบอกจำนวน',
      main.detect_announce_header_people(['แผนหนึ่งวัน']) == [])
check('หัวข้อสองชื่อเรียงตามตำแหน่งที่ปรากฏ',
      main.detect_announce_header_people(['แผนอานุกกับอาหนุ่ยวันนี้']) == ['อานุก', 'อาหนุ่ย'])
zw = CASE.replace('อาหนุ่ยวันนี้', 'อา\u200bหนุ่ยวันนี้')
check('อักขระล่องหนกลางชื่อในหัวข้อยังจับได้',
      main.parse_announcement_items(zw)[0]['header_assignees'] == ['อาหนุ่ย'])

# ---------- 2: resolve ผู้รับเตือน ตัดซ้ำ ----------
os.environ['ANNOUNCE_USER_ID_NUI'] = 'U_NUI'
os.environ['ANNOUNCE_USER_ID_ANUK'] = 'U_ANUK'
check('นายโพสต์แผนอาหนุ่ย: ทุกรายการเตือนนาย+อาหนุ่ย',
      all(main.resolve_announce_targets(i, 'U_NAI') == ['U_NAI', 'U_NUI'] for i in items))
check('ชื่อหัวข้อซ้ำชื่อต้นรายการไม่เตือนซ้ำ (บ่ายสองยัง 2 คน)',
      main.resolve_announce_targets(items[2], 'U_NAI') == ['U_NAI', 'U_NUI'])
check('อาหนุ่ยโพสต์แผนตัวเอง: เหลือคนเดียว ไม่เปลือง push',
      all(main.resolve_announce_targets(i, 'U_NUI') == ['U_NUI'] for i in items))
check('ไม่มีหัวข้อไม่มีคนทำ = คนโพสต์คนเดียว',
      main.resolve_announce_targets(items_nh[0], 'U_NAI') == ['U_NAI'])
check('หัวข้ออาหนุ่ย + คนทำอานุก = คนโพสต์+ทั้งสองคน',
      main.resolve_announce_targets(
          {'assignee': 'อานุก', 'header_assignees': ['อาหนุ่ย']}, 'U_NAI')
      == ['U_NAI', 'U_NUI', 'U_ANUK'])

# ---------- 3: โฟลว์เต็ม เคสนายโพสต์แผนอาหนุ่ย ----------
replies = []
main.TextSendMessage = lambda text=None, **k: SimpleNamespace(text=text)
main.line_bot_api.reply_message = lambda tok, msg: replies.append(msg.text)
main.fetch_events_on_day = lambda day: []
created = []
main.add_to_calendar = lambda summary, start, reminders, recurrence=None, recurrence_days=None, description_extra=None: \
    created.append((summary, start, reminders, description_extra)) or 'link'
main.get_user_display_name = lambda uid, gid=None: 'นาย'


def fake_event(user, text, token='tok'):
    return SimpleNamespace(source=SimpleNamespace(user_id=user, group_id='G1', room_id=None),
                           message=SimpleNamespace(text=text), reply_token=token)


now = TZ.localize(datetime(2026, 12, 14, 9, 53))
main.PENDING_ANNOUNCE.clear()
check('ประกาศหัวข้ออาหนุ่ยถูกเก็บเข้าร่าง',
      main.handle_announcement_flow(fake_event('U_NAI', CASE), CASE, now=now, merge_seconds=0))
check('ร่างทวนโชว์คนทำอาหนุ่ยครบทุกรายการ',
      len(replies) == 1 and replies[0].count('คนทำ: อาหนุ่ย') == 4)
check('เจ้าของพิมพ์ตกลง = default ส่วนตัว',
      main.handle_announcement_flow(fake_event('U_NAI', 'ตกลง'), 'ตกลง', now=now))
check('สร้างครบ 4 รายการ เตือน 30 นาที',
      len(created) == 4 and all(c[2] == [30] for c in created))
check('แท็กเตือนนาย+อาหนุ่ยทุกรายการ (รวมรายการไม่มีชื่อต้นรายการ)',
      all('[announce-personal:U_NAI,U_NUI]' in c[3] for c in created))

# ---------- 4: โหมดกลุ่ม + หัวข้อ / ไม่มีหัวข้อเดิม ----------
replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
main.handle_announcement_flow(fake_event('U_NAI', CASE), CASE, now=now, merge_seconds=0)
main.handle_announcement_flow(fake_event('U_NAI', 'กลุ่ม'), 'กลุ่ม', now=now)
check('โหมดกลุ่ม: แท็กกลุ่ม + เตือนส่วนตัวนาย+อาหนุ่ยทุกรายการ',
      len(created) == 4 and all('[announce-group]' in c[3]
                                and '[announce-personal:U_NAI,U_NUI]' in c[3] for c in created))

replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
main.handle_announcement_flow(fake_event('U_NAI', NO_HEADER), NO_HEADER, now=now, merge_seconds=0)
main.handle_announcement_flow(fake_event('U_NAI', 'ตกลง'), 'ตกลง', now=now)
check('ไม่มีหัวข้อ: รายการไม่มีคนทำเตือนคนโพสต์คนเดียวเหมือน r41',
      '[announce-personal:U_NAI]' in created[0][3]
      and '[announce-personal:U_NAI,U_NUI]' in created[2][3])

# ---------- 5: แยกส่งสองข้อความ หัวข้ออยู่ข้อความแรก ----------
replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
# กัน Timer รอรวมจริงค้างโปรเซสเทสต์ — ส่วนนี้เช็กแค่การรวมร่างในหน่วยความจำ
main.threading.Timer = lambda *a, **k: SimpleNamespace(start=lambda: None)
part1 = "แผนงานอาหนุ่ยวันนี้\n- 10 โมงช่างหน้าต่างมา\n- เที่ยง น้ำกิ๋นมาส่ง\n- บ่ายสอง ซื้อข้าว"
part2 = "- บ่ายสามครึ่ง ส่งอานุกไปทำงาน\n- ห้าโมงเย็น ปิดร้าน\n- หนึ่งทุ่ม เปิดไฟ"
main.handle_announcement_flow(fake_event('U_NAI', part1), part1, now=now, merge_seconds=60)
check('ข้อความชุดหลังรวมเข้าร่างเดียวกัน',
      main.handle_announcement_flow(fake_event('U_NAI', part2), part2, now=now, merge_seconds=60))
pend_items = main.PENDING_ANNOUNCE['G1']['items']
check('รายการชุดหลังสืบทอดคนในหัวข้ออาหนุ่ย',
      len(pend_items) == 6
      and all(i['header_assignees'] == ['อาหนุ่ย'] for i in pend_items))

print()
if failures:
    print(f'FAILED {len(failures)}:', failures)
    raise SystemExit(1)
print('ALL PASS')
