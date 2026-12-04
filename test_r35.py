# เทสต์แพตช์รอบ 35 — ถาม-ตอบตารางนัดแบบ AI: กรองรายคนด้วยโค้ดก่อน + ล็อกตัวตน
# เคสต้นทาง: 4 ธ.ค. 2569 09:54 นายถามในกลุ่ม "มีนัดอากงวันไหนบ้าง" บอทตอบ
# "นัดของอากง (นายธงไท)" และยกนัด รพ. ของอานุกมาตอบเป็นของอากง
# รัน: python3 test_r35.py
# ใช้ชุด stub โมดูลภายนอกชุดเดียวกับ test_r29.py แบบเดียวกับ test_r30–r34
# ส่วนที่ผูก API จริง (ดึงปฏิทิน/Gemini) จำลองด้วย monkeypatch เฉพาะจุด:
# gemini_client=None → เช็กเส้นทางสำรอง deterministic (listing จากโค้ด)
# gemini_client=ตัวจำลอง → จับ prompt ที่ส่งให้ AI ตรวจว่าเห็นเฉพาะนัดของคนที่ถาม
import pathlib
from datetime import timedelta

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

failures = []

def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)

TZ = pytz.timezone('Asia/Bangkok')
_now = datetime.now(TZ)

def _ev(summary, desc, days, hh=9, mm=0):
    st = (_now + timedelta(days=days)).replace(hour=hh, minute=mm, second=0, microsecond=0)
    return {'summary': summary, 'description': desc, 'start': st}

# ปฏิทินจำลอง: นัดอากง 2 (ชื่อจริง เทียนชัย ไม่โผล่ในหัวข้อเลยสักนัด — จับด้วย "(อากง)"/"อากง")
# นัดอานุก 3 (ชื่อจริง ธงไท อยู่ใน description ตามใบนัดจริง) + อีเวนต์บ้านไม่มีชื่อคน 1
_fake_events = [
    _ev('พบหมอทางเดินปัสสาวะ (อากง)', 'ห้องตรวจ OPD พิเศษ ศัลยกรรม 2', 2, 9, 0),
    _ev('พาอากงไปกินติ่มซำ', '', 3, 11, 0),
    _ev('คลินิกโรคระบบประสาท', 'ผู้ป่วย: ธงไท ตั้งทอง', 4, 10, 30),
    _ev('คลินิกมะเร็งทั่วไป รับยาเคมีบำบัด', 'ผู้ป่วย ธงไท ตั้งทอง', 5, 8, 0),
    _ev('MRI Brain', 'ผู้ป่วย ธงไท ตั้งทอง', 11, 13, 0),
    _ev('เปิดไฟหน้าบ้าน', '', 2, 18, 30),
]

# ---------- 1: detect_person_in_schedule_question ----------
check('1.1 "มีนัดอากงวันไหนบ้าง" (เคสจริง 4 ธ.ค.) → อากง',
      main.detect_person_in_schedule_question('มีนัดอากงวันไหนบ้าง') == 'อากง')
check('1.2 "อานุกมีนัดวันไหนบ้าง" → อานุก',
      main.detect_person_in_schedule_question('อานุกมีนัดวันไหนบ้าง') == 'อานุก')
check('1.3 "นัดของธงไทช่วงนี้มีอะไรบ้าง" (ถามด้วยชื่อจริง) → อานุก',
      main.detect_person_in_schedule_question('นัดของธงไทช่วงนี้มีอะไรบ้าง') == 'อานุก')
check('1.4 "เทียนชัยมีนัดวันไหน" (ถามด้วยชื่อจริง) → อากง',
      main.detect_person_in_schedule_question('เทียนชัยมีนัดวันไหน') == 'อากง')
check('1.5 "ชัยพรมีนัดไหม" → อาหนุ่ย',
      main.detect_person_in_schedule_question('ชัยพรมีนัดไหม') == 'อาหนุ่ย')
check('1.6 "พ่อมีนัดวันไหนบ้าง" → อากง',
      main.detect_person_in_schedule_question('พ่อมีนัดวันไหนบ้าง') == 'อากง')
check('1.7 "วันพ่อมีนัดอะไรบ้าง" → None (วันพ่อแห่งชาติ ห้ามนับ "พ่อ" เป็นอากง)',
      main.detect_person_in_schedule_question('วันพ่อมีนัดอะไรบ้าง') is None)
