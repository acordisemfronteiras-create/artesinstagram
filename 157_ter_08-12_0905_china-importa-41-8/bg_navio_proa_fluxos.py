"""Fundo: proa de navio porta-contêineres vindo de frente ao amanhecer,
com dois arcos de rota (saída e entrada de mercadorias) no céu."""
import random
from pathlib import Path

random.seed(1208)
W, H = 1080, 1350
HZ = 430  # horizonte
out = []
A = out.append
A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
A('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e141d"/><stop offset="0.20" stop-color="#18202b"/>
 <stop offset="0.29" stop-color="#2f2a25"/><stop offset="0.32" stop-color="#4a3824"/>
 <stop offset="0.33" stop-color="#14161a"/><stop offset="0.5" stop-color="#0c0d0f"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.318" r="0.42">
 <stop offset="0" stop-color="#e0b56a" stop-opacity="0.55"/>
 <stop offset="0.25" stop-color="#c9a45c" stop-opacity="0.18"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="hull" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#0d0f12"/><stop offset="0.48" stop-color="#22262c"/>
 <stop offset="0.52" stop-color="#191c21"/><stop offset="1" stop-color="#0b0c0e"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/>
 <stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.34" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.45" stop-color="#0a0a0a" stop-opacity="1"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
 <stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto">
 <path d="M0,0 L10,5 L0,10 z" fill="#c9a45c"/></marker>
<marker id="ah2" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto">
 <path d="M0,0 L10,5 L0,10 z" fill="#8fa3b8"/></marker>
</defs>''')
A(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
A(f'<rect width="{W}" height="{H}" fill="url(#sun)"/>')
# estrelas
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.6):.1f}" fill="#efe6d6" opacity="{random.uniform(.15,.55):.2f}"/>')
# disco do sol nascente atrás do navio
A(f'<circle cx="540" cy="{HZ}" r="70" fill="#d9ac5f" opacity="0.35"/>')
A(f'<circle cx="540" cy="{HZ}" r="44" fill="#e7c27a" opacity="0.55"/>')
# arcos de rota: exportação (dourado, para a direita) e importação (azulado, para a esquerda)
A('<path d="M140,330 C320,120 760,120 960,300" fill="none" stroke="#c9a45c" stroke-width="2.6" stroke-dasharray="2 9" stroke-linecap="round" marker-end="url(#ah)" opacity="0.9"/>')
A('<path d="M940,370 C760,200 330,200 110,385" fill="none" stroke="#8fa3b8" stroke-width="2.2" stroke-dasharray="2 9" stroke-linecap="round" marker-end="url(#ah2)" opacity="0.7"/>')
for (x, y, c) in [(140, 330, '#c9a45c'), (940, 370, '#8fa3b8')]:
    A(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/><circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{c}" opacity="0.4"/>')
# costa distante com guindastes nos dois lados
for side in (0, 1):
    base = 0 if side == 0 else 760
    A(f'<path d="M{base},{HZ} L{base},{HZ-14} L{base+60},{HZ-20} L{base+140},{HZ-12} L{base+240},{HZ-18} L{base+320},{HZ-10} L{base+320},{HZ} z" fill="#15171a"/>')
    for i in range(3):
        cx = base + 40 + i * 95
        A(f'<g stroke="#262a30" stroke-width="3" fill="none"><path d="M{cx},{HZ-14} L{cx},{HZ-78} M{cx+14},{HZ-14} L{cx+14},{HZ-78} M{cx-30},{HZ-78} L{cx+55},{HZ-78} M{cx},{HZ-40} L{cx+14},{HZ-60}"/></g>')
        A(f'<circle cx="{cx+7}" cy="{HZ-82}" r="2.4" fill="#c9a45c" opacity="0.8"/>')
# mar
A(f'<rect x="0" y="{HZ}" width="{W}" height="140" fill="#0f1114"/>')
for i in range(26):
    y = HZ + 6 + i * 5
    w = random.uniform(40, 220)
    x = random.uniform(0, W - w)
    A(f'<line x1="{x:.0f}" y1="{y}" x2="{x+w:.0f}" y2="{y}" stroke="#c9a45c" stroke-opacity="{random.uniform(.05,.2):.2f}" stroke-width="1.4"/>')
# reflexo do sol na água
for i in range(10):
    y = HZ + 8 + i * 9
    w = 120 - i * 8
    A(f'<rect x="{540-w/2:.0f}" y="{y}" width="{w}" height="2" fill="#e0b56a" opacity="{0.35-i*0.03:.2f}"/>')

# ---- navio de frente ----
cx = 540
deck_y = 362          # convés (topo do casco)
keel_y = HZ + 22      # linha d'água
hw_top, hw_bot = 250, 70
A(f'<path d="M{cx-hw_top},{deck_y} L{cx+hw_top},{deck_y} L{cx+hw_bot},{keel_y} L{cx-hw_bot},{keel_y} z" fill="url(#hull)" stroke="#2c3036" stroke-width="2"/>')
# roda de proa
A(f'<line x1="{cx}" y1="{deck_y+4}" x2="{cx}" y2="{keel_y}" stroke="#3a3f46" stroke-width="2"/>')
# faixa de calado
A(f'<path d="M{cx-hw_bot-18},{keel_y-28} L{cx+hw_bot+18},{keel_y-28} L{cx+hw_bot},{keel_y} L{cx-hw_bot},{keel_y} z" fill="#3b1c1a" opacity="0.85"/>')
# âncoras
for s in (-1, 1):
    ax = cx + s * 140
    A(f'<circle cx="{ax}" cy="{deck_y+40}" r="9" fill="#0a0b0d" stroke="#3a3f46" stroke-width="2"/>')
    A(f'<path d="M{ax},{deck_y+49} L{ax+s*6},{deck_y+80}" stroke="#2b2f35" stroke-width="3"/>')
# borda/amurada iluminada
A(f'<line x1="{cx-hw_top}" y1="{deck_y}" x2="{cx+hw_top}" y2="{deck_y}" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="2"/>')
# contêineres empilhados (frente) em fileiras
cols = 12
cw = (hw_top * 2 - 20) / cols
ch = 22
palette = ['#7a3b2e', '#2e4a5e', '#8a6a2e', '#3c5a3e', '#5b5f66', '#6b2f36', '#284055', '#9a7b3a']
for row in range(4):
    y = deck_y - (row + 1) * ch
    inset = row * 0  # pilhas retas
    for c in range(cols):
        if row == 3 and c in (0, 11):
            continue
        x = cx - hw_top + 10 + c * cw
        col = random.choice(palette)
        A(f'<rect x="{x+1:.1f}" y="{y+1}" width="{cw-2:.1f}" height="{ch-2}" fill="{col}" opacity="0.92"/>')
        for k in range(1, 4):
            A(f'<line x1="{x+1+k*(cw-2)/4:.1f}" y1="{y+3}" x2="{x+1+k*(cw-2)/4:.1f}" y2="{y+ch-3}" stroke="#000" stroke-opacity="0.25" stroke-width="1"/>')
        A(f'<rect x="{x+1:.1f}" y="{y+1}" width="{cw-2:.1f}" height="3" fill="#e9d8b0" opacity="0.12"/>')
# superestrutura (ponte) atrás das pilhas
by = deck_y - 4 * ch
A(f'<rect x="{cx-120}" y="{by-78}" width="240" height="78" fill="#1a1d22" stroke="#2f343b" stroke-width="2"/>')
A(f'<rect x="{cx-160}" y="{by-92}" width="320" height="16" fill="#22262c" stroke="#2f343b" stroke-width="1.5"/>')
for i in range(10):
    A(f'<rect x="{cx-150+i*31}" y="{by-88}" width="22" height="8" fill="#e7c27a" opacity="{random.uniform(.45,.85):.2f}"/>')
for r in range(2):
    for i in range(7):
        if random.random() < 0.7:
            A(f'<rect x="{cx-100+i*29}" y="{by-62+r*26}" width="14" height="10" fill="#e7c27a" opacity="{random.uniform(.25,.7):.2f}"/>')
# mastro e chaminé
A(f'<rect x="{cx-12}" y="{by-122}" width="24" height="30" fill="#202429"/>')
A(f'<rect x="{cx-12}" y="{by-122}" width="24" height="7" fill="#c9a45c" opacity="0.6"/>')
A(f'<line x1="{cx+60}" y1="{by-92}" x2="{cx+60}" y2="{by-128}" stroke="#30343a" stroke-width="3"/>')
A(f'<circle cx="{cx+60}" cy="{by-131}" r="3.5" fill="#e7c27a"/>')
A(f'<circle cx="{cx+60}" cy="{by-131}" r="10" fill="#e7c27a" opacity="0.2"/>')
# luzes de navegação
A(f'<circle cx="{cx-hw_top+6}" cy="{deck_y-6}" r="4" fill="#b8473c"/><circle cx="{cx+hw_top-6}" cy="{deck_y-6}" r="4" fill="#4c9a6a"/>')
# esteira de espuma na proa
for s in (-1, 1):
    A(f'<path d="M{cx+s*hw_bot},{keel_y} Q{cx+s*(hw_bot+90)},{keel_y+8} {cx+s*(hw_bot+230)},{keel_y+30}" fill="none" stroke="#d8d2c4" stroke-opacity="0.35" stroke-width="3"/>')
    A(f'<path d="M{cx+s*(hw_bot-10)},{keel_y+4} Q{cx+s*(hw_bot+70)},{keel_y+16} {cx+s*(hw_bot+170)},{keel_y+48}" fill="none" stroke="#d8d2c4" stroke-opacity="0.18" stroke-width="2"/>')
A(f'<ellipse cx="{cx}" cy="{keel_y+3}" rx="{hw_bot+12}" ry="6" fill="#d8d2c4" opacity="0.25"/>')

A(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
A(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
A('</svg>')
Path(__file__).with_name('bg.svg').write_text('\n'.join(out))
print('bg.svg ok')
