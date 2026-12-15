# เทสต์แพตช์รอบ 43 — หัวข้อประกาศระบุวัน พรุ่งนี้/มะรืน/วันที่ เลื่อนทั้งชุด
# เคสต้นทางบ่าย 14 ธ.ค. 2569: อาหนุ่ยโพสต์ "แผนงานอาหนุ่ย พรุ่งนี้" + 6 รายการ
# บอท r42 ไม่รู้จักพรุ่งนี้ ตีเป็นวันนี้ รายการเช้าถึงบ่ายโมงโดนตัดเป็นผ่านเวลา
# เหลือลงวันนี้ผิด ๆ 15:00 รับอานุกกลับบ้าน + 16:00 ซ้อมแบด อาหนุ่ยทักยกเลิกเอง
# นายสั่งแก้ r43 + ยกเลิกที่ลงผิดทั้งหมดก่อน แล้วนายลงเทสต์ใหม่ให้อาหนุ่ยดู
# รัน: python3 test_r43.py
import os
import pathlib
from datetime import datetime, date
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
# ข้อความจริงของอาหนุ่ยบ่าย 14 ธ.ค. 2569 (เวลาแบบ 7.00 ไม่มีขีดนำ)
CASE = ("แผนงานอาหนุ่ย พรุ่งนี้\n"
        "7.00 ตื่นไปทำงาน\n9.30 สอนวิชาแรก\n11.30 รับอานุกไปส่ง mri\n"
        "13.00 สอนวิชาที่สอง\n15.00 รับอานุกกลับบ้าน\n16.00 ซ้อมแบดมินตัน")
now = TZ.localize(datetime(2026, 12, 14, 13, 34))  # เวลาโพสต์จริงโดยประมาณ

# ---------- 1: เวอร์ชัน + จับพรุ่งนี้จากหัวข้อ ----------
check('BOT_VERSION เป็น r43', (getattr(main, 'BOT_VERSION', '') or '') >= '2026-12-14-r43')
items = main.parse_announcement_items(CASE, now=now)
check('แยกได้ 6 รายการ', items is not None and len(items) == 6)
check('ทุกรายการเลื่อนไปพรุ่งนี้ 15 ธ.ค. 2026',
      all(i['target_date'] == '2026-12-15' and i['date_explicit'] for i in items))
check('ชื่ออาหนุ่ยในหัวข้อยังผูกทุกรายการ (r42 ไม่พัง)',
      all(i['header_assignees'] == ['อาหนุ่ย'] for i in items))
check('เวลาแยกถูก 7:00/9:30/11:30/13:00/15:00/16:00',
      [(i['hh'], i['mm']) for i in items]
      == [(7, 0), (9, 30), (11, 30), (13, 0), (15, 0), (16, 0)])

# ---------- 2: ตัวจับวันรูปแบบอื่น ----------
today = date(2026, 12, 14)  # จันทร์
check('มะรืน = +2 วัน', main.detect_announce_target_date(['แผนงานอาหนุ่ย มะรืน'], today)
      == (date(2026, 12, 16), True))
check('วันนี้ = วันนี้ ระบุชัด', main.detect_announce_target_date(['แผนงานอาหนุ่ยวันนี้'], today)
      == (today, True))
check('ไม่ระบุวัน = วันนี้ ไม่ชัด (พฤติกรรมเดิม)',
      main.detect_announce_target_date(['แผนงานอาหนุ่ย'], today) == (today, False))
check('ไม่มีหัวข้อ = วันนี้ ไม่ชัด', main.detect_announce_target_date([], today) == (today, False))
check('15 ธ.ค. = 15 ธ.ค. ปีนี้',
      main.detect_announce_target_date(['แผนงานอาหนุ่ย 15 ธ.ค.'], today) == (date(2026, 12, 15), True))
check('15 ธันวาคม 2569 = แปลง พ.ศ.',
      main.detect_announce_target_date(['แผน 15 ธันวาคม 2569'], today) == (date(2026, 12, 15), True))