check('1.8 "พรุ่งนี้มีนัดอะไรบ้าง" (ไม่ระบุคน) → None',
      main.detect_person_in_schedule_question('พรุ่งนี้มีนัดอะไรบ้าง') is None)
check('1.9 "อากงกับอานุกมีนัดวันไหนบ้าง" (2 คน) → None ไม่กรอง ตอบรวมเหมือนเดิม',
      main.detect_person_in_schedule_question('อากงกับอานุกมีนัดวันไหนบ้าง') is None)
check('1.10 "ลงนัดให้อากง พรุ่งนี้ 9 โมง" (คำสั่งสร้างนัด) → None',
      main.detect_person_in_schedule_question('ลงนัดให้อากง พรุ่งนี้ 9 โมง') is None)

# ---------- 2: filter_events_for_person ----------
_g = main.filter_events_for_person(_fake_events, 'อากง')
check('2.1 กรองอากง: ได้ 2 นัด ไม่มีนัดอานุก/อีเวนต์บ้านปน',
      len(_g) == 2 and all('ธงไท' not in f"{e['summary']} {e['description']}" for e in _g)
      and all(e['summary'] != 'เปิดไฟหน้าบ้าน' for e in _g))
_n = main.filter_events_for_person(_fake_events, 'อานุก')
check('2.2 กรองอานุก: ได้ 3 นัด (จับจากชื่อจริง ธงไท ใน description) ไม่มีนัดอากงปน',
      len(_n) == 3 and all('อากง' not in f"{e['summary']} {e['description']}" for e in _n))
check('2.3 กรองอาหนุ่ย: ได้ 0 นัด',
      main.filter_events_for_person(_fake_events, 'อาหนุ่ย') == [])

# ---------- เตรียม monkeypatch ปฏิทินจำลอง ----------
_orig_fetch = main.fetch_upcoming_events
_orig_gemini = main.gemini_client
main.fetch_upcoming_events = lambda *a, **kw: list(_fake_events)
try:
    # ---------- 3: answer_schedule_question แบบไม่มี AI (เส้นทางสำรอง deterministic) ----------
    main.gemini_client = None
    _a = main.answer_schedule_question('มีนัดอากงวันไหนบ้าง')
    check('3.1 ถามอากง: มีนัดอากงครบ 2 และไม่มีนัดอานุก/ชื่อธงไท/อีเวนต์บ้านปน',
          'ปัสสาวะ' in _a and 'ติ่มซำ' in _a and 'MRI' not in _a
          and 'เคมีบำบัด' not in _a and 'ระบบประสาท' not in _a
          and 'ธงไท' not in _a and 'เปิดไฟหน้าบ้าน' not in _a)
    _b = main.answer_schedule_question('อานุกมีนัดวันไหนบ้าง')
    check('3.2 ถามอานุก: มีนัดอานุกครบ 3 และไม่มีนัดอากงปน',
          'MRI Brain' in _b and 'เคมีบำบัด' in _b and 'ระบบประสาท' in _b
          and 'ปัสสาวะ' not in _b and 'ติ่มซำ' not in _b)
    _c = main.answer_schedule_question('อาหนุ่ยมีนัดวันไหนบ้าง')
    check('3.3 ถามอาหนุ่ย (ไม่มีนัดเลย): ตอบไม่พบจากโค้ด ไม่หยิบของคนอื่นมาแทน',
          'ยังไม่มีนัดของอาหนุ่ย' in _c and 'ปัสสาวะ' not in _c and 'MRI' not in _c)
    _d = main.answer_schedule_question('ช่วงนี้มีนัดอะไรบ้าง')
    check('3.4 ไม่ระบุคน: ตอบรวมเหมือนเดิม (มีทั้งนัดอากง อานุก และอีเวนต์บ้าน)',
          'ปัสสาวะ' in _d and 'MRI Brain' in _d and 'เปิดไฟหน้าบ้าน' in _d)

    # ---------- 4: prompt ที่ส่งให้ AI (gemini จำลองจับ prompt) ----------
    class _FakeResp:
        def __init__(self, text):
            self.text = text

    class _FakeModels:
        def __init__(self):
            self.prompts = []

        def generate_content(self, model=None, config=None, contents=None):
            self.prompts.append(contents)
            return _FakeResp('📅 ตอบจากรายการที่ให้มาครับ')

    class _FakeGemini:
        def __init__(self):
            self.models = _FakeModels()

    class _FakeTypes:
        # stub ของ test_r29 ไม่มี GenerateContentConfig — main สร้าง config ก่อน
        # เรียก generate_content ถ้าไม่แทนตัวนี้ prompt จะไม่ถูกส่งถึงตัวจำลองเลย
        @staticmethod
        def GenerateContentConfig(**kw):
            return kw

    _fake = _FakeGemini()
    _orig_types = main.types
    main.types = _FakeTypes
    main.gemini_client = _fake
    _ans = main.answer_schedule_question('มีนัดอากงวันไหนบ้าง')
    _p = _fake.models.prompts[-1]
    check('4.1 ถามอากง: prompt มีเฉพาะนัดอากง — นัดอานุก (MRI/เคมีบำบัด) ไม่ถูกส่งให้ AI เลย',
          'ปัสสาวะ' in _p and 'MRI Brain' not in _p and 'เคมีบำบัด' not in _p
          and 'ระบบประสาท' not in _p)
    check('4.2 ถามอากง: prompt มีโน้ตบอกว่าโค้ดกรองให้แล้ว + โน้ตตัวตนถูกคน',
          'โค้ดกรองรายการข้างบนให้เหลือเฉพาะนัดของอากงแล้ว' in _p
          and 'อากง คือ เทียนชัย ตั้งทอง' in _p and 'อานุก คือ ธงไท ตั้งทอง' in _p)
    check('4.3 คำตอบ AI ผ่านตัวตรวจทานกลับมาตรง ๆ',
          _ans == '📅 ตอบจากรายการที่ให้มาครับ')
    main.answer_schedule_question('อานุกมีนัดวันไหนบ้าง')
    _p2 = _fake.models.prompts[-1]
    check('4.4 ถามอานุก: prompt มีเฉพาะนัดอานุก — นัดอากง (ปัสสาวะ/ติ่มซำ) ไม่ถูกส่งให้ AI',
          'MRI Brain' in _p2 and 'ปัสสาวะ' not in _p2 and 'ติ่มซำ' not in _p2
          and 'เฉพาะนัดของอานุกแล้ว' in _p2)
    main.answer_schedule_question('ช่วงนี้มีนัดอะไรบ้าง')
    _p3 = _fake.models.prompts[-1]
    check('4.5 ไม่ระบุคน: prompt ยังรวมทุกนัดเหมือนเดิม + มีโน้ตตัวตนล็อกชื่ออยู่ด้วย',
          'ปัสสาวะ' in _p3 and 'MRI Brain' in _p3
          and 'ห้ามย้ายรายการนัดข้ามคนเด็ดขาด' in _p3)
