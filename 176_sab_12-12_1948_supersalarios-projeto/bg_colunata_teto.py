"""Fundo: colunata modernista (arcos genéricos) ao entardecer, com colunas de
salários (pilhas de cédulas/moedas) e uma linha dourada de TETO; as que furam
o teto ficam com o topo recortado em vermelho-escuro. Sem logos nem pessoas."""
import random
random.seed(1412)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1621"/><stop offset="0.20" stop-color="#18212d"/>
 <stop offset="0.29" stop-color="#2b2a2a"/><stop offset="0.33" stop-color="#4a3923"/>
 <stop offset="0.36" stop-color="#1a1611"/><stop offset="0.5" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.31" r="0.42">
 <stop offset="0" stop-color="#e0b96a" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#2a2a2c"/><stop offset="0.5" stop-color="#4a4640"/><stop offset="1" stop-color="#1e1e20"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#3a3428"/><stop offset="0.45" stop-color="#6f5f3e"/><stop offset="1" stop-color="#2a261e"/></linearGradient>
<linearGradient id="barHot" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#4a2420"/><stop offset="0.45" stop-color="#7a3a30"/><stop offset="1" stop-color="#341a17"/></linearGradient>
<linearGradient id="refl" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.25" stop-color="#0a0a0a" stop-opacity="0.05"/><stop offset="0.31" stop-color="#0a0a0a" stop-opacity="0.55"/><stop offset="0.36" stop-color="#0a0a0a" stop-opacity="0.92"/>
 <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#sun)"/>')
# estrelas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.5,1.4):.2f}" fill="#efe6d6" opacity="{random.uniform(.12,.5):.2f}"/>')
# horizonte distante: silhuetas baixas de prédios genéricos
hz = 395
x = -20
while x < W:
    w = random.uniform(30, 80); h = random.uniform(14, 60)
    s.append(f'<rect x="{x:.1f}" y="{hz-h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#15161a" opacity="0.9"/>')
    x += w + random.uniform(2, 14)
# Palácio genérico: laje fina sobre colunas em arco (silhueta modernista), atrás das barras
px0, px1, slab_y = 120, 960, 265
s.append(f'<rect x="{px0-30}" y="{slab_y-14}" width="{px1-px0+60}" height="14" fill="#3b3833"/>')
s.append(f'<rect x="{px0-30}" y="{slab_y-14}" width="{px1-px0+60}" height="3" fill="#c9a45c" opacity="0.55"/>')
s.append(f'<rect x="{px0}" y="{slab_y+10}" width="{px1-px0}" height="{hz-slab_y-10}" fill="#101318"/>')
# janelas iluminadas
for i in range(28):
    wx = px0 + 14 + i * ((px1 - px0 - 28) / 28)
    s.append(f'<rect x="{wx:.1f}" y="{slab_y+22}" width="{(px1-px0-28)/28-6:.1f}" height="{hz-slab_y-46}" fill="#c9a45c" opacity="{random.uniform(.05,.22):.2f}"/>')
n = 9
for i in range(n + 1):
    cx = px0 + i * (px1 - px0) / n
    # coluna em "gota invertida": larga em cima, fina no chão
    s.append(f'<path d="M{cx-40:.1f},{slab_y} Q{cx-6:.1f},{slab_y+40} {cx-4:.1f},{hz} L{cx+4:.1f},{hz} Q{cx+6:.1f},{slab_y+40} {cx+40:.1f},{slab_y} Z" fill="url(#col)" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1"/>')
# espelho d'água
s.append(f'<rect x="0" y="{hz}" width="{W}" height="90" fill="#0d0f12"/>')
s.append(f'<rect x="{px0}" y="{hz}" width="{px1-px0}" height="80" fill="url(#refl)"/>')
for k in range(10):
    yy = hz + 8 + k * 8
    s.append(f'<line x1="{px0+random.uniform(0,60):.0f}" y1="{yy}" x2="{px1-random.uniform(0,60):.0f}" y2="{yy}" stroke="#c9a45c" stroke-opacity="{0.10-0.008*k:.3f}" stroke-width="1"/>')
# barras de salário em primeiro plano (pilhas de cédulas)
teto_y = 190
base = 400
bars = [205, 180, 228, 108, 192, 250, 168, 132, 220, 186, 236, 146]
bw, gap = 54, 20
total = len(bars) * bw + (len(bars) - 1) * gap
x0 = (W - total) / 2
for i, h in enumerate(bars):
    bx = x0 + i * (bw + gap)
    top = base - h
    hot = top < teto_y
    if hot:
        # parte até o teto normal, excedente em vermelho-escuro, tracejado
        s.append(f'<rect x="{bx:.1f}" y="{teto_y}" width="{bw}" height="{base-teto_y}" fill="url(#bar)"/>')
        s.append(f'<rect x="{bx:.1f}" y="{top}" width="{bw}" height="{teto_y-top}" fill="url(#barHot)" opacity="0.9"/>')
        s.append(f'<rect x="{bx:.1f}" y="{top}" width="{bw}" height="{teto_y-top}" fill="none" stroke="#c96a5c" stroke-opacity="0.6" stroke-dasharray="4 4"/>')
    else:
        s.append(f'<rect x="{bx:.1f}" y="{top}" width="{bw}" height="{h}" fill="url(#bar)"/>')
    # frisos de cédulas empilhadas
    yy = top + 8
    while yy < base - 4:
        s.append(f'<line x1="{bx+3:.1f}" y1="{yy:.1f}" x2="{bx+bw-3:.1f}" y2="{yy:.1f}" stroke="#efe6d6" stroke-opacity="0.07"/>')
        yy += 9
    s.append(f'<rect x="{bx:.1f}" y="{top}" width="{bw}" height="2" fill="#e6c98a" opacity="0.6"/>')
# linha do teto
s.append(f'<line x1="70" y1="{teto_y}" x2="{W-70}" y2="{teto_y}" stroke="#c9a45c" stroke-width="3" stroke-dasharray="18 10"/>')
s.append(f'<rect x="70" y="{teto_y-36}" width="104" height="28" fill="#0a0a0a" fill-opacity="0.7" stroke="#c9a45c" stroke-width="1.2"/>')
s.append(f'<text x="122" y="{teto_y-16}" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" letter-spacing="5" fill="#c9a45c">TETO</text>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/><rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append('</svg>')
open('bg.svg', 'w').write('\n'.join(s))
