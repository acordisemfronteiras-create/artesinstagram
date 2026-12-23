"""Fundo: medidor de inflação (mostrador) sobre fachadas de lojas à noite — PCE dos EUA."""
import math, random
random.seed(23)
W, H = 1080, 1350
HOR = 432
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1622"/><stop offset="0.22" stop-color="#18212e"/>
 <stop offset="0.30" stop-color="#2a261f"/><stop offset="0.335" stop-color="#3a2e1e"/>
 <stop offset="0.36" stop-color="#0d0d0d"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.30" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="arcG" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#6b7c90" stop-opacity="0.35"/><stop offset="0.40" stop-color="#c9a45c" stop-opacity="0.55"/>
 <stop offset="1" stop-color="#e0b86a" stop-opacity="0.95"/></linearGradient>
<linearGradient id="shop" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#161b22"/><stop offset="1" stop-color="#0b0d10"/></linearGradient>
<linearGradient id="win" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.42"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0.10"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/><stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.315" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.36" stop-color="#0a0a0a" stop-opacity="0.85"/>
 <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')
# estrelas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(20, 300)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.4):.1f}" fill="#d9cfbd" opacity="{random.uniform(.15,.5):.2f}"/>')

# ---- mostrador (semicírculo) ----
cx, cy, R = 540, 400, 240
vmin, vmax = 0.0, 5.0
a0, a1 = 200, 340   # graus (0 = direita, sentido anti-horário invertido em SVG)
def ang(v):
    return math.radians(a0 + (a1 - a0) * (v - vmin) / (vmax - vmin))
def pt(v, r):
    a = ang(v); return cx + r * math.cos(a), cy + r * math.sin(a)
def arc(v0, v1, r):
    x0, y0 = pt(v0, r); x1, y1 = pt(v1, r)
    large = 1 if (ang(v1) - ang(v0)) > math.pi else 0
    return f'M{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f}'
# anéis
s.append(f'<path d="{arc(0,5,R+26)}" fill="none" stroke="#8796a8" stroke-opacity="0.18" stroke-width="1.2"/>')
s.append(f'<path d="{arc(0,5,R)}" fill="none" stroke="url(#arcG)" stroke-width="14" stroke-linecap="round"/>')
s.append(f'<path d="{arc(2,5,R)}" fill="none" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="40" filter="url(#blur)"/>')
s.append(f'<path d="{arc(0,5,R-40)}" fill="none" stroke="#8796a8" stroke-opacity="0.12" stroke-width="1"/>')
# marcas
for i in range(0, 51):
    v = i / 10
    major = i % 10 == 0; mid = i % 5 == 0
    r0 = R - (34 if major else 24 if mid else 16); r1 = R - 10
    x0, y0 = pt(v, r0); x1, y1 = pt(v, r1)
    s.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{"#e3d3b0" if major else "#a9a39a"}" stroke-opacity="{0.75 if major else 0.4}" stroke-width="{2.4 if major else 1.2}"/>')
    if major:
        tx, ty = pt(v, R - 56)
        s.append(f'<text x="{tx:.1f}" y="{ty+9:.1f}" font-family="Georgia,serif" font-size="22" fill="#d4cdc2" fill-opacity="0.7" text-anchor="middle">{int(v)}%</text>')
