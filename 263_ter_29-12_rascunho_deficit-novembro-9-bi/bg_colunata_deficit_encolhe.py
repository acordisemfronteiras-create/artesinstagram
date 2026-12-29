"""Fundo: fachada clássica com colunata (ilustrativa, sem prédio real) e, à frente,
uma linha dourada do zero com duas barras de déficit penduradas: a de novembro/2025
e a de novembro/2026, menor, com o contorno tracejado da altura antiga.
Tema: déficit primário do governo central de novembro (Tesouro, 29/12/2026).
As alturas seguem a proporção 20,1 : 9,1, apenas como ilustração."""
import random, sys
from pathlib import Path

random.seed(263)
W, H = 1080, 1350
ZERO = 262
OLD_H = 176          # nov/25
NEW_H = OLD_H * 9.061 / 20.148   # nov/26

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#101722"/><stop offset="0.2" stop-color="#18212c"/>
 <stop offset="0.3" stop-color="#211f1c"/><stop offset="0.36" stop-color="#14120f"/>
 <stop offset="0.42" stop-color="#0b0b0b"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<radialGradient id="glow" cx="0.62" cy="0.2" r="0.4">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.18"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</radialGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1a1a1c"/><stop offset="0.4" stop-color="#2e2c2a"/>
 <stop offset="0.7" stop-color="#222120"/><stop offset="1" stop-color="#131314"/>
</linearGradient>
<linearGradient id="barOld" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#2a2218"/><stop offset="0.4" stop-color="#5a4a30"/>
 <stop offset="0.7" stop-color="#43372a"/><stop offset="1" stop-color="#1e1912"/>
</linearGradient>
<linearGradient id="barNew" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#6b5326"/><stop offset="0.38" stop-color="#d8b56a"/>
 <stop offset="0.62" stop-color="#a7843f"/><stop offset="1" stop-color="#4a3817"/>
</linearGradient>
<linearGradient id="barFade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.45"/>
</linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/>
 <stop offset="0.09" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.35" stop-color="#0a0a0a" stop-opacity="0.7"/>
 <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="1"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
</linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.25" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/>
</radialGradient>
<filter id="blur6"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
</filter>
</defs>''')
s.append('<rect width="100%" height="100%" fill="url(#sky)"/>')
s.append('<rect width="100%" height="100%" fill="url(#glow)"/>')

# estrelas discretas
for _ in range(60):
    x, y = random.uniform(30, 1050), random.uniform(20, 150)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.5,1.3):.1f}" fill="#e9dfcc" fill-opacity="{random.uniform(0.1,0.45):.2f}"/>')

# fachada clássica ao fundo
FX0, FX1, ROOF, BASEY = 70, 1010, 206, 480
s.append('<g opacity="0.62">')
# frontão
s.append(f'<path d="M{FX0-20},{ROOF+18} L540,{ROOF-58} L{FX1+20},{ROOF+18} Z" fill="#1c1c1e" stroke="#3a352c" stroke-width="2"/>')
s.append(f'<path d="M{FX0+40},{ROOF+8} L540,{ROOF-38} L{FX1-40},{ROOF+8} Z" fill="none" stroke="#4a4234" stroke-width="1.2"/>')
s.append(f'<rect x="{FX0-30}" y="{ROOF+18}" width="{FX1-FX0+60}" height="20" fill="#222224" stroke="#3a352c" stroke-width="1.5"/>')
# colunas
n = 12
gap = (FX1 - FX0) / (n - 1)
for i in range(n):
    cx = FX0 + i * gap
    s.append(f'<rect x="{cx-17:.1f}" y="{ROOF+38}" width="34" height="{BASEY-ROOF-58}" fill="url(#col)"/>')
    for k in (-9, 0, 9):
        s.append(f'<line x1="{cx+k:.1f}" y1="{ROOF+44}" x2="{cx+k:.1f}" y2="{BASEY-26}" stroke="#0f0f10" stroke-opacity="0.6" stroke-width="1.2"/>')
    s.append(f'<rect x="{cx-23:.1f}" y="{ROOF+36}" width="46" height="8" fill="#2c2a27"/>')
    s.append(f'<rect x="{cx-23:.1f}" y="{BASEY-22}" width="46" height="8" fill="#2c2a27"/>')
# degraus
for j in range(3):
    s.append(f'<rect x="{FX0-40-j*18}" y="{BASEY-14+j*10}" width="{FX1-FX0+80+j*36}" height="10" fill="#1b1a19" stroke="#2e2a24" stroke-width="1"/>')
s.append('</g>')

# brilho atrás das barras
s.append(f'<ellipse cx="640" cy="{ZERO+90}" rx="230" ry="150" fill="#c9a45c" fill-opacity="0.09" filter="url(#blur6)"/>')

# barras de déficit penduradas na linha do zero
def bar(x, w, h, fill, stroke):
    o = [f'<rect x="{x}" y="{ZERO}" width="{w}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>',
         f'<rect x="{x}" y="{ZERO}" width="{w}" height="{h:.1f}" fill="url(#barFade)"/>']
    for k in range(1, int(h // 22) + 1):
        o.append(f'<line x1="{x+6}" y1="{ZERO+k*22}" x2="{x+w-6}" y2="{ZERO+k*22}" stroke="#000" stroke-opacity="0.25" stroke-width="1"/>')
    return o

BW = 150
X_OLD, X_NEW = 330, 600
s += bar(X_OLD, BW, OLD_H, "url(#barOld)", "#6f5d3e")
# contorno da altura antiga no lugar da nova
s.append(f'<rect x="{X_NEW}" y="{ZERO}" width="{BW}" height="{OLD_H}" fill="none" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.6" stroke-dasharray="7 7"/>')
s += bar(X_NEW, BW, NEW_H, "url(#barNew)", "#e2c27a")
# seta de encolhimento
ay0, ay1 = ZERO + OLD_H - 8, ZERO + NEW_H + 14
ax = X_NEW + BW + 34
s.append(f'<line x1="{ax}" y1="{ay0:.1f}" x2="{ax}" y2="{ay1:.1f}" stroke="#e6c57d" stroke-width="2.2"/>')
s.append(f'<path d="M{ax-8},{ay1+10:.1f} L{ax},{ay1-2:.1f} L{ax+8},{ay1+10:.1f}" fill="none" stroke="#e6c57d" stroke-width="2.2" stroke-linejoin="round"/>')

# linha do zero
s.append(f'<line x1="110" y1="{ZERO}" x2="970" y2="{ZERO}" stroke="#c9a45c" stroke-width="2.4"/>')
s.append(f'<circle cx="110" cy="{ZERO}" r="4" fill="#c9a45c"/><circle cx="970" cy="{ZERO}" r="4" fill="#c9a45c"/>')
lab = 'font-family="Inter,Helvetica,Arial,sans-serif" font-size="17" letter-spacing="4"'
s.append(f'<text x="122" y="{ZERO-12}" {lab} fill="#c9a45c">ZERO</text>')
s.append(f'<text x="{X_OLD+BW/2}" y="{ZERO-14}" text-anchor="middle" {lab} fill="#a9a39a">NOV 25</text>')
s.append(f'<text x="{X_NEW+BW/2}" y="{ZERO-14}" text-anchor="middle" {lab} fill="#e6c57d">NOV 26</text>')

# poeira dourada
for _ in range(60):
    x, y = random.uniform(60, 1020), random.uniform(140, 430)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.6,1.5):.1f}" fill="#e6c57d" fill-opacity="{random.uniform(0.08,0.3):.2f}"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
out = Path(sys.argv[1] if len(sys.argv) > 1 else "bg.svg")
out.write_text("\n".join(s))
print("ok", out)
