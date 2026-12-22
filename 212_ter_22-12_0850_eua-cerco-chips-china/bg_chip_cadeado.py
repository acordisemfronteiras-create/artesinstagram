"""Fundo: chip de IA visto de cima sobre uma placa de circuito, com um wafer de
silício ao fundo e um cadeado dourado sobre o núcleo (restrição à exportação).
Trilhas do circuito correm até as bordas e são interrompidas por uma barreira
vertical de luz. Gera bg.svg (1080x1350)."""
import random, math
from pathlib import Path

random.seed(2212)
W, H = 1080, 1350
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
o.append('''<defs>
<linearGradient id="room" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0c1219"/><stop offset=".28" stop-color="#111821"/>
 <stop offset=".40" stop-color="#14130f"/><stop offset=".52" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5">
 <stop offset="0" stop-color="#c9a45c" stop-opacity=".30"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="wafer" cx=".45" cy=".4" r=".7">
 <stop offset="0" stop-color="#2a3442"/><stop offset=".6" stop-color="#18202b"/>
 <stop offset="1" stop-color="#10151c"/></radialGradient>
<linearGradient id="pkg" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#22262c"/><stop offset=".5" stop-color="#16191d"/>
 <stop offset="1" stop-color="#0f1114"/></linearGradient>
<linearGradient id="die" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#3a3326"/><stop offset=".5" stop-color="#241f17"/>
 <stop offset="1" stop-color="#17140f"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e8cc8a"/><stop offset=".5" stop-color="#c9a45c"/>
 <stop offset="1" stop-color="#8a6d33"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0"/>
 <stop offset=".5" stop-color="#e8cc8a" stop-opacity=".55"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="blur2"><feGaussianBlur stdDeviation="2"/></filter>
<clipPath id="wclip"><circle cx="540" cy="250" r="330"/></clipPath>
</defs>''')
o.append(f'<rect width="{W}" height="{H}" fill="url(#room)"/>')

# fine PCB grid
for x in range(0, W, 30):
    o.append(f'<rect x="{x}" y="0" width="1" height="470" fill="#1b2430" opacity=".35"/>')
for y in range(0, 470, 30):
    o.append(f'<rect x="0" y="{y}" width="{W}" height="1" fill="#1b2430" opacity=".35"/>')

o.append('<g transform="translate(0,48)">')
# wafer behind the chip
o.append('<circle cx="540" cy="250" r="330" fill="url(#wafer)" opacity=".75"/>')
g = ['<g clip-path="url(#wclip)" opacity=".55">']
for x in range(200, 900, 46):
    for y in range(-90, 600, 46):
        if (x-540)**2 + (y-250)**2 < 318**2:
            shade = random.choice(["#2c3848", "#263140", "#324052", "#2a2f38"])
            g.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="{shade}" stroke="#3b4a5e" stroke-width=".8"/>')
g.append('</g>')
o += g
o.append('<circle cx="540" cy="250" r="330" fill="none" stroke="#4a5a70" stroke-width="2" opacity=".6"/>')
o.append('<path d="M 525 580 L 540 566 L 555 580" fill="none" stroke="#4a5a70" stroke-width="2" opacity=".6"/>')

# circuit traces from chip edges out to borders
cx, cy = 540, 250
traces = []
def trace(pts, w=2.2, col="#c9a45c", op=.55):
    d = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>')
    x, y = pts[-1]
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#0c1219" stroke="{col}" stroke-width="2" opacity="{op}"/>')

for i in range(9):
    y = 140 + i * 28
    # left side
    bend = 330 - random.randint(0, 60)
    y2 = y + random.choice([-40, -20, 20, 40])
    trace([(390, y), (bend, y), (bend - 40, y2), (random.randint(20, 120), y2)], op=.35 + random.random() * .3)
    # right side
    bend = 750 + random.randint(0, 60)
    y2 = y + random.choice([-40, -20, 20, 40])
    trace([(690, y), (bend, y), (bend + 40, y2), (random.randint(960, 1060), y2)], op=.35 + random.random() * .3)
