"""Fundo: lavoura em curvas de nível ao amanhecer, trator, sede com araucárias,
nuvens de chuva se afastando à esquerda (perdas climáticas) e sol nascendo à direita."""
import math, random
random.seed(161)
W, H = 1080, 1350
HZ = 420  # horizonte
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1620"/><stop offset="0.18" stop-color="#18202b"/>
 <stop offset="0.27" stop-color="#2b2a29"/><stop offset="0.31" stop-color="#4a3a24"/>
 <stop offset="0.33" stop-color="#1a1610"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.74" cy="0.31" r="0.32">
 <stop offset="0" stop-color="#e2be74" stop-opacity="0.55"/><stop offset="0.25" stop-color="#c9a45c" stop-opacity="0.18"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="field" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2318"/><stop offset="0.35" stop-color="#16130e"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="cloud" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#3a414b"/><stop offset="1" stop-color="#1c2129"/></linearGradient>
<linearGradient id="rain" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#8a97a8" stop-opacity="0.35"/><stop offset="1" stop-color="#8a97a8" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="2.2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>''')
# estrelas fracas no alto à direita
for _ in range(45):
    x, y = random.uniform(420, 1060), random.uniform(20, 200)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.4):.1f}" fill="#efe6d6" opacity="{random.uniform(.15,.5):.2f}"/>')
s.append('<rect width="100%" height="100%" fill="url(#sun)"/>')
# sol nascendo
s.append(f'<circle cx="800" cy="{HZ+6}" r="46" fill="#d9b468" opacity="0.85"/>')
for i in range(14):
    a = math.radians(200 + i * 10)
    x1, y1 = 800 + 70*math.cos(a), HZ + 6 + 70*math.sin(a)
    x2, y2 = 800 + 190*math.cos(a), HZ + 6 + 190*math.sin(a)
    s.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#c9a45c" stroke-width="1.2" opacity="0.22"/>')
# nuvens de chuva à esquerda, com cortinas de chuva
def cloud(cx, cy, sc, op):
    parts = [(-90,10,60),(-40,-18,62),(20,-28,70),(80,-6,58),(120,12,44),(-130,18,40)]
    g = [f'<g opacity="{op}">']
    for dx, dy, r in parts:
        g.append(f'<circle cx="{cx+dx*sc:.0f}" cy="{cy+dy*sc:.0f}" r="{r*sc:.0f}" fill="url(#cloud)"/>')
    g.append(f'<rect x="{cx-140*sc:.0f}" y="{cy+5*sc:.0f}" width="{270*sc:.0f}" height="{40*sc:.0f}" rx="{20*sc:.0f}" fill="#1e232b"/>')
    g.append('</g>')
    return "".join(g)
# chuva (antes das nuvens)
for _ in range(110):
    x = random.uniform(30, 420); y = random.uniform(255, 330)
    L = random.uniform(40, 120)
    s.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x-14:.0f}" y2="{y+L:.0f}" stroke="#9aa6b5" stroke-width="1" opacity="{random.uniform(.08,.25):.2f}"/>')
s.append(cloud(60, 195, 0.7, 0.55))
s.append(cloud(380, 205, 0.75, 0.75))
s.append(cloud(180, 245, 1.05, 0.95))
# borda dourada das nuvens (luz do sol)
s.append('<path d="M250 195 q40 -30 90 -10 q30 -20 70 0" fill="none" stroke="#c9a45c" stroke-width="1.5" opacity="0.35"/>')
# colinas ao fundo
def hill(y0, amp, col, op, seed):
    random.seed(seed)
    pts = [f"M0 {y0}"]
    for x in range(0, W+40, 40):
        y = y0 - amp*math.sin(x/170 + seed) - random.uniform(0, amp*0.3)
        pts.append(f"L{x} {y:.0f}")
    pts.append(f"L{W} {HZ+40} L0 {HZ+40} Z")
    return f'<path d="{" ".join(pts)}" fill="{col}" opacity="{op}"/>'
