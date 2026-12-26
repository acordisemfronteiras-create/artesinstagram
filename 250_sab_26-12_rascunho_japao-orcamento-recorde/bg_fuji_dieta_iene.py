"""Fundo: Monte Fuji ao entardecer, sol dourado, edifício parlamentar genérico
com torre escalonada e pilhas de moedas de iene. Tema: orçamento recorde do Japão."""
import random
random.seed(26)
W, H = 1080, 1350
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e131c"/><stop offset="0.16" stop-color="#1a1f2a"/>
 <stop offset="0.27" stop-color="#3a2e24"/><stop offset="0.33" stop-color="#5a4128"/>
 <stop offset="0.40" stop-color="#1a1410"/><stop offset="0.5" stop-color="#0a0a0a"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#f0d08a"/><stop offset="0.7" stop-color="#d9ad62"/>
 <stop offset="1" stop-color="#b8893e"/></radialGradient>
<radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.35"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fuji" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2b2a31"/><stop offset="1" stop-color="#16161b"/></linearGradient>
<linearGradient id="snow" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#d9d3c6"/><stop offset="1" stop-color="#8f8a82"/></linearGradient>
<linearGradient id="stone" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#0d0e12"/><stop offset="0.5" stop-color="#1d1f25"/><stop offset="1" stop-color="#0c0d10"/></linearGradient>
<linearGradient id="coin" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#6e5428"/><stop offset="0.35" stop-color="#d6b26a"/>
 <stop offset="0.6" stop-color="#a88446"/><stop offset="1" stop-color="#5a4420"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.28" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.36" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.65"/></radialGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# stars
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 210)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.6):.1f}" fill="#e9dcc0" opacity="{random.uniform(.2,.6):.2f}"/>')
# sun + halo
s.append('<circle cx="540" cy="250" r="300" fill="url(#halo)"/>')
s.append('<circle cx="540" cy="250" r="128" fill="url(#sun)" opacity="0.92"/>')
# thin horizontal cloud bands crossing the sun
for y, x1, x2, op in [(214, 330, 760, .55), (238, 400, 900, .4), (278, 180, 640, .45), (300, 560, 960, .35)]:
    s.append(f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="5" rx="2.5" fill="#1a1612" opacity="{op}"/>')
# Mount Fuji
s.append('<path d="M60 430 L420 222 Q470 196 510 196 L570 196 Q610 196 660 222 L1020 430 Z" fill="url(#fuji)"/>')
s.append('<path d="M420 222 Q470 196 510 196 L570 196 Q610 196 660 222 L622 246 L598 232 L572 254 L548 236 L522 258 L498 236 L472 252 L450 238 Z" fill="url(#snow)" opacity="0.85"/>')
# far hills
s.append('<path d="M0 410 Q140 372 280 398 T560 392 T840 396 T1080 380 L1080 470 L0 470 Z" fill="#121216"/>')
# Parliament-like building (generic): wings + stepped central tower
cx = 540
s.append(f'<rect x="250" y="372" width="580" height="78" fill="url(#stone)"/>')
s.append(f'<rect x="250" y="366" width="580" height="8" fill="#2a2a30"/>')
for i in range(26):
    x = 262 + i * 22
    if 470 < x < 600: continue
    s.append(f'<rect x="{x}" y="384" width="9" height="56" fill="#0a0b0e"/>')
    if random.random() < .35:
        s.append(f'<rect x="{x+1}" y="{random.choice([388,404,420])}" width="7" height="12" fill="#c9a45c" opacity="0.55"/>')
# central block
s.append(f'<rect x="470" y="318" width="140" height="132" fill="url(#stone)"/>')
s.append(f'<rect x="466" y="312" width="148" height="8" fill="#2a2a30"/>')
for i in range(5):
    x = 480 + i * 26
    s.append(f'<rect x="{x}" y="328" width="12" height="110" fill="#0a0b0e"/>')
    s.append(f'<rect x="{x+2}" y="400" width="8" height="34" fill="#c9a45c" opacity="0.45"/>')
# stepped pyramid tower
steps = [(500, 288, 80, 26), (510, 266, 60, 24), (518, 248, 44, 20), (526, 234, 28, 16)]
for x, y, w, h in steps:
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#stone)" stroke="#2c2c32" stroke-width="1"/>')
s.append('<path d="M526 234 L540 206 L554 234 Z" fill="#1d1f25" stroke="#3a3a42" stroke-width="1"/>')
s.append('<line x1="540" y1="206" x2="540" y2="188" stroke="#c9a45c" stroke-width="2"/>')
s.append('<circle cx="540" cy="186" r="3" fill="#c9a45c"/>')
# plaza line
s.append('<rect x="0" y="448" width="1080" height="3" fill="#c9a45c" opacity="0.18"/>')

# coin stacks (yen) left and right
def stack(x, base, n, r=46):
    out = []
    for i in range(n):
        y = base - i * 13
        out.append(f'<ellipse cx="{x}" cy="{y+6}" rx="{r}" ry="12" fill="#3d2f16"/>')
        out.append(f'<rect x="{x-r}" y="{y-6}" width="{2*r}" height="12" fill="url(#coin)"/>')
        out.append(f'<ellipse cx="{x}" cy="{y-6}" rx="{r}" ry="12" fill="#d8b56e"/>')
    top = base - (n - 1) * 13 - 6
    out.append(f'<ellipse cx="{x}" cy="{top}" rx="{r-8}" ry="8" fill="none" stroke="#8a6a32" stroke-width="2"/>')
    out.append(f'<text x="{x}" y="{top+5}" text-anchor="middle" font-family="Georgia,serif" font-size="15" font-weight="700" fill="#6b5226" transform="scale(1,1)">¥</text>')
    return out
for x, base, n in [(110, 452, 9), (200, 452, 6), (40, 452, 4), (880, 452, 7), (970, 452, 11), (1050, 452, 5)]:
    s += stack(x, base, n, 40 if x in (40, 1050) else 46)

# rising thin gold line (spending) over the sky, left to right
pts = [(70, 236), (170, 230), (260, 222), (350, 214), (720, 176), (810, 168), (900, 154), (1010, 138)]
d = "M" + " L".join(f"{x} {y}" for x, y in pts[:4]) + " M" + " L".join(f"{x} {y}" for x, y in pts[4:])
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-width="2" opacity="0.55"/>')
for x, y in pts:
    s.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#c9a45c" opacity="0.7"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append('</svg>')
open('bg.svg', 'w').write("\n".join(s))
print('bg.svg ok')