# marca da meta de 2%
mx0, my0 = pt(2, R - 4); mx1, my1 = pt(2, R + 24)
s.append(f'<line x1="{mx0:.1f}" y1="{my0:.1f}" x2="{mx1:.1f}" y2="{my1:.1f}" stroke="#9fb3c8" stroke-opacity="0.7" stroke-width="2" stroke-dasharray="4 4"/>')
lx, ly = pt(2.15, R - 112)
s.append(f'<text x="{lx:.1f}" y="{ly:.1f}" font-family="Helvetica,Arial,sans-serif" font-size="16" letter-spacing="4" fill="#9fb3c8" fill-opacity="0.75" text-anchor="middle">META 2%</text>')
# ponteiro em 3,4
nx, ny = pt(3.4, R - 26)
a = ang(3.4); px, py = -math.sin(a), math.cos(a)
b1 = (cx + 9 * px, cy + 9 * py); b2 = (cx - 9 * px, cy - 9 * py)
s.append(f'<polygon points="{b1[0]:.1f},{b1[1]:.1f} {nx:.1f},{ny:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="#c9a45c" opacity="0.35" filter="url(#blur)"/>')
s.append(f'<polygon points="{b1[0]:.1f},{b1[1]:.1f} {nx:.1f},{ny:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="#d8b266"/>')
s.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="5" fill="#f1d48e"/>')
# trilha recente (out 3,3 -> nov 3,4)
s.append(f'<path d="{arc(3.3,3.4,R)}" fill="none" stroke="#f1d48e" stroke-width="14" stroke-linecap="round"/>')

# ---- fachadas de lojas no horizonte ----
x = -10
shops = []
while x < W + 10:
    w = random.randint(110, 175); h = random.randint(52, 92)
    shops.append((x, w, h)); x += w + random.randint(0, 6)
for (x, w, h) in shops:
    top = HOR - h
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="url(#shop)"/>')
    s.append(f'<line x1="{x}" y1="{top}" x2="{x+w}" y2="{top}" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="1.2"/>')
    # cornija
    s.append(f'<rect x="{x-3}" y="{top}" width="{w+6}" height="7" fill="#1d232b"/>')
    # andar de cima com janelas
    if h > 80:
        for k in range(3):
            wx = x + 14 + k * (w - 28) / 3
            lit = random.random() < 0.35
            s.append(f'<rect x="{wx:.0f}" y="{top+14}" width="{(w-28)/3-10:.0f}" height="14" fill="{"#c9a45c" if lit else "#0e1217"}" fill-opacity="{0.30 if lit else 1}" stroke="#56606c" stroke-opacity="0.25"/>')
    # toldo listrado
    ay = HOR - 48
    s.append(f'<path d="M{x+6},{ay} L{x+w-6},{ay} L{x+w},{ay+18} L{x},{ay+18} Z" fill="#2a2620"/>')
    stripes = max(4, w // 22)
    for k in range(stripes):
        if k % 2 == 0:
            sx0 = x + 6 + k * (w - 12) / stripes; sx1 = x + 6 + (k + 1) * (w - 12) / stripes
            s.append(f'<path d="M{sx0:.1f},{ay} L{sx1:.1f},{ay} L{x + (k+1)*w/stripes:.1f},{ay+18} L{x + k*w/stripes:.1f},{ay+18} Z" fill="#c9a45c" fill-opacity="0.22"/>')
    # vitrine iluminada
    s.append(f'<rect x="{x+12}" y="{ay+24}" width="{w-24}" height="{HOR-ay-26}" fill="url(#win)"/>')
    # prateleiras/produtos na vitrine
    for k in range(int((w - 30) // 16)):
        bx = x + 16 + k * 16; bh = random.randint(6, 16)
        s.append(f'<rect x="{bx}" y="{HOR-4-bh}" width="10" height="{bh}" fill="#0b0d10" fill-opacity="0.55"/>')
    # etiqueta de preço pendurada
    if random.random() < 0.55:
        tx = x + random.randint(24, w - 40)
        s.append(f'<line x1="{tx+9}" y1="{ay+18}" x2="{tx+9}" y2="{ay+30}" stroke="#c9a45c" stroke-opacity="0.6"/>')
        s.append(f'<path d="M{tx},{ay+30} h18 v12 l-9,7 l-9,-7 Z" fill="#c9a45c" fill-opacity="0.65"/>')
# calçada + reflexo
s.append(f'<rect x="0" y="{HOR}" width="{W}" height="4" fill="#3a3226" opacity="0.8"/>')
s.append(f'<rect x="0" y="{HOR+4}" width="{W}" height="40" fill="#c9a45c" opacity="0.05"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("ok")
