"""Fundo: posto de diesel à beira de rodovia rural ao entardecer, com caminhão graneleiro e silos ao fundo."""
import random
random.seed(28)
W, H = 1080, 1350
HZ = 432  # horizonte / chão do posto
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1622"/><stop offset="0.16" stop-color="#18202c"/>
 <stop offset="0.27" stop-color="#2b2a2a"/><stop offset="0.32" stop-color="#4a3622"/>
 <stop offset="0.36" stop-color="#1a1510"/><stop offset="0.48" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.32" r="0.42">
 <stop offset="0" stop-color="#d9a957" stop-opacity="0.30"/><stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.08"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="canopyLight" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#f3d9a0" stop-opacity="0.34"/><stop offset="0.55" stop-color="#c9a45c" stop-opacity="0.08"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="pump" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1c2028"/><stop offset="0.5" stop-color="#2a2f38"/><stop offset="1" stop-color="#14171d"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#16140f"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/><stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.38" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.06"/></feComponentTransfer></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>''')

# estrelas discretas
for _ in range(40):
    x, y = random.uniform(0, W), random.uniform(20, 200)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(0.6,1.4):.1f}" fill="#e8dcc4" opacity="{random.uniform(0.15,0.45):.2f}"/>')

# colinas distantes
pts = [(0, HZ - 22)]
for x in range(0, W + 40, 40):
    pts.append((x, HZ - 22 - 10 * random.random() - 8 * (1 if 300 < x < 560 else 0)))
pts += [(W, HZ), (0, HZ)]
s.append('<polygon fill="#100f0d" points="' + " ".join(f"{a:.0f},{b:.0f}" for a, b in pts) + '"/>')

# silos e armazém ao fundo (esquerda)
def silo(x, w, h, base):
    top = base - h
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="#0c0c0b"/>')
    s.append(f'<path d="M{x-2},{top} L{x+w/2},{top-w*0.42} L{x+w+2},{top} Z" fill="#0c0c0b"/>')
    for k in range(1, int(h / 9)):
        s.append(f'<line x1="{x}" y1="{top+k*9}" x2="{x+w}" y2="{top+k*9}" stroke="#c9a45c" stroke-opacity="0.07" stroke-width="1"/>')
    s.append(f'<line x1="{x+w*0.25}" y1="{top}" x2="{x+w*0.25}" y2="{base}" stroke="#c9a45c" stroke-opacity="0.10"/>')
for x, w, h in [(28, 46, 96), (82, 46, 112), (136, 46, 96)]:
    silo(x, w, h, HZ - 6)
# elevador e passarela
s.append(f'<rect x="196" y="{HZ-170}" width="10" height="164" fill="#0c0c0b"/>')
s.append(f'<line x1="201" y1="{HZ-166}" x2="105" y2="{HZ-128}" stroke="#0c0c0b" stroke-width="4"/>')
s.append(f'<line x1="201" y1="{HZ-166}" x2="160" y2="{HZ-116}" stroke="#0c0c0b" stroke-width="4"/>')
s.append(f'<circle cx="201" cy="{HZ-172}" r="2.4" fill="#e0b35f" opacity="0.9"/>')

# lavoura em fileiras (perspectiva) à direita, até o horizonte
for i in range(14):
    x0 = 860 + i * 18
    s.append(f'<line x1="{x0}" y1="{HZ-4}" x2="{x0 + (i-6)*60}" y2="{HZ+70}" stroke="#2a2418" stroke-opacity="0.5" stroke-width="2"/>')

# chão / pátio
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#road)"/>')
# reflexo da cobertura no chão
s.append(f'<ellipse cx="520" cy="{HZ+14}" rx="380" ry="26" fill="#c9a45c" opacity="0.10" filter="url(#blur)"/>')
# faixa da rodovia
for x in range(-40, W, 90):
    s.append(f'<rect x="{x}" y="{HZ+44}" width="48" height="4" fill="#c9a45c" opacity="0.16"/>')

# cobertura do posto
cx0, cx1, cy0, cy1 = 210, 830, 172, 212
s.append(f'<polygon points="{cx0},{cy1} {cx1},{cy1} {cx1},{HZ} {cx0},{HZ}" fill="url(#canopyLight)"/>')
s.append(f'<rect x="{cx0}" y="{cy0}" width="{cx1-cx0}" height="{cy1-cy0}" fill="#14171c"/>')
s.append(f'<rect x="{cx0}" y="{cy0}" width="{cx1-cx0}" height="6" fill="#c9a45c" opacity="0.85"/>')
s.append(f'<rect x="{cx0}" y="{cy1-4}" width="{cx1-cx0}" height="4" fill="#c9a45c" opacity="0.35"/>')
# luminárias
for x in range(262, 790, 66):
    s.append(f'<rect x="{x}" y="{cy1}" width="34" height="4" fill="#f6e2b0" opacity="0.95"/>')
    s.append(f'<ellipse cx="{x+17}" cy="{cy1+8}" rx="34" ry="10" fill="#f6e2b0" opacity="0.10" filter="url(#blur)"/>')