for i in range(7):
    x = 440 + i * 33
    x2 = 540 + (x - 540) * .55
    trace([(x, 100), (x, 82), (x2, 58), (x2, 30)], op=.3 + random.random() * .25)
    x2 = x + random.choice([-60, -30, 30, 60])
    trace([(x, 400), (x, 425), (x2, 455), (x2, 470)], op=.25 + random.random() * .2)

# barrier beams: vertical light walls cutting the traces on both sides
for bx in (215, 865):
    o.append(f'<rect x="{bx-26}" y="90" width="52" height="340" fill="url(#beam)" filter="url(#blur6)"/>')
    o.append(f'<rect x="{bx-1}" y="90" width="2" height="340" fill="#e8cc8a" opacity=".7"/>')
    for yy in range(104, 420, 34):
        o.append(f'<rect x="{bx-7}" y="{yy}" width="14" height="3" fill="#e8cc8a" opacity=".55"/>')

# chip glow
o.append('<ellipse cx="540" cy="250" rx="260" ry="200" fill="url(#glow)"/>')
# package shadow + body
o.append('<rect x="378" y="98" width="324" height="324" rx="14" fill="#000" opacity=".55" filter="url(#blur6)"/>')
o.append('<rect x="390" y="100" width="300" height="300" rx="12" fill="url(#pkg)" stroke="#3a3f47" stroke-width="2"/>')
# pins
for i in range(14):
    p = 112 + i * 20.5
    q = 403 + i * 20.5
    for (x, y, w, h) in [(q, 88, 8, 14), (q, 398, 8, 14), (378, p, 14, 8), (688, p, 14, 8)]:
        o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" rx="1.5" fill="url(#gold)" opacity=".9"/>')
# heat spreader / die
o.append('<rect x="430" y="140" width="220" height="220" rx="6" fill="url(#die)" stroke="#c9a45c" stroke-width="1.6" opacity=".95"/>')
# die micro-structure
for i in range(10):
    for j in range(10):
        if random.random() < .8:
            op = .10 + random.random() * .22
            o.append(f'<rect x="{442+i*20}" y="{152+j*20}" width="16" height="16" fill="#c9a45c" opacity="{op:.2f}"/>')
o.append('<rect x="396" y="106" width="22" height="22" rx="3" fill="none" stroke="#c9a45c" stroke-width="1.5" opacity=".6"/>')
o.append('<circle cx="407" cy="117" r="4" fill="#c9a45c" opacity=".6"/>')

# padlock over the die
lx, ly = 540, 262
o.append(f'<ellipse cx="{lx}" cy="{ly+18}" rx="70" ry="66" fill="#0a0a0a" opacity=".55" filter="url(#blur6)"/>')
o.append(f'<path d="M {lx-34} {ly-8} L {lx-34} {ly-40} A 34 34 0 0 1 {lx+34} {ly-40} L {lx+34} {ly-8}" fill="none" stroke="url(#gold)" stroke-width="14" stroke-linecap="round"/>')
o.append(f'<rect x="{lx-56}" y="{ly-12}" width="112" height="88" rx="12" fill="url(#gold)"/>')
o.append(f'<rect x="{lx-56}" y="{ly-12}" width="112" height="10" rx="5" fill="#f3dca2" opacity=".6"/>')
o.append(f'<circle cx="{lx}" cy="{ly+22}" r="11" fill="#1a160f"/>')
o.append(f'<rect x="{lx-4}" y="{ly+26}" width="8" height="24" rx="3" fill="#1a160f"/>')

# small sparks / particles
for _ in range(60):
    x = random.randint(0, W); y = random.randint(130, 440)
    r = random.random() * 1.6 + .4
    o.append(f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="#e8cc8a" opacity="{random.random()*.5+.1:.2f}"/>')

o.append('</g>')
# fade to black
o.append(f'<rect x="0" y="400" width="{W}" height="160" fill="url(#fade)"/>')
o.append(f'<rect x="0" y="560" width="{W}" height="{H-560}" fill="#0a0a0a"/>')
o.append('</svg>')
Path("bg.svg").write_text("\n".join(o))
print("bg.svg ok")
