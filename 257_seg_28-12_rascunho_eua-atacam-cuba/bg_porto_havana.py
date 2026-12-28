"""Fundo: porto ao amanhecer com guindastes de estaleiro, fumaça e linha de mercado em queda."""
import random
random.seed(28)
W, H = 1080, 1350
HZ = 430  # horizonte (linha d'água)
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d131d"/><stop offset="0.20" stop-color="#151d2a"/>
 <stop offset="0.29" stop-color="#2a2830"/><stop offset="0.315" stop-color="#4a3826"/>
 <stop offset="0.33" stop-color="#1a1714"/><stop offset="0.45" stop-color="#0c0c0c"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.66" cy="0.31" r="0.42">
 <stop offset="0" stop-color="#d08a3a" stop-opacity="0.55"/><stop offset="0.35" stop-color="#8a5a2a" stop-opacity="0.22"/>
 <stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<linearGradient id="smoke" x1="0" y1="1" x2="0" y2="0">
 <stop offset="0" stop-color="#6b5a48" stop-opacity="0.55"/><stop offset="0.5" stop-color="#3d3a3a" stop-opacity="0.35"/>
 <stop offset="1" stop-color="#2a2d33" stop-opacity="0"/></linearGradient>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="blur3"><feGaussianBlur stdDeviation="3"/></filter>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.36" stop-color="#0a0a0a" stop-opacity="0.55"/>
 <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')
# estrelas
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(130, 300)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(0.5,1.4):.1f}" fill="#efe6d6" opacity="{random.uniform(0.15,0.55):.2f}"/>')
# linha de mercado em queda (dourada, discreta)
pts, x, y = [], 110, 160
while x <= 480:
    pts.append((x, y)); x += 26; y += random.uniform(-4, 18)
path = ' '.join(f'{px:.0f},{py:.0f}' for px, py in pts)
s.append(f'<polyline points="{path}" fill="none" stroke="#c9a45c" stroke-width="2.2" opacity="0.55"/>')
for px, py in pts[::3]:
    s.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="3" fill="#c9a45c" opacity="0.6"/>')
s.append(f'<line x1="110" y1="330" x2="480" y2="330" stroke="#c9a45c" stroke-width="1" opacity="0.15" stroke-dasharray="4 6"/>')
# fumaça subindo do estaleiro
for i in range(9):
    cx = 700 + i * 9 + random.uniform(-15, 15); cy = 395 - i * 28
    rx = 38 + i * 12; ry = 26 + i * 8
    s.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx}" ry="{ry}" fill="#5a4e44" filter="url(#blur8)" opacity="{0.55 - i*0.05:.2f}"/>')
s.append(f'<ellipse cx="705" cy="{HZ-14}" rx="70" ry="16" fill="#e0a050" opacity="0.45" filter="url(#blur8)"/>')
# skyline distante (genérico, à esquerda)
x = 40
while x < 520:
    w = random.randint(16, 40); h = random.randint(14, 58)
    s.append(f'<rect x="{x}" y="{HZ-h}" width="{w}" height="{h}" fill="#141619"/>')
    for _ in range(random.randint(0, 3)):
        wx = x + random.randint(3, max(4, w-5)); wy = HZ - random.randint(5, max(6, h-4))
        s.append(f'<rect x="{wx}" y="{wy}" width="2.5" height="3" fill="#d9b56e" opacity="{random.uniform(0.3,0.8):.2f}"/>')
    x += w + random.randint(0, 4)
# cúpula/forte genérico na ponta esquerda
s.append(f'<path d="M30 {HZ} L30 {HZ-30} L90 {HZ-30} L90 {HZ} Z" fill="#121315"/>')
s.append(f'<rect x="52" y="{HZ-58}" width="14" height="28" fill="#121315"/><circle cx="59" cy="{HZ-62}" r="5" fill="#d9b56e" opacity="0.7"/>')
# cais e estaleiro
s.append(f'<rect x="540" y="{HZ-10}" width="520" height="10" fill="#101113"/>')
s.append(f'<path d="M600 {HZ-10} L612 {HZ-44} L840 {HZ-44} L870 {HZ-10} Z" fill="#131416"/>')  # casco no dique
s.append(f'<rect x="650" y="{HZ-66}" width="70" height="22" fill="#131416"/><rect x="668" y="{HZ-84}" width="26" height="18" fill="#131416"/>')
def crane(x0, h, arm, flip=1):
    top = HZ - 10 - h
    g = [f'<g stroke="#17191c" fill="none" stroke-width="5">']
    g.append(f'<line x1="{x0-16}" y1="{HZ-10}" x2="{x0}" y2="{top}"/><line x1="{x0+16}" y1="{HZ-10}" x2="{x0}" y2="{top}"/>')
    for k in range(1, 6):
        yy = HZ - 10 - h * k / 6; d = 16 * (1 - k / 6)
        g.append(f'<line x1="{x0-d:.0f}" y1="{yy:.0f}" x2="{x0+d:.0f}" y2="{yy:.0f}" stroke-width="2"/>')
    g.append(f'<line x1="{x0 - 40*flip}" y1="{top}" x2="{x0 + arm*flip}" y2="{top}" stroke-width="6"/>')
    g.append(f'<line x1="{x0}" y1="{top-30}" x2="{x0 + arm*0.8*flip:.0f}" y2="{top}" stroke-width="2"/>')
    g.append(f'<line x1="{x0}" y1="{top-30}" x2="{x0 - 40*flip}" y2="{top}" stroke-width="2"/>')
    g.append(f'<line x1="{x0}" y1="{top}" x2="{x0}" y2="{top-30}" stroke-width="4"/>')
    hx = x0 + arm * 0.65 * flip
    g.append(f'<line x1="{hx:.0f}" y1="{top}" x2="{hx:.0f}" y2="{top+70}" stroke-width="1.5"/></g>')
    g.append(f'<circle cx="{x0}" cy="{top-32}" r="3.5" fill="#e05a3a" opacity="0.85"/>')
    return ''.join(g)
s.append(crane(600, 210, 190))
s.append(crane(930, 250, 220, -1))
s.append(crane(1040, 170, 120, -1))
# armazéns à direita
s.append(f'<path d="M880 {HZ-10} L880 {HZ-40} L940 {HZ-56} L1000 {HZ-40} L1000 {HZ-10} Z" fill="#111214"/>')
# água: reflexos dourados
for i in range(60):
    y = HZ + 4 + i * 1.6 + random.uniform(0, 1)
    if y > HZ + 95: break
    cx = 705 + random.uniform(-60, 60); w = random.uniform(30, 150) * (1 - i / 70)
    s.append(f'<rect x="{cx - w/2:.0f}" y="{y:.0f}" width="{w:.0f}" height="1.4" fill="#d9a55a" opacity="{0.45*(1-i/60):.2f}"/>')
for i in range(40):
    y = HZ + 6 + random.uniform(0, 70); x = random.uniform(40, 520); w = random.uniform(8, 40)
    s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="1" fill="#d9b56e" opacity="{random.uniform(0.05,0.2):.2f}"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append('</svg>')
open('bg.svg', 'w').write('\n'.join(s))
print('bg.svg ok')
