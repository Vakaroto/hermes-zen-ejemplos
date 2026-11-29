#!/usr/bin/env python3
import sys, time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

if len(sys.argv) != 2 or not sys.argv[1].startswith(("http://", "https://")):
    sys.exit("Uso: web.py https://tu-sitio.com")

inicio = time.time()
try:
    with urlopen(Request(sys.argv[1], headers={"User-Agent": "revisor"}), timeout=10) as r:
        print(f"Responde: código {r.status} en {time.time() - inicio:.1f} s")
except HTTPError as e:
    print(f"Responde con error: código {e.code}")
except (URLError, TimeoutError) as e:
    print(f"No responde: {getattr(e, 'reason', e)}")
