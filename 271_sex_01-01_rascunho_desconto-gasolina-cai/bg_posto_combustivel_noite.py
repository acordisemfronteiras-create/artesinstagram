"""Fundo: posto de combustível à noite (marquise iluminada, bombas, totem de preços
sem marca) com refinaria distante no horizonte. Gera bg.svg 1080x1350."""
import random
random.seed(101)
W, H = 1080, 1350
HZ = 418  # horizonte

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e141d"/><stop offset="0.22" stop-color="#18212d"/>
 <stop offset="0.30" stop-color="#2b2a29"/><stop offset="0.335" stop-color="#3b2e1f"/>
 <stop offset="0.40" stop-color="#0d0d0d"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<radialGradient id="flare" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#f2c57a" stop-opacity="0.9"/><stop offset="0.35" stop-color="#c9a45c" stop-opacity="0.35"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="pool" cx="0.5" cy="0" r="0.75">
 <stop offset="0" stop-color="#e9d3a4" stop-opacity="0.30"/><stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.10"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="canopy" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#20252d"/><stop offset="1" stop-color="#11151b"/></linearGradient>
<linearGradient id="pump" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#161a20"/><stop offset="0.5" stop-color="#262b33"/><stop offset="1" stop-color="#12151a"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#15161a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.29" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.36" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.85">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>''')

# estrelas discretas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 260)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.5,1.3):.2f}" fill="#d8d2c4" opacity="{random.uniform(0.15,0.5):.2f}"/>')

