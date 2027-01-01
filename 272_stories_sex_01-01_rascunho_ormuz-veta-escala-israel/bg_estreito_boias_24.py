"""Fundo Stories: estreito visto de cima (mapa genérico, sem contornos reais), com duas massas de terra,
linhas de grade náutica, navios genéricos em rota, rota tracejada dourada cortada por uma linha de boias
(regra de passagem) e um anel de 24 segmentos (24 meses) no alto à direita."""
import math, random
random.seed(101)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0c1016"/><stop offset="0.30" stop-color="#0f1419"/>
 <stop offset="0.44" stop-color="#0d0f12"/><stop offset="0.48" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="land" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#1c1812"/><stop offset="1" stop-color="#15120e"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.33" r="0.35">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.10"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fadeup" x1="0" y1="1" x2="0" y2="0">
 <stop offset="0" stop-color="#0c1016" stop-opacity="0"/><stop offset="1" stop-color="#0c1016" stop-opacity="1"/></linearGradient>
<linearGradient id="landtop" gradientUnits="userSpaceOnUse" x1="0" y1="300" x2="0" y2="430">
 <stop offset="0" stop-color="#1c1812" stop-opacity="0"/><stop offset="1" stop-color="#1a1611" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sea)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
# grade náutica
for gx in range(0, W + 1, 90):
    s.append(f'<line x1="{gx}" y1="340" x2="{gx}" y2="800" stroke="#c9a45c" stroke-opacity="0.045"/>')
for gy in range(360, 801, 90):
    s.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.045"/>')

def coast(points, close_pts):
    d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in points + close_pts) + " Z"
    return d
# terra de cima (esquerda→direita), borda inferior ondulada formando o estreito
top = []
for i in range(0, 23):
    x = i * 50
    base = 440 + 85 * math.exp(-((x - 560) / 190) ** 2)  # projeção que aperta o canal
    top.append((x, base + random.uniform(-10, 10)))
s.append(f'<path d="{coast(top, [(W+20, 240), (-20, 240)])}" fill="url(#landtop)"/>')
s.append('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in top) + '" fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="2"/>')
# terra de baixo
bot = []
for i in range(0, 23):
    x = i * 50
    base = 730 - 100 * math.exp(-((x - 600) / 170) ** 2)
    bot.append((x, base + random.uniform(-9, 9)))
s.append(f'<path d="{coast(bot, [(W+20, 900), (-20, 900)])}" fill="url(#land)"/>')
s.append('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in bot) + '" fill="none" stroke="#c9a45c" stroke-opacity="0.30" stroke-width="2"/>')
# curvas de nível discretas na terra
for k in range(1, 4):
    pts = " ".join(f"{x:.0f},{y - 28*k:.0f}" for x, y in top)
    s.append(f'<polyline points="{pts}" fill="none" stroke="#c9a45c" stroke-opacity="{0.10/k:.3f}" stroke-width="1.2"/>')
    pts = " ".join(f"{x:.0f},{y + 26*k:.0f}" for x, y in bot)
    s.append(f'<polyline points="{pts}" fill="none" stroke="#c9a45c" stroke-opacity="{0.09/k:.3f}" stroke-width="1.2"/>')
# rota tracejada dourada pelo meio do canal
route = []
for i in range(0, 45):
    x = -20 + i * 25
    yt = 440 + 85 * math.exp(-((x - 560) / 190) ** 2)
    yb = 730 - 100 * math.exp(-((x - 600) / 170) ** 2)
    route.append((x, (yt + yb) / 2))
pts = " ".join(f"{x:.0f},{y:.0f}" for x, y in route)
s.append(f'<polyline points="{pts}" fill="none" stroke="#c9a45c" stroke-width="3" stroke-dasharray="16 14" opacity="0.75"/>')
# linha de boias atravessando o canal em x≈585
bx = 585
yt = 440 + 85 * math.exp(-((bx - 560) / 190) ** 2)
yb = 730 - 100 * math.exp(-((bx - 600) / 170) ** 2)
s.append(f'<line x1="{bx}" y1="{yt+6:.0f}" x2="{bx}" y2="{yb-6:.0f}" stroke="#c9a45c" stroke-width="2" stroke-dasharray="3 9" opacity="0.8"/>')
n = 5
for j in range(n):
    y = yt + 18 + j * (yb - yt - 36) / (n - 1)
    s.append(f'<circle cx="{bx}" cy="{y:.0f}" r="14" fill="#c9a45c" opacity="0.25" filter="url(#gl)"/>')
    s.append(f'<circle cx="{bx}" cy="{y:.0f}" r="7" fill="#e6c98a"/>')
    s.append(f'<circle cx="{bx}" cy="{y:.0f}" r="11" fill="none" stroke="#c9a45c" stroke-opacity="0.5" stroke-width="1.5"/>')

def ship(x, y, ang, L=70, op=0.9, wake=True):
    g = [f'<g transform="translate({x},{y}) rotate({ang})" opacity="{op}">']
    if wake:
        g.append(f'<path d="M{-L/2},0 L{-L/2-120},-14 M{-L/2},0 L{-L/2-120},14" stroke="#d8d2c4" stroke-opacity="0.18" stroke-width="2" fill="none"/>')
    g.append(f'<path d="M{-L/2},-9 L{L/2-14},-9 Q{L/2+6},0 {L/2-14},9 L{-L/2},9 Z" fill="#2a2622" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.5"/>')
    for k in range(4):
        g.append(f'<rect x="{-L/2+8+k*12}" y="-5" width="9" height="10" fill="#3a342c"/>')
    g.append(f'<rect x="{-L/2+4}" y="-7" width="6" height="14" fill="#efe6d6" opacity="0.6"/>')
    g.append('</g>')
    return "".join(g)
# navios: dois vindo pela esquerda (antes das boias), um já à direita em sentido contrário
s.append(ship(250, 584, 3))
s.append(ship(440, 606, -5, L=60, op=0.75))
s.append(ship(860, 592, 183, L=64, op=0.7))
# anel de 24 segmentos no alto à direita (24 meses)
cx, cy, r = 920, 410, 52
for k in range(24):
    a0 = math.radians(-90 + k * 15 + 2); a1 = math.radians(-90 + (k + 1) * 15 - 2)
    x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    s.append(f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="#c9a45c" stroke-width="7" stroke-opacity="{0.85 if k==0 else 0.28}"/>')
s.append(f'<circle cx="{cx}" cy="{cy}" r="40" fill="none" stroke="#c9a45c" stroke-opacity="0.15"/>')
# rosa dos ventos discreta no canto esquerdo
rx, ry = 120, 700
s.append(f'<g opacity="0.35" stroke="#c9a45c" fill="none"><circle cx="{rx}" cy="{ry}" r="30"/>'
         f'<path d="M{rx},{ry-44} L{rx+7},{ry} L{rx},{ry+44} L{rx-7},{ry} Z" fill="#c9a45c" fill-opacity="0.4"/>'
         f'<path d="M{rx-44},{ry} L{rx},{ry+7} L{rx+44},{ry} L{rx},{ry-7} Z"/></g>')
# fade para o fundo do texto
s.append('<rect x="0" y="690" width="1080" height="120" fill="url(#fade)"/>')
s.append('<rect x="0" y="808" width="1080" height="1112" fill="#0a0a0a"/>')
s.append('</svg>')
open(__file__.replace("bg_estreito_boias_24.py", "bg.svg"), "w").write("\n".join(s))
