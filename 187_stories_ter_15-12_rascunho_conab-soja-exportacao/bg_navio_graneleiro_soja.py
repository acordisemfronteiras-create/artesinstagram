"""Fundo Stories: terminal graneleiro à noite, carregador despejando soja no porão de um navio."""
import math, random, sys
random.seed(1512)
W, H = 1080, 1920
SEA = 735
g = '#d9b46a'
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0c1016"/><stop offset="0.20" stop-color="#121a22"/>
 <stop offset="0.36" stop-color="#221c13"/><stop offset="0.385" stop-color="#15120d"/><stop offset="0.44" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="560" cy="640" r="420">
 <stop offset="0" stop-color="#e2b866" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="hull" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2b2418"/><stop offset="1" stop-color="#100e0a"/></linearGradient>
<linearGradient id="silo" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#14110d"/><stop offset="0.45" stop-color="#332a1b"/><stop offset="1" stop-color="#100e0b"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="735" x2="0" y2="815">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="900" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 430)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.1" fill="#d8d2c4" opacity="{random.uniform(0.12,0.4):.2f}"/>')
# cais e silos (esquerda)
for x, top in ((40, 520), (122, 520), (204, 520)):
    s.append(f'<path d="M{x},{top} L{x+37},{top-34} L{x+74},{top} Z" fill="#1b1710" stroke="{g}" stroke-width="2" stroke-opacity="0.75"/>')
    s.append(f'<rect x="{x}" y="{top}" width="74" height="{SEA-24-top}" fill="url(#silo)" stroke="{g}" stroke-width="2" stroke-opacity="0.75"/>')
    for yy in range(top+32, SEA-30, 32):
        s.append(f'<line x1="{x}" y1="{yy}" x2="{x+74}" y2="{yy}" stroke="{g}" stroke-width="1" opacity="0.22"/>')
s.append(f'<rect x="0" y="{SEA-24}" width="372" height="44" fill="#14110d"/><line x1="0" y1="{SEA-24}" x2="372" y2="{SEA-24}" stroke="{g}" stroke-width="2.5" opacity="0.7"/>')
for x in range(24, 372, 58):
    s.append(f'<line x1="{x}" y1="{SEA-24}" x2="{x}" y2="{SEA+24}" stroke="{g}" stroke-width="3" opacity="0.28"/>')
# torre do carregador
s.append(f'<path d="M306,{SEA-24} L326,452 L346,452 L366,{SEA-24}" fill="none" stroke="{g}" stroke-width="4" stroke-linejoin="round"/>')
for i in range(5):
    y1, y2 = 711-i*52, 711-(i+1)*52
    k = lambda y: 20*(711-y)/259
    s.append(f'<path d="M{306+k(y1):.0f},{y1} L{366-k(y2):.0f},{y2} M{366-k(y1):.0f},{y1} L{306+k(y2):.0f},{y2}" stroke="{g}" stroke-width="1.6" opacity="0.5"/>')
# esteira: dos silos até a torre e lança sobre o navio (treliça)
s.append(f'<path d="M78,484 L336,470" stroke="{g}" stroke-width="5" opacity="0.8"/>')
ax, ay, bx, by = 318, 484, 640, 452
def P(t, off): return ax+(bx-ax)*t, ay+(by-ay)*t-off
s.append(f'<path d="M{ax},{ay} L{bx},{by} M{ax},{ay-26} L{bx},{by-26} M{bx},{by} L{bx},{by-26}" stroke="{g}" stroke-width="3.5" fill="none"/>')
n = 14
for i in range(n):
    a, b = P(i/n, 0 if i%2 else 26), P((i+1)/n, 26 if i%2 else 0)
    s.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="{g}" stroke-width="1.6" opacity="0.6"/>')
s.append(f'<path d="M336,404 L336,458 M336,404 L560,434 M336,404 L120,478" stroke="{g}" stroke-width="2" fill="none" opacity="0.65"/>')
# bica
s.append(f'<path d="M612,454 L652,450 L644,512 L622,512 Z" fill="#14110d" stroke="{g}" stroke-width="3"/>')
# jorro de grãos
for _ in range(330):
    t = random.random()
    x = 633 + random.gauss(0, 4+9*t); y = 514 + t*122
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(1.8,3.6):.1f}" fill="{random.choice(["#e9cd8c","#d9b46a","#f1e1b8","#c9a45c"])}" opacity="{random.uniform(0.6,1):.2f}"/>')
# monte de soja no porão
s.append('<path d="M556,650 Q596,634 633,616 Q670,634 712,650 Z" fill="#b8934d"/>')
for _ in range(240):
    x = random.uniform(566, 702); top = 618 + abs(x-633)*0.42
    y = random.uniform(top, 650)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(2,3.6):.1f}" fill="{random.choice(["#e9cd8c","#d9b46a","#a98442","#f1e1b8"])}"/>')
# navio
s.append(f'<path d="M418,650 L1012,650 L1046,618 L1058,618 L1020,{SEA+14} L452,{SEA+14} Z" fill="url(#hull)" stroke="{g}" stroke-width="3" stroke-linejoin="round"/>')
s.append(f'<path d="M440,706 L1028,706" stroke="{g}" stroke-width="2" opacity="0.35"/>')
# escotilhas fechadas
for x in (738, 826, 914):
    s.append(f'<rect x="{x}" y="634" width="72" height="16" fill="#1b1710" stroke="{g}" stroke-width="2" opacity="0.9"/>')
# casario na popa
s.append(f'<path d="M432,650 L432,576 L448,576 L448,548 L520,548 L520,576 L532,576 L532,650 Z" fill="#1b1710" stroke="{g}" stroke-width="2.5"/>')
for yy in (560, 590, 616):
    for x in range(456, 516, 16):
        s.append(f'<rect x="{x}" y="{yy}" width="8" height="8" fill="#f1e1b8" opacity="0.8"/>')
s.append(f'<path d="M484,548 L484,520" stroke="{g}" stroke-width="2.5"/>')
# água
for i in range(70):
    y = SEA+16+random.random()**1.4*55
    x = random.uniform(380, 1060); l = random.uniform(18, 80)
    s.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{min(x+l,1080):.0f}" y2="{y:.0f}" stroke="{g}" stroke-width="1.6" opacity="{random.uniform(0.1,0.4):.2f}"/>')
s.append(f'<rect x="0" y="{SEA}" width="{W}" height="{H-SEA}" fill="url(#fade)"/></svg>')
open(sys.argv[1], 'w').write("\n".join(s))