s.append(hill(HZ-6, 16, "#1d1a16", 1, 2))
# araucárias e sede (silhueta) à esquerda do sol
def araucaria(x, base, h):
    g = [f'<line x1="{x}" y1="{base}" x2="{x}" y2="{base-h}" stroke="#0d0c0a" stroke-width="{max(2,h/40):.1f}"/>']
    for k in range(5):
        yy = base - h + k*h*0.09
        wdt = h*0.22 + k*h*0.07
        g.append(f'<path d="M{x-wdt:.0f} {yy+8:.0f} Q{x} {yy-14:.0f} {x+wdt:.0f} {yy+8:.0f} Q{x} {yy-2:.0f} {x-wdt:.0f} {yy+8:.0f}Z" fill="#0d0c0a"/>')
    return "".join(g)
for x, h in [(560, 120), (612, 92), (948, 135), (1005, 100), (470, 70)]:
    s.append(araucaria(x, HZ+2, h))
# casa
s.append(f'<path d="M640 {HZ+2} V{HZ-36} L672 {HZ-58} L704 {HZ-36} V{HZ+2} Z" fill="#0e0d0b"/>')
s.append(f'<rect x="664" y="{HZ-26}" width="12" height="12" fill="#d9b468" opacity="0.85"/>')
s.append(f'<path d="M704 {HZ+2} V{HZ-24} H760 V{HZ+2} Z" fill="#0e0d0b"/>')
# lavoura em curvas de nível
s.append(f'<path d="M0 {HZ} H{W} V{H} H0 Z" fill="url(#field)"/>')
for i in range(26):
    t = i / 25
    y = HZ + 6 + (t**1.7) * 330
    amp = 4 + t * 26
    op = 0.10 + 0.25 * (1 - t)
    d = f"M-20 {y:.0f} C 300 {y-amp:.0f}, 620 {y+amp*1.3:.0f}, 1100 {y-amp*0.4:.0f}"
    col = "#c9a45c" if i % 4 == 0 else "#6d5b3c"
    s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{1+t*1.6:.1f}" opacity="{op:.2f}"/>')
# brotos de plantio próximos ao horizonte
random.seed(9)
for _ in range(160):
    x = random.uniform(0, W); y = random.uniform(HZ+8, HZ+90)
    hh = 2 + (y-HZ)/22
    s.append(f'<path d="M{x:.0f} {y:.0f} l-{hh*0.5:.1f} -{hh:.1f} M{x:.0f} {y:.0f} l{hh*0.5:.1f} -{hh:.1f}" stroke="#8a7448" stroke-width="1" opacity="0.35"/>')
# trator (silhueta) na faixa da lavoura, à direita
tx, ty = 840, HZ + 42
s.append(f'''<g fill="#0c0b09" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.2">
 <path d="M{tx-70} {ty-8} H{tx+18} V{ty-30} H{tx-40} L{tx-58} {ty-20} H{tx-70} Z"/>
 <path d="M{tx+2} {ty-30} V{ty-78} H{tx+52} L{tx+58} {ty-30} Z"/>
 <rect x="{tx-50}" y="{ty-50}" width="5" height="22"/>
 <circle cx="{tx+30}" cy="{ty-4}" r="30"/><circle cx="{tx+30}" cy="{ty-4}" r="12" fill="#1d1912"/>
 <circle cx="{tx-48}" cy="{ty+6}" r="18"/><circle cx="{tx-48}" cy="{ty+6}" r="7" fill="#1d1912"/>
</g>''')
s.append(f'<path d="M{tx+8} {ty-72} H{tx+46} L{tx+50} {ty-36} H{tx+8} Z" fill="#d9b468" opacity="0.18"/>')
# implemento (plantadeira) atrás do trator
s.append(f'<g fill="#0c0b09" stroke="#c9a45c" stroke-opacity="0.25"><rect x="{tx-200}" y="{ty-16}" width="110" height="16"/>'
         f'<line x1="{tx-90}" y1="{ty-8}" x2="{tx-70}" y2="{ty-8}" stroke="#0c0b09" stroke-width="4"/>'
         + "".join(f'<line x1="{tx-195+k*18}" y1="{ty}" x2="{tx-199+k*18}" y2="{ty+12}" stroke-width="2"/>' for k in range(7)) + '</g>')
# poeira dourada atrás
for _ in range(40):
    x = random.uniform(tx-330, tx-190); y = random.uniform(ty-22, ty+6)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1,3):.1f}" fill="#c9a45c" opacity="{random.uniform(.05,.2):.2f}"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("ok")
