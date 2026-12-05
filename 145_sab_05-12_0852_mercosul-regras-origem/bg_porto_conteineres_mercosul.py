"""Fundo: porto de contêineres ao entardecer, guindastes de cais, navio cargueiro
e rotas comerciais pontilhadas no céu (tema: comércio exterior / Mercosul)."""
import random
from pathlib import Path

random.seed(45)
W, H = 1080, 1350
HZ = 404          # linha d'água
QUAY = 452        # borda do cais (primeiro plano)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
svg.append('''
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0e1420"/>
    <stop offset="0.16" stop-color="#151d2b"/>
    <stop offset="0.25" stop-color="#2a2a2e"/>
    <stop offset="0.30" stop-color="#4a3824"/>
    <stop offset="0.36" stop-color="#0c0c0c"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <radialGradient id="sun" cx="0.62" cy="0.30" r="0.42">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/>
    <stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.08"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#2b2418"/>
    <stop offset="0.5" stop-color="#14120f"/>
    <stop offset="1" stop-color="#0b0b0b"/>
  </linearGradient>
  <linearGradient id="hull" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#1c2027"/>
    <stop offset="1" stop-color="#0c0e11"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/>
    <stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.315" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.355" stop-color="#0a0a0a" stop-opacity="0.75"/>
    <stop offset="0.38" stop-color="#0a0a0a" stop-opacity="1"/>
    <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vign" cx="0.5" cy="0.25" r="0.85">
    <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity="0.6"/>
  </radialGradient>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
  </filter>
  <filter id="blur"><feGaussianBlur stdDeviation="2.2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>
''')

# estrelas discretas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 230)
    svg.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([0.7,0.9,1.2])}" fill="#efe6d6" opacity="{random.uniform(0.15,0.5):.2f}"/>')

# rotas comerciais: arcos pontilhados entre "portos" (abstrato, sem mapa real)
nodes = [(150, 300), (330, 215), (560, 175), (790, 205), (950, 290), (690, 300)]
arcs = [(0, 2, -70), (2, 4, -60), (1, 3, -55), (0, 5, -90), (5, 4, -40), (1, 4, -110)]
for a, b, lift in arcs:
    (x1, y1), (x2, y2) = nodes[a], nodes[b]
    cx, cy = (x1 + x2) / 2, min(y1, y2) + lift
    svg.append(f'<path d="M{x1},{y1} Q{cx:.0f},{cy:.0f} {x2},{y2}" fill="none" stroke="#c9a45c" stroke-opacity="0.30" stroke-width="1.4" stroke-dasharray="2 7" stroke-linecap="round"/>')
for x, y in nodes:
    svg.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#c9a45c" opacity="0.10"/>')
    svg.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#c9a45c" opacity="0.75"/>')

# skyline distante da cidade portuária
x = 0
while x < W:
    w = random.randint(22, 60)
    h = random.choice([6, 10, 14, 22, 30, 12, 40, 18])
    svg.append(f'<rect x="{x}" y="{HZ-h}" width="{w}" height="{h}" fill="#10141a"/>')
    if h > 16:
        for _ in range(random.randint(0, 3)):
            svg.append(f'<rect x="{x+random.randint(3,max(4,w-6))}" y="{HZ-h+random.randint(3,h-4)}" width="2" height="2" fill="#d9b56a" opacity="0.55"/>')
    x += w

# água
svg.append(f'<rect x="0" y="{HZ}" width="{W}" height="{QUAY-HZ+40}" fill="url(#water)"/>')
for i in range(26):
    y = HZ + 4 + i * 2.1
    x0 = random.uniform(560, 760)
    svg.append(f'<line x1="{x0:.0f}" y1="{y:.1f}" x2="{x0+random.uniform(30,120):.0f}" y2="{y:.1f}" stroke="#c9a45c" stroke-opacity="{0.28 - i*0.009:.2f}" stroke-width="1"/>')

CONT = ["#7a3b2a", "#2f4a52", "#8a6a2e", "#3a3f48", "#5a2f2a", "#264038", "#6b5a3a", "#40464f"]

def container(x, y, w, h, color, op=1.0):
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{color}" opacity="{op}"/>']
    step = 4 if w > 30 else 3
    xx = x + 2
    while xx < x + w - 1:
        out.append(f'<line x1="{xx:.1f}" y1="{y+1:.1f}" x2="{xx:.1f}" y2="{y+h-1:.1f}" stroke="#000" stroke-opacity="0.22" stroke-width="0.8"/>')
        xx += step
    out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="#000" stroke-opacity="0.35" stroke-width="0.8"/>')
    return out

# navio porta-contêineres no meio do canal
sx, sy, sl = 330, HZ + 18, 470          # proa à direita
svg.append(f'<polygon fill="url(#hull)" points="{sx},{sy-26} {sx+sl},{sy-26} {sx+sl+34},{sy-40} {sx+sl+20},{sy} {sx+12},{sy}"/>')
svg.append(f'<line x1="{sx}" y1="{sy-26}" x2="{sx+sl+30}" y2="{sy-26}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.2"/>')
svg.append(f'<rect x="{sx+6}" y="{sy-8}" width="{sl+6}" height="3" fill="#5a2f2a" opacity="0.7"/>')
# superestrutura (popa)
svg.append(f'<rect x="{sx+18}" y="{sy-84}" width="46" height="58" fill="#1d222a"/>')
svg.append(f'<rect x="{sx+12}" y="{sy-92}" width="58" height="10" fill="#262c35"/>')
svg.append(f'<rect x="{sx+40}" y="{sy-112}" width="12" height="20" fill="#14181e"/>')
for r in range(4):
    for c in range(4):
        if random.random() < 0.6:
            svg.append(f'<rect x="{sx+24+c*10}" y="{sy-76+r*12}" width="5" height="3" fill="#e2c07a" opacity="0.8"/>')
