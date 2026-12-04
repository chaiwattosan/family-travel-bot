# เทสต์แพตช์รอบ 38 — จับคู่ชื่อคนแบบบีบสองฝั่ง + ล้าง Cf ทุกตัว + log odd=
# เคสต้นทาง: 4 ธ.ค. 2569 11:37 น. build r37 (ล้าง U+200B ชุดเดิมแล้ว) คำถาม
# ในกลุ่มยังจับชื่ออานุกไม่ได้ (log: summary_person=None, person=None) ทั้งที่
# ข้อความหน้าตาปกติ -> อักขระแทรกจริงไม่ใช่ตัวในรายการรอบ 37 รอบนี้จึงเลิกเดา
# รายตัว: (1) ล้างอักขระหมวด Cf ทั้งหมดตาม Unicode category (2) ตัวตรวจชื่อ
# จับคู่บนข้อความ "บีบ" (ตัด Cf + Mn/Me ออกจากทั้งข้อความและคำค้น) (3) log
# พิมพ์รหัสอักขระนอกช่วงไทย (odd=) ไว้จับตัวการถ้ายังมีรอบหน้า
# รัน: python3 test_r38.py
import pathlib
from types import SimpleNamespace

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

failures = []


def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)


def ev(text):
    return SimpleNamespace(message=SimpleNamespace(text=text, mention=None))


def split(text):
    return main.split_bot_mention(ev(text), text)


LRM = '\u200e'   # U+200E left-to-right mark (Cf — ไม่อยู่ในรายการรอบ 37)
WJ = '\u2060'    # U+2060 word joiner (Cf)
CGJ = '\u034f'   # U+034F combining grapheme joiner (Mn)
GARUN = '\u0e4c'  # การันต์เกินกลางชื่อ (Mn)

# ---------- 1: เวอร์ชัน + โครงสร้าง ----------
src = pathlib.Path(__file__).with_name('main.py').read_text(encoding='utf-8')
check('BOT_VERSION เป็น r38', getattr(main, 'BOT_VERSION', None) == '2026-12-04-r38')
check('log [QA-route] มี odd= แล้ว', 'odd={[hex(ord(c)) for c in msg_text' in src)

# ---------- 2: บีบสองฝั่ง — อักขระแทรกสารพัดชนิดกลางชื่อ ต้องจับได้ ----------
for label, junk in [('LRM U+200E', LRM), ('WORD JOINER U+2060', WJ), ('CGJ U+034F', CGJ)]:
    t = f'อา{junk}นุกมีนัดทั้งหมดวันไหนบ้าง'
    check(f'{label} กลางชื่อ: summary จับอานุก', main.detect_person_summary_request(t) == 'อานุก')
    check(f'{label} กลางชื่อ: QA จับอานุก', main.detect_person_in_schedule_question(t) == 'อานุก')
t = f'อาน{GARUN}ุกมีนัดทั้งหมดวันไหนบ้าง'
check('การันต์เกินกลางชื่อ: summary จับอานุก', main.detect_person_summary_request(t) == 'อานุก')
check('การันต์เกินกลางชื่อ: QA จับอานุก', main.detect_person_in_schedule_question(t) == 'อานุก')
t = f'อานุกมีนัดทั้ง{LRM}หมดวันไหนบ้าง'
check('LRM กลางคำใบ้ ทั้งหมด: summary จับอานุก', main.detect_person_summary_request(t) == 'อานุก')

# ---------- 3: ผ่านท่อจริง split_bot_mention (เคสกลุ่ม 11:37 จำลอง) ----------
addressed, cleaned = split(f'ทดสอบอีกครั้ง @Bot A บ้านตั้งทอง อา{LRM}นุกมีนัดทั้งหมดวันไหนบ้าง')
check('ท่อกลุ่ม: addressed=True', addressed is True)
check('ท่อกลุ่ม: LRM ถูก Cf-strip ตัดออก', LRM not in cleaned)
check('ท่อกลุ่ม: summary จับอานุก', main.detect_person_summary_request(cleaned) == 'อานุก')
check('ท่อกลุ่ม: QA จับอานุก', main.detect_person_in_schedule_question(cleaned) == 'อานุก')

# ---------- 4: ชุดชื่อหลังบีบต้องไม่ชนกัน และตัวกันพลาดยังทำงาน ----------
sq_names = {}
collision = False
for canonical, ask_names, _m in main.PERSON_SUMMARY_PEOPLE:
    for n in ask_names:
        s = main._squeeze_for_match(n)
        if s in sq_names and sq_names[s] != canonical:
            collision = True
        sq_names[s] = canonical
check('ชื่อหลังบีบไม่ชนกันข้ามคน', not collision)
check('วันพ่อแห่งชาติ: QA ไม่นับเป็นอากง', main.detect_person_in_schedule_question('วันพ่อแห่งชาติปีนี้ตรงกับวันไหน') is None)
check('พาพ่อไปหาหมอ: QA จับอากง', main.detect_person_in_schedule_question('พาพ่อไปหาหมอวันไหน') == 'อากง')
check('สองคนในคำถามเดียว: QA คืน None', main.detect_person_in_schedule_question('อากงกับอานุกมีนัดวันไหนบ้าง') is None)
check('คำถามสะอาดเดิม: summary จับอานุก', main.detect_person_summary_request('อานุกมีนัดทั้งหมดวันไหนบ้าง') == 'อานุก')
check('คำถามสะอาดเดิม: QA จับอากง', main.detect_person_in_schedule_question('อากงมีนัดวันไหน') == 'อากง')
check('มีคำสร้างนัดปน: summary ไม่จับ', main.detect_person_summary_request('ฝากนัดให้อานุกหน่อย ทั้งหมดเลย') is None)

print()
if failures:
    print(f'{len(failures)} FAILURES:', failures)
    raise SystemExit(1)
print('ALL PASS (r38)')
