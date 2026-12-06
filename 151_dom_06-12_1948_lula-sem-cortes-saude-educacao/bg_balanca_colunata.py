"""Fundo 1080x1350: colunata modernista genérica ao entardecer em Brasília,
com uma balança dourada à frente. No prato mais alto, um livro e uma cruz
(saúde e educação preservadas); no outro, a pasta da PEC com papéis."""
import random, math
random.seed(612)
W, H = 1080, 1350
HZ = 420
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
o.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b0f17"/><stop offset="0.14" stop-color="#151b27"/>
 <stop offset="0.24" stop-color="#2c2a30"/><stop offset="0.30" stop-color="#4a3622"/>
 <stop offset="0.325" stop-color="#1e160d"/><stop offset="0.40" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.30" r="0.42">
 <stop offset="0" stop-color="#e8bd72" stop-opacity="0.30"/><stop offset="0.45" stop-color="#c9a45c" stop-opacity="0.08"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1a1d24"/><stop offset="0.45" stop-color="#3a3d46"/><stop offset="1" stop-color="#14161b"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#f2d48f"/><stop offset="0.5" stop-color="#c9a45c"/><stop offset="1" stop-color="#7d5f2c"/></linearGradient>
<linearGradient id="goldv" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e9c983"/><stop offset="1" stop-color="#8a6a32"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2117"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.11" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.325" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.38" stop-color="#0a0a0a" stop-opacity="0.85"/>
 <stop offset="0.43" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="sh"><feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000" flood-opacity="0.75"/></filter>
