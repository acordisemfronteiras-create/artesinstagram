"""Fundo: auditório escuro com telão de três painéis mostrando candles em queda e um microfone de pedestal
sob um foco de luz no palco, para o recuo da bolsa após o primeiro discurso do futuro ministro (sem marcas, sem pessoas)."""
import random, math
random.seed(112026)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="hall" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0c0e12"/><stop offset="0.25" stop-color="#14161b"/>
 <stop offset="0.33" stop-color="#1b1712"/><stop offset="0.40" stop-color="#0c0b0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="screen" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#11161d"/><stop offset="1" stop-color="#0a0d12"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#f3dca4" stop-opacity="0.20"/><stop offset="1" stop-color="#f3dca4" stop-opacity="0.02"/></linearGradient>
<radialGradient id="pool" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#e8c47a" stop-opacity="0.35"/><stop offset="1" stop-color="#e8c47a" stop-opacity="0"/></radialGradient>
<radialGradient id="glow" cx="0.5" cy="0.22" r="0.55">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#2a2a2c"/><stop offset="0.45" stop-color="#8d8778"/><stop offset="1" stop-color="#1c1c1e"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.25"/><stop offset="0.07" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.355" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.05"/></feComponentTransfer></filter>
</defs>''')
s.append('<rect width="100%" height="100%" fill="url(#hall)"/>')
s.append('<rect width="100%" height="100%" fill="url(#glow)"/>')

# side wall acoustic panels (vertical slats)
for x0, x1 in ((0, 150), (930, 1080)):
    for x in range(x0, x1, 14):
        op = 0.05 + 0.05 * random.random()
        s.append(f'<rect x="{x}" y="120" width="8" height="300" fill="#c9a45c" opacity="{op:.2f}"/>')

# video wall: 3 panels
X0, Y0, PW, PH, GAP = 172, 138, 240, 232, 8
wall_w = 3 * PW + 2 * GAP
s.append(f'<rect x="{X0-14}" y="{Y0-14}" width="{wall_w+28}" height="{PH+28}" rx="4" fill="#050608" stroke="#c9a45c" stroke-opacity="0.25"/>')
s.append(f'<rect x="{X0-30}" y="{Y0-30}" width="{wall_w+60}" height="{PH+60}" fill="#c9a45c" opacity="0.07" filter="url(#soft)"/>')
for i in range(3):
    px = X0 + i * (PW + GAP)
    s.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="url(#screen)"/>')
# grid
for gy in range(Y0 + 29, Y0 + PH, 29):
    s.append(f'<line x1="{X0}" y1="{gy}" x2="{X0+wall_w}" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.07"/>')
for gx in range(X0 + 40, X0 + wall_w, 40):
    s.append(f'<line x1="{gx}" y1="{Y0}" x2="{gx}" y2="{Y0+PH}" stroke="#c9a45c" stroke-opacity="0.05"/>')
# candles: mostly rising then a sharp drop at the end
n = 26
cw = wall_w / n
price = Y0 + PH * 0.62
pts = []
for k in range(n):
    if k < 18:
        drift = -random.uniform(2, 9)
    elif k < 20:
        drift = random.uniform(-2, 4)
    else:
        drift = random.uniform(16, 26)
    o = price; c = price + drift + random.uniform(-5, 5)
    c = max(Y0 + 22, min(Y0 + PH - 18, c))
    hi = min(o, c) - random.uniform(4, 12); lo = max(o, c) + random.uniform(4, 12)
    cx = X0 + cw * k + cw / 2
    up = c < o
    col = "#c9a45c" if up else "#b0583f"
    s.append(f'<line x1="{cx:.1f}" y1="{hi:.1f}" x2="{cx:.1f}" y2="{lo:.1f}" stroke="{col}" stroke-width="1.6" opacity="0.85"/>')
    top, h = min(o, c), max(abs(c - o), 3)
    fill = "none" if up else col
    s.append(f'<rect x="{cx-cw*0.3:.1f}" y="{top:.1f}" width="{cw*0.6:.1f}" height="{h:.1f}" fill="{fill}" stroke="{col}" stroke-width="1.6" opacity="0.9"/>')
    pts.append((cx, c)); price = c
# trend line + area
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
s.append(f'<path d="{d} L{pts[-1][0]:.1f},{Y0+PH} L{pts[0][0]:.1f},{Y0+PH} Z" fill="url(#area)"/>')
s.append(f'<path d="{d}" fill="none" stroke="#e8c47a" stroke-width="3" opacity="0.35" filter="url(#gl)"/>')
s.append(f'<path d="{d}" fill="none" stroke="#e8c47a" stroke-width="1.6" opacity="0.6"/>')
# arrow down at end
ex, ey = pts[-1]
s.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="5" fill="#b0583f"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="14" fill="#b0583f" opacity="0.25" filter="url(#gl)"/>')
# ticker strip under wall (abstract bars, no names)
ty = Y0 + PH + 22
s.append(f'<rect x="{X0-14}" y="{ty}" width="{wall_w+28}" height="22" fill="#07080a" stroke="#c9a45c" stroke-opacity="0.15"/>')
x = X0
while x < X0 + wall_w - 40:
    w = random.randint(26, 58)
    s.append(f'<rect x="{x}" y="{ty+8}" width="{w}" height="6" rx="2" fill="#8f8a82" opacity="0.35"/>')
    tri = "#b0583f" if random.random() < 0.8 else "#c9a45c"
    s.append(f'<path d="M{x+w+6},{ty+8} l8,0 l-4,7 z" fill="{tri}" opacity="0.8"/>')
    x += w + 30

# stage edge
s.append('<rect x="0" y="432" width="1080" height="3" fill="#c9a45c" opacity="0.18"/>')
s.append('<rect x="0" y="435" width="1080" height="60" fill="#0d0c0b"/>')
# spotlight cone onto the microphone (right side)
mx = 992
s.append(f'<path d="M{mx-40},0 L{mx+40},0 L{mx+120},432 L{mx-120},432 Z" fill="url(#cone)"/>')
s.append(f'<ellipse cx="{mx}" cy="436" rx="120" ry="14" fill="url(#pool)"/>')
# microphone on stand
s.append(f'<ellipse cx="{mx}" cy="432" rx="46" ry="7" fill="#1a1a1b" stroke="#8d8778" stroke-opacity="0.5"/>')
s.append(f'<rect x="{mx-3}" y="268" width="6" height="164" fill="url(#metal)"/>')
s.append(f'<rect x="{mx-6}" y="330" width="12" height="10" rx="2" fill="#3a3a3c"/>')
# boom arm and mic head tilted toward the hall
s.append(f'<g transform="translate({mx},270) rotate(-28)">'
         f'<rect x="-3" y="-60" width="6" height="62" fill="url(#metal)"/>'
         f'<rect x="-7" y="-102" width="14" height="44" rx="6" fill="#1d1d1f" stroke="#8d8778" stroke-opacity="0.6"/>'
         f'<ellipse cx="0" cy="-108" rx="13" ry="16" fill="#2a2a2c" stroke="#c9a45c" stroke-opacity="0.55"/>'
         + "".join(f'<line x1="-11" y1="{-116+j*4}" x2="11" y2="{-116+j*4}" stroke="#c9a45c" stroke-opacity="0.25"/>' for j in range(5)) +
         '</g>')
# subtle cable
s.append(f'<path d="M{mx+2},420 Q{mx+40},440 {mx+90},436" fill="none" stroke="#1f1f21" stroke-width="3"/>')
# reflection of wall on stage floor
s.append(f'<rect x="{X0}" y="440" width="{wall_w}" height="30" fill="#c9a45c" opacity="0.05" filter="url(#gl)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("ok")
