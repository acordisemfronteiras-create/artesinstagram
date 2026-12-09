"""Fundo: mar calmo ao anoitecer com uma grande âncora suspensa por corrente dourada,
tocando a linha d'água (juros 'ancorados'), ondulações e reflexo. Sem marcas."""
import math, random
random.seed(164)
W, H = 1080, 1350
HZ = 405
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0c121b"/><stop offset="0.18" stop-color="#162030"/>
 <stop offset="0.27" stop-color="#2d2b2a"/><stop offset="0.30" stop-color="#4b3a22"/>
 <stop offset="0.302" stop-color="#16140f"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.30" cy="0.30" r="0.35">
 <stop offset="0" stop-color="#e2be74" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1a1813"/><stop offset="0.45" stop-color="#3a3224"/><stop offset="0.55" stop-color="#5b4a2c"/><stop offset="1" stop-color="#14120e"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="11"/>
 <feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(130, 330)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.5,1.3):.1f}" fill="#efe6d6" opacity="{random.uniform(.1,.4):.2f}"/>')
# sol se pondo à esquerda
s.append(f'<circle cx="320" cy="{HZ+4}" r="40" fill="#d9b468" opacity="0.8"/>')
# nuvens finas
for y, x1, x2, op in [(300, 60, 420, .18), (318, 150, 520, .12), (270, 620, 980, .10)]:
    s.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#c9a45c" stroke-width="3" opacity="{op}" stroke-linecap="round"/>')
# mar
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="#0e0d0b"/>')
for i in range(30):
    t = i / 29
    y = HZ + 3 + t**1.6 * 150
    for _ in range(3 + int(t*5)):
        cx = random.uniform(0, W); L = random.uniform(20, 90) * (0.5 + t)
        s.append(f'<line x1="{cx-L/2:.0f}" y1="{y:.0f}" x2="{cx+L/2:.0f}" y2="{y:.0f}" stroke="#8f8a82" stroke-width="{0.8+t:.1f}" opacity="{0.08+0.06*(1-t):.2f}"/>')
# reflexo do sol
for i in range(16):
    y = HZ + 6 + i * 6
    w = 70 - i * 3 + random.uniform(-10, 10)
    s.append(f'<line x1="{320-w/2:.0f}" y1="{y}" x2="{320+w/2:.0f}" y2="{y}" stroke="#d9b468" stroke-width="2" opacity="{0.5-i*0.028:.2f}"/>')
# corrente dourada descendo do topo até a âncora
AX, AY = 730, 168   # topo do anel da âncora
y = 0; k = 0
while y < AY - 12:
    if k % 2 == 0:
        s.append(f'<ellipse cx="{AX}" cy="{y+11}" rx="7" ry="13" fill="none" stroke="#c9a45c" stroke-width="4" opacity="0.9"/>')
    else:
        s.append(f'<line x1="{AX}" y1="{y+1}" x2="{AX}" y2="{y+21}" stroke="#a8884b" stroke-width="5" opacity="0.9"/>')
    y += 19; k += 1
# âncora
g = []
g.append(f'<circle cx="{AX}" cy="{AY+10}" r="16" fill="none" stroke="url(#metal)" stroke-width="9"/>')
g.append(f'<rect x="{AX-62}" y="{AY+30}" width="124" height="14" rx="7" fill="url(#metal)"/>')  # cepo
g.append(f'<rect x="{AX-9}" y="{AY+24}" width="18" height="178" fill="url(#metal)"/>')         # haste
arm = f'M{AX-110} {AY+150} Q{AX-95} {AY+215} {AX} {AY+218} Q{AX+95} {AY+215} {AX+110} {AY+150}'
g.append(f'<path d="{arm}" fill="none" stroke="url(#metal)" stroke-width="16" stroke-linecap="round"/>')
for sgn in (-1, 1):
    x0 = AX + sgn*110
    g.append(f'<path d="M{x0-sgn*2} {AY+136} L{x0+sgn*16} {AY+158} L{x0-sgn*14} {AY+162} Z" fill="#4a3d26"/>')
s.append(f'<ellipse cx="{AX}" cy="{AY+120}" rx="140" ry="120" fill="#c9a45c" opacity="0.10" filter="url(#blur)"/>')
s.append("".join(g))
# contorno de luz
s.append(f'<path d="{arm}" fill="none" stroke="#e2be74" stroke-width="1.5" opacity="0.5" transform="translate(0,-6)"/>')
s.append(f'<line x1="{AX-5}" y1="{AY+30}" x2="{AX-5}" y2="{AY+200}" stroke="#e2be74" stroke-width="1.2" opacity="0.45"/>')
# âncora toca a água: anéis de ondulação
for r, op in [(60, .35), (110, .22), (170, .13), (240, .07)]:
    s.append(f'<ellipse cx="{AX}" cy="{AY+226}" rx="{r}" ry="{r*0.12:.0f}" fill="none" stroke="#c9a45c" stroke-width="1.4" opacity="{op}"/>')
# reflexo da âncora
s.append(f'<g opacity="0.12" transform="translate(0,{2*(AY+226)}) scale(1,-1)">' + "".join(g) + '</g>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/><rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
