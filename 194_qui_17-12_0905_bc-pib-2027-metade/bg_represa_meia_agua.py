"""Fundo: represa à noite com o reservatório pela metade. A linha tracejada marca a
cota da projeção anterior (1,4%) e a lâmina d'água, a nova (0,7%), na mesma escala."""
import math, random, sys
from pathlib import Path
random.seed(194)
W, H = 1080, 1350
Y0, Y14 = 462, 206              # zero da régua e cota de 1,4%
Y07 = (Y0 + Y14) / 2            # 0,7% = metade exata
CREST = 168
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1420"/><stop offset=".13" stop-color="#1d2b3d"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="dam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#46505c"/><stop offset=".22" stop-color="#39424d"/><stop offset="1" stop-color="#262d36"/></linearGradient>
<linearGradient id="ring" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9a47c" stop-opacity=".36"/><stop offset="1" stop-color="#8f7c58" stop-opacity=".12"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#27415a"/><stop offset=".35" stop-color="#15273a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="streak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0cd86" stop-opacity=".62"/><stop offset="1" stop-color="#e3b96a" stop-opacity="0"/></linearGradient>
<linearGradient id="wash" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0cd86" stop-opacity=".34"/><stop offset="1" stop-color="#e3b96a" stop-opacity="0"/></linearGradient>
<radialGradient id="lamp"><stop offset="0" stop-color="#ffe3a6" stop-opacity=".75"/><stop offset=".25" stop-color="#e3b96a" stop-opacity=".24"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="rockL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0d1116"/><stop offset="1" stop-color="#262a2e"/></linearGradient>
<linearGradient id="rockR" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#0d1116"/><stop offset="1" stop-color="#262a2e"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity=".4"/><stop offset=".09" stop-color="#0a0a0a" stop-opacity="0"/><stop offset=".29" stop-color="#0a0a0a" stop-opacity="0"/><stop offset=".355" stop-color="#0a0a0a" stop-opacity=".8"/><stop offset=".385" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="b1"><feGaussianBlur stdDeviation="1.2"/></filter><filter id="b4"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .07"/></feComponentTransfer></filter>
''']
a = s.append
def R(x, y, w, h, f, o=1, e=''): a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" fill-opacity="{o}" {e}/>')
def L(x1, y1, x2, y2, c, w=1, o=1, e=''): a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}" {e}/>')
def pts(p): return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)
def P(p, f, o=1, e=''): a(f'<polygon points="{pts(p)}" fill="{f}" fill-opacity="{o}" {e}/>')
def T(x, y, t, sz, f, w=600, anc='start', ls=0, o=1): a(f'<text x="{x}" y="{y}" font-family="Inter,sans-serif" font-size="{sz}" font-weight="{w}" fill="{f}" fill-opacity="{o}" text-anchor="{anc}" letter-spacing="{ls}">{t}</text>')

# encostas (contorno irregular) usadas também como clip
def edge(x_top, x_bot, sgn):
    p = []; n = 15
    for i in range(n+1):
        t = i/n; y = 120 + t*(500-120)
        p.append((x_top + (x_bot-x_top)*t**.8 + random.uniform(-5, 5), y))
    return p
eL = edge(176, 268, 1); eR = edge(914, 826, -1)
rockL = [(0, 132), (60, 120), (120, 126)] + eL + [(0, 500)]
rockR = [(W, 126), (1010, 114), (960, 124)] + eR + [(W, 500)]
a(f'<clipPath id="cL"><polygon points="{pts(rockL)}"/></clipPath><clipPath id="cR"><polygon points="{pts(rockR)}"/></clipPath></defs>')
R(0, 0, W, H, 'url(#sky)')
for _ in range(60):
    a(f'<circle cx="{random.randint(0,W)}" cy="{random.randint(8,150)}" r="{random.choice([.8,1,1.4])}" fill="#dfe6ee" fill-opacity="{random.uniform(.12,.5):.2f}"/>')
# serras ao fundo
P([(0,200),(120,140),(260,152),(380,128),(520,150),(660,124),(800,148),(940,130),(1080,150),(1080,260),(0,260)], '#16202c')

# paredão
R(150, CREST, 780, 330, 'url(#dam)')
R(150, Y14, 780, Y07-Y14, 'url(#ring)')                      # faixa exposta
for i in range(7):                                            # marcas d'água antigas
    y = Y14 + 8 + i*(Y07-Y14-8)/7
    L(150, y, 930, y, '#d9c69d', 1, round(.2-.02*i, 2))
for x in range(196, 930, 62):                                 # juntas e contrafortes
    L(x, CREST+14, x, Y07, '#141920', 2.2, .75); L(x+2.4, CREST+14, x+2.4, Y07, '#8b96a3', .9, .25)
for y in range(CREST+30, int(Y07), 26): L(150, y, 930, y, '#11161c', .8, .38)
# escorridos
for _ in range(34):
    x = random.randint(250, 830); y = random.randint(CREST+16, Y14+10)
    L(x, y, x+random.uniform(-1,1), y+random.randint(24, 90), '#10151b', random.choice([2,3,4]), .22, 'filter="url(#b1)"')
# coroamento
R(140, CREST-6, 800, 20, '#59636f'); L(140, CREST-6, 940, CREST-6, '#c9a45c', 1.6, .7); R(140, CREST+12, 800, 4, '#0f1318', .8)
for x in range(152, 932, 13): L(x, CREST-18, x, CREST-6, '#6d7783', 1.2, .8)
L(146, CREST-18, 934, CREST-18, '#7d8894', 1.6, .9)
# casas de comando
for x in (352, 600):
    R(x, CREST-38, 76, 34, '#2c343e'); P([(x-6,CREST-38),(x+82,CREST-38),(x+74,CREST-46),(x+2,CREST-46)], '#4a5461')
    L(x-6, CREST-38, x+82, CREST-38, '#c9a45c', 1.1, .5)
    for k in range(3): R(x+10+k*21, CREST-30, 13, 15, '#f0cd86', .85)
# torre de tomada d'água
R(405, CREST-30, 0, 0, '#000')
tx = 446
R(tx, CREST+4, 78, 200, '#2b333d'); R(tx, CREST+4, 12, 200, '#59636f', .6); R(tx+62, CREST+4, 16, 200, '#0e1216', .55)
R(tx-7, CREST-2, 92, 12, '#4d5763')
for k in range(4):
    y = CREST+24+k*35
    R(tx+25, y, 28, 22, '#0b0e12'); 
    for g in range(1, 4): L(tx+25+g*7, y, tx+25+g*7, y+22, '#5d6773', 1.3, .7)
R(tx, Y14, 78, Y07-Y14, 'url(#ring)', .8)

# encostas
for clip, rock, g in (('cL', rockL, 'rockL'), ('cR', rockR, 'rockR')):
    P(rock, f'url(#{g})')
    a(f'<g clip-path="url(#{clip})">')
    for i in range(17):
        y = 130+i*22; d = ' '.join(f'L{x},{y+math.sin(x*.023+i*1.7)*7+random.uniform(-3,3):.1f}' for x in range(0, W+1, 30))
        a(f'<path d="M0,{y} {d}" fill="none" stroke="{"#0a0d11" if i%2 else "#58616b"}" stroke-width="{random.choice([1,1.6,2.4])}" stroke-opacity="{.6 if i%2 else .24}"/>')
    R(0, Y14, W, Y07-Y14, 'url(#ring)', .5)
    for k in range(5): L(0, Y14+3+k*21, W, Y14+3+k*21, '#d9c69d', 1, .16)
    a('</g>')
# vegetação no alto
for x0, x1, yb in ((0, 168, 130), (920, 1080, 126)):
    for _ in range(30):
        x = random.uniform(x0, x1); h = random.uniform(14, 30); y = yb+random.uniform(0, 12)
        P([(x-6, y), (x+6, y), (x, y-h)], random.choice(['#0c1114', '#10171a', '#0e1518']))

# água
R(0, Y07, W, 500-Y07+60, 'url(#water)')
L(0, Y07, W, Y07, '#e0bd78', 8, .22, 'filter="url(#b4)"')
L(0, Y07, W, Y07, '#e0bd78', 2, .9)
lamps = [x for x in range(214, 900, 62)]
for x in lamps:
    P([(x-5, CREST+14), (x+5, CREST+14), (x+24, CREST+94), (x-24, CREST+94)], 'url(#wash)')
    if any(h-8 < x < h+84 for h in (352, 600)):
        R(x-3.5, Y07+3, 7, 104, 'url(#streak)', .6, 'filter="url(#b1)"'); continue
    L(x, CREST-6, x, CREST-30, '#6d7783', 2); a(f'<circle cx="{x}" cy="{CREST-32}" r="24" fill="url(#lamp)"/><circle cx="{x}" cy="{CREST-32}" r="3.4" fill="#ffe3a6"/>')
    R(x-3.5, Y07+3, 7, 104, 'url(#streak)', 1, 'filter="url(#b1)"')
for _ in range(150):
    y = Y07+5+random.random()**1.5*125; x = random.uniform(0, W); w = (y-Y07)*.35+random.uniform(8, 40)
    L(x, y, x+w, y, random.choice(['#0b1623', '#0b1623', '#6f8aa3', '#c9a45c']), random.uniform(.8, 2), random.uniform(.15, .42))

# cota anterior + régua
L(150, Y14, 1010, Y14, '#f1e8d8', 2, .9, 'stroke-dasharray="9 8"')
gx = 706
R(gx-1, Y14-18, 24, Y07-Y14+18, '#0b0e12', .95); a(f'<rect x="{gx-1}" y="{Y14-18}" width="24" height="{Y07-Y14+18}" fill="none" stroke="#c9a45c" stroke-opacity=".8" stroke-width="1.3"/>')
step = (Y0-Y14)/14
for k in range(8):
    y = Y14+k*step; L(gx, y, gx+(20 if k in (0, 7) else 11), y, '#e0bd78', 2 if k in (0, 7) else 1.4, .95)
# seta de queda
L(gx+42, Y14+14, gx+42, Y07-18, '#e0bd78', 2.6); P([(gx+34, Y07-22), (gx+50, Y07-22), (gx+42, Y07-8)], '#e0bd78')
# rótulos sobre placas escuras
R(782, Y14+10, 212, 50, '#0a0d11', .86, 'rx="3"'); T(796, Y14+43, '1,4%', 27, '#f1e8d8'); T(872, Y14+42, 'SETEMBRO', 14, '#b9b2a6', 500, ls=2)
R(782, Y07-58, 212, 50, '#0a0d11', .86, 'rx="3"'); T(796, Y07-25, '0,7%', 27, '#e0bd78'); T(872, Y07-26, 'DEZEMBRO', 14, '#b9b2a6', 500, ls=2)
a('<rect width="100%" height="100%" fill="url(#fade)"/><rect width="100%" height="100%" filter="url(#grain)"/></svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text('\n'.join(s))
