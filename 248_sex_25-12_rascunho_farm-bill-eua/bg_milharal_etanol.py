"""Fundo: planície americana ao entardecer, milharal em perspectiva,
usina de etanol com colunas de destilação e vapor, celeiro e moinho de vento.
Tema: farm bill dos EUA (milho, etanol E15, apoio ao produtor)."""
import random, sys
from pathlib import Path

random.seed(2512)
W, H = 1080, 1350
HZ = 430  # linha do horizonte

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0f1622"/>
    <stop offset="0.16" stop-color="#18202c"/>
    <stop offset="0.27" stop-color="#2b2a2a"/>
    <stop offset="0.31" stop-color="#4a3a24"/>
    <stop offset="0.335" stop-color="#5e4626"/>
    <stop offset="0.36" stop-color="#1a1612"/>
    <stop offset="0.5" stop-color="#0c0c0b"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <radialGradient id="sun" cx="0.70" cy="0.315" r="0.30">
    <stop offset="0" stop-color="#e7bd6e" stop-opacity="0.55"/>
    <stop offset="0.25" stop-color="#c9a45c" stop-opacity="0.22"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="field" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1c1a13"/>
    <stop offset="0.5" stop-color="#0f0e0b"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <linearGradient id="steel" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#151a20"/>
    <stop offset="0.45" stop-color="#2a313a"/>
    <stop offset="1" stop-color="#11151a"/>
  </linearGradient>
  <linearGradient id="steam" x1="0" y1="1" x2="0" y2="0">
    <stop offset="0" stop-color="#8d8f93" stop-opacity="0.30"/>
    <stop offset="1" stop-color="#8d8f93" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/>
    <stop offset="0.13" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0.04"/>
    <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.70"/>
    <stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/>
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
  <filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>
