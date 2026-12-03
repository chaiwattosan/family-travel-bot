# เทสต์แพตช์รอบ 32 — อากาศ/ฝุ่นหายจากทักทายเช้า (เคส 2–3 ธ.ค. 2569)
# รัน: python3 test_r32.py
# ใช้ชุด stub โมดูลภายนอกชุดเดียวกับ test_r29.py แบบเดียวกับ test_r30/test_r31
# ชั้น HTTP จำลองที่ urllib.request.urlopen (mock ตามแบบที่ repo ใช้ stub ขอบเขต API)
# ส่วน state (bot_state) จำลองด้วย dict ในหน่วยความจำผ่าน read/write_state_value
import json
import pathlib
import urllib.error
import urllib.request
from datetime import timedelta
from unittest.mock import patch

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

TZ = pytz.timezone('Asia/Bangkok')
failures = []

def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)

CITY = ('เชียงใหม่', 18.7883, 98.9853)

# ---------- ข้อ 1: fetch_json_url retry + backoff (429/5xx) ----------
class _Resp:
    def __init__(self, payload):
        self._b = json.dumps(payload).encode('utf-8')
    def read(self):
        return self._b
    def __enter__(self):
        return self
    def __exit__(self, *a):
        return False

def _http(code):
    return urllib.error.HTTPError('https://example.test', code, 'err', {}, None)

def fetch_with_script(script):
    calls = {'n': 0}
    sleeps = []
    def fake_urlopen(req, timeout=None):
        item = script[calls['n']]
        calls['n'] += 1
        if isinstance(item, Exception):
            raise item
        return item
    with patch('urllib.request.urlopen', fake_urlopen), \
         patch('time.sleep', lambda s: sleeps.append(s)):
        try:
            return main.fetch_json_url('https://example.test'), calls['n'], sleeps, None
        except Exception as e:
            return None, calls['n'], sleeps, e

_r, _n, _sl, _e = fetch_with_script([_http(429), _Resp({'ok': 1})])
check('1.1 429 ครั้งแรก → retry สำเร็จ (เรียก 2 ครั้ง, รอ 3 วิ)',
      _r == {'ok': 1} and _n == 2 and _sl == [3] and _e is None)

_r, _n, _sl, _e = fetch_with_script([_http(500), _http(502), _Resp({'ok': 2})])
check('1.2 5xx สองครั้ง → retry สำเร็จครั้งที่ 3 (backoff 3, 6 วิ)',
      _r == {'ok': 2} and _n == 3 and _sl == [3, 6] and _e is None)

_r, _n, _sl, _e = fetch_with_script([_http(404)])
check('1.3 404 (ไม่ใช่ 429/5xx) → โยนทันที ไม่ retry',
      _r is None and _n == 1 and _sl == [] and isinstance(_e, urllib.error.HTTPError))

_r, _n, _sl, _e = fetch_with_script([_http(429), _http(429), _http(429)])
check('1.4 429 รัว 3 ครั้ง → ยอมแพ้หลังครั้งที่ 3 (โยน error ให้ผู้เรียกถอยแหล่งสำรอง)',
      _r is None and _n == 3 and _sl == [3, 6] and isinstance(_e, urllib.error.HTTPError))

# 1.5: ระดับฟังก์ชันอากาศ — Open-Meteo 429 ครั้งแรกแล้ว retry ได้ข้อมูลจริง
_payload = {'daily': {'temperature_2m_max': [30.0], 'temperature_2m_min': [19.0],
                      'precipitation_probability_max': [10]}}
_r, _n, _sl, _e = None, 0, [], None
_calls5 = {'n': 0}
def _fake5(req, timeout=None):
    _calls5['n'] += 1
    if _calls5['n'] == 1:
        raise _http(429)
    return _Resp(_payload)
with patch('urllib.request.urlopen', _fake5), patch('time.sleep', lambda s: None):
    _line = main._weather_from_open_meteo(*CITY)