# pilhas de contêineres no convés
cx0 = sx + 80
while cx0 < sx + sl - 10:
    tiers = random.choice([3, 4, 4, 5, 3])
    for t in range(tiers):
        svg.extend(container(cx0, sy - 26 - (t + 1) * 11, 26, 11, random.choice(CONT), 0.95))
    cx0 += 28
# reflexo do navio
svg.append(f'<rect x="{sx+10}" y="{sy+1}" width="{sl+10}" height="16" fill="#000" opacity="0.35" filter="url(#blur)"/>')

# guindastes de cais (STS) - silhuetas com lança sobre a água
def crane(x, base, height, boom_left, boom_right, op=1.0):
    col = "#3b4049"
    lw = 5
    top = base - height
    leg = 46
    o = [f'<g opacity="{op}">']
    # pernas
    for dx in (0, leg):
        o.append(f'<rect x="{x+dx}" y="{top}" width="{lw}" height="{height}" fill="{col}"/>')
    # travessas e diagonais
    for yy in (top + 18, base - height * 0.45):
        o.append(f'<rect x="{x}" y="{yy:.0f}" width="{leg+lw}" height="4" fill="{col}"/>')
    o.append(f'<line x1="{x+2}" y1="{top+20}" x2="{x+leg+2}" y2="{base-height*0.45:.0f}" stroke="{col}" stroke-width="2.5"/>')
    o.append(f'<line x1="{x+leg+2}" y1="{top+20}" x2="{x+2}" y2="{base-height*0.45:.0f}" stroke="{col}" stroke-width="2.5"/>')
    # lança horizontal
    by = top + 4
    o.append(f'<rect x="{x-boom_left}" y="{by}" width="{boom_left+leg+lw+boom_right}" height="7" fill="{col}"/>')
    # torre (A-frame) e estais
    ax = x + leg / 2
    o.append(f'<polygon fill="{col}" points="{x+4},{by} {ax-3},{by-46} {ax+3},{by-46} {x+leg},{by}"/>')
    o.append(f'<line x1="{ax}" y1="{by-44}" x2="{x-boom_left+6}" y2="{by+1}" stroke="{col}" stroke-width="1.6"/>')
    o.append(f'<line x1="{ax}" y1="{by-44}" x2="{x+leg+boom_right}" y2="{by+1}" stroke="{col}" stroke-width="1.6"/>')
    # cabine e carro
    o.append(f'<rect x="{x-boom_left*0.55:.0f}" y="{by+7}" width="14" height="10" fill="#2a2e35"/>')
    o.append(f'<line x1="{x-boom_left*0.55+7:.0f}" y1="{by+17}" x2="{x-boom_left*0.55+7:.0f}" y2="{by+58}" stroke="#3a3f47" stroke-width="1"/>')
    # luz de topo
    o.append(f'<circle cx="{ax}" cy="{by-47}" r="2.4" fill="#e0b860"/>')
    o.append(f'<circle cx="{ax}" cy="{by-47}" r="8" fill="#e0b860" opacity="0.18"/>')
    o.append('</g>')
    return o

svg.extend(crane(150, QUAY, 250, 95, 30, 1.0))
svg.extend(crane(860, QUAY, 236, 100, 26, 1.0))
svg.extend(crane(980, QUAY - 18, 170, 70, 20, 0.7))

# pátio do cais em primeiro plano com pilhas de contêineres
svg.append(f'<rect x="0" y="{QUAY-4}" width="{W}" height="60" fill="#0d0e10"/>')
svg.append(f'<line x1="0" y1="{QUAY-4}" x2="{W}" y2="{QUAY-4}" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1"/>')

def yard(x0, x1, base, maxt):
    x = x0
    while x < x1:
        w = random.choice([44, 44, 22])
        tiers = random.randint(1, maxt)
        for t in range(tiers):
            svg.extend(container(x, base - (t + 1) * 13, w, 13, random.choice(CONT)))
        x += w + 2
yard(0, 140, QUAY - 4, 4)
yard(215, 300, QUAY - 4, 2)
yard(820, 860, QUAY - 4, 3)
yard(915, W, QUAY - 4, 4)

# postes de iluminação do cais
for px in (60, 240, 900, 1040):
    svg.append(f'<line x1="{px}" y1="{QUAY-4}" x2="{px}" y2="{QUAY-96}" stroke="#2a2d33" stroke-width="2"/>')
    svg.append(f'<circle cx="{px}" cy="{QUAY-98}" r="2.5" fill="#f0cf86"/>')
    svg.append(f'<circle cx="{px}" cy="{QUAY-98}" r="14" fill="#f0cf86" opacity="0.12"/>')

svg.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
svg.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
svg.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
svg.append(f'<rect x="0" y="560" width="{W}" height="{H-560}" fill="#0a0a0a"/>')
svg.append('</svg>')

Path(__file__).with_name("bg.svg").write_text("\n".join(svg))
print("ok")
