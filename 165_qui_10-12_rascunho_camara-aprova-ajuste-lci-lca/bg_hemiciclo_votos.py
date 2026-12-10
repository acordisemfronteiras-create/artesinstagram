"""Fundo 1080x1350: cúpula côncava da Câmara à noite, com um hemiciclo de
485 pontos no céu (361 sim em dourado, 2 abstenções, 122 não em cinza)."""
import random, math
random.seed(6155)
W, H = 1080, 1350
HZ = 440
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
o.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#090d15"/><stop offset="0.17" stop-color="#111824"/>
 <stop offset="0.27" stop-color="#1f2230"/><stop offset="0.32" stop-color="#3a2c1f"/>
 <stop offset="0.35" stop-color="#18130d"/><stop offset="0.42" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.29" r="0.36">
 <stop offset="0" stop-color="#e0b56a" stop-opacity="0.22"/><stop offset="0.55" stop-color="#c9a45c" stop-opacity="0.05"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="bowl" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#0d1016"/><stop offset="0.3" stop-color="#262c38"/>
 <stop offset="0.55" stop-color="#363b47"/><stop offset="0.82" stop-color="#1a1e27"/><stop offset="1" stop-color="#0b0e13"/></linearGradient>
<linearGradient id="bowlIn" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e3c27e" stop-opacity="0.32"/><stop offset="1" stop-color="#5a4321" stop-opacity="0.10"/></linearGradient>
<linearGradient id="slab" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2f3a"/><stop offset="1" stop-color="#13161c"/></linearGradient>
<linearGradient id="tower" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#151a22"/><stop offset="0.6" stop-color="#242a35"/><stop offset="1" stop-color="#10131a"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1c1915"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="seatG" cx="0.4" cy="0.35" r="0.7">
 <stop offset="0" stop-color="#f3d595"/><stop offset="0.65" stop-color="#c9a45c"/><stop offset="1" stop-color="#8a6a32"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.11" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.345" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.39" stop-color="#0a0a0a" stop-opacity="0.8"/>
 <stop offset="0.44" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="2.2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

for _ in range(80):
    x, y = random.uniform(0, W), random.uniform(0, 320)
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([.6,.8,1,1.2])}" fill="#efe6d6" opacity="{random.uniform(.12,.45):.2f}"/>')

# ---- hemiciclo de votos ----
CX, CY = 540, 384
R0, R1, ROWS = 118, 254, 11
TOTAL, SIM, ABST = 485, 361, 2
radii = [R0 + (R1-R0)*i/(ROWS-1) for i in range(ROWS)]
raw = [r/sum(radii)*TOTAL for r in radii]
counts = [int(round(x)) for x in raw]
diff = TOTAL - sum(counts)
order = sorted(range(ROWS), key=lambda i: -(raw[i]-int(raw[i])))
k = 0
while diff != 0:
    i = order[k % ROWS]
    counts[i] += 1 if diff > 0 else -1
    diff += -1 if diff > 0 else 1
    k += 1
seats = []
for r, n in zip(radii, counts):
    for j in range(n):
        a = math.pi - math.pi*(j+0.5)/n
        seats.append((a, r))
