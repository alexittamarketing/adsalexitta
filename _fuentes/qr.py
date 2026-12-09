"""Genera un QR en SVG. Uso: python3 _fuentes/qr.py <url> <archivo.svg>"""
import sys
from reportlab.graphics.barcode import qrencoder as q
url, out = sys.argv[1], sys.argv[2]
for v in range(2, 15):
    try:
        c = q.QRCode(v, q.QRErrorCorrectLevel.M); c.addData(url); c.make(); break
    except Exception:
        pass
n = c.getModuleCount(); pad = 2; N = n + 2 * pad
d = ''.join(f'M{x+pad} {y+pad}h1v1h-1z' for y in range(n) for x in range(n) if c.isDark(y, x))
open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" shape-rendering="crispEdges"><rect width="{N}" height="{N}" fill="#fff"/><path fill="#2e0a75" d="{d}"/></svg>')
print(out, v, n)
