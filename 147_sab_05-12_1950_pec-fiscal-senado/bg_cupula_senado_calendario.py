"""Fundo 1080x1350: cúpula do Senado (vista próxima, à noite) com a pasta
lacrada da PEC sobre a mesa e uma folha de calendário marcando segunda, 7."""
import random, math, sys
from pathlib import Path
random.seed(512)
W, H = 1080, 1350
HZ = 430
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
o.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0f18"/><stop offset="0.16" stop-color="#121a27"/>
 <stop offset="0.26" stop-color="#232634"/><stop offset="0.31" stop-color="#3f3022"/>
 <stop offset="0.345" stop-color="#1a140d"/><stop offset="0.41" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.66" cy="0.27" r="0.34">
 <stop offset="0" stop-color="#e0b56a" stop-opacity="0.26"/><stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.07"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="dome" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#0f1319"/><stop offset="0.32" stop-color="#2b3140"/>
 <stop offset="0.55" stop-color="#3a3f4c"/><stop offset="0.8" stop-color="#1b1f28"/><stop offset="1" stop-color="#0c0f14"/></linearGradient>
<linearGradient id="domeLight" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e3c27e" stop-opacity="0.0"/><stop offset="1" stop-color="#e3c27e" stop-opacity="0.22"/></linearGradient>
<linearGradient id="slab" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2f3a"/><stop offset="1" stop-color="#14171d"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1d1a16"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="folder" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#3b2c17"/><stop offset="0.5" stop-color="#5a4321"/><stop offset="1" stop-color="#2a1e0f"/></linearGradient>
<linearGradient id="paper" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#efe6d6"/><stop offset="1" stop-color="#c9bfae"/></linearGradient>
<radialGradient id="seal" cx="0.4" cy="0.35" r="0.7">
 <stop offset="0" stop-color="#f0cf8a"/><stop offset="0.6" stop-color="#c9a45c"/><stop offset="1" stop-color="#7a5c2a"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.4"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.385" stop-color="#0a0a0a" stop-opacity="0.82"/>
 <stop offset="0.44" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="shadow"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#000" flood-opacity="0.7"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

# estrelas
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    r = random.choice([0.6, 0.8, 1.0, 1.3])
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#efe6d6" opacity="{random.uniform(.15,.55):.2f}"/>')
# lua fina
o.append('<circle cx="955" cy="200" r="24" fill="#efe6d6" opacity="0.85"/><circle cx="965" cy="193" r="22" fill="#151c29"/>')

# horizonte distante: silhueta baixa de prédios ministeriais (blocos repetidos)
x = 0
while x < W:
    w = random.randint(36, 58); h = random.choice([14, 18, 22, 16])
    o.append(f'<rect x="{x}" y="{HZ-h}" width="{w-6}" height="{h}" fill="#0b0e13"/>')
    for wy in range(HZ-h+4, HZ-2, 5):
        if random.random() < 0.35:
            o.append(f'<rect x="{x+random.randint(2,w-14)}" y="{wy}" width="5" height="1.6" fill="#e3c27e" opacity="0.35"/>')
    x += w

# plataforma / laje horizontal do Congresso
o.append(f'<rect x="300" y="{HZ-34}" width="780" height="34" fill="url(#slab)"/>')
o.append(f'<rect x="300" y="{HZ-34}" width="780" height="2" fill="#e3c27e" opacity="0.35"/>')
for i in range(26):
    xx = 312 + i*30
    o.append(f'<rect x="{xx}" y="{HZ-26}" width="16" height="3" fill="#e3c27e" opacity="{random.uniform(.15,.45):.2f}"/>')

# cúpula (Senado): calota convexa, vista de perto
cx, base = 700, HZ-34
rx, ry = 250, 150
o.append(f'<ellipse cx="{cx}" cy="{base}" rx="{rx+40}" ry="40" fill="#e0b56a" opacity="0.10" filter="url(#blur)"/>')
o.append(f'<path d="M{cx-rx},{base} A{rx},{ry} 0 0 1 {cx+rx},{base} Z" fill="url(#dome)"/>')
o.append(f'<path d="M{cx-rx},{base} A{rx},{ry} 0 0 1 {cx+rx},{base} Z" fill="url(#domeLight)"/>')
# meridianos e paralelos sutis na cúpula
for k in range(1, 8):
    f = k/8
    xk = cx - rx + 2*rx*f
    # meridiano como elipse parcial
    rxk = abs(xk - cx)
    sweep = 1 if xk > cx else 0
    o.append(f'<path d="M{cx},{base-ry} A{rxk:.1f},{ry} 0 0 {sweep} {xk:.1f},{base}" fill="none" stroke="#c9a45c" stroke-opacity="0.13" stroke-width="1.2"/>')
for k in range(1, 4):
    yk = base - ry*k/4
    half = rx*math.sqrt(1-(k/4)**2)
    o.append(f'<line x1="{cx-half:.1f}" y1="{yk:.1f}" x2="{cx+half:.1f}" y2="{yk:.1f}" stroke="#c9a45c" stroke-opacity="0.10" stroke-width="1"/>')