check('20/12 = 20 ธ.ค.', main.detect_announce_target_date(['แผน 20/12'], today)
      == (date(2026, 12, 20), True))
check('20/12/69 = พ.ศ. สองหลัก', main.detect_announce_target_date(['แผน 20/12/69'], today)
      == (date(2026, 12, 20), True))
check('วันที่ 15 = 15 เดือนนี้', main.detect_announce_target_date(['แผนวันที่ 15'], today)
      == (date(2026, 12, 15), True))
check('วันที่ 10 ผ่านไปแล้ว = เดือนหน้า',
      main.detect_announce_target_date(['แผนวันที่ 10'], today) == (date(2027, 1, 10), True))
check('วันอังคาร (โพสต์จันทร์) = พรุ่งนี้',
      main.detect_announce_target_date(['แผนวันอังคาร'], today) == (date(2026, 12, 15), True))
check('วันจันทร์ (โพสต์จันทร์) = วันนี้',
      main.detect_announce_target_date(['แผนวันจันทร์'], today) == (today, True))
check('วันที่เต็มชนะคำสัมพัทธ์ (พรุ่งนี้ 20 ธ.ค. = 20 ธ.ค.)',
      main.detect_announce_target_date(['แผนพรุ่งนี้ 20 ธ.ค.'], today) == (date(2026, 12, 20), True))
zw = CASE.replace('พรุ่งนี้', 'พรุ่ง\u200bนี้')
check('อักขระล่องหนกลางคำว่าพรุ่งนี้ยังจับได้',
      main.parse_announcement_items(zw, now=now)[0]['target_date'] == '2026-12-15')

# ---------- 3: โฟลว์เต็ม เคสอาหนุ่ยโพสต์แผนพรุ่งนี้ ----------
replies = []
main.TextSendMessage = lambda text=None, **k: SimpleNamespace(text=text)
main.line_bot_api.reply_message = lambda tok, msg: replies.append(msg.text)
fetched_days = []
main.fetch_events_on_day = lambda day: fetched_days.append(day) or []
created = []
main.add_to_calendar = lambda summary, start, reminders, recurrence=None, recurrence_days=None, description_extra=None: \
    created.append((summary, start, reminders, description_extra)) or 'link'
main.get_user_display_name = lambda uid, gid=None: 'อาหนุ่ย'
os.environ['ANNOUNCE_USER_ID_NUI'] = 'U_NUI'


def fake_event(user, text, token='tok'):
    return SimpleNamespace(source=SimpleNamespace(user_id=user, group_id='G1', room_id=None),
                           message=SimpleNamespace(text=text), reply_token=token)


main.PENDING_ANNOUNCE.clear()
check('ประกาศแผนพรุ่งนี้ถูกเก็บเข้าร่าง',
      main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0))
check('ร่างทวนโชว์วันที่เต็ม อังคารที่ 15 ธันวาคม 2569',
      len(replies) == 1 and 'วันอังคารที่ 15 ธันวาคม 2569' in replies[0])
check('ร่างทวนครบทุกรายการ ไม่มีรายการผ่านเวลา (เช้าพรุ่งนี้ไม่ใช่ของผ่านเวลา)',
      replies[0].count('อ. 15 ธ.ค.') == 6 and 'ผ่านเวลาไปแล้ว' not in replies[0])
check('กันซ้ำเทียบอีเวนต์วันพรุ่งนี้ ไม่ใช่วันนี้',
      fetched_days and all(d == date(2026, 12, 15) for d in fetched_days))
check('เจ้าของพิมพ์ส่วนตัว', main.handle_announcement_flow(fake_event('U_NUI', 'ส่วนตัว'), 'ส่วนตัว', now=now))
check('สร้างครบ 6 รายการลงวันที่ 2026-12-15 ทุกตัว',
      len(created) == 6 and all(c[1].startswith('2026-12-15T') for c in created))
