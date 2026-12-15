"""Fundo: luneta de latão em um terraço à noite, apontada para uma constelação que
desenha as projeções de IPCA do BC (5,5% · 5,1% · 3,6%) em escala, acima da linha da meta (3%)."""
import math, random, sys
from pathlib import Path
random.seed(151226)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
a = s.append
a('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a1120"/><stop offset="0.2" stop-color="#111c30"/>
 <stop offset="0.32" stop-color="#1d2634"/><stop offset="0.385" stop-color="#3a3126"/>
 <stop offset="0.40" stop-color="#15130f"/><stop offset="0.46" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="milky" cx="0.68" cy="0.2" r="0.42">
 <stop offset="0" stop-color="#6c84ad" stop-opacity="0.22"/><stop offset="1" stop-color="#6c84ad" stop-opacity="0"/></radialGradient>
<radialGradient id="star"><stop offset="0" stop-color="#f3d79a" stop-opacity="0.75"/>
 <stop offset="0.35" stop-color="#c9a45c" stop-opacity="0.25"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="brass" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#5d4722"/><stop offset="0.22" stop-color="#e2c17c"/>
 <stop offset="0.45" stop-color="#a98342"/><stop offset="1" stop-color="#2c2010"/></linearGradient>
<linearGradient id="tube" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1b2431"/><stop offset="0.22" stop-color="#56657c"/>
 <stop offset="0.5" stop-color="#273345"/><stop offset="1" stop-color="#0c1118"/></linearGradient>
<linearGradient id="leg" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#2e2112"/><stop offset="0.4" stop-color="#8a6834"/><stop offset="1" stop-color="#22180d"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#e8cd92" stop-opacity="0.16"/><stop offset="1" stop-color="#e8cd92" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.5"/><stop offset="0.11" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.355" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.405" stop-color="#0a0a0a" stop-opacity="0.85"/>
 <stop offset="0.425" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="b2"><feGaussianBlur stdDeviation="7"/></filter>
</defs>''')
a('<rect width="1080" height="1350" fill="url(#sky)"/><rect width="1080" height="1350" fill="url(#milky)"/>')
for _ in range(230):
    x, y = random.uniform(0, W), random.uniform(0, 1) ** 1.2 * 470
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([.7,.8,1,1,1.4])}" fill="#dfe6f2" opacity="{random.uniform(.15,.6):.2f}"/>')

# cidade ao longe
for layer, col, base, hmin, hmax in ((0, '#1a2029', 520, 14, 44), (1, '#10141a', 528, 10, 60)):
    x = -10
    while x < W:
        w = random.randint(22, 58); h = random.randint(hmin, hmax)
        a(f'<rect x="{x}" y="{base-h}" width="{w}" height="{h+40}" fill="{col}"/>')
        if layer:
            for wx in range(x + 5, x + w - 5, 8):
                for wy in range(base - h + 6, base - 4, 9):
                    if random.random() < .2:
                        a(f'<rect x="{wx}" y="{wy}" width="3" height="4" fill="#d7ad62" opacity="{random.uniform(.35,.8):.2f}"/>')
        x += w + random.choice([0, 0, 3, 8])

# constelação em escala: 80 px por ponto percentual, meta de 3% em y=418
Y = lambda v: 418 - (v - 3) * 80
pts = [(470, 5.5, '2026', '5,5%'), (705, 5.1, '2027', '5,1%'), (890, 3.6, '2º TRI 2028', '3,6%')]
F = 'font-family="Inter, sans-serif"'
a(f'<line x1="400" y1="{Y(3)}" x2="985" y2="{Y(3)}" stroke="#b9c4d6" stroke-width="1.5" stroke-dasharray="3 9" opacity="0.6"/>')
a(f'<text x="400" y="{Y(3)+27}" {F} font-size="17" letter-spacing="2.5" fill="#b9c4d6" opacity="0.8">META 3%</text>')
a('<polyline points="' + ' '.join(f'{x},{Y(v):.0f}' for x, v, *_ in pts) + '" fill="none" stroke="#c9a45c" stroke-width="2" opacity="0.8"/>')
for x, v, lab, val in pts:
    y = Y(v); big = lab == '2027'; R = 58 if big else 38; r = 8 if big else 5.5
    a(f'<circle cx="{x}" cy="{y:.0f}" r="{R}" fill="url(#star)"/>')
    L = 34 if big else 20
    a(f'<path d="M{x-L} {y:.0f}H{x+L}M{x} {y-L:.0f}V{y+L:.0f}" stroke="#f3d79a" stroke-width="1.2" opacity="0.7"/>')
    a(f'<circle cx="{x}" cy="{y:.0f}" r="{r}" fill="#fff3d6"/>')
    tx, ty = x + 22, y - 22
    a(f'<text x="{tx}" y="{ty:.0f}" {F} font-size="{30 if big else 24}" font-weight="600" fill="{"#e7c681" if big else "#e8e0d0"}">{val}</text>')
    a(f'<text x="{tx + (82 if big else 66)}" y="{ty:.0f}" {F} font-size="15" letter-spacing="1.5" fill="#aeb6c4">{lab}</text>' if lab != '2º TRI 2028' else
      f'<text x="{tx}" y="{ty+22:.0f}" {F} font-size="14" letter-spacing="1.5" fill="#aeb6c4">{lab}</text>')

# parapeito do terraço
a('<rect x="0" y="520" width="1080" height="9" fill="#2b2822"/><rect x="0" y="520" width="1080" height="1.5" fill="#8a6f42" opacity="0.7"/>')
for x in range(14, W, 36):
    a(f'<rect x="{x}" y="529" width="5" height="60" fill="#1c1a17"/>')

# luneta: pivô (205,372), inclinada para a constelação
px, py, ang = 205, 372, -27
for x2, w in ((118, 11), (292, 11), (212, 9)):
    a(f'<line x1="{px}" y1="{py+18}" x2="{x2}" y2="600" stroke="#0b0805" stroke-width="{w+4}" stroke-linecap="round"/>')
    a(f'<line x1="{px}" y1="{py+18}" x2="{x2}" y2="600" stroke="#7b5c2e" stroke-width="{w}" stroke-linecap="round"/>')
    a(f'<line x1="{px-2}" y1="{py+18}" x2="{x2-2}" y2="600" stroke="#c39a55" stroke-width="2" opacity="0.6"/>')
a(f'<path d="M160 493H254" stroke="#8a6834" stroke-width="4"/>')
a(f'<g transform="translate({px} {py}) rotate({ang})">')
a('<path d="M172 -22 L760 -120 V130 L172 22Z" fill="url(#beam)" filter="url(#b2)"/>')
a('<rect x="-172" y="-9" width="30" height="18" rx="3" fill="url(#brass)"/><rect x="-146" y="-14" width="62" height="28" rx="3" fill="url(#brass)"/>')
a('<rect x="-88" y="-20" width="92" height="40" rx="3" fill="url(#tube)"/><rect x="-92" y="-22" width="10" height="44" rx="2" fill="url(#brass)"/>')
a('<rect x="0" y="-27" width="146" height="54" rx="3" fill="url(#tube)"/><rect x="-5" y="-30" width="13" height="60" rx="2" fill="url(#brass)"/>')
a('<rect x="70" y="-28" width="8" height="56" fill="url(#brass)"/>')
a('<rect x="140" y="-32" width="34" height="64" rx="4" fill="url(#brass)"/><ellipse cx="174" cy="0" rx="7" ry="30" fill="#9fb6d8" opacity="0.55"/><ellipse cx="174" cy="0" rx="7" ry="32" fill="none" stroke="#e2c17c" stroke-width="2"/>')
a('<rect x="-60" y="-40" width="92" height="11" rx="4" fill="url(#brass)"/><rect x="-44" y="-30" width="6" height="10" fill="#8a6834"/><rect x="12" y="-30" width="6" height="8" fill="#8a6834"/>')
a('</g>')
a(f'<circle cx="{px}" cy="{py+12}" r="19" fill="#4a3719"/><circle cx="{px}" cy="{py+12}" r="15" fill="url(#brass)"/><circle cx="{px}" cy="{py+12}" r="5" fill="#2c2010"/>')
a('<rect width="1080" height="1350" fill="url(#fade)"/>')
a('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text('\n'.join(s))
