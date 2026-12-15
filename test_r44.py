# เทสต์แพตช์รอบ 44 — รายการเตือนส่วนตัวไม่โผล่สรุปกลุ่ม + ตามเตือนเมื่อเครื่องตื่นช้า
# เคสต้นทางเช้า 15 ธ.ค. 2569: นายโพสต์แผนอาหนุ่ยแทน เลือกเตือนส่วนตัว
# เตือนตรงหานาย+อาหนุ่ยถูกแล้ว แต่สรุปเช้าในกลุ่มโชว์รายการส่วนตัวทั้งชุด
# และรายการ 07:00 พลาดเตือน 06:30 เพราะ Render หลับ ตื่น 07:11
# นายเคาะลองแบบนี้ วัดผลที่อาหนุ่ยใช้ต่อ
# รัน: python3 test_r44.py
import pathlib
from datetime import datetime, timedelta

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
check('BOT_VERSION เป็น r44', (getattr(main, 'BOT_VERSION', '') or '') >= '2026-12-15-r44')

personal = '[announce-personal:Uaaa,Ubbb] [remind:30]'
group = '[announce-personal:Uaaa,Ubbb] [announce-group] [remind:30]'
check('แท็กส่วนตัวล้วน = personal only', main.is_announce_personal_only(personal))
check('โหมดกลุ่มไม่ใช่ personal only', not main.is_announce_personal_only(group))
check('อีเวนต์ธรรมดาไม่ใช่ personal only', not main.is_announce_personal_only('[remind:30]'))
check('description ว่างไม่ใช่ personal only', not main.is_announce_personal_only(''))

# หน้าต่างตามเตือน: ส่วนตัว 30 นาทีขยายถึงเวลาเริ่ม ชนิดอื่นคงเดิม
check('ส่วนตัว 30 นาที หน้าต่าง 30', main.reminder_window_minutes(30, 5, personal) == 30)
check('ธรรมดา 30 นาที หน้าต่าง 15', main.reminder_window_minutes(30, 5, '') == 15)
check('เตือน 3 ชม. หน้าต่าง 60', main.reminder_window_minutes(180, 5, personal) == 60)
check('เตือน 1 วัน หน้าต่าง 12 ชม.', main.reminder_window_minutes(1440, 5, personal) == 720)
fire = TZ.localize(datetime(2026, 12, 15, 6, 30))
wake = TZ.localize(datetime(2026, 12, 15, 6, 52))  # ตื่นช้า 22 นาที รายการ 07:00 ยังไม่เริ่ม
check('ตื่นช้า 22 นาทียังตามเตือนส่วนตัวทัน',
      main.reminder_due(fire, wake, main.reminder_window_minutes(30, 5, personal)))
check('ตื่นช้าแบบเดิมหลุดหน้าต่าง 15 นาที',
      not main.reminder_due(fire, wake, main.reminder_window_minutes(30, 5, '')))

# สรุปเช้ากลุ่มตัดรายการส่วนตัว แต่เก็บรายการกลุ่ม/ธรรมดาไว้
now = TZ.localize(datetime(2026, 12, 15, 8, 13))


def ev(summary, hh, desc=''):
    start = now.replace(hour=hh, minute=0)
    return {'id': summary, 'summary': summary, 'description': desc,
            'start': {'dateTime': start.isoformat()},
            'end': {'dateTime': (start + timedelta(hours=1)).isoformat()}}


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


today_items = [ev('สอนวิชาแรก', 9, personal),
               ev('พาอานุกไปตรวจ MRI', 13),
               ev('ประชุมกลุ่ม', 15, group)]
main.get_calendar_service = lambda: FakeService(today_items)
lines, ids, ok = main._today_schedule_entries(now)
check('สรุปวันนี้ตัดรายการส่วนตัว', ok and 'สอนวิชาแรก' not in ' '.join(lines))
check('สรุปวันนี้เก็บรายการธรรมดา', any('MRI' in x for x in lines))
check('สรุปวันนี้เก็บรายการโหมดกลุ่ม', any('ประชุมกลุ่ม' in x for x in lines))

tomorrow_items = [ev('สอนวิชาแรก', 9, personal), ev('นัดครอบครัว', 10)]
main.get_calendar_service = lambda: FakeService(tomorrow_items)
lines, ids = main.tomorrow_prep_entries(now)
check('พรุ่งนี้ต้องเตรียมตัดรายการส่วนตัว', 'สอนวิชาแรก' not in ' '.join(lines))
check('พรุ่งนี้ต้องเตรียมเก็บรายการธรรมดา', any('นัดครอบครัว' in x for x in lines))

# สรุปนัดรายคน: ปฏิทินส่วนตัวจับคู่เฉพาะหัวข้อ
base = TZ.localize(datetime(2026, 12, 16, 14, 0))
fake_events = [
    {'summary': 'IMC Webinar', 'description': 'หมายเหตุเรื่องอานุก',
     'start': base, 'source': 'personal'},
    {'summary': 'พาอานุกไปตรวจ', 'description': '', 'start': base, 'source': 'personal'},
    {'summary': 'นัดหมอ', 'description': 'ของธงไท', 'start': base, 'source': 'family'},
]
main.fetch_upcoming_events = lambda **kw: fake_events
ans = main.answer_person_summary('อานุก', include_personal=True)
check('IMC จากปฏิทินส่วนตัวไม่หลุดเข้ารายการอานุก', 'IMC' not in ans)
check('หัวข้อมีชื่ออานุกในปฏิทินส่วนตัวยังเข้า', 'พาอานุกไปตรวจ' in ans)
check('ปฏิทินครอบครัวค้น description ตามเดิม', 'นัดหมอ' in ans)

print()
if failures:
    print('FAIL', len(failures), failures)
    raise SystemExit(1)
print('ALL PASS')
