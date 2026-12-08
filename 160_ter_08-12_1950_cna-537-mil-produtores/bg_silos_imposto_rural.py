import random, math
random.seed(160)
W, H = 1080, 1350
HZ = 430  # horizonte
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d1420"/><stop offset="0.20" stop-color="#18202c"/>
 <stop offset="0.29" stop-color="#2c2a28"/><stop offset="0.32" stop-color="#4a3820"/>
 <stop offset="0.34" stop-color="#1a1612"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.30" cy="0.315" r="0.42">
 <stop offset="0" stop-color="#e2b766" stop-opacity="0.45"/><stop offset="0.35" stop-color="#c9a45c" stop-opacity="0.12"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="silo" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#0c0f14"/><stop offset="0.35" stop-color="#2b2f36"/>
 <stop offset="0.55" stop-color="#3a3a3a"/><stop offset="0.75" stop-color="#1c1f24"/><stop offset="1" stop-color="#090b0e"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.55"/><stop offset="0.18" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="field" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2418"/><stop offset="0.25" stop-color="#15130f"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0.05"/><stop offset="0.42" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.48" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#sun)"/>''')
# estrelas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(150, 300)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.6):.1f}" fill="#efe6d6" opacity="{random.uniform(.15,.5):.2f}"/>')
# sol se pondo
s.append(f'<circle cx="325" cy="{HZ}" r="46" fill="#d9ad5e" opacity="0.55" filter="url(#blur)"/>')
# grade de "livro-caixa" sutil no céu: linhas de lançamentos e % em dourado
for i in range(6):
    y = 175 + i*38
    s.append(f'<line x1="620" y1="{y}" x2="980" y2="{y}" stroke="#c9a45c" stroke-opacity="0.07" stroke-width="1"/>')
s.append('<text x="940" y="305" font-family="Georgia,serif" font-size="150" fill="#c9a45c" fill-opacity="0.07" text-anchor="end">%</text>')
# colinas distantes
pts = []
for x in range(0, W+20, 20):
    pts.append((x, HZ - 14 - 10*math.sin(x/130) - 6*math.sin(x/47)))
d = "M0," + str(HZ) + " " + " ".join(f"L{x},{y:.1f}" for x, y in pts) + f" L{W},{HZ} Z"
s.append(f'<path d="{d}" fill="#141515"/>')
# linha de árvores
x = 0
while x < 560:
    r = random.uniform(7, 15)
    s.append(f'<circle cx="{x:.0f}" cy="{HZ-r*0.8:.0f}" r="{r:.0f}" fill="#0f1011"/>')
    x += random.uniform(9, 22)
# campo com linhas de plantio em perspectiva
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#field)"/>')
vx = 330
for i in range(-26, 40):
    xb = vx + i*70
    s.append(f'<line x1="{vx + i*3.2:.1f}" y1="{HZ}" x2="{xb}" y2="{HZ+420}" stroke="#c9a45c" stroke-opacity="{0.10 if i%2 else 0.05}" stroke-width="1.4"/>')
# horizonte iluminado
s.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.2"/>')

# silos
def silo(cx, w, h, base):
    x0 = cx - w/2; top = base - h
    o = []
    o.append(f'<rect x="{x0}" y="{top}" width="{w}" height="{h}" fill="url(#silo)"/>')
    o.append(f'<rect x="{x0}" y="{top}" width="{w}" height="{h}" fill="url(#rim)"/>')
    # anéis corrugados
    for k in range(1, int(h/16)):
        yy = top + k*16
        o.append(f'<path d="M{x0},{yy} Q{cx},{yy+5} {x0+w},{yy}" stroke="#000" stroke-opacity="0.35" fill="none" stroke-width="1.2"/>')
        o.append(f'<path d="M{x0},{yy+1.5} Q{cx},{yy+6.5} {x0+w},{yy+1.5}" stroke="#8a8172" stroke-opacity="0.10" fill="none" stroke-width="1"/>')
    # teto cônico
    rh = w*0.36
    o.append(f'<path d="M{x0-4},{top} L{cx},{top-rh} L{x0+w+4},{top} Z" fill="#23262b"/>')
    o.append(f'<path d="M{x0-4},{top} L{cx},{top-rh} L{cx-w*0.18},{top} Z" fill="#c9a45c" fill-opacity="0.22"/>')
    o.append(f'<rect x="{cx-7}" y="{top-rh-8}" width="14" height="10" fill="#2b2e33"/>')
    # escada
    lx = x0 + w*0.82
    o.append(f'<line x1="{lx}" y1="{top}" x2="{lx}" y2="{base}" stroke="#5a5448" stroke-opacity="0.5" stroke-width="1.5"/>')
    o.append(f'<line x1="{lx+8}" y1="{top}" x2="{lx+8}" y2="{base}" stroke="#5a5448" stroke-opacity="0.5" stroke-width="1.5"/>')
    for yy in range(int(top)+6, int(base), 12):
        o.append(f'<line x1="{lx}" y1="{yy}" x2="{lx+8}" y2="{yy}" stroke="#5a5448" stroke-opacity="0.4" stroke-width="1"/>')
    return o
base = HZ + 12
for cx, w, h in [(640, 120, 230), (775, 132, 262), (912, 120, 220)]:
    s += silo(cx, w, h, base)
# elevador de grãos e dutos
s.append(f'<rect x="1000" y="{base-320}" width="26" height="320" fill="#15181c"/>')
s.append(f'<rect x="996" y="{base-332}" width="34" height="16" fill="#1d2025"/>')
for tx, ty in [(775, base-262-47), (912, base-220-43), (640, base-230-43)]:
    s.append(f'<line x1="1006" y1="{base-318}" x2="{tx}" y2="{ty}" stroke="#2a2d32" stroke-width="5"/>')
s.append(f'<line x1="1006" y1="{base-318}" x2="1040" y2="{base-140}" stroke="#2a2d32" stroke-width="4"/>')
# luz de trabalho dourada
s.append(f'<circle cx="1013" cy="{base-324}" r="4" fill="#f0c674"/><circle cx="1013" cy="{base-324}" r="22" fill="#f0c674" opacity="0.18" filter="url(#blur)"/>')
# galpão à esquerda dos silos
gx, gw, gh = 470, 120, 70
s.append(f'<path d="M{gx},{base} L{gx},{base-gh} L{gx+gw/2},{base-gh-34} L{gx+gw},{base-gh} L{gx+gw},{base} Z" fill="#111316"/>')
s.append(f'<rect x="{gx+44}" y="{base-44}" width="32" height="44" fill="#c9a45c" opacity="0.35"/>')
# moedas empilhadas sutis no primeiro plano (tributação), à esquerda
for col, (cx, n) in enumerate([(150, 7), (205, 10), (262, 5)]):
    for k in range(n):
        y = base + 4 - k*9
        s.append(f'<ellipse cx="{cx}" cy="{y}" rx="24" ry="6.5" fill="#1a1712" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="1"/>')
    y = base + 4 - (n-1)*9
    s.append(f'<ellipse cx="{cx}" cy="{y}" rx="24" ry="6.5" fill="#2a2216" stroke="#c9a45c" stroke-opacity="0.8" stroke-width="1.2"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/><rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/></svg>')
open("bg.svg", "w").write("\n".join(s))
