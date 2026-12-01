# เทสต์แพตช์รอบ 31 — ถาม-ตอบตารางนัดในแชต 1:1 ของนาย ค้นปฏิทินส่วนตัวรวมด้วย
# รัน: python3 test_r31.py
# ใช้ชุด stub โมดูลภายนอกชุดเดียวกับ test_r29.py แบบเดียวกับ test_r30.py
# ส่วนที่ผูก API จริง (ดึงปฏิทิน) จำลองด้วย fake service เฉพาะจุด
import pathlib
from datetime import datetime, timedelta
from types import SimpleNamespace

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

TZ = pytz.timezone('Asia/Bangkok')
failures = []

def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)

# ---------- ประตู qa_include_personal ----------
def _evt(uid=None, gid=None, rid=None):
    return SimpleNamespace(source=SimpleNamespace(user_id=uid, group_id=gid, room_id=rid))

check('1.1 แชต 1:1 + นาย (ADMIN) → True',
      main.qa_include_personal(_evt(uid=main.ADMIN_USER_ID)) is True)
check('1.2 แชต 1:1 + สมาชิกคนอื่น → False',
      main.qa_include_personal(_evt(uid='U0000000000000000000000000000aaaa')) is False)
check('1.3 ในกลุ่ม + นาย → False (กลุ่มตอบเฉพาะปฏิทินครอบครัว)',
      main.qa_include_personal(_evt(uid=main.ADMIN_USER_ID, gid='C123456')) is False)
check('1.4 ในห้อง (room) + นาย → False',
      main.qa_include_personal(_evt(uid=main.ADMIN_USER_ID, rid='R123456')) is False)
check('1.5 ไม่มี source → False',
      main.qa_include_personal(SimpleNamespace(source=None)) is False)

# ---------- fetch_upcoming_events กับ fake calendar service ----------
def _item(summary, dt, desc=''):
    return {'summary': summary, 'description': desc,
            'start': {'dateTime': dt.isoformat()}}

class _Req:
    def __init__(self, items):
        self._items = items
    def execute(self):
        return {'items': self._items}

class _Events:
    def __init__(self, svc):
        self._svc = svc
    def list(self, calendarId=None, **kw):
        self._svc.calls.append(calendarId)
        if calendarId in self._svc.fail:
            raise RuntimeError('จำลอง: ดึงปฏิทินส่วนตัวพลาด')
        return _Req(self._svc.data.get(calendarId, []))

class _Svc:
    def __init__(self, data, fail=()):
        self.data = data
        self.fail = set(fail)
        self.calls = []
    def events(self):
        return _Events(self)

_now = datetime.now(TZ)
_fam = main.FAMILY_CALENDAR_ID
_per = main.PERSONAL_CALENDAR_ID
_data = {
    _fam: [_item('นัดครอบครัว B', _now + timedelta(days=5)),
           _item('นัดครอบครัว A', _now + timedelta(days=2)),
           {'summary': 'อีเวนต์ทั้งวัน', 'description': '',
            'start': {'date': '2026-12-25'}}],
    _per: [_item('นัดส่วนตัวของนาย', _now + timedelta(days=3))],
}
_orig_svc = main.get_calendar_service
try:
    svc = _Svc(_data)
    main.get_calendar_service = lambda: svc
    evs = main.fetch_upcoming_events(days=30)
    check('2.1 ค่าเริ่มต้น: เรียกเฉพาะปฏิทินครอบครัว',
          svc.calls == [_fam])
    check('2.2 ค่าเริ่มต้น: ได้ 2 รายการ (ข้ามอีเวนต์ทั้งวัน) เรียงเวลา A ก่อน B, ป้าย family',
          [e['summary'] for e in evs] == ['นัดครอบครัว A', 'นัดครอบครัว B']
          and all(e['source'] == 'family' for e in evs))

    svc = _Svc(_data)
    main.get_calendar_service = lambda: svc
    evs = main.fetch_upcoming_events(days=30, include_personal=True)
    check('2.3 include_personal: เรียกทั้งสองปฏิทิน',
          svc.calls == [_fam, _per])
    check('2.4 include_personal: รวม 3 รายการเรียงเวลาข้ามปฏิทิน + ป้าย personal ถูกตัว',
          [e['summary'] for e in evs] == ['นัดครอบครัว A', 'นัดส่วนตัวของนาย', 'นัดครอบครัว B']
          and evs[1]['source'] == 'personal'
          and evs[0]['source'] == 'family' and evs[2]['source'] == 'family')

    svc = _Svc(_data, fail={_per})
    main.get_calendar_service = lambda: svc
    evs = main.fetch_upcoming_events(days=30, include_personal=True)
    check('2.5 ปฏิทินส่วนตัวพลาด → ถอยไปครอบครัวอย่างเดียว ไม่โยน error',
          [e['summary'] for e in evs] == ['นัดครอบครัว A', 'นัดครอบครัว B'])
