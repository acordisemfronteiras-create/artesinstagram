"""Fundo: fachada neoclássica genérica de mármore (sem domo, telhado reto, pórtico com colunas),
escadaria larga iluminada e, no céu, uma linha dourada em degraus subindo (juros em alta),
com folhas de uma ata pairando. Sem logos nem marcas reais. Paleta escura com dourado."""
import random, sys
from pathlib import Path
random.seed(267)
W, H = 1080, 1350
HZ = 420
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b1018"/><stop offset="0.18" stop-color="#121a26"/>
 <stop offset="0.27" stop-color="#231f1c"/><stop offset="0.31" stop-color="#3a2d1c"/>
 <stop offset="0.34" stop-color="#120f0c"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.30" r="0.45">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="marble" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#3a3833"/><stop offset="1" stop-color="#1c1b19"/></linearGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#2a2824"/><stop offset="0.45" stop-color="#5a5244"/><stop offset="1" stop-color="#24221f"/></linearGradient>
<linearGradient id="win" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e8c27a" stop-opacity="0.55"/><stop offset="1" stop-color="#b8863f" stop-opacity="0.25"/></linearGradient>
<linearGradient id="line" x1="0" y1="1" x2="1" y2="0">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.15"/><stop offset="1" stop-color="#f0d08a" stop-opacity="0.95"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.315" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.37" stop-color="#0a0a0a" stop-opacity="0.8"/>
 <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.35" r="0.8">
 <stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>
<filter id="soft"><feGaussianBlur stdDeviation="10"/></filter>
<filter id="blur2"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7"/>
 <feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.05 0"/></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')
# stars
for _ in range(110):
    x, y = random.uniform(0, W), random.uniform(120, 330)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.5,1.5):.2f}" fill="#e9e1cf" fill-opacity="{random.uniform(0.15,0.6):.2f}"/>')
# moon
s.append('<circle cx="968" cy="178" r="26" fill="#efe3c4" fill-opacity="0.85"/><circle cx="980" cy="170" r="24" fill="#141c28"/>')
s.append('<circle cx="968" cy="178" r="56" fill="#efe3c4" fill-opacity="0.06" filter="url(#soft)"/>')

