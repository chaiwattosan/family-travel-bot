# เทสต์แพตช์รอบ 39 — เมนูฟุตบอลอ่าน JSON จาก __NEXT_DATA__ ในหน้าเว็บ FotMob
# เคสต้นทาง: 4 ธ.ค. 2569 18:08 น. อากงกดเมนูบอล 3 ครั้ง บอทตอบดึงข้อมูลไม่ได้
# ทุกครั้ง — FotMob เอา API หลังบ้านไปอยู่หลังลายเซ็น x-mas ตั้งแต่ 2 ธ.ค. 2569
# endpoint เดิมตอบ 401 รอบนี้เปลี่ยนมาอ่าน props.pageProps จากแท็ก __NEXT_DATA__
# ในหน้า fixtures สาธารณะแทน (โครง fixtures.allMatches + table เหมือน API เดิม)
# เทสต์นี้จำลองหน้าเว็บด้วย HTML ปลอมที่ฝัง JSON โครงเดียวกับของจริง ไม่ยิงเน็ตจริง
# รัน: python3 test_r39.py
import json
import pathlib
import urllib.request
from datetime import datetime, timedelta, timezone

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
check('BOT_VERSION เป็น r39', getattr(main, 'BOT_VERSION', None) == '2026-12-04-r39')
check('ไม่เหลือ URL API เดิม (api/data/leagues)', 'api/data/leagues' not in src)
check('ใช้หน้า fixtures + __NEXT_DATA__', '/fixtures?season=2026%2F2027' in src and '__NEXT_DATA__' in src)

# ---------- 2: จำลองหน้าเว็บ FotMob ----------
now_utc = datetime.now(timezone.utc)


def iso(dt):
    return dt.strftime('%Y-%m-%dT%H:%M:%SZ')


def match(round_no, home, away, start, finished, score=''):
    st = {'utcTime': iso(start), 'finished': finished, 'started': finished}
    if score:
        st['scoreStr'] = score
    return {'round': str(round_no), 'home': {'name': home}, 'away': {'name': away}, 'status': st}


fake_matches = [
    match(11, 'Buriram United', 'Port FC', now_utc - timedelta(days=1), True, '2 - 1'),
    match(12, 'Ayutthaya United FC', 'Lamphun Warrior', now_utc + timedelta(days=2), False),
    match(12, 'Chonburi FC', 'Bangkok United', now_utc + timedelta(days=3), False),
]
fake_table_rows = [
    {'idx': 1, 'name': 'Bangkok United', 'played': 10, 'wins': 6, 'draws': 2, 'losses': 2,
     'scoresStr': '15-7', 'goalConDiff': 8, 'pts': 20},
    {'idx': 9, 'name': 'Ayutthaya United FC', 'played': 10, 'wins': 3, 'draws': 3, 'losses': 4,
     'scoresStr': '11-13', 'goalConDiff': -2, 'pts': 12},
]
fake_pageprops = {
    'fixtures': {'allMatches': fake_matches},
    'table': [{'data': {'table': {'all': fake_table_rows}}}],
}
fake_html = ('<html><head></head><body>'
             '<script id="__NEXT_DATA__" type="application/json">'
             + json.dumps({'props': {'pageProps': fake_pageprops}})
             + '</script></body></html>')


class FakeResp:
    def __init__(self, body):
        self._body = body

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


real_urlopen = urllib.request.urlopen
seen_urls = []


def fake_urlopen(req, timeout=None):
    seen_urls.append(req.full_url)
    return FakeResp(fake_html.encode('utf-8'))


def reset_cache():
    main.FOOTBALL_CACHE['ts'] = None
    main.FOOTBALL_CACHE['matches'] = []
    main.FOOTBALL_CACHE['table'] = []


try:
    urllib.request.urlopen = fake_urlopen
    reset_cache()
    got = main.fetch_football_matches()
    check('ดึงจากหน้าเว็บได้ 3 นัด', len(got) == 3)
    check('ยิงไปที่หน้า fixtures ไม่ใช่ API เดิม',
          seen_urls and '/leagues/8984/fixtures?season=2026%2F2027' in seen_urls[0])
    fin = [m for m in got if m['finished']]
    check('นัดจบแล้ว parse สกอร์ได้', len(fin) == 1 and fin[0]['score'] == '2 - 1')
    check('round แปลงเป็น int ได้ (ของจริงส่งมาเป็นสตริง)', all(isinstance(m['round'], int) for m in got))
    check('ตาราง parse ลงแคช 2 แถว', len(main.FOOTBALL_CACHE['table']) == 2)

    fx_text = main.football_fixtures_text()
    check('โปรแกรมแข่งไม่ใช่ข้อความดึงไม่ได้', 'ดึงข้อมูลฟุตบอลไม่ได้' not in fx_text)
    check('โปรแกรมแข่งมีคู่ อยุธยา vs ลำพูน (ชื่อไทย)', 'อยุธยา ยูไนเต็ด' in fx_text and 'ลำพูน วอริเออร์' in fx_text)

    res_text = main.football_results_text()
    check('ผลการแข่งมีสกอร์บุรีรัมย์ 2–1', 'บุรีรัมย์ ยูไนเต็ด' in res_text and '2–1' in res_text)

    team_text = main.football_team_text('ayutthaya')
    check('ปุ่มทีมอยุธยาตอบได้', 'อยุธยา ยูไนเต็ด' in team_text and 'ดึงข้อมูลฟุตบอลไม่ได้' not in team_text)

    table_text = main.football_table_text()
    check('อันดับตารางตอบได้', 'ทรู แบงค็อก ยูไนเต็ด' in table_text and 'อยุธยา ยูไนเต็ด' in table_text)

    # ---------- 3: ทางพัง — หน้าเว็บไม่มี __NEXT_DATA__ ต้อง degrade สุภาพ ไม่ล้ม ----------
    def broken_urlopen(req, timeout=None):
        return FakeResp(b'<html><body>no data here</body></html>')

    urllib.request.urlopen = broken_urlopen
    reset_cache()
    got2 = main.fetch_football_matches()
    check('หน้าเว็บเปลี่ยนโครง: คืน [] ไม่โยน error ออกไป', got2 == [])
    check('หน้าเว็บเปลี่ยนโครง: ตอบข้อความสุภาพเดิม',
          main.football_fixtures_text() == 'ตอนนี้ดึงข้อมูลฟุตบอลไม่ได้ ลองอีกครั้งนะครับ 🙏')
finally:
    urllib.request.urlopen = real_urlopen

print()
if failures:
    print('FAILED:', failures)
    raise SystemExit(1)
print('ALL PASS (r39)')
