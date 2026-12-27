"""Fundo: última semana de 2026. Skyline noturno de distrito financeiro com uma torre de
relógio no centro marcando 23h55 (a virada do ano), fogos dourados discretos no céu e um
telão num prédio com linha de gráfico e três barras acesas (os três pregões) e duas apagadas.
Horizonte em ~y=430; metade de baixo termina em #0a0a0a."""
import math, random, sys
from pathlib import Path

random.seed(2712)
W, H = 1080, 1350
HZ = 432
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b111c"/><stop offset="0.20" stop-color="#121a28"/>
 <stop offset="0.30" stop-color="#1a1d24"/><stop offset="0.34" stop-color="#1e1a14"/>
 <stop offset="0.42" stop-color="#0d0c0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="halo" cx="0.5" cy="0.16" r="0.45">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="bld" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#18202c"/><stop offset="1" stop-color="#0e1218"/></linearGradient>
<linearGradient id="bld2" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#121821"/><stop offset="1" stop-color="#0b0e12"/></linearGradient>
<linearGradient id="tower" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#151b25"/><stop offset="0.5" stop-color="#222a36"/><stop offset="1" stop-color="#121720"/></linearGradient>
<radialGradient id="face" cx="0.5" cy="0.45" r="0.6">
 <stop offset="0" stop-color="#2e2718"/><stop offset="0.8" stop-color="#1b170f"/><stop offset="1" stop-color="#14110b"/></radialGradient>
<radialGradient id="faceglow" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#e8c47a" stop-opacity="0.35"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="screen" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#16130d"/><stop offset="1" stop-color="#0f0d09"/></linearGradient>
<linearGradient id="refl" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.09" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.315" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.38" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.44" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.85">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#halo)"/>')

# estrelas
for _ in range(110):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    if 70 < y < 120: continue
    r = random.choice([0.6, 0.8, 1.0, 1.3])
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#e9dfc9" opacity="{random.uniform(0.15,0.55):.2f}"/>')

# fogos dourados (discretos, longe do topo de texto em y~95)
def firework(cx, cy, R, n, op):
    g = [f'<g opacity="{op}">']
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.9}" fill="#c9a45c" opacity="0.06" filter="url(#blur6)"/>')
    for i in range(n):
        a = 2*math.pi*i/n + random.uniform(-0.05, 0.05)
        r1, r2 = R*0.22, R*random.uniform(0.78, 1.0)
        x1, y1 = cx + r1*math.cos(a), cy + r1*math.sin(a)
        x2, y2 = cx + r2*math.cos(a), cy + r2*math.sin(a) + R*0.06
        g.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#d9b56c" stroke-width="1.6" stroke-linecap="round" opacity="0.75"/>')
        g.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="2.3" fill="#ffe1a0"/>')
        # rastro de faíscas
        for k in range(2):
            t = random.uniform(1.05, 1.25)
            g.append(f'<circle cx="{cx + r2*t*math.cos(a):.1f}" cy="{cy + r2*t*math.sin(a) + R*0.12:.1f}" r="1.1" fill="#f1d08c" opacity="0.6"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="#fff0c8"/>')
    g.append('</g>')
    return "".join(g)
s.append(firework(80, 178, 50, 22, 0.9))
s.append(firework(1000, 186, 52, 22, 0.9))
s.append(firework(745, 166, 32, 16, 0.6))
s.append(firework(345, 170, 28, 14, 0.5))
# trilhas subindo
for x0, y0, x1, y1 in [(84, 230, 80, 196), (996, 245, 1000, 206)]:
    s.append(f'<path d="M{x0},{y0} Q{(x0+x1)/2+6},{(y0+y1)/2} {x1},{y1}" stroke="#c9a45c" stroke-width="1.4" fill="none" opacity="0.35" stroke-dasharray="3 5"/>')

# camada de fundo de prédios (mais escura)
x = -10
while x < W:
    w = random.randint(50, 95); h = random.randint(110, 230)
    s.append(f'<rect x="{x}" y="{HZ-h}" width="{w}" height="{h}" fill="url(#bld2)"/>')
    for wy in range(HZ-h+14, HZ-10, 16):
        for wx in range(x+8, x+w-8, 13):
            if random.random() < 0.16:
                s.append(f'<rect x="{wx}" y="{wy}" width="5" height="7" fill="#c9a45c" opacity="{random.uniform(0.15,0.45):.2f}"/>')
    x += w + random.randint(0, 6)

