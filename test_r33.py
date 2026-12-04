# เทสต์แพตช์รอบ 33 — บันทึกประเทศของ IP ขาออกตอนสตาร์ต (เคส Gemini location error 3 ธ.ค. 2569)
# หมายเหตุรอบ 34 (4 ธ.ค. 2569): พฤติกรรมถูกแทนที่ด้วยแบบถาม 3 แหล่ง — ป้าย log ในเคส 1–3
# จึงเปลี่ยนเป็น [r34-egress] ตามไปด้วย (ยังเช็กเส้นทางสำรองของฟังก์ชันเดียวกันอยู่
# ส่วนเคสเฉพาะทาง 3 แหล่งเต็มรูปแบบอยู่ที่ test_r34.py)
# รัน: python3 test_r33.py
# ใช้ชุด stub โมดูลภายนอกชุดเดียวกับ test_r29.py แบบเดียวกับ test_r30/test_r31/test_r32
# ชั้น HTTP จำลองที่ urllib.request.urlopen (mock ตามแบบที่ repo ใช้ stub ขอบเขต API)
import io
import json
import pathlib
import urllib.error
import urllib.request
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
    def __init__(self, payload):
        self._b = json.dumps(payload).encode('utf-8')
    def read(self):
        return self._b
    def __enter__(self):
        return self
    def __exit__(self, *a):
        return False

def run_with_urlopen(fake):
    buf = io.StringIO()
    with patch('urllib.request.urlopen', fake), redirect_stdout(buf):
        main.log_egress_ip_country()
    return buf.getvalue()

# ---------- 1: lookup สำเร็จ → print ประเทศ+IP ----------
def _ok(req, timeout=None):
    assert timeout == 5, f'timeout ต้อง 5 วิ ได้ {timeout}'
    assert 'ip-api.com' in req.full_url, f'ต้องถาม ip-api.com ได้ {req.full_url}'
    return _Resp({'status': 'success', 'countryCode': 'SG',
                  'country': 'Singapore', 'query': '1.2.3.4'})

out = run_with_urlopen(_ok)
check('1.1 lookup สำเร็จ → log มี IP + country=SG',
      '[r34-egress]' in out and 'IP=1.2.3.4' in out and 'country=SG' in out)

# ---------- 2: เน็ตล่ม / บริการล่ม → ไม่โยน exception ----------
def _boom(req, timeout=None):
    raise urllib.error.URLError('network down')

try:
    out = run_with_urlopen(_boom)
    check('2.1 urlopen พัง → ไม่โยน exception และ log ว่า non-fatal',
          '[r34-egress]' in out and 'non-fatal' in out)
except Exception as e:
    check(f'2.1 urlopen พัง → ต้องไม่โยน exception (โยน {e!r})', False)

# ---------- 3: บริการตอบ status=fail → log ว่า lookup failed ไม่ล้ม ----------
def _fail(req, timeout=None):
    return _Resp({'status': 'fail', 'message': 'invalid query'})

out = run_with_urlopen(_fail)
check('3.1 status=fail → log lookup failed ไม่ล้ม',
      '[r34-egress]' in out and 'lookup failed' in out)

# ---------- 4: ฟังก์ชันมีอยู่จริงและถูกเรียกตอนสตาร์ต (thread แยก) ----------
check('4.1 main มี log_egress_ip_country และเป็นฟังก์ชัน',
      callable(getattr(main, 'log_egress_ip_country', None)))
check('4.2 main.py มีบรรทัดสตาร์ต thread ตอน import (gunicorn ไม่รัน __main__)',
      'threading.Thread(target=log_egress_ip_country, daemon=True).start()' in
      pathlib.Path(__file__).with_name('main.py').read_text(encoding='utf-8'))

print()
if failures:
    print(f'FAILED: {len(failures)} — {failures}')
    raise SystemExit(1)
print('ALL PASS (r33)')
