"""Fundo: polo industrial de alta tecnologia ao anoitecer.
Um wafer de silício (lua dourada com a grade de chips) nasce atrás do skyline
de torres e galpões; em primeiro plano, uma linha de montagem com braços
robóticos. Horizonte em y~430; metade de baixo termina em #0a0a0a.
"""
import math, random, sys
from pathlib import Path

random.seed(1227)
W, H = 1080, 1350
HZ = 430  # horizonte

out = []
a = out.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('''<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0f141c"/>
    <stop offset="0.20" stop-color="#18202b"/>
    <stop offset="0.30" stop-color="#2a2722"/>
    <stop offset="0.34" stop-color="#3b2f20"/>
    <stop offset="0.40" stop-color="#0d0d0d"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/>
    <stop offset="0.55" stop-color="#c9a45c" stop-opacity="0.08"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="wafer" cx="0.42" cy="0.38" r="0.7">
    <stop offset="0" stop-color="#3a3326"/>
    <stop offset="0.6" stop-color="#211e19"/>
    <stop offset="1" stop-color="#141311"/>
  </radialGradient>
  <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#e8cf96" stop-opacity="0"/>
    <stop offset="0.45" stop-color="#e8cf96" stop-opacity="0.22"/>
    <stop offset="0.55" stop-color="#e8cf96" stop-opacity="0.05"/>
    <stop offset="1" stop-color="#e8cf96" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="wclip"><circle cx="540" cy="282" r="150"/></clipPath>
  <linearGradient id="tower" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#10141a"/>
    <stop offset="0.5" stop-color="#171c24"/>
    <stop offset="1" stop-color="#0c0f13"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/>
    <stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0.04"/>
    <stop offset="0.38" stop-color="#0a0a0a" stop-opacity="0.70"/>
    <stop offset="0.44" stop-color="#0a0a0a" stop-opacity="1"/>
    <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
    <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity="0.6"/>
  </radialGradient>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
  </filter>
  <filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
''')

# estrelas discretas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(20, 300)
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(0.6,1.4):.1f}" fill="#d8cfbf" opacity="{random.uniform(0.15,0.5):.2f}"/>')