<filter id="glowf"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>''')
# estrelas
for _ in range(80):
    x, y = random.uniform(0, W), random.uniform(120, 300)
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.5,1.4):.1f}" fill="#efe6d6" opacity="{random.uniform(.15,.55):.2f}"/>')
# horizonte distante (silhuetas de prédios baixos)
x = 0
pts = [f"0,{HZ}"]
while x < W:
    w = random.uniform(30, 80); h = random.uniform(8, 34)
    pts += [f"{x:.0f},{HZ-h:.0f}", f"{x+w:.0f},{HZ-h:.0f}"]
    x += w
pts.append(f"{W},{HZ}")
o.append(f'<polygon points="{" ".join(pts)}" fill="#14141a" opacity="0.8"/>')
# colunata modernista genérica: laje horizontal e colunas em arco invertido
y_top, y_base = 318, 404
o.append(f'<rect x="60" y="{y_top-14}" width="960" height="16" fill="#2e3139"/>')
o.append(f'<rect x="60" y="{y_top-14}" width="960" height="3" fill="#c9a45c" opacity="0.35"/>')
o.append(f'<rect x="60" y="{y_base}" width="960" height="10" fill="#22252c"/>')
# vidro iluminado entre colunas
o.append(f'<rect x="90" y="{y_top+6}" width="900" height="{y_base-y_top-6}" fill="#c9a45c" opacity="0.10"/>')
for i in range(16):
    gx = 100 + i*56
    o.append(f'<rect x="{gx}" y="{y_top+10}" width="40" height="{y_base-y_top-14}" fill="#e6c27a" opacity="{random.uniform(.05,.22):.2f}"/>')
for i in range(12):
    cx = 110 + i*78
    # coluna em forma de "lança": fina em cima e embaixo, larga no meio
    p = (f"M{cx},{y_top+2} C{cx-22},{y_top+40} {cx-22},{y_base-40} {cx},{y_base} "
         f"C{cx+22},{y_base-40} {cx+22},{y_top+40} {cx},{y_top+2} Z")
    o.append(f'<path d="{p}" fill="url(#col)" stroke="#4a4d56" stroke-width="1"/>')
    o.append(f'<path d="M{cx-6},{y_top+30} C{cx-14},{y_top+50} {cx-14},{y_base-50} {cx-6},{y_base-24}" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1.5" fill="none"/>')
# espelho d'água
o.append(f'<rect x="0" y="{y_base+10}" width="{W}" height="60" fill="url(#water)"/>')
for i in range(26):
    yy = y_base + 16 + i*2.2
    o.append(f'<line x1="{random.uniform(120,500):.0f}" y1="{yy:.1f}" x2="{random.uniform(560,960):.0f}" y2="{yy:.1f}" stroke="#c9a45c" stroke-opacity="{random.uniform(.03,.10):.2f}" stroke-width="1"/>')

# ===== balança dourada à frente =====
cx, top = 540, 162
tilt = -6  # graus: lado esquerdo (saúde/educação) mais alto
beam = 300
a = math.radians(tilt)
lx, ly = cx - beam*math.cos(a), top + 40 - beam*math.sin(a)*-1
rx, ry = cx + beam*math.cos(a), top + 40 + beam*math.sin(a)*-1
# corrige: tilt negativo => esquerda sobe
lx, ly = cx - beam*math.cos(a), top + 40 + beam*math.sin(a)
rx, ry = cx + beam*math.cos(a), top + 40 - beam*math.sin(a)
g = ['<g filter="url(#sh)">']
# halo
g.append(f'<circle cx="{cx}" cy="{top+40}" r="120" fill="#c9a45c" opacity="0.10" filter="url(#blur)"/>')
# coluna central e base
g.append(f'<rect x="{cx-6}" y="{top+40}" width="12" height="236" fill="url(#goldv)"/>')
g.append(f'<path d="M{cx-70},{top+290} L{cx+70},{top+290} L{cx+44},{top+272} L{cx-44},{top+272} Z" fill="url(#gold)"/>')
g.append(f'<rect x="{cx-80}" y="{top+288}" width="160" height="8" rx="3" fill="#7d5f2c"/>')
# travessão
g.append(f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="url(#gold)" stroke-width="9" stroke-linecap="round"/>')
g.append(f'<circle cx="{cx}" cy="{top+40}" r="14" fill="url(#gold)"/>')
g.append(f'<circle cx="{cx}" cy="{top+40}" r="5" fill="#3a2c14"/>')
g.append(f'<path d="M{cx},{top+6} L{cx+9},{top+24} L{cx-9},{top+24} Z" fill="url(#gold)"/>')
def pan(px, py, drop):
    by = py + drop
    s = []
    s.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px-62:.1f}" y2="{by:.1f}" stroke="#c9a45c" stroke-width="1.6" opacity="0.85"/>')
    s.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px+62:.1f}" y2="{by:.1f}" stroke="#c9a45c" stroke-width="1.6" opacity="0.85"/>')
    s.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{by:.1f}" stroke="#c9a45c" stroke-width="1.2" opacity="0.5"/>')
    s.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="url(#gold)"/>')
    s.append(f'<path d="M{px-74:.1f},{by:.1f} Q{px:.1f},{by+34:.1f} {px+74:.1f},{by:.1f} Z" fill="url(#gold)"/>')
    s.append(f'<ellipse cx="{px:.1f}" cy="{by:.1f}" rx="74" ry="7" fill="#f0d08c" opacity="0.6"/>')
    return s, by
s1, b1 = pan(lx, ly, 120)
s2, b2 = pan(rx, ry, 120)
g += s1 + s2
# prato esquerdo: livro aberto + cruz (saúde e educação)
bx, byy = lx, b1
g.append(f'<path d="M{bx-50:.1f},{byy-6:.1f} L{bx-50:.1f},{byy-30:.1f} Q{bx-24:.1f},{byy-38:.1f} {bx:.1f},{byy-28:.1f} L{bx:.1f},{byy-4:.1f} Q{bx-24:.1f},{byy-14:.1f} {bx-50:.1f},{byy-6:.1f} Z" fill="#efe6d6"/>')
g.append(f'<path d="M{bx+50:.1f},{byy-6:.1f} L{bx+50:.1f},{byy-30:.1f} Q{bx+24:.1f},{byy-38:.1f} {bx:.1f},{byy-28:.1f} L{bx:.1f},{byy-4:.1f} Q{bx+24:.1f},{byy-14:.1f} {bx+50:.1f},{byy-6:.1f} Z" fill="#d9cfbd"/>')
for k in range(3):
    g.append(f'<line x1="{bx-42:.1f}" y1="{byy-25+k*6:.1f}" x2="{bx-8:.1f}" y2="{byy-21+k*6:.1f}" stroke="#8f8a82" stroke-width="1"/>')
    g.append(f'<line x1="{bx+8:.1f}" y1="{byy-21+k*6:.1f}" x2="{bx+42:.1f}" y2="{byy-25+k*6:.1f}" stroke="#8f8a82" stroke-width="1"/>')
# cruz flutuando acima do livro
qx, qy = bx, byy - 66
g.append(f'<g filter="url(#glowf)"><rect x="{qx-7:.1f}" y="{qy-20:.1f}" width="14" height="40" rx="2" fill="#efe6d6"/>'
         f'<rect x="{qx-20:.1f}" y="{qy-7:.1f}" width="40" height="14" rx="2" fill="#efe6d6"/></g>')
# prato direito: pasta da PEC com papéis
px2, py2 = rx, b2
g.append(f'<rect x="{px2-46:.1f}" y="{py2-40:.1f}" width="86" height="34" rx="2" fill="#efe6d6" transform="rotate(-4 {px2:.1f} {py2-23:.1f})"/>')
g.append(f'<rect x="{px2-50:.1f}" y="{py2-34:.1f}" width="94" height="30" rx="3" fill="#5a4321" stroke="#c9a45c" stroke-width="1.2"/>')
g.append(f'<rect x="{px2-50:.1f}" y="{py2-40:.1f}" width="34" height="8" rx="2" fill="#5a4321"/>')
g.append(f'<circle cx="{px2:.1f}" cy="{py2-19:.1f}" r="8" fill="url(#gold)"/>')
g.append('</g>')
o += g
# névoa e fade
o.append(f'<rect x="0" y="{HZ-30}" width="{W}" height="90" fill="#0a0a0a" opacity="0.35" filter="url(#blur)"/>')
o.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
o.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
o.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
o.append('</svg>')
open("bg.svg", "w").write("\n".join(o))
print("bg.svg ok")
