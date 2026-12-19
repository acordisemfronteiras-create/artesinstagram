"""Fundo: skyline genérico de Nova York à noite visto do rio, com a linha
dourada de recuperação (queda no início da semana e três dias de alta)
cruzando o céu e refletida na água. Sem marcas nem prédios reconhecíveis."""
import random
W, H = 1080, 1350
random.seed(1219)
HZ = 430  # linha d'água

o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
o.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d1320"/><stop offset="0.20" stop-color="#162032"/>
 <stop offset="0.31" stop-color="#2b2a2c"/><stop offset="0.335" stop-color="#3b3022"/>
 <stop offset="0.45" stop-color="#0c0c0c"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.62" cy="0.27" r="0.45">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="bld" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#151b25"/><stop offset="1" stop-color="#0b0e13"/></linearGradient>
<linearGradient id="bldfar" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1d2533"/><stop offset="1" stop-color="#141a24"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#10141b"/><stop offset="0.5" stop-color="#0b0c0e"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.55"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<linearGradient id="refl" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="reflmask"><rect x="0" y="''' + str(HZ) + '''" width="1080" height="170" fill="url(#refl)"/></mask>
<filter id="blur2"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

# estrelas discretas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(20, 250)
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.5,1.3):.1f}" fill="#efe6d6" opacity="{random.uniform(.12,.45):.2f}"/>')

# grade fina de gráfico no céu
for gy in range(110, 380, 45):
    o.append(f'<line x1="70" y1="{gy}" x2="1010" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.07" stroke-width="1" stroke-dasharray="2 8"/>')
for gx in range(70, 1011, 188):
    o.append(f'<line x1="{gx}" y1="100" x2="{gx}" y2="{HZ-20}" stroke="#c9a45c" stroke-opacity="0.05" stroke-width="1"/>')

city = []
def building(x, w, h, far=False, spire=False, stepped=False):
    top = HZ - h
    g = 'bldfar' if far else 'bld'
    s = f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="url(#{g})"/>'
    if stepped:
        s += f'<rect x="{x+w*0.15:.0f}" y="{top-28}" width="{w*0.7:.0f}" height="30" fill="url(#{g})"/>'
        s += f'<rect x="{x+w*0.3:.0f}" y="{top-50}" width="{w*0.4:.0f}" height="24" fill="url(#{g})"/>'
        top -= 50
    if spire:
        cx = x + w/2
        s += f'<polygon points="{cx-5},{top} {cx+5},{top} {cx},{top-60}" fill="url(#{g})"/>'
        s += f'<circle cx="{cx}" cy="{top-62}" r="2.2" fill="#e0b96a" opacity="0.9"/>'
    # janelas
    if not far:
        for wy in range(int(HZ-h+10), HZ-8, 11):
            for wx in range(int(x+5), int(x+w-6), 9):
                r = random.random()
                if r < 0.20:
                    col = '#e0b96a' if random.random() < 0.7 else '#c8d3e0'
                    s += f'<rect x="{wx}" y="{wy}" width="4" height="5" fill="{col}" opacity="{random.uniform(.25,.8):.2f}"/>'
    else:
        for wy in range(int(HZ-h+8), HZ-6, 14):
            for wx in range(int(x+4), int(x+w-4), 11):
                if random.random() < 0.10:
                    s += f'<rect x="{wx}" y="{wy}" width="3" height="4" fill="#c9a45c" opacity="0.30"/>'
    return s

# camada distante
x = 0
while x < W:
    w = random.randint(30, 60); h = random.randint(60, 150)
    city.append(building(x, w, h, far=True)); x += w + random.randint(0, 6)
# camada próxima
x = -10
specs = []
while x < W:
    w = random.randint(42, 92)
    h = random.randint(80, 190)
    specs.append([x, w, h]); x += w + random.randint(2, 10)
# alguns destaques mais altos
for i in (3, 7, 11):
    if i < len(specs): specs[i][2] = random.randint(220, 255)
for i, (x, w, h) in enumerate(specs):
    city.append(building(x, w, h, spire=(i == 7), stepped=(i == 3)))
cityg = '<g id="city">' + ''.join(city) + '</g>'
o.append(cityg)

# linha d'água e rio
o.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#water)"/>')
o.append(f'<g mask="url(#reflmask)" opacity="0.5" filter="url(#blur2)"><use href="#city" transform="translate(0,{2*HZ}) scale(1,-1)"/></g>')
for _ in range(60):
    y = random.uniform(HZ+4, HZ+150); x = random.uniform(0, W); w = random.uniform(20, 120)
    o.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x+w:.0f}" y2="{y:.0f}" stroke="#c9a45c" stroke-opacity="{random.uniform(.05,.18)*(1-(y-HZ)/170):.3f}" stroke-width="1.2"/>')
o.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1"/>')

# linha de recuperação: semana que começa em queda e termina com três dias de alta
pts = [(70, 205), (190, 230), (300, 268), (380, 300), (430, 312), (500, 286), (560, 290),
       (640, 232), (700, 214), (770, 226), (850, 170), (930, 150), (1010, 118)]
pts = [(x, round(150 + (y - 118) * 0.85)) for x, y in pts]
d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
area = d + f' L1010,{HZ-60} L70,{HZ-60} Z'
o.append('<linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>')
o.append(f'<path d="{area}" fill="url(#ar)"/>')
o.append(f'<path d="{d}" fill="none" stroke="#e0b96a" stroke-width="9" stroke-opacity="0.25" filter="url(#blur6)" stroke-linejoin="round"/>')
o.append(f'<path d="{d}" fill="none" stroke="#e0b96a" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>')
for (x, y) in (pts[4], pts[7], pts[10], pts[-1]):
    o.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="#0d1320" stroke="#e0b96a" stroke-width="2.4"/>')
o.append(f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="16" fill="#e0b96a" opacity="0.18" filter="url(#blur6)"/>')

o.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
o.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
o.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
o.append('</svg>')
open('bg.svg', 'w').write('\n'.join(o))
print('bg.svg ok')
