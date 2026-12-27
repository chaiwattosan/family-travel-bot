# เทสต์แพตช์รอบ 51 — เคสจริงเช้า 27 ธ.ค. 2569 ทักเช้าช้า 27 วินาที
import pathlib
_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))
failures=[]
def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond: failures.append(name)
check('BOT_VERSION เป็น r51', main.BOT_VERSION=='2026-12-27-r51')
src=pathlib.Path('main.py').read_text(encoding='utf-8')
check('ข้อความทั่วไปทักเช้าก่อนโฟลว์วิเคราะห์', 'early_morning_greeting(event, msg_text)' in src)
check('สติกเกอร์ทักเช้าก่อนบันทึก', 'def handle_sticker_message(event):\r\n    try:\r\n        early_morning_greeting(event)' in src or 'early_morning_greeting(event)\n        user_id' in src)
check('อากาศสองเมืองดึงพร้อมกัน', 'ThreadPoolExecutor' in src and 'fetch_city_weather(c[0], c[1], c[2])' in src)
print('FAILURES',failures)
raise SystemExit(1 if failures else 0)
