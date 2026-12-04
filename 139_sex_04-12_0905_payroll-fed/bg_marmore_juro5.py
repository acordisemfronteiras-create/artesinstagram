"""Fundo: fachada neoclássica de mármore (banco central genérico, sem marcas) ao anoitecer,
com a linha dourada do juro longo subindo no céu e rompendo a marca tracejada de 5%."""
import random, sys
from pathlib import Path
random.seed(41)
W, H = 1080, 1350
HZ = 440  # linha do chão / horizonte
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e1420"/><stop offset="0.20" stop-color="#18202d"/>
 <stop offset="0.31" stop-color="#2b2723"/><stop offset="0.36" stop-color="#3b2e1f"/>
 <stop offset="0.42" stop-color="#0d0d0d"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.72" cy="0.13" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="marble" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#3a3630"/><stop offset="1" stop-color="#1c1a17"/></linearGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#25221e"/><stop offset="0.35" stop-color="#5a5247"/>
 <stop offset="0.6" stop-color="#3d382f"/><stop offset="1" stop-color="#1a1815"/></linearGradient>
<linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.15"/><stop offset="0.6" stop-color="#c9a45c" stop-opacity="0.75"/>
 <stop offset="1" stop-color="#e8c983" stop-opacity="1"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.10"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.29" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.335" stop-color="#0a0a0a" stop-opacity="0.8"/>
 <stop offset="0.37" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.25" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="soft"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

# estrelas discretas
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(130, 300)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.4):.1f}" fill="#e9e1d0" fill-opacity="{random.uniform(.08,.3):.2f}"/>')

# grade do gráfico no céu
for gy in (175, 215, 255, 295):
    s.append(f'<line x1="60" y1="{gy}" x2="{W-60}" y2="{gy}" stroke="#8796a8" stroke-opacity="0.07"/>')
# marca de 5% tracejada
Y5 = 196
s.append(f'<line x1="60" y1="{Y5}" x2="{W-60}" y2="{Y5}" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.6" stroke-dasharray="10 9"/>')
s.append(f'<text x="64" y="{Y5-10}" text-anchor="start" font-family="Georgia,serif" font-size="22" fill="#c9a45c" fill-opacity="0.8">5%</text>')

roof = 272
# série do juro longo: sobe com oscilações e rompe 5% no fim
pts, x, y = [], 60, 300
while x <= W - 80:
    pts.append((x, y))
    x += 22
    drift = -2.6 if x < W * 0.7 else -4.2
    y = max(150, min(318, y + drift + random.uniform(-9, 8)))
pts[-1] = (pts[-1][0], 168); pts[-2] = (pts[-2][0], 184)
path = " ".join(f"{'M' if i==0 else 'L'}{px:.0f},{py:.0f}" for i, (px, py) in enumerate(pts))
s.append(f'<path d="{path} L{pts[-1][0]:.0f},{roof+2} L60,{roof+2} Z" fill="url(#area)"/>')
s.append(f'<path d="{path}" fill="none" stroke="#e3b96a" stroke-width="7" stroke-opacity="0.25" filter="url(#blur6)"/>')
s.append(f'<path d="{path}" fill="none" stroke="url(#line)" stroke-width="3.2" stroke-linejoin="round"/>')
ex, ey = pts[-1]
s.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="16" fill="#e8c983" fill-opacity="0.18" filter="url(#soft)"/>')
s.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="6" fill="#f0d79c"/>')

# ---- edifício neoclássico (vista frontal, largo e baixo) ----
bx0, bx1 = 150, 930
roof, attic_b, ent_b = 272, 300, 314   # topo, base do ático, base do entablamento
stylo = 408                            # base das colunas / topo da escadaria
# corpo e laterais mais baixas
s.append(f'<rect x="60" y="322" width="{bx0-60+20}" height="{HZ-322}" fill="#191714"/>')
s.append(f'<rect x="{bx1-20}" y="322" width="{W-60-bx1+20}" height="{HZ-322}" fill="#191714"/>')
for x0, x1 in ((60, bx0), (bx1, W - 60)):
    xx = x0 + 14
    while xx < x1 - 18:
        for wy in (340, 380):
            lit = random.random() < 0.3
            s.append(f'<rect x="{xx}" y="{wy}" width="14" height="24" fill="{"#e3b96a" if lit else "#0c0b0a"}" fill-opacity="{0.45 if lit else 0.9}"/>')
        xx += 30
