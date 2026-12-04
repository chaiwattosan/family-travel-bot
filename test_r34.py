# เทสต์แพตช์รอบ 34 — บันทึกประเทศของ IP ขาออกแบบ 3 แหล่ง (เคสต่อเนื่องจากรอบ 33:
# ip-api.com ตัวฟรีใช้ HTTPS ไม่ได้ ได้ 403 — log จริงบน Render 4 ธ.ค. 2569 08:37)
# รัน: python3 test_r34.py
# ใช้ชุด stub โมดูลภายนอกชุดเดียวกับ test_r29.py แบบเดียวกับ test_r30–r33
# ชั้น HTTP จำลองที่ urllib.request.urlopen (mock ตามแบบที่ repo ใช้ stub ขอบเขต API)
import io
import json
import pathlib
import urllib.error
from contextlib import redirect_stdout
from unittest.mock import patch

_src = pathlib.Path(__file__).with_name('test_r29.py').read_text(encoding='utf-8')
_pre = _src.split('import main  # noqa: E402')[0] + 'import main  # noqa: E402\n'
exec(compile(_pre, 'test_r29_preamble', 'exec'))

failures = []

def check(name, cond):
    print(('PASS' if cond else 'FAIL'), '-', name)
    if not cond:
        failures.append(name)

class _Resp:
    def __init__(self, body):
        if isinstance(body, bytes):
            self._b = body
        elif isinstance(body, str):
            self._b = body.encode('utf-8')
        else:  # dict → JSON แบบเดียวกับ _Resp ของ test_r33
            self._b = json.dumps(body).encode('utf-8')
    def read(self):
        return self._b
    def __enter__(self):
        return self
    def __exit__(self, *a):
        return False

def make_fake(handlers, calls):
    def fake(req, timeout=None):
        assert timeout == 5, f'timeout ต้อง 5 วิ ได้ {timeout}'
        url = req.full_url
        calls.append(url)
        for key, fn in handlers:
            if key in url:
                return fn(url)
        raise AssertionError(f'ไม่มี handler สำหรับ {url}')
    return fake

def run_with(fake):
    buf = io.StringIO()
    with patch('urllib.request.urlopen', fake), redirect_stdout(buf):
        main.log_egress_ip_country()
    return buf.getvalue()

def _boom(url):
    raise urllib.error.URLError('network down')

# ---------- 1: Cloudflare ตอบได้ → ใช้แหล่ง 1 แล้วหยุด ไม่ถามแหล่งอื่น ----------
calls = []
fake = make_fake([
    ('cloudflare.com', lambda url: _Resp('fl=1f1\nip=203.0.113.7\nloc=TH\ntls=TLSv1.3\n')),
    ('ip-api.com', lambda url: _Resp({'status': 'success', 'countryCode': 'SG',
                                      'country': 'Singapore', 'query': '1.2.3.4'})),
], calls)
out = run_with(fake)
check('1.1 cloudflare สำเร็จ → log source=cloudflare IP + country=TH',
      '[r34-egress]' in out and 'source=cloudflare' in out
      and 'IP=203.0.113.7' in out and 'country=TH' in out)
check('1.2 ได้คำตอบแล้วหยุด — เรียกแค่ 1 ครั้ง', len(calls) == 1)

# ---------- 2: Cloudflare ล่ม → ตกไป ip-api และต้องเป็น http:// (บทเรียนรอบ 33) ----------
calls = []
fake = make_fake([
    ('cloudflare.com', _boom),
    ('ip-api.com', lambda url: _Resp({'status': 'success', 'countryCode': 'SG',
                                      'country': 'Singapore', 'query': '1.2.3.4'})),
], calls)
out = run_with(fake)
check('2.1 cloudflare ล่ม → log source=ip-api country=SG',
      'source=ip-api' in out and 'IP=1.2.3.4' in out and 'country=SG' in out)
ipapi_calls = [u for u in calls if 'ip-api.com' in u]
check('2.2 URL ของ ip-api ต้องขึ้นต้น http:// (ห้าม https — ตัวฟรีได้ 403)',
      len(ipapi_calls) == 1 and ipapi_calls[0].startswith('http://'))

# ---------- 3: สองแหล่งแรกใช้ไม่ได้ → ตกไป ipapi.co ----------
calls = []
fake = make_fake([
    ('cloudflare.com', lambda url: _Resp('hello world')),  # ไม่มี ip=/loc=
    ('ip-api.com', lambda url: _Resp({'status': 'fail', 'message': 'invalid query'})),
    ('ipapi.co', lambda url: _Resp({'ip': '5.6.7.8', 'country_code': 'JP',
                                    'country_name': 'Japan'})),
], calls)
out = run_with(fake)
check('3.1 สองแหล่งแรกไม่ได้ → log source=ipapi country=JP',
      'source=ipapi' in out and 'IP=5.6.7.8' in out and 'country=JP' in out)

# ---------- 4: ล่มทุกแหล่ง → ไม่โยน exception และ log ว่า non-fatal ----------
calls = []
fake = make_fake([
    ('cloudflare.com', _boom),
    ('ip-api.com', _boom),
    ('ipapi.co', _boom),
], calls)
try:
    out = run_with(fake)
    check('4.1 ล่มทุกแหล่ง → ไม่โยน exception และ log ว่า non-fatal',
          '[r34-egress]' in out and 'non-fatal' in out)
except Exception as e:
    check(f'4.1 ล่มทุกแหล่ง → ต้องไม่โยน exception (โยน {e!r})', False)

# ---------- 5: ฟังก์ชันมีอยู่จริงและถูกเรียกตอนสตาร์ต (thread แยก) ----------
check('5.1 main มี log_egress_ip_country และเป็นฟังก์ชัน',
      callable(getattr(main, 'log_egress_ip_country', None)))
check('5.2 main.py มีบรรทัดสตาร์ต thread ตอน import (gunicorn ไม่รัน __main__)',
      'threading.Thread(target=log_egress_ip_country, daemon=True).start()' in
      pathlib.Path(__file__).with_name('main.py').read_text(encoding='utf-8'))

print()
if failures:
    print(f'FAILED: {len(failures)} — {failures}')
    raise SystemExit(1)
print('ALL PASS (r34)')