# ---- wafer (lua) ----
cx, cy, R = 540, 282, 150
a(f'<circle cx="{cx}" cy="{cy}" r="{R*1.9:.0f}" fill="url(#halo)"/>')
a(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#wafer)" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="2"/>')
a('<g clip-path="url(#wclip)">')
die = 24
gold_dies = set(random.sample(range(400), 46))
k = 0
for gy in range(-7, 8):
    for gx in range(-7, 8):
        x0 = cx + gx * die - die / 2
        y0 = cy + gy * die - die / 2
        # só dies inteiramente dentro do disco (com margem)
        corners = [(x0, y0), (x0 + die, y0), (x0, y0 + die), (x0 + die, y0 + die)]
        if all(math.hypot(px - cx, py - cy) < R - 8 for px, py in corners):
            k += 1
            lit = k in gold_dies
            fill = "#c9a45c" if lit else "#2c2820"
            op = random.uniform(0.35, 0.7) if lit else 0.9
            a(f'<rect x="{x0+2:.1f}" y="{y0+2:.1f}" width="{die-4}" height="{die-4}" fill="{fill}" opacity="{op:.2f}" stroke="#4a4232" stroke-width="0.6"/>')
            if not lit and random.random() < 0.35:
                a(f'<rect x="{x0+8:.1f}" y="{y0+8:.1f}" width="{die-16}" height="{die-16}" fill="none" stroke="#5c513b" stroke-width="0.6" opacity="0.7"/>')
a(f'<rect x="{cx-R}" y="{cy-R}" width="{2*R}" height="{2*R}" fill="url(#sheen)"/>')
a('</g>')
# entalhe (notch) do wafer
a(f'<path d="M{cx-9},{cy+R-1} L{cx},{cy+R-10} L{cx+9},{cy+R-1}" fill="#1b1f27" stroke="#c9a45c" stroke-opacity="0.5" stroke-width="1.5"/>')

# ---- skyline distante (tons frios) ----
x = 0
while x < W:
    w = random.randint(26, 60)
    h = random.randint(30, 110)
    a(f'<rect x="{x}" y="{HZ-h}" width="{w}" height="{h}" fill="#141920" opacity="0.95"/>')
    for wy in range(HZ - h + 8, HZ - 6, 11):
        for wx in range(x + 5, x + w - 5, 9):
            if random.random() < 0.10:
                a(f'<rect x="{wx}" y="{wy}" width="4" height="3" fill="#c9a45c" opacity="{random.uniform(0.25,0.6):.2f}"/>')
    x += w + random.randint(0, 6)

# ---- torres de alta tecnologia (plano médio), fora do centro p/ não cobrir o wafer ----
def tower(x, w, h, crown=False, antenna=False):
    top = HZ - h
    a(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="url(#tower)" stroke="#232a35" stroke-width="1"/>')
    # faixas de vidro
    for yy in range(top + 14, HZ - 4, 14):
        a(f'<line x1="{x+4}" y1="{yy}" x2="{x+w-4}" y2="{yy}" stroke="#2a3340" stroke-width="1"/>')
    for wy in range(top + 18, HZ - 8, 14):
        for wx in range(x + 7, x + w - 7, 10):
            if random.random() < 0.16:
                a(f'<rect x="{wx}" y="{wy}" width="6" height="5" fill="#c9a45c" opacity="{random.uniform(0.3,0.75):.2f}"/>')
    if crown:
        a(f'<path d="M{x},{top} L{x+w/2},{top-26} L{x+w},{top} Z" fill="#12161c" stroke="#2b3340"/>')
    if antenna:
        a(f'<line x1="{x+w/2}" y1="{top-(26 if crown else 0)}" x2="{x+w/2}" y2="{top-(26 if crown else 0)-48}" stroke="#3a4250" stroke-width="2"/>')
        a(f'<circle cx="{x+w/2}" cy="{top-(26 if crown else 0)-48}" r="3" fill="#c9a45c"/>')

tower(70, 78, 200, crown=True, antenna=True)
tower(160, 60, 180)
tower(230, 52, 140)
tower(790, 58, 150)
tower(858, 84, 230, antenna=True)
tower(952, 66, 180, crown=True)

# ---- galpões fabris (plano médio baixo) com telhado curvo ----
def hall(x, w, h):
    top = HZ - h
    a(f'<path d="M{x},{HZ} L{x},{top+14} Q{x+w/2},{top-10} {x+w},{top+14} L{x+w},{HZ} Z" fill="#101318" stroke="#252b34" stroke-width="1"/>')
    for i in range(1, 6):
        xx = x + w * i / 6
        a(f'<line x1="{xx:.0f}" y1="{top+12}" x2="{xx:.0f}" y2="{HZ}" stroke="#1d232c" stroke-width="1"/>')
    a(f'<rect x="{x+10}" y="{HZ-26}" width="{w-20}" height="6" fill="#c9a45c" opacity="0.22"/>')

hall(300, 160, 70)
hall(620, 170, 64)
hall(455, 170, 46)

# ---- chão / linha de montagem ----
a(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="#0b0b0b"/>')
a(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.2"/>')
# brilho do horizonte
a(f'<ellipse cx="540" cy="{HZ}" rx="520" ry="22" fill="#c9a45c" opacity="0.10" filter="url(#blur6)"/>')

# esteira
belt_y = HZ - 34
a(f'<rect x="40" y="{belt_y}" width="1000" height="12" rx="6" fill="#16191e" stroke="#2d333c"/>')
for xx in range(52, 1030, 26):
    a(f'<circle cx="{xx}" cy="{belt_y+6}" r="3.2" fill="#262b33"/>')
for lx in range(60, 1040, 120):
    a(f'<rect x="{lx}" y="{belt_y+12}" width="6" height="{HZ-belt_y-12}" fill="#14171b"/>')
# placas/chips sobre a esteira
for i, bx in enumerate(range(90, 1000, 92)):
    lit = i % 3 == 1
    a(f'<rect x="{bx}" y="{belt_y-11}" width="34" height="11" fill="{"#c9a45c" if lit else "#1f242b"}" opacity="{0.75 if lit else 1}" stroke="#3a3f47" stroke-width="0.8"/>')
    for p in range(4):
        a(f'<line x1="{bx+5+p*8}" y1="{belt_y}" x2="{bx+5+p*8}" y2="{belt_y+3}" stroke="#555" stroke-width="1"/>')

# braços robóticos (silhuetas)
def robot(bx, flip=1, s=1.0):
    base_y = belt_y + 12
    j1 = (bx, base_y - 30 * s)
    j2 = (bx + flip * 46 * s, base_y - 96 * s)
    j3 = (bx + flip * 98 * s, base_y - 70 * s)
    tip = (bx + flip * 104 * s, belt_y - 16)
    a(f'<rect x="{bx-22*s:.0f}" y="{base_y-12*s:.0f}" width="{44*s:.0f}" height="{12*s:.0f}" rx="3" fill="#15181d" stroke="#2c323b"/>')
    a(f'<rect x="{bx-12*s:.0f}" y="{base_y-30*s:.0f}" width="{24*s:.0f}" height="{20*s:.0f}" rx="4" fill="#191d23" stroke="#2c323b"/>')
    for (p, q, wdt) in [(j1, j2, 15), (j2, j3, 11), (j3, tip, 7)]:
        a(f'<line x1="{p[0]:.0f}" y1="{p[1]:.0f}" x2="{q[0]:.0f}" y2="{q[1]:.0f}" stroke="#1b1f26" stroke-width="{wdt*s:.0f}" stroke-linecap="round"/>')
        a(f'<line x1="{p[0]:.0f}" y1="{p[1]:.0f}" x2="{q[0]:.0f}" y2="{q[1]:.0f}" stroke="#3a414c" stroke-width="1" stroke-linecap="round" opacity="0.8"/>')
    for p in (j1, j2, j3):
        a(f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{8*s:.0f}" fill="#1d2128" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.4"/>')
    a(f'<path d="M{tip[0]-6:.0f},{tip[1]-4:.0f} L{tip[0]-6:.0f},{tip[1]+6:.0f} M{tip[0]+6:.0f},{tip[1]-4:.0f} L{tip[0]+6:.0f},{tip[1]+6:.0f}" stroke="#c9a45c" stroke-width="2" opacity="0.8"/>')

robot(150, 1, 1.0)
robot(930, -1, 1.0)

a('<rect width="100%" height="100%" fill="url(#fade)"/>')
a('<rect width="100%" height="100%" fill="url(#vign)"/>')
a('<rect width="100%" height="100%" filter="url(#grain)"/>')
a('</svg>')

dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("bg.svg")
dest.write_text("\n".join(out), encoding="utf-8")
print("ok", dest)