seats.sort(key=lambda s: (-s[0], s[1]))
dot = 5.2
# halo atrás do bloco dourado
o.append(f'<path d="M{CX-R1-10},{CY} A{R1+10},{R1+10} 0 0 1 {CX+(R1+10)*math.cos(math.pi*(1-SIM/TOTAL)):.1f},{CY-(R1+10)*math.sin(math.pi*(1-SIM/TOTAL)):.1f}" fill="none" stroke="#e0b56a" stroke-opacity="0.18" stroke-width="40" filter="url(#blur)"/>')
for idx, (a, r) in enumerate(seats):
    x, y = CX + r*math.cos(a), CY - r*math.sin(a)
    if idx < SIM:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{dot}" fill="url(#seatG)"/>')
    elif idx < SIM+ABST:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{dot-0.6}" fill="none" stroke="#c9a45c" stroke-width="1.4" opacity="0.8"/>')
    else:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{dot}" fill="#4a4e58" opacity="0.85"/>')
# mesa diretora (pequena barra no centro)
o.append(f'<rect x="{CX-46}" y="{CY-22}" width="92" height="10" rx="3" fill="#c9a45c" opacity="0.55"/>')
o.append(f'<rect x="{CX-30}" y="{CY-36}" width="60" height="8" rx="3" fill="#c9a45c" opacity="0.35"/>')

# ---- horizonte: ministérios ----
x = 0
while x < W:
    w = random.randint(34, 56); h = random.choice([12, 16, 20, 14])
    o.append(f'<rect x="{x}" y="{HZ-h}" width="{w-6}" height="{h}" fill="#0b0e13"/>')
    for wy in range(HZ-h+4, HZ-2, 5):
        if random.random() < 0.3:
            o.append(f'<rect x="{x+random.randint(2,w-14)}" y="{wy}" width="5" height="1.6" fill="#e3c27e" opacity="0.32"/>')
    x += w

# torres gêmeas estilizadas à direita (genéricas)
for tx in (880, 922):
    o.append(f'<rect x="{tx}" y="{HZ-150}" width="34" height="150" fill="url(#tower)"/>')
    for wy in range(HZ-144, HZ-40, 7):
        if random.random() < 0.55:
            o.append(f'<rect x="{tx+5}" y="{wy}" width="24" height="2" fill="#e3c27e" opacity="{random.uniform(.12,.4):.2f}"/>')
o.append(f'<rect x="878" y="{HZ-104}" width="80" height="8" fill="#1d222b"/>')

# laje do Congresso
o.append(f'<rect x="90" y="{HZ-30}" width="900" height="30" fill="url(#slab)"/>')
o.append(f'<rect x="90" y="{HZ-30}" width="900" height="2" fill="#e3c27e" opacity="0.35"/>')
for i in range(30):
    xx = 104 + i*29.5
    o.append(f'<rect x="{xx:.0f}" y="{HZ-22}" width="15" height="3" fill="#e3c27e" opacity="{random.uniform(.15,.45):.2f}"/>')

# cúpula côncava (Câmara): tigela aberta para cima, à esquerda, discreta
bx, by, brx, bry = 196, HZ-30, 104, 52
o.append(f'<ellipse cx="{bx}" cy="{by-bry}" rx="{brx+30}" ry="26" fill="#e0b56a" opacity="0.10" filter="url(#blur)"/>')
o.append(f'<path d="M{bx-brx},{by-bry} A{brx},{bry} 0 0 0 {bx+brx},{by-bry} L{bx+24},{by} L{bx-24},{by} Z" fill="url(#bowl)"/>')
o.append(f'<path d="M{bx-brx},{by-bry} Q{bx},{by+6} {bx+brx},{by-bry} Z" fill="url(#bowl)"/>')
o.append(f'<ellipse cx="{bx}" cy="{by-bry}" rx="{brx}" ry="15" fill="#1a1d24"/>')
o.append(f'<ellipse cx="{bx}" cy="{by-bry}" rx="{brx}" ry="15" fill="url(#bowlIn)"/>')
o.append(f'<ellipse cx="{bx}" cy="{by-bry}" rx="{brx}" ry="15" fill="none" stroke="#e3c27e" stroke-opacity="0.6" stroke-width="1.8"/>')

# espelho d'água
o.append(f'<rect x="0" y="{HZ}" width="{W}" height="92" fill="url(#water)"/>')
for i in range(18):
    y = HZ + 6 + i*4.6
    w = random.randint(60, 260)
    xx = CX - w/2 + random.randint(-280, 280)
    o.append(f'<rect x="{xx:.0f}" y="{y:.0f}" width="{w}" height="1.4" fill="#e3c27e" opacity="{max(0.04, 0.2 - i*0.01):.2f}"/>')

o.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
o.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
o.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
o.append('</svg>')
open('bg.svg', 'w').write('\n'.join(o))
print('ok', len(seats))
