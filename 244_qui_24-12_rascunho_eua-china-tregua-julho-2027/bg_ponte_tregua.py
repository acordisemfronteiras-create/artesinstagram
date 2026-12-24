"""Fundo: ponte pênsil ligando duas margens (skyline ocidental x skyline oriental genérico),
rota dourada em arco no céu e ampulheta discreta = trégua comercial prorrogada."""
import math, random, sys
from pathlib import Path

random.seed(24)
W, H = 1080, 1350
HZ = 430  # linha d'água / horizonte

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0e1520"/>
    <stop offset="0.20" stop-color="#162030"/>
    <stop offset="0.29" stop-color="#2a2a2e"/>
    <stop offset="0.32" stop-color="#43352a"/>
    <stop offset="0.335" stop-color="#151617"/>
    <stop offset="0.6" stop-color="#0b0b0b"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.5" cy="0.31" r="0.42">
    <stop offset="0" stop-color="#d8a95a" stop-opacity="0.30"/>
    <stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.08"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="route" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.15"/>
    <stop offset="0.5" stop-color="#e6c27a" stop-opacity="0.95"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0.15"/>
  </linearGradient>
  <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#151a22"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/>
    <stop offset="0.14" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.31" stop-color="#0a0a0a" stop-opacity="0.04"/>
    <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.72"/>
    <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="1"/>
    <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
    <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity="0.65"/>
  </radialGradient>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
  </filter>
  <filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
  <filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>