check('เวลาสร้างถูกชุด 07:00 ถึง 16:00',
      [c[1][11:16] for c in created] == ['07:00', '09:30', '11:30', '13:00', '15:00', '16:00'])
check('เตือนส่วนตัวอาหนุ่ยคนเดียว (โพสต์แผนตัวเอง ตัดซ้ำ)',
      all('[announce-personal:U_NUI]' in c[3] for c in created))
check('ข้อความยืนยันโชว์วัน อ. 15 ธ.ค. ทุกรายการ',
      replies[-1].count('อ. 15 ธ.ค.') == 6)

# ---------- 4: แผนวันนี้พฤติกรรมเดิม (รายการผ่านเวลายังโดนตัด) ----------
replies.clear(); created.clear(); fetched_days.clear(); main.PENDING_ANNOUNCE.clear()
TODAY_CASE = CASE.replace('พรุ่งนี้', 'วันนี้')
main.handle_announcement_flow(fake_event('U_NUI', TODAY_CASE), TODAY_CASE, now=now, merge_seconds=0)
check('แผนวันนี้: ร่างโชว์วันจันทร์ที่ 14 ธันวาคม 2569',
      'วันจันทร์ที่ 14 ธันวาคม 2569' in replies[0])
check('แผนวันนี้: รายการก่อน 13:34 เป็นผ่านเวลา 4 รายการ เหลือ 2',
      replies[0].count('ผ่านเวลาไปแล้ว') == 4)
main.handle_announcement_flow(fake_event('U_NUI', 'ตกลง'), 'ตกลง', now=now)
check('แผนวันนี้: สร้างเฉพาะ 15:00/16:00 วันนี้เหมือนเดิม',
      [c[1] for c in created] == ['2026-12-14T15:00:00', '2026-12-14T16:00:00'])

# ---------- 5: แยกส่งสองข้อความ หัวข้อพรุ่งนี้อยู่ข้อความแรก ----------
replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
main.threading.Timer = lambda *a, **k: SimpleNamespace(start=lambda: None)
part1 = "แผนงานอาหนุ่ย พรุ่งนี้\n7.00 ตื่นไปทำงาน\n9.30 สอนวิชาแรก\n11.30 รับอานุกไปส่ง mri"
part2 = "13.00 สอนวิชาที่สอง\n15.00 รับอานุกกลับบ้าน\n16.00 ซ้อมแบดมินตัน"
main.handle_announcement_flow(fake_event('U_NUI', part1), part1, now=now, merge_seconds=60)
check('ข้อความชุดหลังรวมเข้าร่างเดียวกัน',
      main.handle_announcement_flow(fake_event('U_NUI', part2), part2, now=now, merge_seconds=60))
pend_items = main.PENDING_ANNOUNCE['G1']['items']
check('รายการชุดหลังสืบทอดวันพรุ่งนี้ทั้งชุด',
      len(pend_items) == 6 and all(i['target_date'] == '2026-12-15' for i in pend_items))

# ---------- 6: กันซ้ำวันเป้าหมาย ----------
replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
main.fetch_events_on_day = lambda day: [
    {'id': 'x', 'summary': 'รับอานุกกลับบ้าน',
     'start_dt': TZ.localize(datetime(2026, 12, 15, 15, 0)), 'description': ''}] \
    if day == date(2026, 12, 15) else []
main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0)
check('รายการซ้ำในวันพรุ่งนี้ถูกหมายเหตุไม่ลงซ้ำ',
      'มีในปฏิทินแล้ว ไม่ลงซ้ำ' in replies[0] and replies[0].count('อ. 15 ธ.ค.') == 6)
main.handle_announcement_flow(fake_event('U_NUI', 'ตกลง'), 'ตกลง', now=now)
check('สร้างเหลือ 5 รายการ ข้ามตัวซ้ำ', len(created) == 5)

print()
if failures:
    print(f'FAILED {len(failures)}:', failures)
    raise SystemExit(1)
print('ALL PASS')
