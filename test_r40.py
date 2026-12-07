# เทสต์แพตช์รอบ 40 — บรรทัดรำลึกถึงคุณแม่ในทักทายเช้า
# เคสต้นทาง: นายสั่ง 7 ธ.ค. 2569 ให้บอททักรำลึกถึงคุณแม่ (จากไป 9 ก.ย. 2569)
# รวมในทักทายเช้าปกติ 2 วาระ: ครบ 100 วัน 17 ธ.ค. 2569 (ครั้งเดียว) และ
# ครบรอบวันจากไปทุกปี 9 ก.ย. — วันอื่นต้องไม่มีบรรทัดนี้เด็ดขาด
# รัน: python3 test_r40.py
import pathlib
from datetime import datetime

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

failures = []


def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)


# ---------- 1: เวอร์ชัน + โครงสร้างซอร์ส ----------
src = pathlib.Path(__file__).with_name('main.py').read_text(encoding='utf-8')
check('BOT_VERSION เป็น r40', getattr(main, 'BOT_VERSION', None) == '2026-12-07-r40')
check('compose_greeting_lines เรียก remembrance_line', 'rem = remembrance_line(now)' in src)

# ---------- 2: พฤติกรรม remembrance_line ----------
check('17 ธ.ค. 2569 = บรรทัด 100 วัน',
      'ครบ 100 วัน' in (main.remembrance_line(datetime(2026, 12, 17, 7, 0)) or ''))
check('17 ธ.ค. 2569 ตอนเย็นก็ยังเป็นบรรทัด 100 วัน (ไม่ชนวาระรายปี)',
      'ครบ 100 วัน' in (main.remembrance_line(datetime(2026, 12, 17, 18, 30)) or ''))
check('9 ก.ย. 2570 = บรรทัดครบรอบรายปี',
      'ครบรอบ' in (main.remembrance_line(datetime(2027, 9, 9, 7, 0)) or ''))
check('9 ก.ย. 2571 = บรรทัดครบรอบรายปี (ทุกปี)',
      'ครบรอบ' in (main.remembrance_line(datetime(2028, 9, 9, 7, 0)) or ''))
check('18 ธ.ค. 2569 (วันถัดจาก 100 วัน) = ไม่มีบรรทัด',
      main.remembrance_line(datetime(2026, 12, 18, 7, 0)) is None)
check('16 ธ.ค. 2569 (วันก่อน 100 วัน) = ไม่มีบรรทัด ไม่เตือนล่วงหน้า',
      main.remembrance_line(datetime(2026, 12, 16, 7, 0)) is None)
check('8 ก.ย. 2570 (วันก่อนครบรอบ) = ไม่มีบรรทัด',
      main.remembrance_line(datetime(2027, 9, 8, 7, 0)) is None)
check('10 ก.ย. 2570 (วันหลังครบรอบ) = ไม่มีบรรทัด',
      main.remembrance_line(datetime(2027, 9, 10, 7, 0)) is None)
check('วันธรรมดา 7 ธ.ค. 2569 = ไม่มีบรรทัด',
      main.remembrance_line(datetime(2026, 12, 7, 7, 0)) is None)
check('17 ธ.ค. 2570 ไม่ใช่บรรทัด 100 วันอีก (ครั้งเดียวจบ)',
      main.remembrance_line(datetime(2027, 12, 17, 7, 0)) is None)

print()
if failures:
    print(f'FAILURES: {len(failures)}')
    raise SystemExit(1)
print('ALL PASS')
