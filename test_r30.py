# เทสต์แพตช์รอบ 30 (ข้อ 1–3) — รัน: python3 test_r30.py
# ใช้ชุด stub โมดูลภายนอกชุดเดียวกับ test_r29.py (exec ส่วนนำของไฟล์นั้นจนถึง
# import main) เพื่อให้ stub เป็นแหล่งเดียว — ถ้า stub เปลี่ยน ทั้งสองชุดตามทันที
# ส่วนที่ผูก API จริง (ดึงปฏิทิน/เขียน bot_state) จำลองด้วย monkeypatch เฉพาะจุด
import pathlib
from datetime import datetime, date

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

import json as _json  # noqa: E402

TZ = pytz.timezone('Asia/Bangkok')
failures = []

def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)

# ---------- ข้อ 1: detect_person_summary_request ----------
check('1.1 "สรุปนัดอากง" (เคสจริง 1 ธ.ค.) → อากง',
      main.detect_person_summary_request('สรุปนัดอากง') == 'อากง')
check('1.2 "นัดของอากง" (เคสจริง 1 ธ.ค.) → อากง',
      main.detect_person_summary_request('นัดของอากง') == 'อากง')
check('1.3 "อานุกเหลือนัดอะไรบ้าง" → อานุก',
      main.detect_person_summary_request('อานุกเหลือนัดอะไรบ้าง') == 'อานุก')
check('1.4 "สรุปนัดหาหมอของอานุก" → อานุก (มีเรื่องหมอด้วย ยังจับรายคนก่อน)',
      main.detect_person_summary_request('สรุปนัดหาหมอของอานุก') == 'อานุก')
check('1.5 "พ่อมีนัดอะไรบ้าง" → อากง',
      main.detect_person_summary_request('พ่อมีนัดอะไรบ้าง') == 'อากง')
check('1.6 "สรุปนัดหาหมอทั้งหมด" → None (สรุปนัดหมอรวมรอบ 26 ไม่ถูกแย่ง)',
      main.detect_person_summary_request('สรุปนัดหาหมอทั้งหมด') is None)
check('1.7 "สรุปนัด" เฉย ๆ → None (โหมดสรุปนัดบทสนทนาไม่ถูกแย่ง)',
      main.detect_person_summary_request('สรุปนัด') is None)
check('1.8 "ลงนัดให้อากง พรุ่งนี้ 9 โมง" → None (คำสั่งสร้างนัดไม่ถูกแย่ง)',
      main.detect_person_summary_request('ลงนัดให้อากง พรุ่งนี้ 9 โมง') is None)
check('1.9 "อากงไปหาหมอพรุ่งนี้ไหม" → None (ไม่มีสัญญาณขอรายการ)',
      main.detect_person_summary_request('อากงไปหาหมอพรุ่งนี้ไหม') is None)
check('1.10 "สรุปใบนัดของอากง" → None (งานรูปมีโฟลว์ของมัน)',
      main.detect_person_summary_request('สรุปใบนัดของอากง') is None)
check('1.11 is_medical_summary_request("สรุปนัดหาหมอทั้งหมด") ยัง True',
      main.is_medical_summary_request('สรุปนัดหาหมอทั้งหมด') is True)

# ---------- ข้อ 1: answer_person_summary (ปฏิทินจำลอง) ----------
def _ev(summary, desc, day, hh=9, mm=0):
    return {'summary': summary, 'description': desc,
            'start': TZ.localize(datetime(2026, 12, day, hh, mm))}