check('1.5 _weather_from_open_meteo: 429 ครั้งแรก → retry สำเร็จ ได้บรรทัดอากาศจริง',
      _line is not None and '19–30°C' in _line and 'โอกาสฝน 10%' in _line and _calls5['n'] == 2)

# ---------- ตัวช่วยจำลอง state + แหล่งอากาศ ----------
_orig = {
    'read': main.read_state_value,
    'write': main.write_state_value,
    'om': main._weather_from_open_meteo,
    'wttr': main._weather_from_wttr,
    'dust': main.fetch_pm25_line,
    'pmmax': main._fetch_pm25_max,
}
_state = {}
_writes = {}

def _install_state():
    main.read_state_value = lambda key: (True, _state.get(key))
    def _w(key, value):
        _state[key] = value
        _writes[key] = value
        return True
    main.write_state_value = _w

def _restore():
    main.read_state_value = _orig['read']
    main.write_state_value = _orig['write']
    main._weather_from_open_meteo = _orig['om']
    main._weather_from_wttr = _orig['wttr']
    main.fetch_pm25_line = _orig['dust']
    main._fetch_pm25_max = _orig['pmmax']
    main.WEATHER_CACHE.clear()

_now = datetime.now(TZ)

def _stale_ts_today():
    ts = _now - timedelta(hours=3)
    if ts.date() != _now.date():
        ts = _now - timedelta(minutes=61)
    return ts

# ---------- ข้อ 2: ทุกแหล่งล่ม + มีแคชเก่าของวันนี้ใน bot_state → เสิร์ฟแคช ----------
try:
    _install_state()
    main.WEATHER_CACHE.clear()
    main._weather_from_open_meteo = lambda *a: None
    main._weather_from_wttr = lambda *a: None
    main.fetch_pm25_line = lambda *a: None
    _stale_text = '🌡 เชียงใหม่ วันนี้ 19–30°C · โอกาสฝน 0%'
    _state['weather_cache:เชียงใหม่'] = json.dumps(
        {'text': _stale_text, 'ts': _stale_ts_today().isoformat()}, ensure_ascii=False)
    _r = main.fetch_city_weather(*CITY)
    check('2.1 ทุกแหล่งล่ม + แคช bot_state ของวันนี้ → ได้ส่วนอากาศจากแคช',
          _r is not None and '19–30°C' in _r)
    check('2.2 แคชเก่ามีป้ายเวลาข้อมูลกำกับ (ข้อมูลอากาศล่าสุดเมื่อ ...)',
          _r is not None and 'ข้อมูลอากาศล่าสุดเมื่อ' in _r)

    # 2.3: ประกอบทักทายจริง — ส่วนอากาศจากแคชต้องโผล่ในข้อความทักทาย
    _lines, _ids = main.compose_greeting_lines(_now)
    check('2.3 compose_greeting_lines: ทักทายมีบรรทัดอากาศจากแคช',
          any('19–30°C' in ln for ln in _lines))

    # 2.4: แคชข้ามวัน (เมื่อวาน) → ห้ามเสิร์ฟเป็นอากาศวันนี้
    _state['weather_cache:เชียงใหม่'] = json.dumps(
        {'text': '🌡 เชียงใหม่ วันนี้ 11–22°C', 'ts': (_now - timedelta(days=1)).isoformat()},
        ensure_ascii=False)
    _r = main.fetch_city_weather(*CITY)
    check('2.4 แคชของเมื่อวาน → ไม่เสิร์ฟ (คืน None เมื่อไม่มีอะไรเหลือ)',
          _r is None)
finally:
    _restore()