''')

# sol baixo, parcialmente atrás do horizonte
s.append(f'<circle cx="756" cy="{HZ-8}" r="34" fill="#e3b96a" fill-opacity="0.55" filter="url(#soft)"/>')

# nuvens finas e alongadas
for (cx, cy, rx, op) in [(300, 250, 260, .10), (760, 205, 220, .08), (560, 300, 340, .07), (180, 330, 180, .06)]:
    s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="9" fill="#c9a45c" fill-opacity="{op}" filter="url(#blur6)"/>')

# estrelas discretas no alto
for _ in range(40):
    x, y = random.uniform(0, W), random.uniform(10, 200)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.3):.1f}" fill="#efe6d6" fill-opacity="{random.uniform(.15,.45):.2f}"/>')

# linha distante de árvores (quebra-vento)
pts = [(0, HZ)]
x = 0
while x < W:
    h = random.uniform(4, 13)
    w = random.uniform(10, 26)
    pts += [(x, HZ - h), (x + w / 2, HZ - h - random.uniform(1, 4)), (x + w, HZ - h)]
    x += w
pts += [(W, HZ), (W, HZ + 4), (0, HZ + 4)]
s.append('<polygon fill="#0b0c0d" points="' + " ".join(f"{a:.0f},{b:.0f}" for a, b in pts) + '"/>')

# ---------- usina de etanol (lado esquerdo) ----------
gx = 120
# tanques de fermentação (cilindros)
for i, (tx, tw, th) in enumerate([(gx, 64, 92), (gx + 70, 64, 92), (gx + 140, 64, 92), (gx + 210, 64, 92)]):
    y0 = HZ - th
    s.append(f'<rect x="{tx}" y="{y0}" width="{tw}" height="{th}" fill="url(#steel)"/>')
    s.append(f'<ellipse cx="{tx+tw/2}" cy="{y0}" rx="{tw/2}" ry="6" fill="#2f3741"/>')
    for k in range(1, 4):
        s.append(f'<line x1="{tx}" y1="{y0+k*th/4:.0f}" x2="{tx+tw}" y2="{y0+k*th/4:.0f}" stroke="#9aa8b8" stroke-opacity="0.10"/>')
    s.append(f'<line x1="{tx+tw-6}" y1="{y0}" x2="{tx+tw-6}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.12"/>')
# colunas de destilação (altas e finas)
cols = [(gx + 300, 22, 230), (gx + 330, 18, 196), (gx + 356, 26, 262)]
for cx, cw, ch in cols:
    y0 = HZ - ch
    s.append(f'<rect x="{cx}" y="{y0}" width="{cw}" height="{ch}" fill="url(#steel)"/>')
    s.append(f'<rect x="{cx-3}" y="{y0-4}" width="{cw+6}" height="6" fill="#2f3741"/>')
    for k in range(6, ch, 26):
        s.append(f'<rect x="{cx-4}" y="{y0+k}" width="{cw+8}" height="2" fill="#56606c" fill-opacity="0.55"/>')
    # luz de sinalização
    s.append(f'<circle cx="{cx+cw/2}" cy="{y0-8}" r="2.6" fill="#e3b96a" fill-opacity="0.9"/>')
    s.append(f'<circle cx="{cx+cw/2}" cy="{y0-8}" r="9" fill="#e3b96a" fill-opacity="0.15"/>')
# estrutura de tubulações e escadas
s.append(f'<rect x="{gx+290}" y="{HZ-120}" width="100" height="3" fill="#3a434e"/>')
s.append(f'<rect x="{gx+290}" y="{HZ-70}" width="100" height="3" fill="#3a434e"/>')
s.append(f'<path d="M{gx+274} {HZ-80} H{gx+300} M{gx+274} {HZ-80} V{HZ-60}" stroke="#4a5460" stroke-width="4" fill="none"/>')
# prédio de processamento com janelas acesas
s.append(f'<rect x="{gx+400}" y="{HZ-74}" width="120" height="74" fill="#12161b"/>')
s.append(f'<polygon fill="#1b2027" points="{gx+396},{HZ-74} {gx+460},{HZ-96} {gx+524},{HZ-74}"/>')
for r in range(3):
    for c in range(5):
        if random.random() < 0.55:
            s.append(f'<rect x="{gx+410+c*22}" y="{HZ-62+r*18}" width="12" height="8" fill="#e3b96a" fill-opacity="{random.uniform(.25,.55):.2f}"/>')
# chaminé com vapor
s.append(f'<rect x="{gx+500}" y="{HZ-178}" width="14" height="104" fill="url(#steel)"/>')
for k, (dx, dy, r) in enumerate([(0, 0, 18), (14, -38, 26), (34, -82, 34), (60, -130, 44), (92, -182, 54)]):
    s.append(f'<circle cx="{gx+507+dx}" cy="{HZ-196+dy}" r="{r}" fill="#9a9a98" fill-opacity="{0.20-k*0.03:.2f}" filter="url(#blur6)"/>')
for cx, cw, ch in cols[::2]:
    s.append(f'<ellipse cx="{cx+cw/2+18}" cy="{HZ-ch-40}" rx="34" ry="22" fill="#9a9a98" fill-opacity="0.10" filter="url(#blur6)"/>')

# vagões-tanque ferroviários na base da usina
ry = HZ - 2
s.append(f'<line x1="40" y1="{ry+2}" x2="660" y2="{ry+2}" stroke="#3a3a36" stroke-width="2"/>')
for i in range(6):
    vx = 60 + i * 64
    s.append(f'<rect x="{vx}" y="{ry-20}" width="56" height="18" rx="9" fill="#171b20"/>')
    s.append(f'<rect x="{vx+24}" y="{ry-24}" width="8" height="5" fill="#171b20"/>')
    s.append(f'<line x1="{vx+4}" y1="{ry-12}" x2="{vx+52}" y2="{ry-12}" stroke="#c9a45c" stroke-opacity="0.18"/>')

# ---------- celeiro e moinho (lado direito) ----------
bx = 858
s.append(f'<rect x="{bx}" y="{HZ-58}" width="92" height="58" fill="#14100d"/>')
s.append(f'<polygon fill="#1c1611" points="{bx-8},{HZ-56} {bx+20},{HZ-92} {bx+72},{HZ-92} {bx+100},{HZ-56}"/>')
s.append(f'<polygon fill="none" stroke="#c9a45c" stroke-opacity="0.22" points="{bx+30},{HZ} {bx+30},{HZ-34} {bx+62},{HZ-34} {bx+62},{HZ}"/>')
s.append(f'<line x1="{bx+30}" y1="{HZ-34}" x2="{bx+62}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.18"/>')
s.append(f'<line x1="{bx+62}" y1="{HZ-34}" x2="{bx+30}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.18"/>')
s.append(f'<rect x="{bx+38}" y="{HZ-80}" width="16" height="12" fill="#e3b96a" fill-opacity="0.45"/>')
# moinho de vento (cata-vento)
mx, my = 990, HZ - 150
s.append(f'<polygon fill="none" stroke="#2c323a" stroke-width="3" points="{mx-16},{HZ} {mx},{my} {mx+16},{HZ}"/>')
for k in range(1, 5):
    yy = my + k * (HZ - my) / 5
    half = 16 * (yy - my) / (HZ - my)
    s.append(f'<line x1="{mx-half:.1f}" y1="{yy:.0f}" x2="{mx+half:.1f}" y2="{yy:.0f}" stroke="#2c323a" stroke-width="1.5"/>')
import math
for k in range(16):
    a = math.radians(k * 22.5 + 8)
    s.append(f'<line x1="{mx}" y1="{my}" x2="{mx+30*math.cos(a):.1f}" y2="{my+30*math.sin(a):.1f}" stroke="#39414b" stroke-width="3"/>')
s.append(f'<circle cx="{mx}" cy="{my}" r="31" fill="none" stroke="#39414b" stroke-width="1.5"/>')
s.append(f'<circle cx="{mx}" cy="{my}" r="4" fill="#c9a45c" fill-opacity="0.6"/>')
s.append(f'<polygon fill="#2c323a" points="{mx+4},{my-3} {mx+44},{my-12} {mx+44},{my+10} {mx+4},{my+3}"/>')

# ---------- milharal em perspectiva ----------
FB = 640  # fundo do campo (some no preto)
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{FB-HZ+40}" fill="url(#field)"/>')
vx = 760  # ponto de fuga no sol
for i in range(-30, 31):
    xb = vx + i * 70
    s.append(f'<line x1="{vx + i*1.6:.1f}" y1="{HZ+2}" x2="{xb}" y2="{FB+60}" stroke="#c9a45c" stroke-opacity="{0.05 + 0.10*(1-abs(i)/30):.3f}" stroke-width="1.1"/>')
# pés de milho: fileiras horizontais que crescem para perto
for row in range(14):
    t = row / 13
    y = HZ + 6 + (t ** 1.7) * (FB - HZ - 10)
    sc = 0.25 + t * 2.0
    step = 7 + t * 34
    x = random.uniform(-step, 0)
    op = 0.35 + 0.45 * t
    while x < W + step:
        hgt = (14 + random.uniform(-2, 3)) * sc
        col = "#2a2618" if random.random() < 0.7 else "#3a311c"
        s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+random.uniform(-1,1):.1f}" y2="{y-hgt:.1f}" stroke="{col}" stroke-opacity="{op:.2f}" stroke-width="{0.9*sc:.2f}"/>')
        # folhas
        for side in (-1, 1):
            ly = y - hgt * random.uniform(.35, .7)
            s.append(f'<path d="M{x:.1f} {ly:.1f} q{side*6*sc:.1f} {-3*sc:.1f} {side*10*sc:.1f} {2*sc:.1f}" stroke="{col}" stroke-opacity="{op:.2f}" stroke-width="{0.7*sc:.2f}" fill="none"/>')
        # pendão dourado no topo (luz do entardecer)
        if random.random() < 0.6:
            s.append(f'<line x1="{x:.1f}" y1="{y-hgt:.1f}" x2="{x:.1f}" y2="{y-hgt-3*sc:.1f}" stroke="#c9a45c" stroke-opacity="{0.25+0.3*t:.2f}" stroke-width="{0.8*sc:.2f}"/>')
        x += step * random.uniform(.8, 1.2)

# reflexo do sol na linha do horizonte
s.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.22"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