# refinaria distante (esquerda e direita ao fundo)
def refinery(x0, scale, op):
    g = [f'<g opacity="{op}" fill="#1b2029">']
    # tanques
    for i, (dx, w, h) in enumerate([(0, 46, 22), (52, 38, 18), (96, 52, 26)]):
        g.append(f'<rect x="{x0+dx*scale:.1f}" y="{HZ-h*scale:.1f}" width="{w*scale:.1f}" height="{h*scale:.1f}" rx="2"/>')
        g.append(f'<ellipse cx="{x0+(dx+w/2)*scale:.1f}" cy="{HZ-h*scale:.1f}" rx="{w*scale/2:.1f}" ry="{3*scale:.1f}"/>')
    # torres de destilação
    for dx, w, h in [(160, 12, 92), (180, 9, 70), (198, 14, 110), (222, 8, 58)]:
        g.append(f'<rect x="{x0+dx*scale:.1f}" y="{HZ-h*scale:.1f}" width="{w*scale:.1f}" height="{h*scale:.1f}"/>')
    # tubulações
    for k in range(3):
        y = HZ - (18 + k*14)*scale
        g.append(f'<rect x="{x0+140*scale:.1f}" y="{y:.1f}" width="{100*scale:.1f}" height="{1.6*scale:.1f}"/>')
    # chaminé com chama
    cx = x0 + 250*scale
    g.append(f'<rect x="{cx:.1f}" y="{HZ-150*scale:.1f}" width="{5*scale:.1f}" height="{150*scale:.1f}"/>')
    g.append('</g>')
    fx, fy = cx + 2.5*scale, HZ - 156*scale
    g.append(f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="{34*scale:.1f}" fill="url(#flare)" opacity="{op}"/>')
    g.append(f'<path d="M{fx-4*scale:.1f},{fy+4*scale:.1f} Q{fx:.1f},{fy-14*scale:.1f} {fx+5*scale:.1f},{fy+4*scale:.1f} Z" fill="#f3cf8a" opacity="{op*0.9:.2f}"/>')
    # luzes
    for _ in range(14):
        lx = x0 + random.uniform(0, 240)*scale; ly = HZ - random.uniform(6, 100)*scale
        g.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{1.1*scale:.1f}" fill="#e7c27c" opacity="{op*0.8:.2f}"/>')
    return ''.join(g)

s.append(refinery(20, 0.95, 0.85))
s.append(refinery(812, 0.7, 0.6))

# linha do horizonte / campo
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#road)"/>')
s.append(f'<rect x="0" y="{HZ-1}" width="{W}" height="1.5" fill="#c9a45c" opacity="0.25"/>')

# ----- posto -----
cx0, cx1 = 250, 830     # marquise
ct, cb = 196, 236       # topo/base da faixa da marquise
# poça de luz sob a marquise
s.append(f'<ellipse cx="540" cy="{HZ+6}" rx="420" ry="60" fill="url(#pool)"/>')
# colunas
for x in (318, 762):
    s.append(f'<rect x="{x-7}" y="{cb}" width="14" height="{HZ-cb+4}" fill="#1a1e24"/>')
    s.append(f'<rect x="{x-7}" y="{cb}" width="3" height="{HZ-cb+4}" fill="#c9a45c" opacity="0.18"/>')
# marquise
s.append(f'<rect x="{cx0}" y="{ct}" width="{cx1-cx0}" height="{cb-ct}" fill="url(#canopy)"/>')
s.append(f'<rect x="{cx0}" y="{ct}" width="{cx1-cx0}" height="3" fill="#c9a45c" opacity="0.75"/>')
s.append(f'<rect x="{cx0}" y="{cb-5}" width="{cx1-cx0}" height="5" fill="#c9a45c" opacity="0.35"/>')
# luminárias sob a marquise + brilho
for i in range(8):
    x = cx0 + 40 + i*((cx1-cx0-80)/7)
    s.append(f'<rect x="{x-22:.1f}" y="{cb}" width="44" height="4" fill="#f4e6c6" opacity="0.9"/>')
    s.append(f'<ellipse cx="{x:.1f}" cy="{cb+18}" rx="52" ry="20" fill="#f1dcae" opacity="0.10" filter="url(#blur)"/>')
# cone de luz
s.append(f'<path d="M{cx0+20},{cb+4} L{cx1-20},{cb+4} L{cx1+70},{HZ+6} L{cx0-70},{HZ+6} Z" fill="#e9d3a4" opacity="0.05"/>')

# ilhas e bombas
def pump(x, w=62, h=118):
    y = HZ - h
    g = []
    g.append(f'<rect x="{x-w/2-14}" y="{HZ-10}" width="{w+28}" height="12" rx="3" fill="#1c2026"/>')  # ilha
    g.append(f'<rect x="{x-w/2}" y="{y}" width="{w}" height="{h-10}" rx="5" fill="url(#pump)" stroke="#2f343c" stroke-width="1"/>')
    g.append(f'<rect x="{x-w/2+8}" y="{y+12}" width="{w-16}" height="26" rx="2" fill="#0b0d10" stroke="#c9a45c" stroke-opacity="0.45"/>')
    # visor com dígitos abstratos
    for k in range(4):
        g.append(f'<rect x="{x-w/2+13+k*10}" y="{y+19}" width="6" height="12" fill="#e8c27a" opacity="{0.55 if k!=1 else 0.25}"/>')
    g.append(f'<rect x="{x-w/2+8}" y="{y+46}" width="{w-16}" height="3" fill="#c9a45c" opacity="0.5"/>')
    g.append(f'<rect x="{x-w/2+8}" y="{y+56}" width="{(w-16)/2-3}" height="16" rx="2" fill="#15181d"/>')
    g.append(f'<rect x="{x+3}" y="{y+56}" width="{(w-16)/2-3}" height="16" rx="2" fill="#15181d"/>')
    # mangueira e bico
    g.append(f'<path d="M{x+w/2},{y+30} C{x+w/2+22},{y+40} {x+w/2+20},{y+80} {x+w/2+6},{y+92}" stroke="#0c0e11" stroke-width="4" fill="none"/>')
    g.append(f'<rect x="{x+w/2-2}" y="{y+22}" width="8" height="18" rx="2" fill="#2a2f37"/>')
    return ''.join(g)

for x in (420, 540, 660):
    s.append(pump(x))

# totem de preços (sem marca) à direita
tx, tw, tt = 900, 96, 150
s.append(f'<rect x="{tx+tw/2-6}" y="{tt+190}" width="12" height="{HZ-tt-190}" fill="#181b21"/>')
s.append(f'<rect x="{tx}" y="{tt}" width="{tw}" height="190" rx="4" fill="#12151a" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.5"/>')
s.append(f'<rect x="{tx}" y="{tt}" width="{tw}" height="30" rx="4" fill="#c9a45c" opacity="0.85"/>')
s.append(f'<rect x="{tx+30}" y="{tt+12}" width="36" height="6" fill="#0a0a0a" opacity="0.6"/>')
for r in range(3):
    yy = tt + 44 + r*48
    s.append(f'<rect x="{tx+10}" y="{yy}" width="22" height="6" fill="#8f8a80" opacity="0.6"/>')
    for k in range(3):
        op = 0.9 if r == 0 else 0.55
        s.append(f'<rect x="{tx+40+k*17}" y="{yy-4}" width="12" height="24" rx="1" fill="#e8c27a" opacity="{op}"/>')
    # seta para baixo na primeira linha
    if r == 0:
        s.append(f'<path d="M{tx+20},{yy+14} l-6,-6 h12 z" fill="#e8c27a"/>')
s.append(f'<ellipse cx="{tx+tw/2}" cy="{tt+95}" rx="90" ry="120" fill="#c9a45c" opacity="0.07" filter="url(#blur)"/>')

# loja de conveniência à esquerda (silhueta)
s.append(f'<rect x="70" y="{HZ-92}" width="150" height="92" fill="#13161b"/>')
s.append(f'<rect x="70" y="{HZ-92}" width="150" height="4" fill="#c9a45c" opacity="0.4"/>')
s.append(f'<rect x="88" y="{HZ-66}" width="114" height="44" fill="#e3c98f" opacity="0.18"/>')
for k in range(4):
    s.append(f'<rect x="{88+k*29}" y="{HZ-66}" width="1.5" height="44" fill="#0a0a0a" opacity="0.7"/>')

# estrada com faixa tracejada
for i in range(12):
    x = i*100 - 20
    s.append(f'<rect x="{x}" y="{HZ+34}" width="52" height="3" fill="#c9a45c" opacity="0.22"/>')
# reflexos no asfalto
for x in (420, 540, 660, 948):
    s.append(f'<rect x="{x-3}" y="{HZ+8}" width="6" height="40" fill="#e8c27a" opacity="0.07" filter="url(#soft)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)" opacity="0.9"/>')
s.append('</svg>')
open('bg.svg', 'w').write('\n'.join(s))
print('ok')
