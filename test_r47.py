# เทสต์แพตช์รอบ 47 — เคสจริงเย็น 26 ธ.ค. 2569 อาหนุ่ยแท็กบอทว่า "เงียบจัง"
# log เหลือข้อความ "เงียบจัง" แต่ addressed=False บอทจึงเงียบ
# รัน: python3 test_r47.py
import pathlib
from types import SimpleNamespace
_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))
failures=[]
def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond: failures.append(name)
def ev(text, mention=None):
    return SimpleNamespace(message=SimpleNamespace(text=text, mention=mention))
check('BOT_VERSION เป็น r47', main.BOT_VERSION == '2026-12-26-r47')
# mention metadata แบบ dict + isSelf และข้อความเหลือแค่คำทัก
addressed, cleaned = main.split_bot_mention(ev('เงียบจัง', {'mentionees':[{'index':0,'length':18,'isSelf':True}]}), 'เงียบจัง')
check('dict mention isSelf addressed=True', addressed is True and cleaned == 'เงียบจัง')
# mention metadata แบบ object + is_self
mention = SimpleNamespace(mentionees=[SimpleNamespace(index=0,length=18,is_self=True)])
addressed, cleaned = main.split_bot_mention(ev('เงียบจัง', mention), 'เงียบจัง')
check('object mention is_self addressed=True', addressed is True)
# แท็กคนอื่นต้องไม่กลายเป็นเรียกบอท
addressed, cleaned = main.split_bot_mention(ev('เงียบจัง', {'mentionees':[{'index':0,'length':8,'isSelf':False}]}), 'เงียบจัง')
check('แท็กคนอื่น addressed=False', addressed is False)
# marker ข้อความตรงตัวเดิมยังทำงาน
addressed, cleaned = main.split_bot_mention(ev('@Bot A บ้านตั้งทอง เงียบจัง'), '@Bot A บ้านตั้งทอง เงียบจัง')
check('marker ข้อความ addressed=True และตัดชื่อบอท', addressed is True and cleaned == 'เงียบจัง')
print('FAILURES', failures)
raise SystemExit(1 if failures else 0)