# prédios da frente (deixando o centro para a torre)
def building(x, w, h, lit=0.22, crown=None):
    y = HZ - h
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#bld)" stroke="#2a3240" stroke-width="1"/>')
    if crown == "step":
        s.append(f'<rect x="{x+w*0.15}" y="{y-22}" width="{w*0.7}" height="22" fill="url(#bld)" stroke="#2a3240"/>')
        s.append(f'<rect x="{x+w*0.35}" y="{y-40}" width="{w*0.3}" height="18" fill="url(#bld)" stroke="#2a3240"/>')
        s.append(f'<line x1="{x+w/2}" y1="{y-40}" x2="{x+w/2}" y2="{y-72}" stroke="#3a4352" stroke-width="2"/>')
        s.append(f'<circle cx="{x+w/2}" cy="{y-73}" r="2.6" fill="#e0b765"/>')
    elif crown == "slant":
        s.append(f'<polygon points="{x},{y} {x+w},{y-34} {x+w},{y}" fill="url(#bld)" stroke="#2a3240"/>')
    for wy in range(y+16, HZ-12, 19):
        for wx in range(int(x)+10, int(x+w)-10, 16):
            if random.random() < lit:
                s.append(f'<rect x="{wx}" y="{wy}" width="7" height="10" fill="#d9b56c" opacity="{random.uniform(0.35,0.85):.2f}"/>')
            else:
                s.append(f'<rect x="{wx}" y="{wy}" width="7" height="10" fill="#1f2734" opacity="0.8"/>')

building(20, 120, 205, 0.25, "slant")
building(150, 100, 222, 0.2, "step")
building(830, 110, 214, 0.22, "step")
building(948, 130, 190, 0.26)

# prédio do telão (esquerda do centro)
bx, bw, bh = 262, 170, 215
by = HZ - bh
s.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="url(#bld)" stroke="#2a3240"/>')
sx, sy, sw, sh = bx+14, by+18, bw-28, 96
s.append(f'<rect x="{sx-4}" y="{sy-4}" width="{sw+8}" height="{sh+8}" fill="#0b0a08" stroke="#5c4b2c" stroke-width="1.5"/>')
s.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="url(#screen)"/>')
for gy in range(sy+16, sy+sh, 20):
    s.append(f'<line x1="{sx}" y1="{gy}" x2="{sx+sw}" y2="{gy}" stroke="#2c2618" stroke-width="1"/>')
pts = []
vals = [0.55, 0.62, 0.48, 0.58, 0.40, 0.52, 0.35, 0.44, 0.30, 0.38, 0.26]
for i, v in enumerate(vals):
    pts.append(f'{sx+6+i*(sw-12)/(len(vals)-1):.1f},{sy+sh*v:.1f}')
s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#e0b765" stroke-width="2.2" stroke-linejoin="round"/>')
s.append(f'<circle cx="{pts[-1].split(",")[0]}" cy="{pts[-1].split(",")[1]}" r="3.4" fill="#ffe1a0"/>')
# 5 barras: 3 acesas (pregões), 2 apagadas
for i in range(5):
    bxx = sx + 14 + i*24
    hh = [26, 34, 42, 18, 18][i]
    on = i < 3
    s.append(f'<rect x="{bxx}" y="{sy+sh-6-hh}" width="14" height="{hh}" fill="{"#c9a45c" if on else "#2b2519"}" opacity="{0.9 if on else 1}"/>')
for wy in range(sy+sh+20, HZ-12, 19):
    for wx in range(bx+12, bx+bw-10, 16):
        s.append(f'<rect x="{wx}" y="{wy}" width="7" height="10" fill="{"#d9b56c" if random.random()<0.25 else "#1f2734"}" opacity="0.7"/>')

# prédio à direita do centro
building(648, 165, 230, 0.22)

# torre do relógio central
tx, tw = 540, 150
t_top = 158
s.append(f'<rect x="{tx-tw/2-30}" y="{HZ-260}" width="{tw+60}" height="260" fill="url(#tower)" stroke="#2f3846"/>')
s.append(f'<rect x="{tx-tw/2}" y="{t_top+120}" width="{tw}" height="{HZ-260-(t_top+120)}" fill="url(#tower)" stroke="#2f3846"/>')
# colunas na base
for i in range(6):
    cx = tx - tw/2 - 18 + i*(tw+36)/5
    s.append(f'<rect x="{cx-5}" y="{HZ-236}" width="10" height="200" fill="#1c2330" stroke="#323b4a" stroke-width="0.8"/>')
