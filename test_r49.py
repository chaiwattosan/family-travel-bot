# เทสต์แพตช์รอบ 49 — เคสจริงเย็น 26 ธ.ค. 2569 นายทวนประโยคอาหนุ่ย
# "@เชฟเทียน @Snukie วันอังคาร 29 ธันวา ไปกินข้าวซอยบ้านม้งดอยปุยกันครับ"
# เวลาล้อหมุนอยู่ข้อความก่อนหน้า บอทต้องถามเวลากลับ ไม่เงียบและไม่เดาเวลา
import pathlib
from datetime import datetime
from types import SimpleNamespace
import pytz
_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))
failures=[]
def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond: failures.append(name)
now = pytz.timezone('Asia/Bangkok').localize(datetime(2026,12,26,19,7))
text = "@เชฟเทียน @Snukie *_* วันอังคาร 29 ธันวา ไปกินข้าวซอยบ้านม้งดอยปุยกันครับ ไปก่อนวันหยุดยาวคนไม่เยอะดี"
outing = main.parse_single_outing_without_time(text, now=now)
check('BOT_VERSION เป็น r49', main.BOT_VERSION == '2026-12-26-r49')
check('จับนัดออกบ้านไม่มีเวลาได้', bool(outing))
check('วันเป้าหมาย 29 ธ.ค. 2026', bool(outing) and outing['target_date']=='2026-12-29')
check('ชื่อกิจกรรมไม่มีแท็ก/วันที่', bool(outing) and 'กินข้าวซอยบ้านม้งดอยปุย' in outing['summary'] and '@' not in outing['summary'])
check('ตอบเวลา 10 โมงเช้า', main.parse_departure_time_reply('10 โมงเช้า')==(10,0))
check('ตอบเวลา 10.00', main.parse_departure_time_reply('ล้อหมุน 10.00 ครับ')==(10,0))
# ท่อจริง: โพสต์นัด -> บอทถามเวลา -> เจ้าของตอบ -> บอททวนร่าง
replies=[]
main.TextSendMessage = lambda text: SimpleNamespace(text=text)
main.line_bot_api.reply_message = lambda token,msg: replies.append(msg.text)
main.get_user_display_name = lambda uid,gid=None: 'นาย'
main.PENDING_ANNOUNCE.clear()
def ev(txt):
    return SimpleNamespace(source=SimpleNamespace(user_id='U1',group_id='G1'),reply_token='t')
check('โพสต์นัดแล้วบอทถามเวลาล้อหมุน', main.handle_announcement_flow(ev(text), text, now=now, merge_seconds=0) is True and replies and 'ล้อหมุนกี่โมง' in replies[-1])
check('ตอบเวลาแล้วบอททวนร่าง', main.handle_announcement_flow(ev('10 โมงเช้า'), '10 โมงเช้า', now=now, merge_seconds=0) is True and '10:00' in replies[-1] and 'กินข้าวซอยบ้านม้ง' in replies[-1])
print('FAILURES', failures)
raise SystemExit(1 if failures else 0)