_fake_events = [
    _ev('พบหมอทางเดินปัสสาวะ (อากง)', 'ห้องตรวจ OPD พิเศษ ศัลยกรรม 2', 7),
    _ev('พานาย ธงไท ตั้งทองไปคลินิกมะเร็งทั่วไป', 'ผู้ป่วย: ธงไท ตั้งทอง', 9),
    _ev('พาอากงไปกินติ่มซำ', '', 12),
    _ev('วันพระ', '', 20),
]
_orig_fetch = main.fetch_upcoming_events
main.fetch_upcoming_events = lambda days=180, max_results=250, **kw: list(_fake_events)
try:
    _a = main.answer_person_summary('อานุก')
    check('1.12 สรุปอานุก: เห็นนัดชื่อ "ธงไท" และไม่ปนนัดอากง/วันพระ',
          'ธงไท' in _a and 'ปัสสาวะ' not in _a and 'วันพระ' not in _a
          and '(1 นัด)' in _a)
    _g_all = main.answer_person_summary('อากง')
    check('1.13 สรุปอากง (ทุกนัด): 2 นัด รวมติ่มซำ',
          '(2 นัด)' in _g_all and 'ติ่มซำ' in _g_all)
    _g_med = main.answer_person_summary('อากง', hospital_only=True)
    check('1.14 สรุปอากง (เฉพาะหมอ): เหลือ 1 นัด ไม่มีติ่มซำ',
          '(1 นัด)' in _g_med and 'ติ่มซำ' not in _g_med and 'ปัสสาวะ' in _g_med)
    _n = main.answer_person_summary('อาหนุ่ย')
    check('1.15 อาหนุ่ยไม่มีนัด → บอกชัดว่าไม่มี',
          'ยังไม่มีนัดของอาหนุ่ย' in _n)
finally:
    main.fetch_upcoming_events = _orig_fetch

# ---------- ข้อ 2: load_family_rules — migration ถอดกฎใบส่งตัว ----------
_legacy = {'type': 'advance_errand', 'patient_kw': 'ธงไท', 'place_kw': 'มหาราช',
           'errand_title': 'ขอใบส่งตัว', 'days_before': 7, 'group_adjacent_days': 1,
           'note': 'กฎเดิมรอบ 29'}
_other = {'type': 'advance_errand', 'patient_kw': 'อากง', 'place_kw': 'มหาราช',
          'errand_title': 'เตรียมเอกสาร', 'days_before': 3}
_written = {}
_orig_read, _orig_write = main.read_state_value, main.write_state_value
main.write_state_value = lambda k, v: _written.update({k: v}) or True
try:
    main.read_state_value = lambda k: (True, _json.dumps([_legacy, _other], ensure_ascii=False))
    _rules = main.load_family_rules()
    check('2.1 กฎใบส่งตัวเดิมถูกถอด เหลือกฎอื่นที่บ้านตั้งเอง',
          _rules == [_other])
    check('2.2 มีการเขียนค่ากลับเข้า state หลังถอด',
          _json.loads(_written.get(main.FAMILY_RULES_KEY, '[]')) == [_other])
    _written.clear()
    main.read_state_value = lambda k: (True, '[]')
    check('2.3 state เป็น [] → คืน [] และไม่เขียนซ้ำ (ไม่มีอะไรให้ถอด)',
          main.load_family_rules() == [] and not _written)
    main.read_state_value = lambda k: (False, '')
    check('2.4 ไม่มี key เลย → เริ่มจาก [] (ไม่ seed กฎใบส่งตัวอีก) และจด [] ไว้',
          main.load_family_rules() == []
          and _written.get(main.FAMILY_RULES_KEY) == '[]')
finally:
    main.read_state_value, main.write_state_value = _orig_read, _orig_write

# ---------- ข้อ 3: ด่านกันซ้ำเห็นอีเวนต์ทั้งวัน ----------
_allday = [{'id': 'E-BONE', 'summary': 'นัด nuclear (อากง)',
            'date': date(2026, 12, 1), 'description': ''}]
