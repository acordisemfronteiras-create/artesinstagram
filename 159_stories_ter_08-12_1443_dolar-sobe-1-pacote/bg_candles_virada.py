"""Fundo Stories notícia: candles do dólar de lado na segunda e um candle longo de alta na terça (reação ao pacote fiscal)."""
import random
random.seed(812)
W, H = 1080, 1920
TOP, BOT = 400, 860
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#11151c"/><stop offset="0.26" stop-color="#1a1d24"/>
 <stop offset="0.44" stop-color="#14120e"/><stop offset="0.52" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.78" cy="0.24" r="0.38">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="bull" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e8cb8a"/><stop offset="1" stop-color="#a8853f"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.43" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.50" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="10"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')
for gy in range(TOP + 40, BOT, 66):
    s.append(f'<line x1="70" y1="{gy}" x2="1010" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.07"/>')
# separador entre os dias
SEP = 690
s.append(f'<line x1="{SEP}" y1="{TOP+10}" x2="{SEP}" y2="{BOT}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="8 10"/>')
s.append(f'<text x="{SEP-22}" y="{BOT-22}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" letter-spacing="6" fill="#8f8a82">SEG</text>')
s.append(f'<text x="{SEP+22}" y="{BOT-22}" font-family="Inter, sans-serif" font-size="22" letter-spacing="6" fill="#c9a45c">TER</text>')
# segunda: candles pequenos, de lado com leve queda
x = 100; level = 700
for i in range(11):
    o = level + random.uniform(-10, 10)
    c = o + random.uniform(-22, 26)
    hi = min(o, c) - random.uniform(6, 20); lo = max(o, c) + random.uniform(6, 20)
    up = c < o
    s.append(f'<line x1="{x}" y1="{hi:.0f}" x2="{x}" y2="{lo:.0f}" stroke="#6f6a62" stroke-width="2"/>')
    y0, h = min(o, c), max(abs(c - o), 4)
    fill = '#4a463f' if not up else 'none'
    s.append(f'<rect x="{x-14}" y="{y0:.0f}" width="28" height="{h:.0f}" fill="{fill}" stroke="#7a756c" stroke-width="2"/>')
    level = c + 2; x += 52
# terça: candle longo de alta
cx, o, c = 820, 712, 486
s.append(f'<rect x="{cx-40}" y="{c}" width="80" height="{o-c}" fill="#c9a45c" opacity="0.35" filter="url(#gl)"/>')
s.append(f'<line x1="{cx}" y1="{c-34}" x2="{cx}" y2="{o+22}" stroke="#e2c27e" stroke-width="3"/>')
s.append(f'<rect x="{cx-34}" y="{c}" width="68" height="{o-c}" fill="url(#bull)" stroke="#f1e1b8" stroke-width="2"/>')
# seta de alta à direita
ax = 935
s.append(f'<line x1="{ax}" y1="{o}" x2="{ax}" y2="{c+18}" stroke="#c9a45c" stroke-width="3" stroke-opacity="0.8"/>')
s.append(f'<path d="M{ax-14},{c+30} L{ax},{c+6} L{ax+14},{c+30} Z" fill="#c9a45c" opacity="0.9"/>')
s.append(f'<line x1="70" y1="{BOT}" x2="1010" y2="{BOT}" stroke="#2a2824" stroke-width="2"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
