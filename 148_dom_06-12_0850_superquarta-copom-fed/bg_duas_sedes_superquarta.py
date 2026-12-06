"""Fundo: duas sedes de banco central frente a frente (torre modernista à esquerda,
templo neoclássico à direita) sob um céu dividido, com um medalhão de calendário
'QUA 9' ao centro e dois sinais: seta reta (manutenção) e seta para cima (alta).
Sem logos ou marcas reais."""
import random
from pathlib import Path

random.seed(906)
W, H = 1080, 1350
HZ = 430  # horizonte

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''
<defs>
  <linearGradient id="skyL" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#16120d"/>
    <stop offset="0.20" stop-color="#2a2014"/>
    <stop offset="0.31" stop-color="#4a3820"/>
    <stop offset="0.36" stop-color="#140f0a"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <linearGradient id="skyR" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0e1420"/>
    <stop offset="0.20" stop-color="#18233a"/>
    <stop offset="0.31" stop-color="#2b3550"/>
    <stop offset="0.36" stop-color="#0d1017"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <linearGradient id="blend" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="1"/>
    <stop offset="0.38" stop-color="#fff" stop-opacity="1"/>
    <stop offset="0.62" stop-color="#fff" stop-opacity="0"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <mask id="mL"><rect width="100%" height="100%" fill="url(#blend)"/></mask>
  <linearGradient id="glass" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#0c0e12"/>
    <stop offset="0.5" stop-color="#1b1f26"/>
    <stop offset="1" stop-color="#0a0b0e"/>
  </linearGradient>
  <linearGradient id="stone" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#3a3e48"/>
    <stop offset="1" stop-color="#1a1d24"/>
  </linearGradient>
  <linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#20242c"/>
    <stop offset="0.45" stop-color="#4a505c"/>
    <stop offset="1" stop-color="#1a1d23"/>
  </linearGradient>
  <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/>
    <stop offset="0.6" stop-color="#c9a45c" stop-opacity="0.06"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/>
    <stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0.04"/>
    <stop offset="0.375" stop-color="#0a0a0a" stop-opacity="0.70"/>
    <stop offset="0.45" stop-color="#0a0a0a" stop-opacity="1"/>
    <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
    <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity="0.6"/>
  </radialGradient>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="11"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
  </filter>
  <filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
  <filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#skyR)"/>
