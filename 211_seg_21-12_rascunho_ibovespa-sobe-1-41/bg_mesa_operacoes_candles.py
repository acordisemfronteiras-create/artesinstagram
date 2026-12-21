"""Fundo: mesa de operações vista de frente, com três monitores de candles
em alta no último pregão e um painel de cotações corrido no alto, sob luzes
de fim de ano. Gera bg.svg (1080x1350)."""
import random
from pathlib import Path

random.seed(2112)
W, H = 1080, 1350
o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
o.append('''<defs>
<linearGradient id="room" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f141c"/><stop offset=".30" stop-color="#151b24"/>
 <stop offset=".46" stop-color="#1a1714"/><stop offset=".56" stop-color="#0c0c0c"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="scr" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d131b"/><stop offset="1" stop-color="#080b10"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".42" r=".5">
 <stop offset="0" stop-color="#c9a45c" stop-opacity=".22"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2520"/><stop offset=".35" stop-color="#15120f"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="soft"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
</defs>''')
o.append(f'<rect width="{W}" height="{H}" fill="url(#room)"/>')
o.append(f'<ellipse cx="540" cy="250" rx="560" ry="260" fill="url(#glow)"/>')

# back wall panels (vertical slats)
for i in range(0, W, 54):
    o.append(f'<rect x="{i}" y="0" width="1" height="470" fill="#1f2630" opacity=".5"/>')

