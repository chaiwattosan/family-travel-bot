# เทสต์แพตช์รอบ 45 — ประกาศไปนอนค้าง (สัมมนา/อบรม/ไม่อยู่หลายวัน)
# เคสต้นทางบ่าย 15 ธ.ค. 2569: อาหนุ่ยโพสต์ในกลุ่มพร้อมภาพกำหนดการสัมมนา
# "@เชฟเทียน @Snukie *_* เสาร์นี้อาหนุ่ยไปสัมมนานะครับ นอน 1 คืนกลับอาทิตย์เช้า"
# (สัมมนา 19-20 ธ.ค. 2569) บอท r44 เงียบเพราะไม่มีเวลาเริ่มและเป็นช่วงข้ามวัน
# นายเคาะจังหวะ: เช้าวันศุกร์สรุปกลุ่มบอกพรุ่งนี้อาหนุ่ยไม่อยู่ / เช้าวันเสาร์
# push ส่วนตัวอาหนุ่ยก่อนออกเดินทาง + สรุปกลุ่มสุดสัปดาห์นี้ไม่อยู่ / เช้าวัน
# อาทิตย์สรุปกลุ่มวันนี้กลับบ้าน — push กลุ่มไม่มีเลย
# รัน: python3 test_r45.py
import os
import pathlib
from datetime import datetime, date, timedelta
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
check('BOT_VERSION เป็น r45', (getattr(main, 'BOT_VERSION', '') or '') >= '2026-12-15-r45')

# ---------- 1: จับข้อความจริงของอาหนุ่ย (โพสต์อังคาร 15 ธ.ค. 2569) ----------
CASE = "@เชฟเทียน @Snukie *_* เสาร์นี้อาหนุ่ยไปสัมมนานะครับ นอน 1 คืนกลับอาทิตย์เช้า"
now = TZ.localize(datetime(2026, 12, 15, 16, 50))  # เวลาโพสต์จริงโดยประมาณ
trip = main.parse_overnight_announcement(CASE, now=now)
check('จับประกาศนอนค้างได้', trip is not None)
check('คนเดินทางคืออาหนุ่ย ไม่ใช่อากงที่โดนแท็ก', trip and trip['person'] == 'อาหนุ่ย')
check('กิจกรรมสัมมนา', trip and trip['kind'] == 'สัมมนา')
check('เสาร์นี้ = 19 ธ.ค. 2026', trip and trip['depart'] == '2026-12-19')
check('กลับอาทิตย์ = 20 ธ.ค. 2026 เช้า',
      trip and trip['return'] == '2026-12-20' and trip['return_part'] == 'เช้า')
check('นอน 1 คืน', trip and trip['nights'] == 1)

# รูปแบบอื่นที่ควรจับได้
t2 = main.parse_overnight_announcement(
    'พรุ่งนี้อานุกไปอบรม นอนค้าง 2 คืน กลับวันอาทิตย์', now=now)
check('พรุ่งนี้ไปอบรมนอน 2 คืนกลับอาทิตย์ = 16→20 ธ.ค. (วันกลับชนะจำนวนคืน)',
      t2 and t2['depart'] == '2026-12-16' and t2['return'] == '2026-12-20')
t3 = main.parse_overnight_announcement(
    'อาหนุ่ยไปสัมมนา นอน 1 คืน กลับอาทิตย์เช้า', now=now)
check('ไม่มีวันไป อนุมานจากวันกลับ-คืน = ไปเสาร์ 19 ธ.ค.',
      t3 and t3['depart'] == '2026-12-19' and t3['return'] == '2026-12-20')
t4 = main.parse_overnight_announcement(
    'เสาร์นี้ไปเที่ยว นอนค้าง 1 คืน กลับอาทิตย์', now=now)
check('ไม่ระบุชื่อ = คนโพสต์เดินทางเอง (person None)',
      t4 and t4['person'] is None and t4['depart'] == '2026-12-19')

# ---------- 2: เคสลบ ไม่จับวงคุยทั่วไป/เรื่องผ่านไปแล้ว ----------
check('คุยเรื่องสัมมนาเฉย ๆ ไม่มีนอนค้าง ไม่จับ',
      main.parse_overnight_announcement('สัมมนาวันเสาร์นี้ใครไปบ้างครับ', now=now) is None)
check('นอนดึกคืนนี้ ไม่จับ',
      main.parse_overnight_announcement('คืนนี้อาหนุ่ยนอนดึกหน่อยนะครับ', now=now) is None)
check('เรื่องผ่านไปแล้ว (เสาร์ที่แล้ว) ไม่จับ',
      main.parse_overnight_announcement(
          'เสาร์ที่แล้วอาหนุ่ยไปสัมมนา นอน 1 คืนกลับอาทิตย์เช้า', now=now) is None)
