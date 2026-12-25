"""Fundo Stories: candles em queda longa desde o topo e repique no fim, encostando na linha tracejada dos US$ 50 mil."""
import random
random.seed(25)
W, H = 1080, 1920
TOP, BOT = 400, 860
L50 = 640                 # linha dos US$ 50 mil
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#10131a"/><stop offset="0.26" stop-color="#161a22"/>
 <stop offset="0.43" stop-color="#14120e"/><stop offset="0.52" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.86" cy="0.33" r="0.32">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.18"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.43" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.50" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="7"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(40, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([0.8,1,1.3])}" fill="#d8d2c4" opacity="{random.uniform(0.1,0.4):.2f}"/>')
# grade
for gy in range(TOP + 40, BOT, 60):
    s.append(f'<line x1="70" y1="{gy}" x2="1010" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.06"/>')
# linha tracejada dos US$ 50 mil
s.append(f'<line x1="70" y1="{L50}" x2="1010" y2="{L50}" stroke="#c9a45c" stroke-width="2.5" stroke-dasharray="14 10" opacity="0.85"/>')
s.append(f'<text x="80" y="{L50-18}" font-family="Inter, sans-serif" font-size="26" letter-spacing="5" fill="#c9a45c">US$ 50 MIL</text>')
# candles: queda do topo (esq.) até o fundo, repique final até a linha
n = 30; x0, x1 = 100, 990; step = (x1 - x0) / (n - 1); cw = step * 0.56
prev = 430
closes = []
for i in range(n):
    t = i / (n - 1)
    if t < 0.82:
        base = 430 + (800 - 430) * (t / 0.82) ** 0.9
    else:
        base = 800 - (800 - (L50 + 6)) * ((t - 0.82) / 0.18) ** 1.2
    c = base + random.uniform(-22, 22)
    if i == n - 1: c = L50 + 4
    closes.append(c)
o = 420
for i, c in enumerate(closes):
    x = x0 + i * step
    up = c < o
    hi = min(o, c) - random.uniform(8, 26); lo = max(o, c) + random.uniform(8, 26)
    col = "#e2c27e" if up else "#5b5446"
    op = 0.95 if up else 0.8
    last = i == n - 1
    if last: hi = L50 - 6
    s.append(f'<line x1="{x:.1f}" y1="{hi:.1f}" x2="{x:.1f}" y2="{lo:.1f}" stroke="{col}" stroke-width="2.2" opacity="{op}"/>')
    hgt = max(abs(c - o), 6)
    s.append(f'<rect x="{x-cw/2:.1f}" y="{min(o,c):.1f}" width="{cw:.1f}" height="{hgt:.1f}" rx="2" fill="{col}" opacity="{op}"/>')
    o = c
ex = x0 + (n - 1) * step
s.append(f'<circle cx="{ex:.0f}" cy="{L50:.0f}" r="34" fill="#c9a45c" opacity="0.16" filter="url(#gl)"/>')
s.append(f'<circle cx="{ex:.0f}" cy="{L50:.0f}" r="8" fill="#f1e1b8"/>')
s.append(f'<line x1="70" y1="{BOT}" x2="1010" y2="{BOT}" stroke="#2a2824" stroke-width="2"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
