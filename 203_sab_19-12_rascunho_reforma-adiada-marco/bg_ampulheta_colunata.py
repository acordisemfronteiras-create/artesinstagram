"""Fundo: ampulheta dourada diante de uma colunata de palácio (genérica) à noite, refletida no espelho d'água.
Tema: proposta de adiar a cobrança de CBS/IBS para 1º de março (mais dois meses de transição)."""
import math, random
random.seed(203)
W, H = 1080, 1350
HZ = 430  # linha do horizonte / base da colunata
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e1420"/><stop offset="0.22" stop-color="#18202d"/>
 <stop offset="0.31" stop-color="#2b2822"/><stop offset="0.335" stop-color="#3b2f1f"/>
 <stop offset="0.36" stop-color="#121212"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.30" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#3a3a3c"/><stop offset="0.5" stop-color="#6c6a66"/><stop offset="1" stop-color="#2a2a2c"/></linearGradient>
<linearGradient id="glassL" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/><stop offset="0.25" stop-color="#ffffff" stop-opacity="0.03"/>
 <stop offset="0.8" stop-color="#ffffff" stop-opacity="0.02"/><stop offset="1" stop-color="#ffffff" stop-opacity="0.12"/></linearGradient>
<linearGradient id="sand" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e6c785"/><stop offset="1" stop-color="#9c7a3c"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#d8b874"/><stop offset="0.5" stop-color="#a8843f"/><stop offset="1" stop-color="#5e4720"/></linearGradient>
<linearGradient id="pool" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1a1d22"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.36" stop-color="#0a0a0a" stop-opacity="0.05"/><stop offset="0.43" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.65"/></radialGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

# estrelas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 250)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.5,1.4):.2f}" fill="#efe6d6" opacity="{random.uniform(0.15,0.55):.2f}"/>')

# colunata do palácio: laje fina no topo, colunas em curva (estilo modernista genérico)
roof_y, roof_h = 250, 12
x0, x1 = 30, 1050
s.append(f'<rect x="{x0}" y="{roof_y}" width="{x1-x0}" height="{roof_h}" fill="#77736c"/>')
s.append(f'<rect x="{x0}" y="{roof_y+roof_h}" width="{x1-x0}" height="4" fill="#2a2826"/>')
# fachada de vidro recuada, com janelas iluminadas
s.append(f'<rect x="{x0+20}" y="{roof_y+16}" width="{x1-x0-40}" height="{HZ-roof_y-16}" fill="#11151b"/>')
for i in range(40):
    gx = x0 + 30 + i * 25
    s.append(f'<line x1="{gx}" y1="{roof_y+16}" x2="{gx}" y2="{HZ}" stroke="#202833" stroke-width="1"/>')
for _ in range(26):
    gx = x0 + 30 + random.randint(0, 38) * 25
    gy = roof_y + 30 + random.randint(0, 5) * 24
    s.append(f'<rect x="{gx+2}" y="{gy}" width="21" height="18" fill="#c9a45c" opacity="{random.uniform(0.10,0.28):.2f}"/>')
# colunas: forma de "lâmina" que afina no meio e abre na base e no topo
n = 11
span = (x1 - x0 - 60) / (n - 1)
for i in range(n):
    cx = x0 + 30 + i * span
    top, bot = roof_y + roof_h + 4, HZ
    mid = (top + bot) / 2 + 20
    wt, wm, wb = 34, 7, 3
    p = (f'M{cx-wt:.1f},{top} C{cx-wt*0.5:.1f},{top+30} {cx-wm:.1f},{mid-40} {cx-wm:.1f},{mid} '
         f'C{cx-wm:.1f},{mid+40} {cx-wb-6:.1f},{bot-20} {cx-wb:.1f},{bot} L{cx+wb:.1f},{bot} '
         f'C{cx+wb+6:.1f},{bot-20} {cx+wm:.1f},{mid+40} {cx+wm:.1f},{mid} '
         f'C{cx+wm:.1f},{mid-40} {cx+wt*0.5:.1f},{top+30} {cx+wt:.1f},{top} Z')
    s.append(f'<path d="{p}" fill="url(#col)"/>')
    s.append(f'<path d="{p}" fill="none" stroke="#a49e94" stroke-width="0.8" opacity="0.5"/>')
# piso / base
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="8" fill="#3c3934"/>')
# espelho d'água
s.append(f'<rect x="0" y="{HZ+8}" width="{W}" height="140" fill="url(#pool)"/>')
# reflexo das colunas
for i in range(n):
    cx = x0 + 30 + i * span
    s.append(f'<rect x="{cx-4:.1f}" y="{HZ+10}" width="8" height="70" fill="#6c6a66" opacity="0.18" filter="url(#blur)"/>')
for k in range(9):
    yy = HZ + 18 + k * 13
    s.append(f'<line x1="{random.randint(60,300)}" y1="{yy}" x2="{random.randint(700,1020)}" y2="{yy}" stroke="#c9a45c" stroke-opacity="{0.10 - k*0.009:.3f}" stroke-width="1"/>')