# contorno dourado
o.append(f'<path d="M{cx-rx},{base} A{rx},{ry} 0 0 1 {cx+rx},{base}" fill="none" stroke="#e3c27e" stroke-opacity="0.55" stroke-width="2"/>')
# reflexo de luz na cúpula
o.append(f'<path d="M{cx-150},{base-90} A{rx},{ry} 0 0 1 {cx-40},{base-142}" fill="none" stroke="#f0cf8a" stroke-opacity="0.35" stroke-width="5" stroke-linecap="round"/>')

# espelho d'água à frente
o.append(f'<rect x="0" y="{HZ}" width="{W}" height="90" fill="url(#water)"/>')
o.append(f'<path d="M{cx-rx},{HZ+2} A{rx},{ry*0.45} 0 0 0 {cx+rx},{HZ+2} Z" fill="#c9a45c" opacity="0.07"/>')
for i in range(18):
    y = HZ + 6 + i*4.5
    w = random.randint(60, 240)
    xx = cx - w/2 + random.randint(-60, 60)
    o.append(f'<rect x="{xx:.0f}" y="{y:.0f}" width="{w}" height="1.4" fill="#e3c27e" opacity="{max(0.04, 0.22 - i*0.011):.2f}"/>')

# folha de calendário (esquerda, flutuando sobre o céu)
calx, caly, calw, calh = 112, 150, 220, 250
o.append(f'<g filter="url(#shadow)" transform="rotate(-5 {calx+calw/2} {caly+calh/2})">')
o.append(f'<rect x="{calx}" y="{caly}" width="{calw}" height="{calh}" rx="10" fill="url(#paper)"/>')
o.append(f'<rect x="{calx}" y="{caly}" width="{calw}" height="62" rx="10" fill="#1a1712"/>')
o.append(f'<rect x="{calx}" y="{caly+50}" width="{calw}" height="12" fill="#1a1712"/>')
o.append(f'<text x="{calx+calw/2}" y="{caly+42}" text-anchor="middle" font-family="Georgia, serif" font-size="26" letter-spacing="6" fill="#c9a45c">DEZ</text>')
o.append(f'<text x="{calx+calw/2}" y="{caly+190}" text-anchor="middle" font-family="Georgia, serif" font-size="128" fill="#1a1712">7</text>')
o.append(f'<text x="{calx+calw/2}" y="{caly+232}" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" letter-spacing="8" fill="#5a4321">SEGUNDA</text>')
for i in range(2):
    rx_ = calx + 60 + i*100
    o.append(f'<rect x="{rx_-5}" y="{caly-14}" width="10" height="30" rx="5" fill="#8c6c34"/>')
# círculo dourado à mão em volta do 7
o.append(f'<ellipse cx="{calx+calw/2+2}" cy="{caly+148}" rx="62" ry="58" fill="none" stroke="#c9a45c" stroke-width="4" stroke-dasharray="330 30" transform="rotate(-12 {calx+calw/2} {caly+148})"/>')
o.append('</g>')

# pasta lacrada da PEC (primeiro plano, sobre a laje à esquerda da cúpula)
px, py = 385, 312
o.append(f'<g filter="url(#shadow)" transform="rotate(4 {px+120} {py+60})">')
o.append(f'<rect x="{px+10}" y="{py-10}" width="230" height="130" rx="4" fill="url(#paper)" opacity="0.9"/>')
for i in range(5):
    o.append(f'<rect x="{px+30}" y="{py+4+i*12}" width="{150-i*12}" height="3" fill="#8f8a82" opacity="0.6"/>')
o.append(f'<path d="M{px},{py+20} L{px+90},{py+20} L{px+105},{py+6} L{px+250},{py+6} L{px+250},{py+130} L{px},{py+130} Z" fill="url(#folder)"/>')
o.append(f'<path d="M{px},{py+20} L{px+250},{py+20}" stroke="#c9a45c" stroke-opacity="0.4" stroke-width="1.5"/>')
o.append(f'<text x="{px+22}" y="{py+70}" font-family="Georgia, serif" font-size="34" letter-spacing="4" fill="#e3c27e">PEC</text>')
o.append(f'<rect x="{px+22}" y="{py+86}" width="110" height="2" fill="#c9a45c" opacity="0.6"/>')
o.append(f'<rect x="{px+22}" y="{py+96}" width="80" height="2" fill="#c9a45c" opacity="0.4"/>')
# fita e lacre
o.append(f'<rect x="{px+170}" y="{py+6}" width="14" height="124" fill="#7a5c2a" opacity="0.85"/>')
o.append(f'<circle cx="{px+177}" cy="{py+70}" r="26" fill="url(#seal)"/>')
o.append(f'<circle cx="{px+177}" cy="{py+70}" r="18" fill="none" stroke="#5a4321" stroke-width="2" opacity="0.7"/>')
o.append(f'<path d="M{px+168},{py+70} l6,7 l12,-14" fill="none" stroke="#3b2c17" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
o.append('</g>')

o.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
o.append('<mask id="vm"><rect width="100%" height="100%" fill="url(#vmask)"/></mask>')
o.append('<linearGradient id="vmask" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="0.36" stop-color="#fff"/><stop offset="0.44" stop-color="#000"/></linearGradient>')
o.append('<rect width="100%" height="100%" fill="url(#vign)" mask="url(#vm)"/>')
o.append('<rect width="100%" height="100%" filter="url(#grain)" mask="url(#vm)"/>')
o.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else "bg.svg").write_text("\n".join(o))
