"""Fundo do post 273: IR de 5% em novas LCI, LCA, CRI, CRA e LIG entra em vigor (01/01/2027).
Cena noturna dividida: à esquerda, torres residenciais (crédito imobiliário); à direita,
silos e lavoura (agronegócio); ao centro, um selo dourado nascendo no horizonte, como
carimbo fiscal sobre o ano novo. Gera bg.svg (1080x1350)."""
import math, random
from pathlib import Path

random.seed(2027)
W, H = 1080, 1350
HZ = 410  # linha do horizonte

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0d131c"/>
    <stop offset="0.20" stop-color="#151d29"/>
    <stop offset="0.29" stop-color="#2a2620"/>
    <stop offset="0.32" stop-color="#3b2f1f"/>
    <stop offset="0.36" stop-color="#0d0d0d"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <radialGradient id="halo" cx="540" cy="385" r="330" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.34"/>
    <stop offset="0.45" stop-color="#c9a45c" stop-opacity="0.10"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="coin" cx="0.42" cy="0.35" r="0.75">
    <stop offset="0" stop-color="#f0d9a2"/>
    <stop offset="0.45" stop-color="#c9a45c"/>
    <stop offset="1" stop-color="#6e5527"/>
  </radialGradient>
  <linearGradient id="tower" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#10151d"/>
    <stop offset="0.6" stop-color="#1a212c"/>
    <stop offset="1" stop-color="#0c1016"/>
  </linearGradient>
  <linearGradient id="silo" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#0f1319"/>
    <stop offset="0.35" stop-color="#2a2f38"/>
    <stop offset="0.55" stop-color="#1c2028"/>
    <stop offset="1" stop-color="#0b0e12"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/>
    <stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.41" stop-color="#0a0a0a" stop-opacity="0.75"/>
    <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="1"/>
    <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
    <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity="0.6"/>
  </radialGradient>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
  </filter>
  <filter id="blur"><feGaussianBlur stdDeviation="2"/></filter>
  <clipPath id="above"><rect x="0" y="0" width="1080" height="410"/></clipPath>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