finally:
    main.fetch_upcoming_events = _orig_fetch
    main.gemini_client = _orig_gemini
    if '_orig_types' in dir():
        main.types = _orig_types

# ---------- 5: ตารางตัวตนต้องถูกคน (ต้นเหตุเคสจริงคือป้ายวงเล็บสลับคน) ----------
check('5.1 PERSON_REAL_NAMES: อากง=เทียนชัย ตั้งทอง, อานุก=ธงไท ตั้งทอง, อาหนุ่ย=ชัยพร ตั้งทอง',
      main.PERSON_REAL_NAMES.get('อากง') == 'เทียนชัย ตั้งทอง'
      and main.PERSON_REAL_NAMES.get('อานุก') == 'ธงไท ตั้งทอง'
      and main.PERSON_REAL_NAMES.get('อาหนุ่ย') == 'ชัยพร ตั้งทอง')
check('5.2 โน้ตตัวตนใน prompt จับคู่ถูกคนทุกคู่ และไม่มีคู่สลับ (อากง คือ ธงไท)',
      'อากง คือ เทียนชัย ตั้งทอง' in main.PERSON_IDENTITY_NOTE_FOR_AI
      and 'อานุก คือ ธงไท ตั้งทอง' in main.PERSON_IDENTITY_NOTE_FOR_AI
      and 'อาหนุ่ย คือ ชัยพร ตั้งทอง' in main.PERSON_IDENTITY_NOTE_FOR_AI
      and 'อากง คือ ธงไท' not in main.PERSON_IDENTITY_NOTE_FOR_AI
      and 'ห้ามเติมชื่อจริงในวงเล็บ' in main.PERSON_IDENTITY_NOTE_FOR_AI)

print()
if failures:
    print(f'FAILED: {len(failures)} — {failures}')
    raise SystemExit(1)
print('ALL PASS (r35)')