s.append(f'<rect x="{bx0}" y="{roof}" width="{bx1-bx0}" height="{HZ-roof}" fill="url(#marble)"/>')
# ático e cornija
s.append(f'<rect x="{bx0-8}" y="{attic_b-4}" width="{bx1-bx0+16}" height="6" fill="#5b5348"/>')
s.append(f'<rect x="{bx0-14}" y="{ent_b-4}" width="{bx1-bx0+28}" height="7" fill="#6a6153"/>')
s.append(f'<line x1="{bx0}" y1="{roof}" x2="{bx1}" y2="{roof}" stroke="#c9a45c" stroke-opacity="0.35"/>')
# friso com faixa de inscrição vazia
s.append(f'<rect x="{bx0+260}" y="{attic_b+3}" width="{bx1-bx0-520}" height="8" fill="#2a2621"/>')
# recesso escuro atrás das colunas (com luz quente do saguão)
s.append(f'<rect x="{bx0+20}" y="{ent_b+3}" width="{bx1-bx0-40}" height="{stylo-ent_b-3}" fill="#0c0b0a"/>')
s.append(f'<rect x="{bx0+60}" y="{ent_b+30}" width="{bx1-bx0-120}" height="{stylo-ent_b-34}" fill="#d9ad62" fill-opacity="0.13" filter="url(#soft)"/>')
# portas/janelas altas iluminadas no recesso
n = 14
step = (bx1 - bx0 - 40) / n
for i in range(n):
    cx = bx0 + 20 + step * (i + 0.5)
    op = random.uniform(0.25, 0.55)
    s.append(f'<rect x="{cx-9:.1f}" y="{ent_b+30}" width="18" height="{stylo-ent_b-48}" fill="#e3b96a" fill-opacity="{op:.2f}"/>')
# colunas
nc = 15
cstep = (bx1 - bx0 - 30) / (nc - 1)
for i in range(nc):
    cx = bx0 + 15 + cstep * i
    s.append(f'<rect x="{cx-11:.1f}" y="{ent_b+3}" width="22" height="{stylo-ent_b-3}" fill="url(#col)"/>')
    s.append(f'<rect x="{cx-15:.1f}" y="{ent_b+3}" width="30" height="6" fill="#6d6457"/>')
    s.append(f'<rect x="{cx-15:.1f}" y="{stylo-6}" width="30" height="6" fill="#4e473d"/>')
    for k in (-5, 0, 5):
        s.append(f'<line x1="{cx+k:.1f}" y1="{ent_b+10}" x2="{cx+k:.1f}" y2="{stylo-7}" stroke="#1a1815" stroke-opacity="0.45" stroke-width="1"/>')
# escadaria
for k in range(4):
    y = stylo + k * 8
    s.append(f'<rect x="{bx0-10-k*14}" y="{y}" width="{bx1-bx0+20+k*28}" height="8" fill="{["#4a443b","#3c372f","#2f2b25","#24211c"][k]}"/>')
    s.append(f'<line x1="{bx0-10-k*14}" y1="{y}" x2="{bx1+10+k*14}" y2="{y}" stroke="#c9a45c" stroke-opacity="0.12"/>')
# postes de luz
for lx in (110, 970):
    s.append(f'<line x1="{lx}" y1="{HZ-70}" x2="{lx}" y2="{HZ}" stroke="#3a352e" stroke-width="3"/>')
    s.append(f'<circle cx="{lx}" cy="{HZ-74}" r="7" fill="#f0d79c" fill-opacity="0.85"/>')
    s.append(f'<circle cx="{lx}" cy="{HZ-74}" r="26" fill="#e3b96a" fill-opacity="0.18" filter="url(#soft)"/>')
# chão / praça
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="60" fill="#080808"/>')
s.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.18"/>')
s.append(f'<rect x="{bx0}" y="{HZ}" width="{bx1-bx0}" height="40" fill="#d9ad62" fill-opacity="0.05" filter="url(#soft)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
