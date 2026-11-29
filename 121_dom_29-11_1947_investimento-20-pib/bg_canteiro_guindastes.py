"""Fundo: canteiro de obra ao entardecer, estrutura metálica em construção e guindastes de torre
(tema: taxa de investimento / formação bruta de capital fixo)."""
import random
random.seed(121)
W, H = 1080, 1350
HZ = 430  # horizonte
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1621"/><stop offset="0.20" stop-color="#18212e"/>
 <stop offset="0.29" stop-color="#2b2a2a"/><stop offset="0.33" stop-color="#4a3a24"/>
 <stop offset="0.36" stop-color="#1a1611"/><stop offset="0.45" stop-color="#0b0b0b"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<radialGradient id="sun" cx="0.62" cy="0.31" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.40"/><stop offset="0.13" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0.04"/><stop offset="0.37" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.43" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
</linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.85">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/>
</radialGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#8a6d36"/><stop offset="0.5" stop-color="#e0bf7a"/><stop offset="1" stop-color="#8a6d36"/>
</linearGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sun)"/>')
# estrelas discretas
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(0, 230)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.4):.1f}" fill="#efe6d6" opacity="{random.uniform(.15,.45):.2f}"/>')
# skyline distante
x = 0
while x < W:
    w = random.randint(28, 70); h = random.randint(30, 110)
    s.append(f'<rect x="{x}" y="{HZ-h}" width="{w}" height="{h}" fill="#141821"/>')
    for wy in range(HZ-h+8, HZ-6, 12):
        for wx in range(x+5, x+w-5, 10):
            if random.random() < .08:
                s.append(f'<rect x="{wx}" y="{wy}" width="4" height="5" fill="#c9a45c" opacity="{random.uniform(.25,.6):.2f}"/>')
    x += w + random.randint(2, 10)

# estrutura metálica em construção (centro)
L, R, TOP = 380, 760, 245
floors = 9
fh = (HZ - TOP) / floors
cols = 7
cw = (R - L) / (cols - 1)
st = '#3a4250'
for i in range(cols):
    cx = L + i * cw
    # colunas: a última coluna à direita só vai até a metade (obra em andamento)
    top = TOP if i < cols - 2 else TOP + fh * 3
    s.append(f'<line x1="{cx:.1f}" y1="{top:.1f}" x2="{cx:.1f}" y2="{HZ}" stroke="{st}" stroke-width="5"/>')
for f in range(floors + 1):
    y = TOP + f * fh
    right = R if f >= 3 else R - 2 * cw
    s.append(f'<line x1="{L}" y1="{y:.1f}" x2="{right:.1f}" y2="{y:.1f}" stroke="{st}" stroke-width="4"/>')
    # contraventamentos em X em alguns vãos
    if f < floors:
        for i in range(cols - 1):
            if random.random() < .28 and (f >= 3 or i < cols - 3):
                x1 = L + i * cw; x2 = x1 + cw
                s.append(f'<path d="M{x1:.1f} {y:.1f} L{x2:.1f} {y+fh:.1f} M{x2:.1f} {y:.1f} L{x1:.1f} {y+fh:.1f}" stroke="#2c323c" stroke-width="2"/>')
# lajes já concluídas nos andares baixos com luzes de obra
for f in range(5, floors):
    y = TOP + f * fh
    s.append(f'<rect x="{L-6}" y="{y-3:.1f}" width="{R-L+12}" height="7" fill="#20252d"/>')
    for i in range(cols - 1):
        if random.random() < .45:
            x1 = L + i * cw + 8
            s.append(f'<rect x="{x1:.1f}" y="{y+6:.1f}" width="{cw-16:.1f}" height="{fh-12:.1f}" fill="#c9a45c" opacity="{random.uniform(.06,.20):.2f}"/>')

