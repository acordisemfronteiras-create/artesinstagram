"""Fundo: céu noturno com grade e nuvens de pontos estilo 'dot plot' subindo em degraus
(sem valores reais), sobre um horizonte genérico de Washington: cúpula, obelisco e
prédio neoclássico baixo. Paleta escura com dourado."""
import math, random
random.seed(163)
W, H = 1080, 1350
HZ = 430
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d131c"/><stop offset="0.20" stop-color="#151d29"/>
 <stop offset="0.29" stop-color="#2a2a2b"/><stop offset="0.32" stop-color="#3f3220"/>
 <stop offset="0.345" stop-color="#14110d"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.32" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="dot" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#f0d08a"/><stop offset="0.6" stop-color="#c9a45c"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.335" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="8"/>
 <feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
# estrelas
for _ in range(60):
    x, y = random.uniform(0, W), random.uniform(130, 330)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.5,1.2):.1f}" fill="#efe6d6" opacity="{random.uniform(.1,.35):.2f}"/>')
# grade horizontal discreta (área do gráfico)
G0, G1 = 140, 330
for i in range(9):
    y = G0 + i * (G1 - G0) / 8
    s.append(f'<line x1="80" y1="{y:.0f}" x2="1000" y2="{y:.0f}" stroke="#c9a45c" stroke-width="0.8" opacity="{0.10 if i%2 else 0.17}" stroke-dasharray="2 7"/>')
for i, x in enumerate([200, 420, 640, 860]):
    s.append(f'<line x1="{x}" y1="{G0-10}" x2="{x}" y2="{G1+10}" stroke="#c9a45c" stroke-width="0.8" opacity="0.10"/>')
# nuvens de pontos subindo em degraus (estilizado, sem valores)
levels = [(365, 252, [3, 5, 3], 0.5, False), (585, 202, [4, 5, 2], 0.65, False),
          (700, 150, [3, 5, 4], 1.0, True), (905, 180, [2, 4, 3], 0.45, False)]
for cx, cy, rows, op, gold in levels:
    for r, n in enumerate(rows):
        y = cy + (r - 1) * 13
        for j in range(n):
            x = cx + (j - (n - 1) / 2) * 14
            col = "url(#dot)" if gold else "#d4cdc2"
            s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{col}" opacity="{op:.2f}"/>')
# linha em degraus dourada (alta de 0,25 em 0,25)
pts = [(80, 318), (200, 318), (200, 300), (310, 300), (310, 280), (420, 280), (420, 255), (530, 255), (530, 230), (640, 230), (640, 205)]
d = "M" + " L".join(f"{x} {y}" for x, y in pts)
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-width="7" opacity="0.18" filter="url(#blur)"/>')
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-width="2.2" opacity="0.85"/>')
s.append('<circle cx="640" cy="205" r="9" fill="none" stroke="#e2be74" stroke-width="2"/>')
s.append('<path d="M640 205 L684 176" stroke="#c9a45c" stroke-width="1.5" stroke-dasharray="4 5" opacity="0.6"/>')
# horizonte: árvores baixas
pts = [f"M0 {HZ}"]
x = 0
while x <= W:
    pts.append(f"Q{x+15} {HZ-random.uniform(10,24):.0f} {x+30} {HZ-random.uniform(2,8):.0f}")
    x += 30
pts.append(f"L{W} {HZ+30} L0 {HZ+30} Z")
s.append(f'<path d="{" ".join(pts)}" fill="#11100e"/>')
# obelisco
s.append(f'<path d="M226 {HZ} L234 {HZ-210} L240 {HZ-224} L246 {HZ-210} L254 {HZ} Z" fill="#121110" stroke="#c9a45c" stroke-opacity="0.25"/>')
s.append(f'<circle cx="240" cy="{HZ-218}" r="1.8" fill="#e2be74"/>')
# cúpula genérica (centro-direita)
cx = 760
s.append(f'<g fill="#121110" stroke="#c9a45c" stroke-opacity="0.28" stroke-width="1.2">'
         f'<rect x="{cx-180}" y="{HZ-48}" width="360" height="48"/>'
         f'<rect x="{cx-70}" y="{HZ-86}" width="140" height="40"/>'
         f'<rect x="{cx-52}" y="{HZ-110}" width="104" height="26"/>'
         f'<path d="M{cx-50} {HZ-110} Q{cx-50} {HZ-180} {cx} {HZ-186} Q{cx+50} {HZ-180} {cx+50} {HZ-110} Z"/>'
         f'<rect x="{cx-7}" y="{HZ-206}" width="14" height="22"/>'
         f'<path d="M{cx-5} {HZ-206} L{cx} {HZ-220} L{cx+5} {HZ-206} Z"/></g>')
for k in range(-4, 5):  # colunas do tambor
    s.append(f'<line x1="{cx+k*11}" y1="{HZ-108}" x2="{cx+k*11}" y2="{HZ-86}" stroke="#c9a45c" stroke-opacity="0.35"/>')
for k in range(-15, 16):  # colunatas laterais
    if abs(k) < 7: continue
    s.append(f'<line x1="{cx+k*11}" y1="{HZ-42}" x2="{cx+k*11}" y2="{HZ-4}" stroke="#c9a45c" stroke-opacity="0.22"/>')
# janelas acesas
for k in range(-14, 15, 4):
    if abs(k) < 7: continue
    s.append(f'<rect x="{cx+k*11+3}" y="{HZ-30}" width="5" height="9" fill="#d9b468" opacity="0.55"/>')
s.append(f'<ellipse cx="{cx}" cy="{HZ-150}" rx="120" ry="70" fill="#c9a45c" opacity="0.07" filter="url(#blur)"/>')
# prédio neoclássico baixo à esquerda
bx = 420
s.append(f'<g fill="#121110" stroke="#c9a45c" stroke-opacity="0.25"><rect x="{bx-90}" y="{HZ-56}" width="180" height="56"/>'
         f'<path d="M{bx-98} {HZ-56} L{bx} {HZ-86} L{bx+98} {HZ-56} Z"/></g>')
for k in range(-3, 4):
    s.append(f'<rect x="{bx+k*24-4}" y="{HZ-50}" width="8" height="46" fill="#1c1a16" stroke="#c9a45c" stroke-opacity="0.2"/>')
# espelho d'água com reflexo
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="70" fill="#0f0e0c"/>')
for i in range(14):
    y = HZ + 6 + i * 4.6
    s.append(f'<line x1="{random.uniform(560,700):.0f}" y1="{y:.0f}" x2="{random.uniform(820,960):.0f}" y2="{y:.0f}" stroke="#c9a45c" stroke-width="1.2" opacity="{0.22-i*0.014:.2f}"/>')
    s.append(f'<line x1="{random.uniform(225,232):.0f}" y1="{y:.0f}" x2="{random.uniform(248,256):.0f}" y2="{y:.0f}" stroke="#c9a45c" stroke-width="1" opacity="{0.2-i*0.013:.2f}"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/><rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
