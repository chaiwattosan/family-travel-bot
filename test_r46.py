# เทสต์แพตช์รอบ 46 — สองเคสจริงเช้า 16 ธ.ค. 2569
# (1) อาหนุ่ยถามในกลุ่ม "วันนี้มีนัดหมายอะไรบ้าง" บอทตอบมีเปิดไฟหน้าบ้าน
#     18:30 น. แต่นาทีถัดมาสรุปทักทายเช้าบอก "วันนี้ไม่มีนัดหมายครับ"
#     เพราะสรุปเช้าตัดงานเปิดไฟทิ้ง สองข้อความขัดกันจนอาหนุ่ยพิมพ์ 555
# (2) เครื่อง Render หลับอยู่ อาหนุ่ยทัก 09:30 เครื่องตื่นช้า + ประกอบ
#     ข้อความนานจน reply token หมดอายุ (log: Invalid reply token)
#     ทักทายเลยออกทาง push กินโควตา แทนที่จะรอข้อความถัดไป reply ฟรี
# รัน: python3 test_r46.py
import pathlib
from datetime import datetime, timedelta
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
check('BOT_VERSION เป็น r46', getattr(main, 'BOT_VERSION', None) == '2026-12-16-r46')

# ---------- 1: สรุปเช้าแสดงเปิดไฟ ไม่บอกไม่มีนัดหมาย ----------
now = TZ.localize(datetime(2026, 12, 16, 9, 30))


def ev(summary, hh, mm=0, desc=''):
    start = now.replace(hour=hh, minute=mm)
    return {'id': 'id-' + summary, 'summary': summary, 'description': desc,
            'start': {'dateTime': start.isoformat()},
            'end': {'dateTime': (start + timedelta(minutes=30)).isoformat()}}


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


# วันที่มีแค่เปิดไฟ (เคสจริง 16 ธ.ค.)
main.get_calendar_service = lambda: FakeService([ev('เปิดไฟหน้าบ้าน', 18, 30)])
lines, ids, ok = main._today_schedule_entries(now)
check('วันมีแค่เปิดไฟ สรุปเช้าโชว์บรรทัดเปิดไฟ 18:30',
      ok and any('18:30' in x and 'เปิดไฟหน้าบ้าน' in x for x in lines))
check('ID เปิดไฟไม่เข้า listed_ids (เตือนตรงหาอากงไม่ถูกข้าม)',
      'id-เปิดไฟหน้าบ้าน' not in ids)

main.fetch_city_weather = lambda *a: None
main.tomorrow_prep_entries = lambda n: ([], [])
g_lines, _ = main.compose_greeting_lines(now)
check('ทักทายเช้าไม่บอกไม่มีนัดหมายเมื่อมีเปิดไฟ',
      not any('ไม่มีนัดหมาย' in x for x in g_lines)
      and any('เปิดไฟหน้าบ้าน' in x for x in g_lines))

# วันมีนัดอื่น + เปิดไฟ: โชว์ทั้งคู่
main.get_calendar_service = lambda: FakeService(
    [ev('ประชุมครอบครัว', 10), ev('เปิดไฟหน้าบ้าน', 18, 30)])
lines, ids, ok = main._today_schedule_entries(now)
check('มีนัดอื่น+เปิดไฟ โชว์ครบทั้งสอง',
      any('ประชุมครอบครัว' in x for x in lines)
      and any('เปิดไฟหน้าบ้าน' in x for x in lines)
      and 'id-ประชุมครอบครัว' in ids and 'id-เปิดไฟหน้าบ้าน' not in ids)

# เปิดไฟจบไปแล้ว (ทักหลังเวลา) ไม่โชว์ซ้ำ
late = TZ.localize(datetime(2026, 12, 16, 19, 30))
lines, ids, ok = main._today_schedule_entries(late)
check('เปิดไฟจบแล้วไม่โชว์ในสรุป', not any('เปิดไฟ' in x for x in lines))

# ---------- 2: reply token หมดอายุ รอข้อความถัดไป ไม่ push ----------
main.FAMILY_GROUP_ID = 'G1'
main.MORNING_GREETED.update({'date': None, 'group': None})
main.GREETING_PENDING.update({'date': None, 'group': None})
main.read_persisted_greeting = lambda gid: (True, None)
main.write_persisted_greeting = lambda gid, d: True
main.write_greeting_listed = lambda gid, d, ids: True
main.compose_greeting_lines = lambda n: (['☀️ สวัสดีตอนเช้าครับทุกคน'], [])


class FakeDateTime(datetime):
    @classmethod
    def now(cls, tz=None):
        return TZ.localize(datetime(2026, 12, 16, 9, 30))


main.datetime = FakeDateTime

pushes, replies = [], []
main.line_bot_api.push_message = lambda *a, **k: pushes.append(a)


def bad_reply(*a, **k):
    raise Exception('Invalid reply token')


main.line_bot_api.reply_message = bad_reply
event = SimpleNamespace(source=SimpleNamespace(group_id='G1'), reply_token='tok1')
main.maybe_morning_greeting(event)
check('token หมดอายุ ตั้งธงรอข้อความถัดไป',
      main.GREETING_PENDING['date'] == '2026-12-16'
      and main.GREETING_PENDING['group'] == 'G1')
check('token หมดอายุ คืนสิทธิ์ทัก (ข้อความถัดไปทักได้)',
      main.MORNING_GREETED['date'] is None)
check('token หมดอายุ ไม่ push แทน', pushes == [])

# ตัวเตือนขอ push ทักทายในช่วงเช้า ต้องถูกเลื่อน
res = main.send_greeting_push(TZ.localize(datetime(2026, 12, 16, 9, 35)))
check('ก่อน 11:00 ตัวเตือน push ทักทายถูกเลื่อน รอ reply ฟรี',
      res is None and pushes == [])

# ข้อความถัดไปในกลุ่ม reply สำเร็จ ล้างธงรอ
main.line_bot_api.reply_message = lambda *a, **k: replies.append(a)
event2 = SimpleNamespace(source=SimpleNamespace(group_id='G1'), reply_token='tok2')
main.maybe_morning_greeting(event2)
check('ข้อความถัดไป reply ทักทายสำเร็จ', len(replies) == 1 and pushes == [])
check('ทักสำเร็จ ล้างธงรอ', main.GREETING_PENDING['date'] is None)

# เลยหน้าต่างเช้า 11:00 แล้วยังไม่มีใครทัก กลับไป push ตามกฎเดิม
main.GREETING_PENDING.update({'date': '2026-12-16', 'group': 'G1'})
main.claim_greeting_state = lambda gid, today, ids: True
res = main.send_greeting_push(TZ.localize(datetime(2026, 12, 16, 11, 30)))
check('เลย 11:00 push ทักทายตามกฎเดิม', res == [] and len(pushes) == 1)

print()
if failures:
    print('FAIL', len(failures), failures)
    raise SystemExit(1)
print('ALL PASS')