def crane(mx, base, top, jl, jr, hook_x, hook_y, load=False, op=1.0):
    c = '#4a5363'
    g = []
    w = 16
    # torre treliçada
    g.append(f'<rect x="{mx-w/2}" y="{top}" width="{w}" height="{base-top}" fill="none" stroke="{c}" stroke-width="2.5"/>')
    y = top
    step = 18
    k = 0
    while y < base:
        y2 = min(y + step, base)
        if k % 2 == 0:
            g.append(f'<line x1="{mx-w/2}" y1="{y}" x2="{mx+w/2}" y2="{y2}" stroke="{c}" stroke-width="1.4"/>')
        else:
            g.append(f'<line x1="{mx+w/2}" y1="{y}" x2="{mx-w/2}" y2="{y2}" stroke="{c}" stroke-width="1.4"/>')
        y = y2; k += 1
    # cabine e lança
    g.append(f'<rect x="{mx-14}" y="{top-4}" width="28" height="16" fill="#2a303a"/>')
    g.append(f'<rect x="{mx+4}" y="{top}" width="9" height="7" fill="#c9a45c" opacity=".8"/>')
    g.append(f'<line x1="{mx}" y1="{top-40}" x2="{mx}" y2="{top}" stroke="{c}" stroke-width="3"/>')
    g.append(f'<path d="M{mx-jl} {top-6} L{mx+jr} {top-6} L{mx+jr} {top+4} L{mx-jl} {top+4} Z" fill="none" stroke="{c}" stroke-width="2.4"/>')
    xx = mx - jl
    while xx < mx + jr - 1:
        g.append(f'<line x1="{xx}" y1="{top+4}" x2="{xx+10}" y2="{top-6}" stroke="{c}" stroke-width="1.1"/>')
        xx += 14
    g.append(f'<line x1="{mx}" y1="{top-40}" x2="{mx+jr*0.85}" y2="{top-6}" stroke="{c}" stroke-width="1.4"/>')
    g.append(f'<line x1="{mx}" y1="{top-40}" x2="{mx-jl*0.9}" y2="{top-6}" stroke="{c}" stroke-width="1.4"/>')
    g.append(f'<rect x="{mx-jl}" y="{top+4}" width="34" height="22" fill="#2a303a"/>')  # contrapeso
    # luz de sinalização
    g.append(f'<circle cx="{mx}" cy="{top-42}" r="3.2" fill="#e0bf7a"/><circle cx="{mx}" cy="{top-42}" r="10" fill="#c9a45c" opacity=".22"/>')
    g.append(f'<circle cx="{mx+jr}" cy="{top-6}" r="2.6" fill="#e0bf7a" opacity=".9"/>')
    # cabo e gancho
    g.append(f'<line x1="{hook_x}" y1="{top+4}" x2="{hook_x}" y2="{hook_y}" stroke="#7b8494" stroke-width="1.3"/>')
    g.append(f'<rect x="{hook_x-5}" y="{hook_y}" width="10" height="8" fill="#4a5363"/>')
    if load:
        ly = hook_y + 30
        g.append(f'<line x1="{hook_x}" y1="{hook_y+8}" x2="{hook_x-55}" y2="{ly}" stroke="#7b8494" stroke-width="1.1"/>')
        g.append(f'<line x1="{hook_x}" y1="{hook_y+8}" x2="{hook_x+55}" y2="{ly}" stroke="#7b8494" stroke-width="1.1"/>')
        g.append(f'<rect x="{hook_x-80}" y="{ly}" width="160" height="11" fill="url(#beam)"/>')
        g.append(f'<rect x="{hook_x-80}" y="{ly}" width="160" height="11" fill="none" stroke="#c9a45c" stroke-width="1"/>')
        g.append(f'<ellipse cx="{hook_x}" cy="{ly+6}" rx="120" ry="26" fill="#c9a45c" opacity=".10"/>')
    return f'<g opacity="{op}">' + ''.join(g) + '</g>'

# guindaste de fundo (esquerda, menor)
s.append(crane(190, HZ, 205, 120, 230, 390, 275, load=False, op=.75))
# guindaste principal (direita), içando viga dourada sobre a obra
s.append(crane(900, HZ, 172, 170, 290, 640, 195, load=True))

# chão do canteiro
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="40" fill="#101010"/>')
for _ in range(14):
    x = random.randint(20, W-80)
    s.append(f'<rect x="{x}" y="{HZ+4}" width="{random.randint(30,70)}" height="{random.randint(6,14)}" fill="#1a1a1a"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append('</svg>')
open('bg.svg', 'w').write('\n'.join(s))
print('bg.svg ok')
