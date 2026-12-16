"""Fundo: rua de comércio ao anoitecer (padaria, oficina, loja, mercearia) com o
'teto' em linhas douradas subindo em três degraus acima dos telhados."""
import random, sys
from pathlib import Path
random.seed(193)
W, H = 1080, 1350
G = 470  # calçada
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1622"/><stop offset=".2" stop-color="#1a2534"/><stop offset=".3" stop-color="#3a3026"/><stop offset=".36" stop-color="#4a3a24"/><stop offset=".42" stop-color="#0c0b0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="lit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0cd86"/><stop offset="1" stop-color="#a9772f"/></linearGradient>
<linearGradient id="spill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3b96a" stop-opacity=".34"/><stop offset="1" stop-color="#e3b96a" stop-opacity="0"/></linearGradient>
<radialGradient id="lamp"><stop offset="0" stop-color="#ffe3a6" stop-opacity=".6"/><stop offset=".25" stop-color="#e3b96a" stop-opacity=".22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity=".45"/><stop offset=".1" stop-color="#0a0a0a" stop-opacity="0"/><stop offset=".35" stop-color="#0a0a0a" stop-opacity="0"/><stop offset=".415" stop-color="#0a0a0a" stop-opacity=".88"/><stop offset=".44" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="vign" cx=".5" cy=".24" r=".78"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".62"/></radialGradient>
<filter id="b3"><feGaussianBlur stdDeviation="4"/></filter><filter id="b1"><feGaussianBlur stdDeviation="1.4"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="9"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .07"/></feComponentTransfer></filter>
</defs><rect width="100%" height="100%" fill="url(#sky)"/>''']
a = s.append
def R(x, y, w, h, f, o=1, e=''): a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" fill-opacity="{o}" {e}/>')
def L(x1, y1, x2, y2, c, w=1, o=1, e=''): a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}" {e}/>')
def P(pts, f, o=1): a(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{f}" fill-opacity="{o}"/>')

for _ in range(46):
    a(f'<circle cx="{random.randint(0,W)}" cy="{random.randint(10,250)}" r="{random.choice([.8,1,1.4])}" fill="#dfe6ee" fill-opacity="{random.uniform(.12,.45):.2f}"/>')
# morros e prédios distantes
P([(0,G),(0,352),(130,318),(280,346),(430,306),(600,342),(770,300),(930,336),(1080,312),(1080,G)], '#141a22')
x = 0
while x < W:
    w = random.randint(34, 64); h = random.randint(120, 178)
    R(x, G-h, w, h, '#0f141b')
    for yy in range(int(G-h+10), G-60, 15):
        for xx in range(int(x+7), int(x+w-8), 12):
            if random.random() < .2: R(xx, yy, 5, 7, '#e3b96a', round(random.uniform(.15,.45),2))
    x += w + random.randint(0, 16)

# teto: três degraus dourados subindo da esquerda para a direita
steps = [(60, 372, 262), (372, 704, 212), (704, 1020, 162)]
for i, (x0, x1, y) in enumerate(steps):
    L(x0, y, x1, y, '#c9a45c', 9, .28, 'filter="url(#b3)"')
    L(x0, y, x1, y, '#e0bd78', 3, .95)
    for xx in range(x0+14, x1, 22): L(xx, y, xx-8, y-9, '#c9a45c', 1.2, .4)
    if i: L(x0, y, x0, steps[i-1][2], '#c9a45c', 1.6, .7, 'stroke-dasharray="5 6"')
# seta discreta no último degrau
L(985, 150, 985, 126, '#e0bd78', 0, 0)

def windows(x, y, w, n, h=34):
    cw = w / n
    for i in range(n):
        wx = x + i*cw + cw*.22; ww = cw*.56
        on = random.random() < .55
        R(wx-3, y-3, ww+6, h+6, '#0a0d11')
        R(wx, y, ww, h, 'url(#lit)' if on else '#1c2531', .75 if on else 1)
        L(wx+ww/2, y, wx+ww/2, y+h, '#0a0d11', 1.6); L(wx, y+h*.45, wx+ww, y+h*.45, '#0a0d11', 1.4)
        R(wx-5, y+h+3, ww+10, 3, '#39414c')
def awning(x, y, w, n, c1, c2, d=24):
    cw = w/n
    for i in range(n):
        c = c1 if i % 2 == 0 else c2
        P([(x+i*cw+6-(12*i/n), y), (x+(i+1)*cw+6-(12*(i+1)/n), y), (x-4+(i+1)*(w+8)/n, y+d), (x-4+i*(w+8)/n, y+d)], c)
        ax = x-4+i*(w+8)/n; aw = (w+8)/n
        a(f'<path d="M{ax:.1f},{y+d} h{aw:.1f} a{aw/2:.1f},7 0 0 1 {-aw:.1f},0 z" fill="{c}" fill-opacity=".85"/>')
    L(x+6, y, x+w-6, y, '#e0bd78', 1.4, .5)
def building(x, w, top, wall, par):
    R(x, top, w, G-top, wall); R(x-4, top-8, w+8, 10, par); L(x-4, top-8, x+w+4, top-8, '#c9a45c', 1.2, .45)
    R(x+w-8, top, 8, G-top, '#000', .25)
def sign(x, y, w):
    R(x, y, w, 18, '#0b0d10', 1, 'rx="2"'); a(f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="2" fill="none" stroke="#c9a45c" stroke-opacity=".6"/>')
def spill(x, w): P([(x, G), (x+w, G), (x+w+34, G+80), (x-34, G+80)], 'url(#spill)')

# 1. padaria
building(60, 226, 306, '#252a31', '#343b45'); windows(76, 322, 194, 4, 30)
sign(120, 368, 106)
a('<path d="M150,377 q23,-11 46,0 q-23,9 -46,0z" fill="#c9a45c"/>')
R(78, 414, 124, G-414, 'url(#lit)', .95); R(212, 410, 54, G-410, '#0b0e12'); R(217, 415, 44, G-415, 'url(#lit)', .6)
for yy in (434, 454):
    R(78, yy, 124, 2.5, '#4a3515')
    for xx in range(84, 196, 16): a(f'<ellipse cx="{xx+5}" cy="{yy-4}" rx="6.5" ry="4" fill="#6d4618"/>')
awning(66, 390, 208, 10, '#c9a45c', '#2c2519', 18); spill(78, 124)
# 2. oficina
building(296, 214, 334, '#1d232b', '#2c343e'); sign(338, 344, 130)
a('<g transform="translate(403,353)"><circle r="6.5" fill="none" stroke="#c9a45c" stroke-width="3" stroke-dasharray="3 2.1"/><circle r="4.4" fill="#c9a45c"/><circle r="1.8" fill="#0b0d10"/></g>')
R(316, 374, 174, G-374, '#0a0d11'); R(322, 392, 162, G-392, 'url(#lit)', .72)
for yy in range(376, 392, 4): R(320, yy, 166, 2.6, '#4d5661')
R(352, 436, 102, 18, '#15191f', 1, 'rx="5"'); a('<path d="M368,437 q8,-18 22,-18 h24 q14,0 22,18z" fill="#15191f"/><path d="M376,435 q6,-11 15,-11 h9 v11z M405,424 h9 q8,0 14,11 h-23z" fill="#c2954a"/>')
for cx in (372, 434): a(f'<circle cx="{cx}" cy="455" r="9" fill="#07090b"/><circle cx="{cx}" cy="455" r="4" fill="#545d68"/>')
R(330, 400, 2.5, 34, '#4a3515'); R(466, 398, 12, 34, '#4a3515'); spill(322, 162)
# 3. loja (sobrado)
building(520, 238, 268, '#2a2d31', '#3a4049'); windows(536, 286, 206, 4, 34); windows(536, 336, 206, 4, 30)
sign(584, 377, 110); a('<path d="M627,381 l6,-2 q6,5 12,0 l6,2 l5,5 l-5,3 l-2,-2 v6 h-20 v-6 l-2,2 l-5,-3z" fill="#c9a45c"/>')
R(536, 418, 84, G-418, 'url(#lit)', .95); R(662, 418, 84, G-418, 'url(#lit)', .95); R(626, 414, 30, G-414, '#0b0e12'); R(630, 418, 22, G-418, 'url(#lit)', .55)
for mx in (558, 596, 686, 722):
    a(f'<path d="M{mx-8},{G-4} l3,-24 q-5,-8 -1,-12 h12 q4,4 -1,12 l3,24z" fill="#2a1e0e"/><circle cx="{mx}" cy="{G-45}" r="3.6" fill="#2a1e0e"/>')
awning(528, 396, 222, 9, '#56616e', '#222931', 17); spill(536, 84); spill(662, 84)
# 4. mercearia do campo
building(768, 252, 318, '#22272e', '#333b45'); windows(786, 332, 216, 4, 28)
sign(838, 372, 112); a('<path d="M894,375 q-9,6 0,12 q9,-6 0,-12z M884,378 q0,9 8,9 M904,378 q0,9 -8,9" fill="#c9a45c" stroke="#c9a45c" stroke-width="1"/>')
R(786, 416, 150, G-416, 'url(#lit)', .95); R(950, 410, 52, G-410, '#0b0e12'); R(955, 415, 42, G-415, 'url(#lit)', .6)
for xx in range(792, 930, 24):
    R(xx, 452, 20, 18, '#3b2812'); 
    for k in range(3): a(f'<circle cx="{xx+4+k*6}" cy="450" r="3.8" fill="{random.choice(["#8a5a20","#6f7a35","#93401f"])}"/>')
awning(776, 392, 236, 11, '#c9a45c', '#2c2519', 18); spill(786, 150)

# postes
for px in (291, 763):
    L(px, G+6, px, 356, '#4d5661', 3); L(px-9, 358, px+9, 358, '#4d5661', 2.4)
    a(f'<circle cx="{px}" cy="350" r="62" fill="url(#lamp)"/><circle cx="{px}" cy="350" r="5.5" fill="#ffe3a6"/>')
R(0, G, W, 4, '#4a4337', .7); R(0, G+4, W, 10, '#15140f', .6)
L(0, G+34, W, G+34, '#c9a45c', 1.5, .22, 'stroke-dasharray="36 26"')
# bicicleta de entrega
a(f'<g transform="translate(40,{G-13})" fill="none" stroke="#8a93a0" stroke-width="2"><circle r="12"/><circle cx="-29" r="12"/></g>' if False else '')
a('<rect width="100%" height="100%" fill="url(#fade)"/><rect width="100%" height="100%" fill="url(#vign)"/><rect width="100%" height="100%" filter="url(#grain)"/></svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text('\n'.join(s))