check('คำถาม ไม่จับ',
      main.parse_overnight_announcement(
          'เสาร์นี้อาหนุ่ยไปสัมมนานอนกี่คืนครับ', now=now) is None)
check('วันที่เต็มในอดีต ไม่จับ',
      main.parse_overnight_announcement(
          'อาหนุ่ยไปสัมมนา 10 ธันวาคม 2569 นอน 1 คืนกลับอาทิตย์เช้า', now=now) is None)
check('ข้อความคุยทั่วไป ไม่จับ',
      main.parse_overnight_announcement('ส่งอานุกเรียบร้อยครับ', now=now) is None)

# ---------- 3: โฟลว์ร่างทวน + ยืนยันลงปฏิทิน ----------
replies = []
main.TextSendMessage = lambda text=None, **k: SimpleNamespace(text=text)
main.line_bot_api.reply_message = lambda tok, msg: replies.append(msg.text)
main.fetch_events_on_day = lambda day: []
created = []
main.add_to_calendar = lambda summary, start, reminders, recurrence=None, recurrence_days=None, description_extra=None, end_time_str=None: \
    created.append((summary, start, reminders, description_extra, end_time_str)) or 'link'
main.get_user_display_name = lambda uid, gid=None: 'อาหนุ่ย'
os.environ['ANNOUNCE_USER_ID_NUI'] = 'U_NUI'


def fake_event(user, text, token='tok'):
    return SimpleNamespace(source=SimpleNamespace(user_id=user, group_id='G1', room_id=None),
                           message=SimpleNamespace(text=text), reply_token=token)


main.PENDING_ANNOUNCE.clear()
check('ประกาศนอนค้างถูกเก็บเข้าร่างทันที',
      main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0))
check('ยังไม่ลงปฏิทินก่อนยืนยัน', created == [])
check('ร่างทวนโชว์คน/วันไป/วันกลับเต็ม',
      len(replies) == 1 and 'อาหนุ่ยไปสัมมนา' in replies[0]
      and 'วันเสาร์ที่ 19 ธันวาคม 2569' in replies[0]
      and 'กลับวันอาทิตย์เช้า' in replies[0]
      and 'วันอาทิตย์ที่ 20 ธันวาคม 2569' in replies[0])
check('ร่างทวนบอกจังหวะเตือนครบสามจังหวะ',
      'พรุ่งนี้อาหนุ่ยไม่อยู่' in replies[0]
      and 'เตือนส่วนตัวอาหนุ่ยก่อนออกเดินทาง' in replies[0]
      and 'วันนี้อาหนุ่ยกลับบ้าน' in replies[0])
check('คนอื่นพิมพ์ตกลงแทนไม่ได้',
      not main.handle_announcement_flow(fake_event('U_OTHER', 'ตกลง'), 'ตกลง', now=now)
      and created == [])
check('เจ้าของพิมพ์ตกลง', main.handle_announcement_flow(fake_event('U_NUI', 'ตกลง'), 'ตกลง', now=now))
check('สร้างอีเวนต์เดียวครอบช่วงไป-กลับ 19 ธ.ค. 08:00 ถึง 20 ธ.ค. 12:00',
      len(created) == 1 and created[0][1] == '2026-12-19T08:00:00'
      and created[0][4] == '2026-12-20T12:00:00')
check('ชื่ออีเวนต์บอกคน/กิจกรรม/คืน',
      created[0][0] == 'อาหนุ่ยไปสัมมนา นอนค้าง 1 คืน')
check('เตือนชั้นเดียว 30 นาทีก่อนออกเดินทาง (push เสาร์ 07:30)',
      created[0][2] == [30])
desc = created[0][3]
check('แท็ก overnight-trip ครบ person/kind/depart/return/nights',
      '[overnight-trip:person=อาหนุ่ย;kind=สัมมนา;depart=2026-12-19;'
      'return=2026-12-20;nights=1;rpart=เช้า]' in desc)
check('แท็ก push ส่วนตัวชี้ไปอาหนุ่ยจาก env ไม่ฝัง userId ในโค้ด',
      '[overnight-personal:U_NUI]' in desc)
check('ไม่มีแท็กเตือนกลุ่ม (ไม่มี push กลุ่ม)',
      '[announce-group]' not in desc)
check('ตัวเตือนอ่านปลายทางยิงตรงได้ = อาหนุ่ยคนเดียว',
      main.announce_personal_targets(desc) == ['U_NUI']
      and main.any_direct_target(created[0][0], desc) == 'U_NUI')
check('อีเวนต์นอนค้างไม่ใช่ personal-only (ต้องโผล่สรุปเช้ากลุ่ม)',
      not main.is_announce_personal_only(desc))
check('ข้อความยืนยันบอกวันไป-กลับและช่องเตือน',
      'ลงปฏิทินครอบครัวแล้ว' in replies[-1] and 'กลับวันอาทิตย์เช้า' in replies[-1])