finally:
    main.get_calendar_service = _orig_svc

# ---------- ชั้นคำตอบ: ธงถูกส่งต่อ + ป้าย [ปฏิทินส่วนตัว] + ป้ายขอบเขต ----------
_captured = {}
def _fake_fetch(days=180, max_results=250, include_personal=False):
    _captured['flag'] = include_personal
    base = datetime.now(TZ)
    return [
        {'summary': 'พาธงไทไปพบหมอ (ครอบครัว)', 'description': '',
         'start': base + timedelta(days=1), 'source': 'family'},
        {'summary': 'พาธงไทไปหาหมอฟัน (ส่วนตัว)', 'description': '',
         'start': base + timedelta(days=2), 'source': 'personal'},
    ]

_orig_fetch = main.fetch_upcoming_events
main.fetch_upcoming_events = _fake_fetch
try:
    a = main.answer_person_summary('อานุก', include_personal=True)
    check('3.1 สรุปนัดรายคน: ธง include_personal ถูกส่งเข้า fetch',
          _captured.get('flag') is True)
    check('3.2 สรุปนัดรายคน: เห็นนัดทั้งสองปฏิทิน, บรรทัดส่วนตัวมีป้าย [ปฏิทินส่วนตัว]',
          '(2 นัด)' in a and '[ปฏิทินส่วนตัว]' in a
          and a.count('[ปฏิทินส่วนตัว]') == 1)
    a2 = main.answer_person_summary('อานุก')
    check('3.3 สรุปนัดรายคน (ไม่ส่งธง): ธงเป็น False',
          _captured.get('flag') is False)

    m = main.answer_medical_summary(include_personal=True)
    check('3.4 สรุปนัดหมอรวม: รวมปฏิทินส่วนตัว + ป้ายครบ',
          '(2 นัด)' in m and m.count('[ปฏิทินส่วนตัว]') == 1)

    main.fetch_upcoming_events = lambda days=180, max_results=250, include_personal=False: []
    e1 = main.answer_medical_summary(include_personal=True)
    check('3.5 ไม่มีนัด + โหมดรวม: ข้อความบอกขอบเขตสองปฏิทิน',
          'ปฏิทินครอบครัวและปฏิทินส่วนตัว' in e1)
    e2 = main.answer_medical_summary()
    check('3.6 ไม่มีนัด + โหมดปกติ: ข้อความบอกเฉพาะปฏิทินครอบครัว',
          'ในปฏิทินครอบครัวครับ' in e2 and 'และปฏิทินส่วนตัว' not in e2)
finally:
    main.fetch_upcoming_events = _orig_fetch

# ---------- answer_schedule_question: ป้ายในรายการ (ปิด Gemini ใช้คำตอบสำรอง) ----------
_now2 = datetime.now(TZ)
if _now2.hour == 23 and _now2.minute > 15:
    _day, _q = _now2 + timedelta(days=1), 'พรุ่งนี้มีนัดอะไรไหม'
else:
    _day, _q = _now2, 'วันนี้มีนัดอะไรไหม'
def _at(day, hh, mm=0):
    return day.replace(hour=hh, minute=mm, second=0, microsecond=0)

def _fake_fetch_q(days=30, max_results=250, include_personal=False):
    return [
        {'summary': 'นัดครอบครัววันนี้', 'description': '',
         'start': _at(_day, 9), 'source': 'family'},
        {'summary': 'นัดส่วนตัววันนี้', 'description': '',
         'start': _at(_day, 10), 'source': 'personal'},
    ]

_orig_gemini = getattr(main, 'gemini_client', None)
main.gemini_client = None
main.fetch_upcoming_events = _fake_fetch_q
try:
    ans = main.answer_schedule_question(_q, include_personal=True)
    check('4.1 QA ตาราง: รายการส่วนตัวมีป้าย [ปฏิทินส่วนตัว], ครอบครัวไม่มีป้าย',
          'นัดส่วนตัววันนี้ [ปฏิทินส่วนตัว]' in ans
          and 'นัดครอบครัววันนี้ [ปฏิทินส่วนตัว]' not in ans)
finally:
    main.fetch_upcoming_events = _orig_fetch
    main.gemini_client = _orig_gemini

print()
if failures:
    print(f'FAILURES: {len(failures)}')
    for f in failures:
        print(' -', f)
    raise SystemExit(1)
print('ALL PASS')
