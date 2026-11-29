"""Fundo: escadaria de 20 degraus dourados (20 trimestres de alta) e um 21º degrau
tracejado, ainda em aberto, abaixo da linha. Gera bg.svg 1080x1350."""
import random
from pathlib import Path

random.seed(29)
W, H = 1080, 1350
out = []
A = out.append

A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
A('''<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0f1520"/>
    <stop offset="0.22" stop-color="#18202c"/>
    <stop offset="0.33" stop-color="#231f1a"/>
    <stop offset="0.40" stop-color="#16130f"/>
    <stop offset="0.46" stop-color="#0a0a0a"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.62" cy="0.20" r="0.45">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="topF" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#6d5a36"/>
    <stop offset="1" stop-color="#d8b56e"/>
  </linearGradient>
  <linearGradient id="front" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#3a3122"/>
    <stop offset="1" stop-color="#121010"/>
  </linearGradient>
  <linearGradient id="side" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#211c15"/>
    <stop offset="1" stop-color="#0b0a09"/>
  </linearGradient>
  <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1a1712"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.37" stop-color="#0a0a0a" stop-opacity="0.75"/>
    <stop offset="0.41" stop-color="#0a0a0a" stop-opacity="1"/>
    <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vign" cx="0.5" cy="0.25" r="0.85">
    <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity="0.6"/>
  </radialGradient>
  <filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="11"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
  </filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

# Stars / dust
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(130, 330)
    A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.5,1.3):.2f}" fill="#e8dcc4" fill-opacity="{random.uniform(0.08,0.35):.2f}"/>')

# Faint chart grid behind the stairs (quarter ticks)
for gy in range(170, 420, 36):
    A(f'<line x1="60" y1="{gy}" x2="1020" y2="{gy}" stroke="#8796a8" stroke-opacity="0.06" stroke-width="1"/>')

# Floor plane (horizon ~ y=430)
HOR = 430
A(f'<rect x="0" y="{HOR}" width="{W}" height="{H-HOR}" fill="url(#floor)"/>')
A(f'<line x1="0" y1="{HOR}" x2="{W}" y2="{HOR}" stroke="#c9a45c" stroke-opacity="0.30" stroke-width="1.2"/>')
# perspective floor lines
for k in range(-8, 9):
    x2 = 540 + k * 150
    A(f'<line x1="{540 + k*38}" y1="{HOR}" x2="{x2}" y2="{HOR+140}" stroke="#c9a45c" stroke-opacity="0.05" stroke-width="1"/>')

# Staircase: 20 blocks rising left -> right, isometric depth
N = 20
x0, step_w = 64, 40.0
depth_dx, depth_dy = 16, -12          # back face offset
base = HOR - 6
h0, dh = 22, 10.5                     # first height, increment per step
blocks = []
for i in range(N):
    x = x0 + i * step_w
    hgt = h0 + i * dh + (3 if i % 4 == 0 else 0)
    blocks.append((x, hgt))

# soft golden glow under the top of the stairs
A(f'<ellipse cx="{x0 + N*step_w*0.8:.0f}" cy="{base-170}" rx="260" ry="110" fill="#c9a45c" fill-opacity="0.10" filter="url(#blur)"/>')

for i, (x, hgt) in enumerate(blocks):
    top = base - hgt
    w = step_w - 3
    # side (right) face
    A(f'<polygon fill="url(#side)" points="{x+w:.1f},{top:.1f} {x+w+depth_dx:.1f},{top+depth_dy:.1f} {x+w+depth_dx:.1f},{base+depth_dy:.1f} {x+w:.1f},{base:.1f}"/>')
    # front face
    A(f'<rect x="{x:.1f}" y="{top:.1f}" width="{w:.1f}" height="{hgt:.1f}" fill="url(#front)"/>')
    # top face
    op = 0.55 + 0.45 * (i / (N - 1))
    A(f'<polygon fill="url(#topF)" fill-opacity="{op:.2f}" points="{x:.1f},{top:.1f} {x+w:.1f},{top:.1f} {x+w+depth_dx:.1f},{top+depth_dy:.1f} {x+depth_dx:.1f},{top+depth_dy:.1f}"/>')
    # gold edge on front-top
    A(f'<line x1="{x:.1f}" y1="{top:.1f}" x2="{x+w:.1f}" y2="{top:.1f}" stroke="#e6c47e" stroke-opacity="{0.35+0.5*i/(N-1):.2f}" stroke-width="1.6"/>')
    # quarter tick mark on front
    A(f'<line x1="{x+w/2:.1f}" y1="{base-8}" x2="{x+w/2:.1f}" y2="{base-2}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1"/>')
    # small lit "window" slit
    if i % 2 == 0:
        A(f'<rect x="{x+w/2-1.5:.1f}" y="{top+10:.1f}" width="3" height="{max(6, hgt*0.35):.1f}" fill="#e3b96a" fill-opacity="0.18"/>')

# Year markers every 4 steps (thin vertical gold lines in the floor reflection)
for i in range(0, N, 4):
    x = x0 + i * step_w
    A(f'<line x1="{x:.1f}" y1="{base+6}" x2="{x:.1f}" y2="{base+22}" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1"/>')

# Trend line over the tops
pts = " ".join(f"{x + (step_w-3)/2 + depth_dx/2:.1f},{base - hgt + depth_dy/2 - 18:.1f}" for x, hgt in blocks)
A(f'<polyline points="{pts}" fill="none" stroke="#e6c47e" stroke-opacity="0.55" stroke-width="2" filter="url(#soft)"/>')
for x, hgt in blocks[::4] + [blocks[-1]]:
    A(f'<circle cx="{x + (step_w-3)/2 + depth_dx/2:.1f}" cy="{base - hgt + depth_dy/2 - 18:.1f}" r="3.2" fill="#e6c47e" fill-opacity="0.8"/>')

# 21st step: dashed outline, lower than the 20th (open question)
xl, hl = blocks[-1]
x21 = x0 + N * step_w + 16
h21 = hl - 75
top21 = base - h21
w = step_w - 3
dash = 'stroke="#c9a45c" stroke-width="1.8" stroke-dasharray="6 6" fill="none"'
A(f'<rect x="{x21:.1f}" y="{top21:.1f}" width="{w:.1f}" height="{h21:.1f}" {dash} stroke-opacity="0.75"/>')
A(f'<polyline points="{x21:.1f},{top21:.1f} {x21+depth_dx:.1f},{top21+depth_dy:.1f} {x21+w+depth_dx:.1f},{top21+depth_dy:.1f} {x21+w+depth_dx:.1f},{base+depth_dy:.1f}" {dash} stroke-opacity="0.55"/>')
A(f'<line x1="{x21+w:.1f}" y1="{top21:.1f}" x2="{x21+w+depth_dx:.1f}" y2="{top21+depth_dy:.1f}" {dash} stroke-opacity="0.55"/>')
# dashed continuation of trend line dipping to the 21st step
lx = xl + (step_w-3)/2 + depth_dx/2
ly = base - hl + depth_dy/2 - 18
nx = x21 + w/2 + depth_dx/2
ny = top21 + depth_dy/2 - 18
A(f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="#e6c47e" stroke-opacity="0.75" stroke-width="2" stroke-dasharray="5 5"/>')
A(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="9" fill="none" stroke="#e6c47e" stroke-opacity="0.8" stroke-width="1.6"/>')
A(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="3.5" fill="#e6c47e"/>')
A(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="22" fill="#c9a45c" fill-opacity="0.12" filter="url(#blur)"/>')

# Reflection of stairs on the polished floor
A('<g opacity="0.10" transform="translate(0,%d) scale(1,-0.35) translate(0,-%d)">' % (base, base))
for x, hgt in blocks:
    A(f'<rect x="{x:.1f}" y="{base-hgt:.1f}" width="{step_w-3:.1f}" height="{hgt:.1f}" fill="#c9a45c"/>')
A('</g>')

A('<rect width="100%" height="100%" fill="url(#fade)"/>')
A('<rect width="100%" height="100%" fill="url(#vign)"/>')
A('<rect width="100%" height="100%" filter="url(#grain)"/>')
A('</svg>')

Path(__file__).with_name("bg.svg").write_text("\n".join(out), encoding="utf-8")
print("bg.svg ok")