# string of warm lights across the top (fim de ano), catenary
import math
for k in range(2):
    y0 = 6 + k * 14
    pts = []
    for i in range(0, 41):
        x = i * W / 40
        y = y0 + 16 * math.sin(math.pi * ((x % 540) / 540))
        pts.append((x, y))
    o.append('<polyline fill="none" stroke="#2c2a26" stroke-width="1.2" points="' +
             " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + '"/>')
    for idx, (x, y) in enumerate(pts):
        if idx % 2 == k % 2:
            continue
        r = 3.2 + random.random() * 1.4
        o.append(f'<circle cx="{x:.0f}" cy="{y+5:.0f}" r="{r*3:.1f}" fill="#e6c27a" opacity=".10" filter="url(#soft)"/>')
        o.append(f'<circle cx="{x:.0f}" cy="{y+5:.0f}" r="{r:.1f}" fill="#f0d08f" opacity=".85"/>')

# ticker band
ty = 132
o.append(f'<rect x="0" y="{ty}" width="{W}" height="40" fill="#07090c" opacity=".92"/>')
o.append(f'<rect x="0" y="{ty}" width="{W}" height="1" fill="#c9a45c" opacity=".35"/>')
o.append(f'<rect x="0" y="{ty+39}" width="{W}" height="1" fill="#c9a45c" opacity=".35"/>')
x = -20
while x < W:
    w = random.randint(70, 110)
    up = random.random() < 0.88
    col = "#c9a45c" if up else "#7a6f63"
    # pseudo letters as small blocks
    for j in range(4):
        o.append(f'<rect x="{x+j*11}" y="{ty+14}" width="8" height="12" fill="#6f7782" opacity=".75"/>')
    tri = (f'{x+50},{ty+26} {x+56},{ty+15} {x+62},{ty+26}' if up else
           f'{x+50},{ty+15} {x+56},{ty+26} {x+62},{ty+15}')
    o.append(f'<polygon points="{tri}" fill="{col}"/>')
    for j in range(3):
        o.append(f'<rect x="{x+68+j*9}" y="{ty+14}" width="6" height="12" fill="{col}" opacity=".85"/>')
    x += w + 40

# monitors
def monitor(cx, top, w, h, seed, big=False):
    rnd = random.Random(seed)
    x0 = cx - w / 2
    o.append(f'<rect x="{x0-10}" y="{top-10}" width="{w+20}" height="{h+20}" rx="6" fill="#1c1f24"/>')
    o.append(f'<rect x="{x0}" y="{top}" width="{w}" height="{h}" fill="url(#scr)"/>')
    # grid
    for gy in range(1, 5):
        yy = top + gy * h / 5
        o.append(f'<line x1="{x0}" y1="{yy:.0f}" x2="{x0+w}" y2="{yy:.0f}" stroke="#1d2631" stroke-width="1"/>')
    for gx in range(1, 7):
        xx = x0 + gx * w / 7
        o.append(f'<line x1="{xx:.0f}" y1="{top}" x2="{xx:.0f}" y2="{top+h}" stroke="#161e28" stroke-width="1"/>')
    # candles: sideways/down then strong up at the end
    n = 16 if big else 12
    cw = w / (n + 2)
    level = 0.45
    path = []
    for i in range(n):
        if i < n - 4:
            d = rnd.uniform(-0.07, 0.05)
        elif i < n - 1:
            d = rnd.uniform(0.0, 0.06)
        else:
            d = 0.20
        o_ = level; c_ = min(0.92, max(0.08, level + d))
        hi = max(o_, c_) + rnd.uniform(0.01, 0.05); lo = min(o_, c_) - rnd.uniform(0.01, 0.05)
        X = x0 + cw * (i + 1.2)
        def Y(v): return top + h * (1 - v)
        upc = c_ >= o_
        last = i == n - 1
        col = "#e3bf72" if (upc and last) else ("#a8894f" if upc else "#5b5f66")
        o.append(f'<line x1="{X+cw*0.32:.1f}" y1="{Y(hi):.1f}" x2="{X+cw*0.32:.1f}" y2="{Y(lo):.1f}" stroke="{col}" stroke-width="1.5"/>')
        o.append(f'<rect x="{X:.1f}" y="{Y(max(o_,c_)):.1f}" width="{cw*0.64:.1f}" height="{max(2,h*abs(c_-o_)):.1f}" fill="{col}"/>')
        if last:
            o.append(f'<rect x="{X-4:.1f}" y="{Y(max(o_,c_))-4:.1f}" width="{cw*0.64+8:.1f}" height="{h*abs(c_-o_)+8:.1f}" fill="#e3bf72" opacity=".25" filter="url(#soft)"/>')
        path.append((X + cw * 0.32, Y((o_ + c_) / 2)))
        level = c_
    o.append('<polyline fill="none" stroke="#c9a45c" stroke-opacity=".35" stroke-width="1.5" points="' +
             " ".join(f"{a:.0f},{b:.0f}" for a, b in path) + '"/>')
    # small header bar
    o.append(f'<rect x="{x0+12}" y="{top+10}" width="{w*0.22:.0f}" height="8" fill="#3a4250"/>')
    o.append(f'<rect x="{x0+w-60}" y="{top+10}" width="44" height="8" fill="#c9a45c" opacity=".8"/>')
    # glare
    o.append(f'<polygon points="{x0},{top} {x0+w*0.35:.0f},{top} {x0},{top+h*0.6:.0f}" fill="#ffffff" opacity=".025"/>')
    # stand
    o.append(f'<rect x="{cx-8}" y="{top+h+10}" width="16" height="34" fill="#16181c"/>')
    o.append(f'<rect x="{cx-46}" y="{top+h+42}" width="92" height="6" rx="3" fill="#1d2025"/>')

monitor(540, 200, 380, 210, 5, big=True)
monitor(230, 222, 250, 166, 9)
monitor(850, 222, 250, 166, 13)

# screen glow reflection on desk
o.append('<ellipse cx="540" cy="470" rx="460" ry="40" fill="#c9a45c" opacity=".10" filter="url(#blur8)"/>')
# desk
o.append(f'<polygon points="0,455 {W},455 {W},720 0,720" fill="url(#desk)"/>')
o.append(f'<rect x="0" y="455" width="{W}" height="2" fill="#4a3f30" opacity=".8"/>')
# keyboards and objects on desk
for kx in (170, 470, 790):
    o.append(f'<polygon points="{kx},478 {kx+130},478 {kx+140},498 {kx-10},498" fill="#191b1f"/>')
    for r in range(3):
        o.append(f'<line x1="{kx-4+r*2}" y1="{483+r*5}" x2="{kx+134-r*2}" y2="{483+r*5}" stroke="#262a30" stroke-width="1.5" stroke-dasharray="6 3"/>')
# coffee cup and phone
o.append('<rect x="660" y="470" width="26" height="30" rx="3" fill="#1e1b18"/><ellipse cx="673" cy="470" rx="13" ry="3" fill="#2b2620"/>')
o.append('<rect x="352" y="486" width="56" height="10" rx="3" fill="#121418" stroke="#2a2d33"/>')

o.append(f'<rect x="0" y="430" width="{W}" height="300" fill="url(#fade)"/>')
o.append(f'<rect x="0" y="700" width="{W}" height="{H-700}" fill="#0a0a0a"/>')
o.append('</svg>')
Path(__file__).with_name("bg.svg").write_text("\n".join(o))
print("ok")