# pilares
for x in (300, 742):
    s.append(f'<rect x="{x-9}" y="{cy1}" width="18" height="{HZ-cy1}" fill="#101318"/>')
    s.append(f'<rect x="{x-9}" y="{cy1}" width="3" height="{HZ-cy1}" fill="#c9a45c" opacity="0.18"/>')

# ilhas de bomba
def bomba(x):
    base = HZ
    s.append(f'<rect x="{x-62}" y="{base-14}" width="124" height="14" fill="#1a1c20"/>')
    s.append(f'<rect x="{x-62}" y="{base-14}" width="124" height="2" fill="#c9a45c" opacity="0.4"/>')
    top = base - 150
    s.append(f'<rect x="{x-34}" y="{top}" width="68" height="136" rx="4" fill="url(#pump)"/>')
    s.append(f'<rect x="{x-34}" y="{top}" width="68" height="16" rx="3" fill="#c9a45c" opacity="0.75"/>')
    # visor
    s.append(f'<rect x="{x-24}" y="{top+26}" width="48" height="30" rx="2" fill="#07090b" stroke="#c9a45c" stroke-opacity="0.5"/>')
    for k in range(3):
        s.append(f'<rect x="{x-18+k*13}" y="{top+38}" width="9" height="3" fill="#e9c27a" opacity="0.85"/>')
    # botões
    for k in range(3):
        s.append(f'<circle cx="{x-14+k*14}" cy="{top+72}" r="3" fill="#3a3f48"/>')
    # bico e mangueira
    s.append(f'<rect x="{x+34}" y="{top+56}" width="10" height="26" rx="2" fill="#0d0f12"/>')
    s.append(f'<path d="M{x+42},{top+82} C{x+70},{top+110} {x+58},{base-10} {x+28},{base-16}" fill="none" stroke="#0d0f12" stroke-width="5"/>')
    s.append(f'<path d="M{x+36},{top+60} l14,-8 l4,6 l-12,8 z" fill="#c9a45c" opacity="0.7"/>')
for x in (430, 612):
    bomba(x)

# caminhão graneleiro (cavalo + carreta) à direita, saindo do quadro
tb = HZ - 2
# carreta
s.append(f'<rect x="880" y="{tb-118}" width="240" height="88" fill="#121418"/>')
for k in range(1, 10):
    s.append(f'<line x1="{880+k*24}" y1="{tb-116}" x2="{880+k*24}" y2="{tb-32}" stroke="#c9a45c" stroke-opacity="0.08"/>')
s.append(f'<rect x="880" y="{tb-118}" width="240" height="3" fill="#c9a45c" opacity="0.35"/>')
s.append(f'<rect x="870" y="{tb-34}" width="250" height="8" fill="#0b0c0e"/>')
# cavalo mecânico voltado para a esquerda
s.append(f'<path d="M790,{tb-26} L790,{tb-96} Q792,{tb-128} 822,{tb-132} L866,{tb-132} L866,{tb-26} Z" fill="#171a20"/>')
s.append(f'<path d="M798,{tb-96} Q800,{tb-120} 824,{tb-122} L846,{tb-122} L846,{tb-92} Z" fill="#2c3542" opacity="0.9"/>')
s.append(f'<path d="M800,{tb-110} L840,{tb-120}" stroke="#9fb0c4" stroke-opacity="0.25" stroke-width="2"/>')
s.append(f'<rect x="784" y="{tb-46}" width="20" height="8" fill="#f2d79c" opacity="0.9"/>')
s.append(f'<ellipse cx="770" cy="{tb-40}" rx="40" ry="10" fill="#f2d79c" opacity="0.18" filter="url(#blur)"/>')
s.append(f'<rect x="870" y="{tb-150}" width="7" height="60" fill="#0f1114"/>')
for wx in (818, 900, 940, 1040, 1076):
    s.append(f'<circle cx="{wx}" cy="{tb-14}" r="15" fill="#08090a" stroke="#2a2d33" stroke-width="3"/>')
    s.append(f'<circle cx="{wx}" cy="{tb-14}" r="5" fill="#3a3d44"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("bg.svg ok")