<rect width="100%" height="100%" fill="url(#skyL)" mask="url(#mL)"/>
''')

# estrelas discretas no lado azul
for _ in range(55):
    x = random.uniform(560, W); y = random.uniform(20, 300)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(0.6,1.5):.1f}" fill="#dfe6f2" fill-opacity="{random.uniform(0.15,0.5):.2f}"/>')

# skyline distante
pts = [(0, HZ)]
x = 0
while x < W:
    h = random.choice([10, 16, 24, 34, 14, 42, 20])
    w = random.randint(26, 64)
    pts += [(x, HZ - h), (x + w, HZ - h)]
    x += w
pts += [(W, HZ), (W, HZ + 80), (0, HZ + 80)]
s.append('<polygon fill="#08090c" points="' + " ".join(f"{a},{b}" for a, b in pts) + '"/>')

# ---------------- torre modernista (esquerda) ----------------
tx0, tx1, ttop = 120, 340, 150
s.append(f'<rect x="{tx0}" y="{ttop}" width="{tx1-tx0}" height="{HZ-ttop}" fill="url(#glass)"/>')
s.append(f'<rect x="{tx0-6}" y="{ttop-10}" width="{tx1-tx0+12}" height="16" fill="#2b2a28"/>')
s.append(f'<line x1="{tx0-6}" y1="{ttop+6}" x2="{tx1+6}" y2="{ttop+6}" stroke="#c9a45c" stroke-opacity="0.45"/>')
floors = 20
fh = (HZ - 60 - ttop - 14) / floors
for i in range(floors + 1):
    y = ttop + 14 + i * fh
    s.append(f'<line x1="{tx0}" y1="{y:.1f}" x2="{tx1}" y2="{y:.1f}" stroke="#a49a88" stroke-opacity="0.15" stroke-width="1.3"/>')
cols = 11
cw = (tx1 - tx0) / cols
for j in range(cols + 1):
    xx = tx0 + j * cw
    s.append(f'<line x1="{xx:.1f}" y1="{ttop+14}" x2="{xx:.1f}" y2="{HZ-60}" stroke="#b3a892" stroke-opacity="{0.22 if j%2==0 else 0.10}" stroke-width="{1.6 if j%2==0 else 1}"/>')
for i in range(floors):
    for j in range(cols):
        if random.random() < 0.10:
            y = ttop + 14 + i * fh
            s.append(f'<rect x="{tx0+j*cw+2:.1f}" y="{y+2:.1f}" width="{cw-4:.1f}" height="{fh-4:.1f}" fill="#e3b96a" fill-opacity="{random.uniform(0.12,0.34):.2f}"/>')
# reflexo quente na lateral
s.append(f'<rect x="{tx1-26}" y="{ttop+14}" width="26" height="{HZ-ttop-74}" fill="#c9a45c" fill-opacity="0.07"/>')
# pilotis
s.append(f'<rect x="{tx0}" y="{HZ-60}" width="{tx1-tx0}" height="60" fill="#040405"/>')
s.append(f'<rect x="{tx0-4}" y="{HZ-64}" width="{tx1-tx0+8}" height="8" fill="#26252a"/>')
for k in range(7):
    cx = tx0 + 14 + k * (tx1 - tx0 - 28) / 6
    s.append(f'<rect x="{cx-4:.1f}" y="{HZ-56}" width="8" height="56" fill="#2c2b30"/>')
s.append(f'<rect x="{tx0+20}" y="{HZ-44}" width="{tx1-tx0-40}" height="44" fill="#d9ad62" fill-opacity="0.15" filter="url(#soft)"/>')
# anexo baixo
s.append(f'<rect x="20" y="{HZ-40}" width="{tx0-34}" height="40" fill="#0d0e11"/>')
s.append(f'<rect x="{tx1+14}" y="{HZ-34}" width="90" height="34" fill="#0d0e11"/>')

# ---------------- templo neoclássico (direita) ----------------
cx0, cx1 = 680, 1020
base_top = HZ - 30        # topo do embasamento
col_top = 262             # topo das colunas
ent_h = 34                # entablamento
ped_h = 70                # frontão
# escadaria / embasamento
for k in range(5):
    y = base_top + k * 6
    s.append(f'<rect x="{cx0-14-k*8}" y="{y}" width="{cx1-cx0+28+k*16}" height="6" fill="{["#2a2e37","#252932","#20232b","#1b1e25","#16181e"][k]}"/>')
# parede interna escura
s.append(f'<rect x="{cx0+8}" y="{col_top}" width="{cx1-cx0-16}" height="{base_top-col_top}" fill="#0b0d12"/>')
# portas iluminadas
for k in range(3):
    dx = cx0 + 92 + k * 72
    s.append(f'<rect x="{dx}" y="{base_top-74}" width="30" height="74" fill="#d9ad62" fill-opacity="0.22"/>')
    s.append(f'<rect x="{dx-4}" y="{base_top-80}" width="38" height="6" fill="#30343d"/>')
# colunas
n = 8
span = cx1 - cx0
for k in range(n):
    x = cx0 + 14 + k * (span - 28 - 22) / (n - 1)
    s.append(f'<rect x="{x:.1f}" y="{col_top+10}" width="22" height="{base_top-col_top-10}" fill="url(#col)"/>')
    s.append(f'<rect x="{x-4:.1f}" y="{col_top}" width="30" height="10" fill="#4a505c"/>')
    s.append(f'<rect x="{x-3:.1f}" y="{base_top-8}" width="28" height="8" fill="#3a3f49"/>')
    for f in (6, 11, 16):
        s.append(f'<line x1="{x+f:.1f}" y1="{col_top+12}" x2="{x+f:.1f}" y2="{base_top-10}" stroke="#0e1015" stroke-opacity="0.45" stroke-width="1"/>')
# entablamento
s.append(f'<rect x="{cx0-8}" y="{col_top-ent_h}" width="{span+16}" height="{ent_h}" fill="url(#stone)"/>')
s.append(f'<line x1="{cx0-8}" y1="{col_top-ent_h+12}" x2="{cx1+8}" y2="{col_top-ent_h+12}" stroke="#0f1116" stroke-opacity="0.6"/>')
# frontão
py = col_top - ent_h
s.append(f'<polygon fill="#2c3039" points="{cx0-16},{py} {cx1+16},{py} {(cx0+cx1)/2},{py-ped_h}"/>')
s.append(f'<polygon fill="#14161c" points="{cx0+26},{py-6} {cx1-26},{py-6} {(cx0+cx1)/2},{py-ped_h+16}"/>')
s.append(f'<polyline fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.4" points="{cx0-16},{py} {(cx0+cx1)/2},{py-ped_h} {cx1+16},{py}"/>')
# luar frio na fachada

# árvores baixas
for k in range(9):
    x = 560 + k * 14 + random.uniform(-4, 4)
    r = random.uniform(14, 22)
    s.append(f'<ellipse cx="{x:.0f}" cy="{HZ-r*0.8:.0f}" rx="{r:.0f}" ry="{r*1.1:.0f}" fill="#07080b"/>')

# ---------------- medalhão de calendário ao centro ----------------
mx, my, mr = 470, 240, 70
s.append(f'<circle cx="{mx}" cy="{my}" r="{mr*2.1:.0f}" fill="url(#halo)"/>')
s.append(f'<circle cx="{mx}" cy="{my}" r="{mr+10}" fill="none" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1"/>')
s.append(f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="#0d0c0a" fill-opacity="0.92" stroke="#c9a45c" stroke-width="2"/>')
for k in range(60):
    import math
    a = k * 6 * math.pi / 180
    r1 = mr - (9 if k % 5 == 0 else 5)
    s.append(f'<line x1="{mx+r1*math.sin(a):.1f}" y1="{my-r1*math.cos(a):.1f}" x2="{mx+(mr-2)*math.sin(a):.1f}" y2="{my-(mr-2)*math.cos(a):.1f}" stroke="#c9a45c" stroke-opacity="{0.6 if k%5==0 else 0.25}" stroke-width="{1.6 if k%5==0 else 1}"/>')
s.append(f'<text x="{mx}" y="{my-14}" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="17" letter-spacing="5" fill="#c9a45c">QUA</text>')
s.append(f'<text x="{mx}" y="{my+38}" text-anchor="middle" font-family="Georgia, serif" font-size="58" fill="#f1e8d8">9</text>')

# fios de ligação até as sedes
s.append(f'<path d="M {mx-mr-12} {my+18} C {380} {my+60}, {360} {ttop+40}, {tx1+4} {ttop+60}" fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.3" stroke-dasharray="3 7"/>')
s.append(f'<path d="M {mx+mr+12} {my+18} C {600} {my+60}, {640} {py-30}, {cx0-20} {py-10}" fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.3" stroke-dasharray="3 7"/>')

# chão / espelho d'água com reflexos suaves
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="120" fill="#0b0b0c"/>')
s.append(f'<g opacity="0.18" filter="url(#blur6)"><rect x="{tx0}" y="{HZ+4}" width="{tx1-tx0}" height="70" fill="#c9a45c" fill-opacity="0.4"/><rect x="{cx0}" y="{HZ+4}" width="{span}" height="60" fill="#8fa3c8" fill-opacity="0.4"/></g>')
for k in range(14):
    y = HZ + 8 + k * 7
    s.append(f'<line x1="{random.randint(60,300)}" y1="{y}" x2="{random.randint(700,1020)}" y2="{y}" stroke="#c9a45c" stroke-opacity="{0.05 - k*0.003:.3f}"/>')

s.append(f'<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append(f'<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append(f'<rect width="{W}" height="560" filter="url(#grain)"/>')
s.append('</svg>')

out = Path(__file__).resolve().parent / "bg.svg"
out.write_text("\n".join(s))
print(out)