''')

# estrelas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(150, 330)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.5,1.4):.2f}" fill="#efe6d6" fill-opacity="{random.uniform(0.12,0.5):.2f}"/>')

# rota dourada em arco (de margem a margem) com pontos de carga
x0, x1, ytop = 90, 990, 190
def arc(t):
    x = x0 + (x1 - x0) * t
    y = HZ - 150 - (HZ - 150 - ytop) * math.sin(math.pi * t)
    return x, y
pts = " ".join(f"{arc(i/80)[0]:.1f},{arc(i/80)[1]:.1f}" for i in range(81))
s.append(f'<polyline points="{pts}" fill="none" stroke="url(#route)" stroke-width="2.2" stroke-dasharray="2 9" stroke-linecap="round"/>')
s.append(f'<polyline points="{pts}" fill="none" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="10" filter="url(#blur6)"/>')
for t in (0.18, 0.5, 0.82):
    x, y = arc(t)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="none" stroke="#c9a45c" stroke-opacity="0.55"/>')
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="#e6c27a"/>')

# ampulheta discreta no topo do arco (o prazo que foi estendido)
hx, hy = 540, 238
s.append(f'<g transform="translate({hx},{hy})" opacity="0.9">'
         '<line x1="-22" y1="-34" x2="22" y2="-34" stroke="#c9a45c" stroke-width="3"/>'
         '<line x1="-22" y1="34" x2="22" y2="34" stroke="#c9a45c" stroke-width="3"/>'
         '<path d="M-16,-30 C-16,-8 -3,-4 -3,0 C-3,4 -16,8 -16,30 L16,30 C16,8 3,4 3,0 C3,-4 16,-8 16,-30 Z" fill="#0e1520" fill-opacity="0.6" stroke="#c9a45c" stroke-width="1.6"/>'
         '<path d="M-11,-20 L11,-20 C9,-10 3,-6 0,-3 C-3,-6 -9,-10 -11,-20 Z" fill="#e6c27a" fill-opacity="0.75"/>'
         '<path d="M-13,28 L13,28 C10,22 4,19 0,18 C-4,19 -10,22 -13,28 Z" fill="#e6c27a" fill-opacity="0.75"/>'
         '<line x1="0" y1="-2" x2="0" y2="18" stroke="#e6c27a" stroke-width="1.2" stroke-opacity="0.8"/>'
         '</g>')

# skyline ocidental (esquerda): torres retangulares genéricas
def windows(x, y, w, h, p=0.3):
    out = []
    yy = y + 10
    while yy < h + y - 8:
        xx = x + 5
        while xx < x + w - 7:
            if random.random() < p:
                out.append(f'<rect x="{xx:.1f}" y="{yy:.1f}" width="4" height="5" fill="#e3b96a" fill-opacity="{random.uniform(0.2,0.6):.2f}"/>')
            xx += 9
        yy += 11
    return out

left = [(0, 70, 120), (66, 48, 175), (110, 60, 145), (166, 42, 210), (204, 56, 160), (256, 38, 120)]
for x, w, h in left:
    y = HZ - h
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0f131a"/>')
    s.append(f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="#c9a45c" stroke-opacity="0.22"/>')
    s += windows(x, y, w, h)
s.append(f'<line x1="187" y1="{HZ-210}" x2="187" y2="{HZ-248}" stroke="#56606c" stroke-width="2"/>')
s.append(f'<circle cx="187" cy="{HZ-249}" r="2.5" fill="#e6c27a"/>')

# skyline oriental (direita): torres escalonadas + pagode genérico
right = [(830, 54, 150), (880, 46, 205), (924, 60, 135), (980, 50, 175), (1028, 52, 115)]
for x, w, h in right:
    y = HZ - h
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0f131a"/>')
    s.append(f'<rect x="{x+8}" y="{y-14}" width="{w-16}" height="14" fill="#0f131a"/>')
    s.append(f'<line x1="{x+8}" y1="{y-14}" x2="{x+w-8}" y2="{y-14}" stroke="#c9a45c" stroke-opacity="0.22"/>')
    s += windows(x, y, w, h)
# pagode (telhados curvos sobrepostos)
px, pb = 790, HZ
for i in range(5):
    wv = 70 - i * 11
    y = pb - 26 - i * 24
    s.append(f'<rect x="{px-wv/2+8:.1f}" y="{y:.1f}" width="{wv-16:.1f}" height="24" fill="#10141b"/>')
    s.append(f'<path d="M{px-wv/2-10:.1f},{y+2:.1f} Q{px-wv/2:.1f},{y-4:.1f} {px-wv/2+6:.1f},{y-8:.1f} L{px+wv/2-6:.1f},{y-8:.1f} Q{px+wv/2:.1f},{y-4:.1f} {px+wv/2+10:.1f},{y+2:.1f} Z" fill="#141a22" stroke="#c9a45c" stroke-opacity="0.35"/>')
    s.append(f'<rect x="{px-4}" y="{y+8:.1f}" width="8" height="8" fill="#e3b96a" fill-opacity="0.45"/>')
s.append(f'<line x1="{px}" y1="{pb-26-4*24-8}" x2="{px}" y2="{pb-26-4*24-34}" stroke="#56606c" stroke-width="2"/>')

# ponte pênsil entre as margens
deck = HZ - 40
t1, t2, ttop = 380, 700, HZ - 200
for tx in (t1, t2):
    s.append(f'<rect x="{tx-9}" y="{ttop}" width="18" height="{HZ-ttop}" fill="#151b24" stroke="#c9a45c" stroke-opacity="0.35"/>')
    for k in range(3):
        yy = ttop + 30 + k * 55
        s.append(f'<rect x="{tx-9}" y="{yy}" width="18" height="6" fill="#0a0d12"/>')
    s.append(f'<circle cx="{tx}" cy="{ttop-6}" r="3" fill="#e6c27a"/>')
# cabo principal: vão central + vãos laterais
def cable(xa, ya, xb, yb, sag):
    return f'M{xa},{ya} Q{(xa+xb)/2},{max(ya,yb)+sag} {xb},{yb}'
s.append(f'<path d="{cable(t1, ttop+4, t2, ttop+4, 2*(deck-12-ttop))}" fill="none" stroke="#c9a45c" stroke-width="2.4" stroke-opacity="0.85"/>')
s.append(f'<path d="M262,{deck} Q330,{deck-40} {t1},{ttop+4}" fill="none" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.7"/>')
s.append(f'<path d="M{t2},{ttop+4} Q750,{deck-40} 818,{deck}" fill="none" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.7"/>')
# pendurais do vão central
for i in range(1, 24):
    x = t1 + (t2 - t1) * i / 24
    tt = i / 24
    ycab = (1 - tt) ** 2 * (ttop + 4) + 2 * tt * (1 - tt) * (ttop + 4 + 2 * (deck - 12 - ttop)) / 1 * 0.5 * 2 / 2 + tt ** 2 * (ttop + 4)
    # quadrática com controle em max+sag: y = (1-t)^2*a + 2t(1-t)*c + t^2*a
    c = ttop + 4 + 2 * (deck - 12 - ttop)
    ycab = (1 - tt) ** 2 * (ttop + 4) + 2 * tt * (1 - tt) * c + tt ** 2 * (ttop + 4)
    s.append(f'<line x1="{x:.1f}" y1="{ycab:.1f}" x2="{x:.1f}" y2="{deck}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1"/>')
# tabuleiro com luzes
s.append(f'<rect x="250" y="{deck}" width="580" height="9" fill="#141a22"/>')
s.append(f'<line x1="250" y1="{deck}" x2="830" y2="{deck}" stroke="#e6c27a" stroke-opacity="0.55" stroke-width="1.4"/>')
for i in range(30):
    x = 262 + i * 19.3
    s.append(f'<circle cx="{x:.1f}" cy="{deck+4}" r="1.6" fill="#f0cf8a" fill-opacity="0.85"/>')

# margens e água com reflexos
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="140" fill="url(#water)"/>')
s.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.2"/>')
for _ in range(60):
    x = random.uniform(240, 840)
    y = random.uniform(HZ + 6, HZ + 90)
    w = random.uniform(10, 40)
    s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+w:.1f}" y2="{y:.1f}" stroke="#e6c27a" stroke-opacity="{random.uniform(0.06,0.25):.2f}" stroke-width="1.2"/>')
# reflexo das torres da ponte
for tx in (t1, t2):
    s.append(f'<rect x="{tx-9}" y="{HZ}" width="18" height="70" fill="#c9a45c" fill-opacity="0.06"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