_orig_fod, _orig_fad = main.fetch_events_on_day, main.fetch_allday_events_on_day
main.fetch_allday_events_on_day = lambda d: list(_allday) if d == date(2026, 12, 1) else []
try:
    main.fetch_events_on_day = lambda d: []
    _m = main.find_suspected_duplicate(
        'พาเทียนชัย ตั้งทองไปตรวจเวชศาสตร์นิวเคลียร์', '2026-12-01T08:00:00', None)
    check('3.1 เคส Bone Scan: นัดใหม่ชนอีเวนต์ทั้งวัน (นัด รพ. ทั้งคู่) → match แบบ allday',
          bool(_m) and _m.get('reason') == 'allday' and _m.get('all_day') is True
          and _m.get('id') == 'E-BONE')
    _m2 = main.find_suspected_duplicate('ไปซื้อของที่ตลาด', '2026-12-01T10:00:00', None)
    check('3.2 นัดทั่วไปวันเดียวกันแต่คนละเรื่อง → ไม่ match',
          _m2 is None)
    _timed = [{'id': 'E-T1', 'summary': 'พาอากงไปเจาะเลือด',
               'start_dt': TZ.localize(datetime(2026, 12, 1, 9, 0)),
               'end_dt': TZ.localize(datetime(2026, 12, 1, 10, 0)),
               'description': ''}]
    main.fetch_events_on_day = lambda d: list(_timed)
    _m3 = main.find_suspected_duplicate('พาอากงไปเจาะเลือด', '2026-12-01T09:30:00', None)
    check('3.3 regression: ด่านแบบมีเวลาเดิมยังจับ overlap ได้',
          bool(_m3) and _m3.get('reason') == 'overlap')
finally:
    main.fetch_events_on_day, main.fetch_allday_events_on_day = _orig_fod, _orig_fad

# ---------- ข้อ 3: บรรทัดเตือนในร่างใบนัด ----------
main.fetch_allday_events_on_day = lambda d: list(_allday) if d == date(2026, 12, 1) else []
main.fetch_events_on_day = lambda d: []
try:
    _appt = {'title': 'พาเทียนชัย ตั้งทองไปตรวจเวชศาสตร์นิวเคลียร์',
             'patient_name': 'เทียนชัย ตั้งทอง', 'department': 'เวชศาสตร์นิวเคลียร์',
             'hospital': 'รพ.มหาราชนครเชียงใหม่', 'date': '2026-12-01',
             'time': '08:00', 'time_is_default': True, 'note': None,
             'steps': [], 'steps_title': None}
    _warn = main.appt_same_day_warning(_appt)
    check('3.4 ร่างใบนัด Bone Scan มีบรรทัดเตือนนัดทั้งวันเดิม',
          bool(_warn) and 'นัด nuclear (อากง)' in _warn)
    _draft = main.format_appt_draft(_appt)
    check('3.5 format_appt_draft แนบคำเตือนก่อนบรรทัด "ตกลง"',
          'นัด nuclear (อากง)' in _draft
          and _draft.index('นัด nuclear (อากง)') < _draft.index('ตกลง'))
    _appt2 = dict(_appt, date='2026-12-02')
    check('3.6 คนละวัน → ไม่มีบรรทัดเตือน',
          main.appt_same_day_warning(_appt2) is None)
finally:
    main.fetch_events_on_day, main.fetch_allday_events_on_day = _orig_fod, _orig_fad

# ---------- ข้อ G (ตามสกิล handler_wiring_check): decorator ผูก handler ถูกฟังก์ชัน ----------
_reg = {}
for _a, _k, _fn in main.handler.registered:
    _reg[(_a, tuple(sorted(_k.items())))] = _fn
check('G1 ImageMessage → handle_image_message',
      _reg.get(((main.MessageEvent,), (('message', main.ImageMessage),))) is main.handle_image_message)
check('G2 TextMessage → handle_text_message',
      _reg.get(((main.MessageEvent,), (('message', main.TextMessage),))) is main.handle_text_message)
check('G3 StickerMessage → handle_sticker_message',
      _reg.get(((main.MessageEvent,), (('message', main.StickerMessage),))) is main.handle_sticker_message)
check('G4 PostbackEvent → handle_postback',
      _reg.get(((main.PostbackEvent,), ())) is main.handle_postback)

print()
if failures:
    print(f'FAILED {len(failures)} เคส:', failures)
    raise SystemExit(1)
print('ALL TESTS PASSED')
