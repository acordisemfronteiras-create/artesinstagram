"""Fundo Stories notícia: velas (candles) em queda forte da esquerda para a direita, batendo numa linha
tracejada de 'mínima de 2 anos', e um cadeado fechado com órbitas (criptografia pós-quântica) no alto à direita.
Bitcoin cai mais de 13% em 24h após alerta da NSA (03/12/2026). Cadeado intacto: não houve quebra de criptografia."""
import math, random, sys
random.seed(312)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#10131a"/><stop offset="0.3" stop-color="#161a22"/>
 <stop offset="0.44" stop-color="#13110e"/><stop offset="0.48" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.76" cy="0.24" r="0.30">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(50):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.3):.2f}"/>')
# grade leve
for gy in range(420, 860, 70):
    s.append(f'<line x1="80" y1="{gy}" x2="1000" y2="{gy}" stroke="#1e1d1a" stroke-width="1"/>')
# velas
FLOOR = 810
n = 22
x0, dx = 100, 40
price = 470.0
closes = []
for i in range(n):
    if i < 12:
        step = random.uniform(-14, 16)
    else:
        step = random.uniform(18, 40)  # queda forte
    o = price; c = min(price + step, FLOOR - 8)
    hi = min(o, c) - random.uniform(6, 22); lo = max(o, c) + random.uniform(6, 20)
    lo = min(lo, FLOOR + 4)
    x = x0 + i * dx
    down = c > o
    col = "#c9a45c" if not down else "#6e5e45"
    if i >= 12: col = "#8a6f42"
    top, h = min(o, c), max(abs(c - o), 3)
    s.append(f'<line x1="{x+12}" y1="{hi:.0f}" x2="{x+12}" y2="{lo:.0f}" stroke="{col}" stroke-width="2"/>')
    fill = "none" if not down else col
    s.append(f'<rect x="{x}" y="{top:.0f}" width="24" height="{h:.0f}" fill="{fill}" stroke="{col}" stroke-width="2"/>')
    closes.append((x+12, c)); price = c
# linha de tendência brilhante nas últimas velas
pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in closes[10:])
s.append(f'<polyline points="{pts}" fill="none" stroke="#c9a45c" stroke-width="10" opacity="0.25" filter="url(#gl)"/>')
s.append(f'<polyline points="{pts}" fill="none" stroke="#d9b770" stroke-width="2.5" stroke-dasharray="2 8" stroke-linecap="round"/>')
# nível tracejado de mínima
s.append(f'<line x1="80" y1="{FLOOR}" x2="1000" y2="{FLOOR}" stroke="#c9a45c" stroke-width="2" stroke-dasharray="10 10" opacity="0.7"/>')
s.append(f'<text x="80" y="{FLOOR-14}" text-anchor="start" font-family="Inter, sans-serif" font-size="19" letter-spacing="4" fill="#a9905e">MÍNIMA EM MAIS DE 2 ANOS</text>')
# cadeado com órbitas (alto à direita)
cx, cy = 820, 500
for k, (rx, ry, rot) in enumerate([(135, 42, -25), (135, 42, 25), (120, 40, 90)]):
    s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#c9a45c" stroke-width="1.6" opacity="0.45" transform="rotate({rot} {cx} {cy})"/>')
    a = math.radians(40 + 110*k)
    ex, ey = rx*math.cos(a), ry*math.sin(a)
    r = math.radians(rot)
    px, py = cx + ex*math.cos(r) - ey*math.sin(r), cy + ex*math.sin(r) + ey*math.cos(r)
    s.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="#e2c47f"/>')
s.append(f'<path d="M {cx-34} {cy-12} L {cx-34} {cy-48} A 34 34 0 0 1 {cx+34} {cy-48} L {cx+34} {cy-12}" fill="none" stroke="#c9a45c" stroke-width="9" stroke-linecap="round"/>')
s.append(f'<rect x="{cx-56}" y="{cy-14}" width="112" height="88" rx="12" fill="#17150f" stroke="#c9a45c" stroke-width="3"/>')
s.append(f'<circle cx="{cx}" cy="{cy+22}" r="10" fill="#c9a45c"/><rect x="{cx-4}" y="{cy+26}" width="8" height="24" rx="3" fill="#c9a45c"/>')
s.append(f'<rect y="860" width="1080" height="{H-860}" fill="#0a0a0a"/>')
s.append('</svg>')
open(sys.argv[1] if len(sys.argv) > 1 else "bg.svg", "w").write("\n".join(s))
