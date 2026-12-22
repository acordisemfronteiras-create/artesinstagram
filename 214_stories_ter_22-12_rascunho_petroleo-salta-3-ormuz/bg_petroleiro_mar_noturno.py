"""Fundo Stories: petroleiro genérico em mar noturno, com linha de preço subindo e cruzando o nível tracejado de US$ 90."""
import math, random
random.seed(22)
W, H = 1080, 1920
SEA = 735                 # linha do horizonte
L90 = 520                 # nível tracejado US$ 90
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d1219"/><stop offset="0.25" stop-color="#151c26"/>
 <stop offset="0.38" stop-color="#1a1712"/><stop offset="0.46" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.78" cy="0.27" r="0.38">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.18"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#121821"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.42" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.455" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.47" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(60, 470)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.38):.2f}"/>')
# mar
s.append(f'<rect x="0" y="{SEA}" width="{W}" height="{H-SEA}" fill="url(#sea)"/>')
s.append(f'<line x1="0" y1="{SEA}" x2="{W}" y2="{SEA}" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1.5"/>')
for i in range(14):
    y = SEA + 10 + i * 9
    for _ in range(5):
        x = random.uniform(0, W); w = random.uniform(30, 140) * (1 - i / 18)
        s.append(f'<line x1="{x:.0f}" y1="{y}" x2="{x+w:.0f}" y2="{y}" stroke="#c9a45c" stroke-opacity="{0.16 - i*0.009:.3f}" stroke-width="1.5"/>')
# grade do gráfico (céu)
for gx in range(90, 1000, 90):
    s.append(f'<line x1="{gx}" y1="400" x2="{gx}" y2="{SEA}" stroke="#c9a45c" stroke-opacity="0.04"/>')
# nível US$ 90
s.append(f'<line x1="70" y1="{L90}" x2="1010" y2="{L90}" stroke="#c9a45c" stroke-width="2.4" stroke-dasharray="14 10" opacity="0.8"/>')
s.append(f'<text x="70" y="{L90-18}" font-family="Inter, sans-serif" font-size="25" letter-spacing="5" fill="#c9a45c">US$ 90</text>')
# série de preço: lateral e depois sobe forte, cruzando o nível
n = 60; pts = []
for i in range(n + 1):
    t = i / n
    x = 70 + t * 900
    base = 640 - 40 * t
    if t > 0.72:
        base -= 160 * ((t - 0.72) / 0.28) ** 1.3
    y = base + random.uniform(-10, 10) * (1 - t)
    pts.append((x, y))
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
s.append(f'<path d="{d} L{pts[-1][0]:.1f},{SEA} L{pts[0][0]:.1f},{SEA} Z" fill="url(#area)"/>')
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-width="9" stroke-opacity="0.25" filter="url(#gl)"/>')
s.append(f'<path d="{d}" fill="none" stroke="#e2c27e" stroke-width="3.4" stroke-linejoin="round"/>')
ex, ey = pts[-1]
s.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="24" fill="#c9a45c" opacity="0.2"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="8.5" fill="#f1e1b8"/>')
# petroleiro genérico (silhueta), à esquerda do centro, sobre o horizonte
bx, by = 150, SEA + 6     # proa à esquerda
hull = (f'M{bx},{by-38} L{bx+560},{by-38} L{bx+600},{by-60} L{bx+610},{by-60} L{bx+598},{by-30} '
        f'L{bx+570},{by+10} L{bx+40},{by+10} L{bx},{by-26} Z')
s.append(f'<path d="{hull}" fill="#0b0d11" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
s.append(f'<line x1="{bx+30}" y1="{by-20}" x2="{bx+580}" y2="{by-20}" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="2"/>')
# tubulações no convés
for k in range(7):
    x = bx + 90 + k * 62
    s.append(f'<rect x="{x}" y="{by-50}" width="34" height="12" rx="3" fill="#0b0d11" stroke="#c9a45c" stroke-opacity="0.3" stroke-width="1.5"/>')
s.append(f'<line x1="{bx+70}" y1="{by-44}" x2="{bx+520}" y2="{by-44}" stroke="#c9a45c" stroke-opacity="0.3" stroke-width="1.5"/>')
# superestrutura na popa
sx = bx + 500
s.append(f'<rect x="{sx}" y="{by-118}" width="72" height="80" fill="#0b0d11" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
s.append(f'<rect x="{sx-8}" y="{by-130}" width="88" height="14" fill="#0b0d11" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
s.append(f'<rect x="{sx+46}" y="{by-168}" width="18" height="38" fill="#0b0d11" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
for r in range(3):
    for c in range(4):
        s.append(f'<rect x="{sx+8+c*16}" y="{by-108+r*22}" width="8" height="6" fill="#e2c27e" opacity="{0.35+0.25*random.random():.2f}"/>')
s.append(f'<line x1="{bx+40}" y1="{by-38}" x2="{bx+40}" y2="{by-86}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
s.append(f'<circle cx="{bx+40}" cy="{by-88}" r="3" fill="#e2c27e" opacity="0.8"/>')
# reflexo
s.append(f'<path d="M{bx+40},{by+14} L{bx+570},{by+14} L{bx+540},{by+50} L{bx+70},{by+50} Z" fill="#c9a45c" opacity="0.05" filter="url(#soft)"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
