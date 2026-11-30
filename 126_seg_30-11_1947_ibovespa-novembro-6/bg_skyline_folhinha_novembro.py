"""Fundo: skyline genérico ao entardecer com linha de alta dourada atravessando o céu e uma folhinha de calendário 'NOV' virando, para o fechamento mensal da bolsa (sem marcas, sem pessoas)."""
import random, math
random.seed(3011)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b0f15"/><stop offset="0.18" stop-color="#131820"/>
 <stop offset="0.29" stop-color="#2a2116"/><stop offset="0.335" stop-color="#3b2c17"/>
 <stop offset="0.37" stop-color="#0d0c0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.74" cy="0.31" r="0.42">
 <stop offset="0" stop-color="#e8c47a" stop-opacity="0.38"/><stop offset="0.35" stop-color="#c9a45c" stop-opacity="0.12"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#6e5d3a"/><stop offset="0.7" stop-color="#c9a45c"/><stop offset="1" stop-color="#f5e2ad"/></linearGradient>
<linearGradient id="bld" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#151a21"/><stop offset="1" stop-color="#0b0d10"/></linearGradient>
<linearGradient id="bld2" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1217"/><stop offset="1" stop-color="#090a0c"/></linearGradient>
<linearGradient id="paper" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#efe6d6"/><stop offset="1" stop-color="#d9ccb4"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.2"/><stop offset="0.08" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.29" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.345" stop-color="#0a0a0a" stop-opacity="0.7"/>
 <stop offset="0.39" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.06"/></feComponentTransfer></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#sun)"/>''')
# stars
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 230)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.5):.1f}" fill="#efe6d6" opacity="{random.uniform(.12,.45):.2f}"/>')
# faint grid lines in sky (chart)
for gy in range(160, 340, 44):
    s.append(f'<line x1="320" y1="{gy}" x2="1020" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.07" stroke-width="1" stroke-dasharray="4 8"/>')
# gold line chart: month-long path — dip then strong climb at the end
pts = []
n = 22
base = [0.0, -0.4, -0.9, -0.5, -1.3, -1.0, -1.8, -1.4, -2.2, -2.6, -2.0, -2.9, -3.3, -2.6, 1.6, 2.4, 2.1, 2.6, 2.3, 2.8, 2.7, 3.4]
x0, x1 = 330, 990
for i, v in enumerate(base):
    x = x0 + (x1 - x0) * i / (n - 1)
    y = 232 - v * 24 + random.uniform(-3, 3)
    pts.append((x, y))
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
area = d + f" L{x1},420 L{x0},420 Z"
s.append(f'<path d="{area}" fill="url(#area)"/>')
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-width="10" stroke-opacity="0.35" filter="url(#gl)"/>')
s.append(f'<path d="{d}" fill="none" stroke="url(#line)" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
ex, ey = pts[-1]
s.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="20" fill="#f5e2ad" opacity="0.35" filter="url(#gl)"/>')
s.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="7" fill="#f5e2ad"/>')
# day ticks on x
for i in range(n):
    x = x0 + (x1 - x0) * i / (n - 1)
    s.append(f'<line x1="{x:.0f}" y1="132" x2="{x:.0f}" y2="138" stroke="#c9a45c" stroke-opacity="0.18"/>')

# skyline back layer
x = -10
while x < W:
    w = random.randint(40, 90); h = random.randint(40, 100)
    s.append(f'<rect x="{x}" y="{445-h}" width="{w}" height="{h+10}" fill="url(#bld2)"/>')
    x += w + random.randint(-4, 6)
# skyline front layer with windows
x = -20
heights = []
while x < W:
    w = random.randint(60, 120); h = random.randint(60, 120)
    if 380 < x < 520: h = random.randint(120, 150)
    top = 455 - h
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h+20}" fill="url(#bld)" stroke="#c9a45c" stroke-opacity="0.08"/>')
    # rooftop detail
    if random.random() < 0.4:
        s.append(f'<rect x="{x+w*0.3:.0f}" y="{top-14}" width="{w*0.4:.0f}" height="14" fill="#11151b"/>')
    if random.random() < 0.25:
        s.append(f'<line x1="{x+w/2:.0f}" y1="{top}" x2="{x+w/2:.0f}" y2="{top-38}" stroke="#2b2f36" stroke-width="2"/>'
                 f'<circle cx="{x+w/2:.0f}" cy="{top-38}" r="2.5" fill="#e8c47a" opacity="0.8"/>')
    for wy in range(top + 12, 450, 16):
        for wx in range(x + 8, x + w - 10, 14):
            if random.random() < 0.34:
                op = random.uniform(0.25, 0.8)
                col = "#e8c47a" if random.random() < 0.8 else "#cfd6df"
                s.append(f'<rect x="{wx}" y="{wy}" width="6" height="8" fill="{col}" opacity="{op:.2f}"/>')
    x += w + random.randint(2, 14)

# calendar page (NOV) top-left, slightly rotated, with page lifting
cx, cy = 108, 172
s.append(f'<g transform="translate({cx},{cy}) rotate(-6)">')
s.append('<rect x="6" y="10" width="170" height="190" rx="8" fill="#000" opacity="0.55" filter="url(#sh)"/>')
s.append('<rect x="0" y="0" width="170" height="190" rx="8" fill="url(#paper)"/>')
s.append('<rect x="0" y="0" width="170" height="48" rx="8" fill="#c9a45c"/><rect x="0" y="30" width="170" height="18" fill="#c9a45c"/>')
for rx in (40, 130):
    s.append(f'<circle cx="{rx}" cy="0" r="7" fill="#1a1a1a"/><rect x="{rx-3}" y="-18" width="6" height="22" rx="3" fill="#6b6b6b"/>')
s.append('<text x="85" y="35" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="26" letter-spacing="6" fill="#0a0a0a">NOV</text>')
s.append('<text x="85" y="150" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="92" fill="#1a1712">30</text>')
s.append('<text x="85" y="176" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="12" letter-spacing="3" fill="#6b604e">FECHAMENTO</text>')
# page curl
s.append('<path d="M170,166 L170,190 L146,190 Q160,180 170,166 Z" fill="#b9a988"/>')
s.append('</g>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("ok")
