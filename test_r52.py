import json
from datetime import datetime
from types import SimpleNamespace
import pytz
import pathlib
_src=pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre=_src.split('import main  # noqa: E402')[0]+'import main  # noqa: E402\n'
exec(compile(_pre,'test_r29_preamble','exec'))

tz=pytz.timezone('Asia/Bangkok')
now=tz.localize(datetime(2026,12,28,15,2))
state={}
main.FAMILY_GROUP_ID='family'
main.read_state_value=lambda k:(True,state.get(k,''))
main.write_state_value=lambda k,v: state.__setitem__(k,v) or True
main.match_reschedule_event=lambda text,now: None

def ev(summary,start):
    return {'id':summary,'summary':summary,'start_dt':tz.localize(start),'end_dt':tz.localize(start)}
# one tomorrow
main._cancel_events_on_date=lambda d,now:[ev('ล้อหมุนไปกินข้าวซอยบ้านม้งดอยปุย',datetime(2026,12,29,10,0))]
event=SimpleNamespace(source=SimpleNamespace(group_id='family'))
reply=main.handle_cancel_flow(event,'ยกเลิกนัดพรุ่งนี้',True,now)
assert 'ยืนยันยกเลิกนัดนี้ไหม' in reply and 'ข้าวซอย' in reply,reply
# confirm deletes only after ตกลง
deleted=[]
class Events:
    def delete(self,calendarId,eventId): deleted.append(eventId); return SimpleNamespace(execute=lambda:{})
main.get_calendar_service=lambda:SimpleNamespace(events=lambda:Events())
reply=main.handle_cancel_flow(event,'ตกลง',False,now)
assert deleted and 'ยกเลิกนัดให้แล้ว' in reply,reply
# multiple choices
state.clear();main._cancel_events_on_date=lambda d,now:[ev('นัดหนึ่ง',datetime(2026,12,29,10,0)),ev('นัดสอง',datetime(2026,12,29,18,30))]
reply=main.handle_cancel_flow(event,'เลิกนัดพรุ่งนี้',True,now)
assert '1. นัดหนึ่ง' in reply and '2. นัดสอง' in reply,reply
reply=main.handle_cancel_flow(event,'2',False,now)
assert 'นัดสอง' in reply and 'ยืนยันยกเลิก' in reply,reply
print('r52 tests passed')