# floating sheets of the minutes (ata), faint
def sheet(cx, cy, w, h, rot, op):
    g = [f'<g transform="translate({cx},{cy}) rotate({rot})" opacity="{op}">',
         f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#d9cfb8" fill-opacity="0.10" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="1.2"/>']
    yy = -h/2 + 14
    g.append(f'<rect x="{-w/2+12}" y="{yy}" width="{w*0.45}" height="4" fill="#c9a45c" fill-opacity="0.7"/>')
    yy += 16
    while yy < h/2 - 10:
        ln = w - 24 - (random.random() < 0.25) * random.uniform(10, w*0.4)
        g.append(f'<rect x="{-w/2+12}" y="{yy}" width="{ln:.1f}" height="2.2" fill="#e9e1cf" fill-opacity="0.35"/>')
        yy += 9
    g.append('</g>')
    return "".join(g)
s.append(sheet(165, 180, 74, 96, -12, 0.5))
s.append(sheet(262, 150, 54, 70, 9, 0.3))
s.append(sheet(930, 262, 70, 92, 14, 0.4))

# rising stair-step line (juros em alta) across the sky
pts = []
x, y = 70, 240
steps = [(130, 0), (0, -18), (140, 0), (0, -20), (140, 0), (0, -22), (140, 0), (0, -24), (130, 0), (0, -26), (110, 0)]
pts.append((x, y))
for dx, dy in steps:
    x += dx; y += dy; pts.append((x, y))
d = "M" + " L".join(f"{a},{b}" for a, b in pts)
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="10" filter="url(#soft)"/>')
s.append(f'<path d="{d}" fill="none" stroke="url(#line)" stroke-width="3"/>')
ex, ey = pts[-1]
s.append(f'<polygon points="{ex+18},{ey} {ex},{ey-9} {ex},{ey+9}" fill="#f0d08a"/>')
for (a, b) in pts[2::2]:
    s.append(f'<circle cx="{a}" cy="{b}" r="5" fill="#f0d08a"/><circle cx="{a}" cy="{b}" r="12" fill="#c9a45c" fill-opacity="0.18"/>')

# --- neoclassical facade ---
L, R = 150, 930
top, base = 262, 392
# side wings (lower)
s.append(f'<rect x="60" y="{top+48}" width="{L-60+6}" height="{base-top-48}" fill="#191816"/>')
s.append(f'<rect x="{R-6}" y="{top+48}" width="{W-60-R+6}" height="{base-top-48}" fill="#191816"/>')
for x0, x1 in ((60, L), (R, W-60)):
    s.append(f'<line x1="{x0}" y1="{top+48}" x2="{x1}" y2="{top+48}" stroke="#c9a45c" stroke-opacity="0.3"/>')
    xx = x0 + 14
    while xx < x1 - 16:
        s.append(f'<rect x="{xx}" y="{top+70}" width="12" height="44" fill="url(#win)" fill-opacity="{random.uniform(0.25,0.6):.2f}"/>')
        xx += 24
# main block
s.append(f'<rect x="{L}" y="{top}" width="{R-L}" height="{base-top}" fill="url(#marble)"/>')
# cornice and attic
s.append(f'<rect x="{L-12}" y="{top-14}" width="{R-L+24}" height="14" fill="#4a463e"/>')
s.append(f'<rect x="{L-4}" y="{top-30}" width="{R-L+8}" height="16" fill="#2e2c28"/>')
s.append(f'<line x1="{L-12}" y1="{top}" x2="{R+12}" y2="{top}" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.5"/>')
# frieze dentils
xx = L - 8
while xx < R + 8:
    s.append(f'<rect x="{xx}" y="{top+2}" width="6" height="6" fill="#57514a"/>')
    xx += 12
# wings of main block: tall recessed windows between pilasters
PL, PR = 400, 680  # portico span
for x0, x1 in ((L+20, PL-20), (PR+20, R-20)):
    n = 5
    w = (x1 - x0) / n
    for k in range(n + 1):
        px = x0 + k * w
        s.append(f'<rect x="{px-5:.1f}" y="{top+16}" width="10" height="{base-top-28}" fill="#4b463e" fill-opacity="0.9"/>')
    for k in range(n):
        wx = x0 + k * w + 12
        lit = random.random() < 0.55
        s.append(f'<rect x="{wx:.1f}" y="{top+34}" width="{w-24:.1f}" height="{base-top-64}" fill="#0c0c0c"/>')
        if lit:
            s.append(f'<rect x="{wx:.1f}" y="{top+34}" width="{w-24:.1f}" height="{base-top-64}" fill="url(#win)" fill-opacity="{random.uniform(0.35,0.8):.2f}"/>')
        s.append(f'<line x1="{wx:.1f}" y1="{top+34+(base-top-64)/2:.1f}" x2="{wx+w-24:.1f}" y2="{top+34+(base-top-64)/2:.1f}" stroke="#2a2824" stroke-width="2"/>')
# portico: recessed and bright entrance, columns
s.append(f'<rect x="{PL}" y="{top+14}" width="{PR-PL}" height="{base-top-14}" fill="#0e0d0b"/>')
s.append(f'<rect x="{PL+30}" y="{top+40}" width="{PR-PL-60}" height="{base-top-40}" fill="#d9ad62" fill-opacity="0.22" filter="url(#soft)"/>')
s.append(f'<rect x="{(PL+PR)/2-40}" y="{base-78}" width="80" height="78" fill="#e8c27a" fill-opacity="0.45"/>')
s.append(f'<rect x="{(PL+PR)/2-40}" y="{base-78}" width="80" height="78" fill="none" stroke="#c9a45c" stroke-opacity="0.7"/>')
s.append(f'<line x1="{(PL+PR)/2}" y1="{base-78}" x2="{(PL+PR)/2}" y2="{base}" stroke="#7a5f33" stroke-width="2"/>')
ncol = 6
for k in range(ncol):
    cx = PL + 18 + k * (PR - PL - 36) / (ncol - 1)
    s.append(f'<rect x="{cx-12:.1f}" y="{top+22}" width="24" height="{base-top-26}" fill="url(#col)"/>')
    s.append(f'<rect x="{cx-17:.1f}" y="{top+14}" width="34" height="9" fill="#615a4c"/>')
    s.append(f'<rect x="{cx-16:.1f}" y="{base-6}" width="32" height="6" fill="#4d473d"/>')
    for f in (-6, 0, 6):
        s.append(f'<line x1="{cx+f:.1f}" y1="{top+26}" x2="{cx+f:.1f}" y2="{base-8}" stroke="#1d1c19" stroke-opacity="0.5"/>')
# entablature text band (blank, no names)
s.append(f'<rect x="{PL-6}" y="{top-30}" width="{PR-PL+12}" height="16" fill="#3a362f"/>')
s.append(f'<line x1="{PL+40}" y1="{top-22}" x2="{PR-40}" y2="{top-22}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="14 8"/>')

# broad stairs
for i in range(7):
    y = base + i * 7
    inset = 240 - i * 26
    s.append(f'<rect x="{PL-60-(6-inset/40)*0+ -i*26:.1f}" y="{y}" width="{PR-PL+120+i*52:.1f}" height="7" fill="{["#3a362f","#34312b","#2e2b26","#282622","#23211e","#1e1c1a","#191816"][i]}"/>')
    s.append(f'<line x1="{PL-60-i*26}" y1="{y}" x2="{PR+60+i*26}" y2="{y}" stroke="#c9a45c" stroke-opacity="{0.28-0.03*i:.2f}"/>')
# plaza
s.append(f'<rect x="0" y="{base+49}" width="{W}" height="60" fill="#0d0c0b"/>')
s.append(f'<line x1="0" y1="{base+49}" x2="{W}" y2="{base+49}" stroke="#c9a45c" stroke-opacity="0.18"/>')
# lamp posts
for lx in (PL-110, PR+110):
    s.append(f'<line x1="{lx}" y1="{base+48}" x2="{lx}" y2="{base-40}" stroke="#4a463e" stroke-width="4"/>')
    s.append(f'<rect x="{lx-9}" y="{base-58}" width="18" height="20" fill="#f0d08a" fill-opacity="0.9"/>')
    s.append(f'<circle cx="{lx}" cy="{base-48}" r="40" fill="#e8c27a" fill-opacity="0.18" filter="url(#soft)"/>')
# trees silhouettes at edges
for tx, tw in ((40, 70), (1040, 70), (95, 50), (985, 50)):
    s.append(f'<ellipse cx="{tx}" cy="{base+5}" rx="{tw}" ry="{tw*1.1}" fill="#070707"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect width="{W}" height="{H}" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