# ---------- 4: บรรทัดสรุปเช้า ศุกร์/เสาร์/อาทิตย์ ----------
def ov_event():
    start = TZ.localize(datetime(2026, 12, 19, 8, 0))
    end = TZ.localize(datetime(2026, 12, 20, 12, 0))
    return {'id': 'ov1', 'summary': created[0][0], 'description': desc,
            'start': {'dateTime': start.isoformat()},
            'end': {'dateTime': end.isoformat()}}


class FakeEvents:
    def __init__(self, items):
        self._items = items

    def list(self, **kw):
        items = self._items
        return type('R', (), {'execute': lambda self: {'items': items}})()


class FakeService:
    def __init__(self, items):
        self._items = items

    def events(self):
        return FakeEvents(self._items)


main.get_calendar_service = lambda: FakeService([ov_event()])
fri = TZ.localize(datetime(2026, 12, 18, 8, 0))
lines, ids = main.tomorrow_prep_entries(fri)
check('เช้าวันศุกร์ พรุ่งนี้ต้องเตรียมบอกพรุ่งนี้อาหนุ่ยไม่อยู่',
      any('พรุ่งนี้อาหนุ่ยไม่อยู่' in x and 'กลับวันอาทิตย์เช้า' in x for x in lines))
sat = TZ.localize(datetime(2026, 12, 19, 8, 30))
lines, ids, ok = main._today_schedule_entries(sat)
check('เช้าวันเสาร์ สรุปกลุ่มบอกสุดสัปดาห์นี้อาหนุ่ยไม่อยู่',
      ok and any('สุดสัปดาห์นี้อาหนุ่ยไม่อยู่' in x for x in lines))
lines, ids = main.tomorrow_prep_entries(sat)
check('เช้าวันเสาร์ หัวข้อพรุ่งนี้ไม่เล่าซ้ำเรื่องกลับ (อาทิตย์เช้าเล่าเอง)',
      not any('อาหนุ่ย' in x for x in lines))
sun = TZ.localize(datetime(2026, 12, 20, 8, 0))
lines, ids, ok = main._today_schedule_entries(sun)
check('เช้าวันอาทิตย์ สรุปกลุ่มบอกวันนี้อาหนุ่ยกลับบ้าน',
      ok and any('วันนี้อาหนุ่ยกลับบ้าน' in x for x in lines))
sun_pm = TZ.localize(datetime(2026, 12, 20, 13, 0))
lines, ids, ok = main._today_schedule_entries(sun_pm)
check('ทักเช้าหลังเที่ยงวันกลับ บรรทัดกลับบ้านยังอยู่ (ยกเว้นตัวตัดจบแล้ว)',
      ok and any('วันนี้อาหนุ่ยกลับบ้าน' in x for x in lines))
thu = TZ.localize(datetime(2026, 12, 17, 8, 0))
lines, ids = main.tomorrow_prep_entries(thu)
check('เช้าวันพฤหัส ยังไม่เล่าเรื่องสัมมนา (เล่าวันก่อนไปเท่านั้น)',
      not any('อาหนุ่ย' in x for x in lines))

# ---------- 5: ไม่ยืนยัน/ปฏิเสธ/ลงซ้ำ ----------
replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0)
check('พิมพ์ไม่เอา ทิ้งร่าง',
      main.handle_announcement_flow(fake_event('U_NUI', 'ไม่เอา'), 'ไม่เอา', now=now)
      and created == [] and 'G1' not in main.PENDING_ANNOUNCE)

replies.clear(); main.PENDING_ANNOUNCE.clear()
main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0)
late = now + timedelta(minutes=11)
check('หมดเวลา 10 นาทีไม่ยืนยัน ร่างถูกทิ้งเงียบ ไม่ลงเอง',
      not main.handle_announcement_flow(fake_event('U_NUI', 'ตกลง'), 'ตกลง', now=late)
      and created == [])

replies.clear(); created.clear(); main.PENDING_ANNOUNCE.clear()
main.fetch_events_on_day = lambda day: [
    {'id': 'ov1', 'summary': 'อาหนุ่ยไปสัมมนา นอนค้าง 1 คืน',
     'start_dt': TZ.localize(datetime(2026, 12, 19, 8, 0)), 'description': desc}]
main.handle_announcement_flow(fake_event('U_NUI', CASE), CASE, now=now, merge_seconds=0)
main.handle_announcement_flow(fake_event('U_NUI', 'ตกลง'), 'ตกลง', now=now)
check('มีอีเวนต์นอนค้างเดิมอยู่แล้ว ไม่ลงซ้ำ',
      created == [] and 'ไม่ลงซ้ำ' in replies[-1])

print()
if failures:
    print(f'FAILED {len(failures)}:', failures)
    raise SystemExit(1)
print('ALL PASS')