''')

# estrelas
for _ in range(120):
    x, y = random.uniform(0, W), random.uniform(150, 330)
    r = random.choice([0.6, 0.8, 1.0, 1.3])
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#efe6d6" opacity="{random.uniform(0.15,0.55):.2f}"/>')

# halo + selo dourado nascendo no horizonte
s.append('<rect width="100%" height="100%" fill="url(#halo)"/>')
cx, cy, R = 540, 398, 112
s.append('<g clip-path="url(#above)">')
s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#coin)"/>')
# serrilha do selo
teeth = []
for i in range(72):
    a = 2 * math.pi * i / 72
    rr = R if i % 2 == 0 else R - 5
    teeth.append(f'{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}')
s.append(f'<polygon points="{" ".join(teeth)}" fill="none" stroke="#8a6b31" stroke-width="2" opacity="0.7"/>')
for rr, op in [(R-16, 0.55), (R-24, 0.35), (R-58, 0.45)]:
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="#6e5527" stroke-width="2" opacity="{op}"/>')
# ramos de louro estilizados no anel
for side in (-1, 1):
    for k in range(9):
        a = math.radians(200 + k * 9) if side < 0 else math.radians(340 - k * 9)
        px, py = cx + (R-41)*math.cos(a), cy + (R-41)*math.sin(a)
        rot = math.degrees(a) + 90
        s.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="4" ry="9" transform="rotate({rot:.1f} {px:.1f} {py:.1f})" fill="#7a5e2b" opacity="0.6"/>')
# brilho especular
s.append(f'<ellipse cx="{cx-38}" cy="{cy-52}" rx="40" ry="16" fill="#fff6dd" opacity="0.18" transform="rotate(-25 {cx-38} {cy-52})"/>')
s.append('</g>')

# faixas de luz refletida
s.append(f'<rect x="0" y="{HZ-3}" width="{W}" height="3" fill="#c9a45c" opacity="0.35"/>')

# ---------- esquerda: torres residenciais ----------
x = -10
towers = []
while x < 340:
    w = random.randint(46, 78)
    h = random.randint(120, 260) if x > 40 else random.randint(200, 280)
    if x > 260:
        h = random.randint(80, 150)
    towers.append((x, w, h))
    x += w + random.randint(4, 14)
for (x, w, h) in towers:
    top = HZ - h
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="url(#tower)"/>')
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="2" fill="#c9a45c" opacity="0.25"/>')
    # varandas
    for yy in range(top + 14, HZ - 6, 16):
        s.append(f'<rect x="{x+3}" y="{yy}" width="{w-6}" height="1.2" fill="#2b3340" opacity="0.8"/>')
        for xx in range(x + 7, x + w - 8, 11):
            if random.random() < 0.22:
                col = random.choice(["#e8c77e", "#f1dca6", "#c9a45c"])
                s.append(f'<rect x="{xx}" y="{yy-9}" width="6" height="7" fill="{col}" opacity="{random.uniform(0.45,0.9):.2f}"/>')
    # guindaste em uma das torres
guy = towers[2]
gx = guy[0] + guy[1] // 2
gt = HZ - guy[2]
s.append(f'<g stroke="#8f8a82" stroke-width="2" opacity="0.55" fill="none">'
         f'<line x1="{gx}" y1="{gt}" x2="{gx}" y2="{gt-70}"/>'
         f'<line x1="{gx-40}" y1="{gt-62}" x2="{gx+95}" y2="{gt-62}"/>'
         f'<line x1="{gx}" y1="{gt-70}" x2="{gx+95}" y2="{gt-62}"/>'
         f'<line x1="{gx}" y1="{gt-70}" x2="{gx-40}" y2="{gt-62}"/>'
         f'<line x1="{gx+80}" y1="{gt-62}" x2="{gx+80}" y2="{gt-20}"/></g>')
s.append(f'<circle cx="{gx}" cy="{gt-72}" r="2.5" fill="#d9534f" opacity="0.8"/>')

# ---------- direita: silos e armazém ----------
def silo(x, w, h):
    top = HZ - h
    out = [f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="url(#silo)"/>']
    out.append(f'<path d="M{x-2},{top} L{x+w/2},{top-w*0.42} L{x+w+2},{top} Z" fill="#262b33"/>')
    out.append(f'<path d="M{x+w/2},{top-w*0.42} L{x+w+2},{top}" stroke="#c9a45c" stroke-width="1.5" opacity="0.35"/>')
    for yy in range(top + 10, HZ, 12):
        out.append(f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="#3a404a" stroke-width="1" opacity="0.6"/>')
    out.append(f'<rect x="{x+w*0.62}" y="{top}" width="2" height="{h}" fill="#c9a45c" opacity="0.18"/>')
    return out

for (x, w, h) in [(700, 62, 190), (770, 62, 215), (840, 62, 190), (915, 54, 150)]:
    s += silo(x, w, h)
# torre de elevação com tubos
s.append(f'<rect x="986" y="{HZ-260}" width="26" height="260" fill="#151a21"/>')
s.append(f'<rect x="982" y="{HZ-272}" width="34" height="16" fill="#1f252e"/>')
for tx in (801, 871, 942):
    s.append(f'<path d="M999,{HZ-250} L{tx},{HZ-232 if tx!=942 else HZ-196}" stroke="#4a505a" stroke-width="3" opacity="0.7"/>')
s.append(f'<circle cx="999" cy="{HZ-276}" r="2.5" fill="#d9534f" opacity="0.8"/>')
# armazém baixo
s.append(f'<rect x="1030" y="{HZ-60}" width="60" height="60" fill="#10141a"/>')

# ---------- centro: lavoura em perspectiva ----------
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="120" fill="#0f0f0e"/>')
for i in range(-14, 15):
    x2 = 540 + i * 110
    s.append(f'<line x1="{540 + i*6}" y1="{HZ}" x2="{x2}" y2="{HZ+150}" stroke="#c9a45c" stroke-width="1.2" opacity="{0.22 - abs(i)*0.01:.2f}"/>')
for j, yy in enumerate([HZ + 8, HZ + 20, HZ + 38, HZ + 62]):
    s.append(f'<line x1="0" y1="{yy}" x2="{W}" y2="{yy}" stroke="#c9a45c" stroke-width="0.8" opacity="{0.14 - j*0.025:.3f}"/>')
# reflexo do selo no solo
s.append(f'<ellipse cx="540" cy="{HZ+14}" rx="160" ry="12" fill="#c9a45c" opacity="0.16" filter="url(#blur)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')

Path(__file__).with_name("bg.svg").write_text("\n".join(s))
print("bg.svg ok")