s.append(f'<rect x="{tx-tw/2-38}" y="{HZ-266}" width="{tw+76}" height="10" fill="#262e3b"/>')
s.append(f'<rect x="{tx-tw/2-38}" y="{HZ-36}" width="{tw+76}" height="36" fill="#161c26"/>')
# portal iluminado
s.append(f'<path d="M{tx-26},{HZ-36} L{tx-26},{HZ-120} Q{tx},{HZ-150} {tx+26},{HZ-120} L{tx+26},{HZ-36} Z" fill="#2a2214" stroke="#6a5530"/>')
s.append(f'<path d="M{tx-18},{HZ-36} L{tx-18},{HZ-116} Q{tx},{HZ-138} {tx+18},{HZ-116} L{tx+18},{HZ-36} Z" fill="#c9a45c" opacity="0.28"/>')
# janelas da torre
for wy in range(t_top+260, HZ-280, 28):
    for wx in (tx-40, tx-12, tx+16):
        s.append(f'<rect x="{wx}" y="{wy}" width="22" height="16" fill="{"#d9b56c" if random.random()<0.35 else "#1c2330"}" opacity="0.7"/>')
# bloco do relógio
cy_clock = t_top + 182
s.append(f'<rect x="{tx-tw/2-8}" y="{t_top+100}" width="{tw+16}" height="170" fill="#1a212c" stroke="#3a4352" stroke-width="1.2"/>')
s.append(f'<circle cx="{tx}" cy="{cy_clock}" r="92" fill="url(#faceglow)"/>')
s.append(f'<circle cx="{tx}" cy="{cy_clock}" r="62" fill="url(#face)" stroke="#c9a45c" stroke-width="3"/>')
s.append(f'<circle cx="{tx}" cy="{cy_clock}" r="55" fill="none" stroke="#8a7140" stroke-width="1"/>')
for i in range(60):
    a = math.radians(i*6 - 90)
    r1 = 49 if i % 5 else 44
    s.append(f'<line x1="{tx+r1*math.cos(a):.1f}" y1="{cy_clock+r1*math.sin(a):.1f}" x2="{tx+53*math.cos(a):.1f}" y2="{cy_clock+53*math.sin(a):.1f}" stroke="#c9a45c" stroke-width="{2.4 if i%5==0 else 0.8}"/>')
# ponteiros: 23h55
ah = math.radians((11 + 55/60)*30 - 90); am = math.radians(55*6 - 90)
s.append(f'<line x1="{tx}" y1="{cy_clock}" x2="{tx+30*math.cos(ah):.1f}" y2="{cy_clock+30*math.sin(ah):.1f}" stroke="#f1e2bd" stroke-width="5" stroke-linecap="round"/>')
s.append(f'<line x1="{tx}" y1="{cy_clock}" x2="{tx+46*math.cos(am):.1f}" y2="{cy_clock+46*math.sin(am):.1f}" stroke="#f1e2bd" stroke-width="3" stroke-linecap="round"/>')
s.append(f'<circle cx="{tx}" cy="{cy_clock}" r="4.5" fill="#c9a45c"/>')
# telhado / agulha
s.append(f'<polygon points="{tx-tw/2-14},{t_top+100} {tx},{t_top+18} {tx+tw/2+14},{t_top+100}" fill="#1d2430" stroke="#3a4352" stroke-width="1.2"/>')
s.append(f'<polygon points="{tx-tw/2-14},{t_top+100} {tx},{t_top+18} {tx},{t_top+100}" fill="#c9a45c" opacity="0.06"/>')
s.append(f'<line x1="{tx}" y1="{t_top+18}" x2="{tx}" y2="{t_top-14}" stroke="#8a7140" stroke-width="2.5"/>')
s.append(f'<circle cx="{tx}" cy="{t_top-16}" r="3.5" fill="#e0b765"/>')

# chão / reflexo
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="3" fill="#3a3020" opacity="0.8"/>')
s.append(f'<rect x="0" y="{HZ+3}" width="{W}" height="120" fill="url(#refl)"/>')
s.append(f'<ellipse cx="{tx}" cy="{HZ+14}" rx="220" ry="14" fill="#c9a45c" opacity="0.10" filter="url(#blur6)"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else "bg.svg").write_text("\n".join(s))