# ampulheta em primeiro plano, centralizada, base pousada um pouco abaixo do horizonte
cx = 540
top_y, bot_y = 148, 418
cap_h = 16
neck_y = (top_y + bot_y) / 2
bw = 86   # meia-largura do bulbo
nw = 7     # meia-largura do gargalo
# brilho atrás
s.append(f'<ellipse cx="{cx}" cy="{neck_y}" rx="190" ry="220" fill="#c9a45c" opacity="0.10" filter="url(#blur8)"/>')
# sombra no espelho
s.append(f'<ellipse cx="{cx}" cy="{bot_y+12}" rx="150" ry="10" fill="#000" opacity="0.6" filter="url(#blur)"/>')
gt, gb = top_y + cap_h, bot_y - cap_h
def bulb(y_from, y_to, up):
    # meia curva do bulbo, de y_from (largo) até o gargalo
    if up:
        return (f'M{cx-bw+8},{gt} C{cx-bw-6},{gt+70} {cx-nw-22},{neck_y-46} {cx-nw},{neck_y} '
                f'L{cx+nw},{neck_y} C{cx+nw+22},{neck_y-46} {cx+bw+6},{gt+70} {cx+bw-8},{gt} Z')
    return (f'M{cx-bw+8},{gb} C{cx-bw-6},{gb-70} {cx-nw-22},{neck_y+46} {cx-nw},{neck_y} '
            f'L{cx+nw},{neck_y} C{cx+nw+22},{neck_y+46} {cx+bw+6},{gb-70} {cx+bw-8},{gb} Z')
s.append('<clipPath id="cTop"><path d="' + bulb(0,0,True) + '"/></clipPath>')
s.append('<clipPath id="cBot"><path d="' + bulb(0,0,False) + '"/></clipPath>')
# vidro (fundo escuro translúcido)
s.append(f'<path d="{bulb(0,0,True)}" fill="#1a1f27" opacity="0.55"/>')
s.append(f'<path d="{bulb(0,0,False)}" fill="#1a1f27" opacity="0.55"/>')
# areia de cima: ainda bastante (transição ainda longa), superfície côncava
sand_top = gt + 72
s.append(f'<g clip-path="url(#cTop)"><path d="M{cx-bw-20},{sand_top} Q{cx},{sand_top+34} {cx+bw+20},{sand_top} L{cx+bw+20},{neck_y+2} L{cx-bw-20},{neck_y+2} Z" fill="url(#sand)"/></g>')
# fio de areia
s.append(f'<rect x="{cx-1.6}" y="{neck_y}" width="3.2" height="{gb-neck_y-58}" fill="#e6c785" opacity="0.95"/>')
# monte de areia embaixo
pile_y = gb - 52
s.append(f'<g clip-path="url(#cBot)"><path d="M{cx-bw-20},{gb+2} L{cx-bw-20},{gb-20} Q{cx-50},{gb-22} {cx},{pile_y} Q{cx+50},{gb-22} {cx+bw+20},{gb-20} L{cx+bw+20},{gb+2} Z" fill="url(#sand)"/></g>')
# grãos caindo
for _ in range(14):
    yy = random.uniform(neck_y + 8, pile_y - 6)
    s.append(f'<circle cx="{cx + random.uniform(-4,4):.1f}" cy="{yy:.1f}" r="1.1" fill="#f3dca0" opacity="0.8"/>')
# reflexos do vidro
s.append(f'<path d="{bulb(0,0,True)}" fill="url(#glassL)"/>')
s.append(f'<path d="{bulb(0,0,False)}" fill="url(#glassL)"/>')
s.append(f'<path d="{bulb(0,0,True)}" fill="none" stroke="#e8dcc4" stroke-opacity="0.55" stroke-width="2"/>')
s.append(f'<path d="{bulb(0,0,False)}" fill="none" stroke="#e8dcc4" stroke-opacity="0.55" stroke-width="2"/>')
s.append(f'<path d="M{cx-bw+22},{gt+14} C{cx-bw+10},{gt+60} {cx-50},{neck_y-60} {cx-30},{neck_y-30}" fill="none" stroke="#fff" stroke-opacity="0.35" stroke-width="3" stroke-linecap="round"/>')
s.append(f'<path d="M{cx-bw+22},{gb-14} C{cx-bw+12},{gb-50} {cx-60},{neck_y+70} {cx-36},{neck_y+38}" fill="none" stroke="#fff" stroke-opacity="0.22" stroke-width="3" stroke-linecap="round"/>')
# tampas e hastes douradas
for (y, h) in [(top_y, cap_h), (bot_y - cap_h, cap_h)]:
    s.append(f'<rect x="{cx-bw-26}" y="{y}" width="{2*bw+52}" height="{h}" rx="4" fill="url(#wood)"/>')
    s.append(f'<rect x="{cx-bw-26}" y="{y}" width="{2*bw+52}" height="2" fill="#f3dca0" opacity="0.6"/>')
for hx in (cx - bw - 14, cx + bw + 14):
    s.append(f'<rect x="{hx-5}" y="{gt}" width="10" height="{gb-gt}" fill="url(#col)"/>')
    s.append(f'<rect x="{hx-5}" y="{gt}" width="10" height="{gb-gt}" fill="#c9a45c" opacity="0.35"/>')
    for yy in (gt + 6, neck_y - 6, gb - 18):
        s.append(f'<rect x="{hx-8}" y="{yy}" width="16" height="12" rx="3" fill="url(#wood)"/>')

# acabamento
s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append(f'<rect x="0" y="{H-400}" width="{W}" height="400" fill="#0a0a0a"/>')
s.append('</svg>')
open('bg.svg', 'w').write('\n'.join(s))
print('bg.svg ok')