# ---------- ข้อ 3: อากาศล่มสนิท ไม่มีแคช → บรรทัดฝุ่นยังแสดงได้ ----------
try:
    _install_state()
    main.WEATHER_CACHE.clear()
    main._weather_from_open_meteo = lambda *a: None
    main._weather_from_wttr = lambda *a: None

    # 3.1: fetch_pm25_line (จำลอง) คืนบรรทัดฝุ่น → fetch_city_weather คืนบรรทัดฝุ่นล้วน
    main.fetch_pm25_line = lambda *a: '   ฝุ่น PM2.5 สูงสุด 30 µg/m³ (ปานกลาง, ≈AQI 89)'
    _r = main.fetch_city_weather(*CITY)
    check('3.1 อากาศล่ม+ไม่มีแคช แต่ฝุ่นดึงได้ → คืนเฉพาะบรรทัดฝุ่น',
          _r is not None and 'ฝุ่น PM2.5 สูงสุด 30' in _r and '°C' not in _r)

    # 3.2: ใช้ fetch_pm25_line ตัวจริง (จำลองเฉพาะตัวดึงค่า _fetch_pm25_max)
    main.fetch_pm25_line = _orig['dust']
    main._fetch_pm25_max = lambda lat, lon: 42.0
    _r = main.fetch_city_weather(*CITY)
    check('3.2 fetch_pm25_line ตัวจริง: อากาศล่ม → ทักทายยังมีบรรทัดฝุ่นจากชั้นฝุ่นอิสระ',
          _r is not None and 'ฝุ่น PM2.5 สูงสุด 42' in _r)
finally:
    _restore()

# ---------- ข้อ 4: แคชสด → ไม่ยิง API ซ้ำ + ดึงสดสำเร็จเขียนแคชลง bot_state ----------
try:
    _install_state()
    _hits = {'om': 0, 'wttr': 0, 'dust': 0}
    def _count(key):
        def _f(*a):
            _hits[key] += 1
            return None
        return _f
    main._weather_from_open_meteo = _count('om')
    main._weather_from_wttr = _count('wttr')
    main.fetch_pm25_line = _count('dust')

    # 4.1: แคชสดในหน่วยความจำ → คืนทันที ไม่แตะแหล่ง/ฝุ่นเลย
    main.WEATHER_CACHE['เชียงใหม่'] = {'text': 'CACHED-IN-MEM', 'ts': datetime.now(TZ)}
    _r = main.fetch_city_weather(*CITY)
    check('4.1 แคชหน่วยความจำยังสด → ใช้เลย ไม่ยิง API/ไม่ดึงฝุ่นซ้ำ',
          _r == 'CACHED-IN-MEM' and _hits == {'om': 0, 'wttr': 0, 'dust': 0})

    # 4.2: หน่วยความจำว่าง (จำลอง deploy) แต่แคช bot_state ยังสด (30 นาที) → ใช้เลยเช่นกัน
    main.WEATHER_CACHE.clear()
    _state['weather_cache:เชียงใหม่'] = json.dumps(
        {'text': 'CACHED-IN-STATE', 'ts': (datetime.now(TZ) - timedelta(minutes=30)).isoformat()},
        ensure_ascii=False)
    _r = main.fetch_city_weather(*CITY)
    check('4.2 แคช bot_state ยังสด → ใช้เลย ไม่ยิง API (รอดข้าม deploy)',
          _r == 'CACHED-IN-STATE' and _hits == {'om': 0, 'wttr': 0, 'dust': 0})

    # 4.3: ดึงสดสำเร็จ → เขียนแคชลง bot_state (กุญแจ weather_cache:<เมือง>) + หน่วยความจำ
    main.WEATHER_CACHE.clear()
    _state.clear()
    _writes.clear()
    main._weather_from_open_meteo = lambda *a: '🌡 เชียงใหม่ วันนี้ 20–31°C · โอกาสฝน 10%'
    main.fetch_pm25_line = lambda *a: None
    _r = main.fetch_city_weather(*CITY)
    _saved = json.loads(_writes.get('weather_cache:เชียงใหม่', '{}'))
    check('4.3 ดึงสดสำเร็จ → แคชถูกเขียนลง bot_state พร้อมข้อความ+เวลา',
          _r is not None and '20–31°C' in _r
          and _saved.get('text') == _r and bool(_saved.get('ts'))
          and main.WEATHER_CACHE.get('เชียงใหม่', {}).get('text') == _r)
finally:
    _restore()

print()
if failures:
    print(f'FAILURES: {len(failures)}')
    for f in failures:
        print(' -', f)
    raise SystemExit(1)
print('ALL PASS')
