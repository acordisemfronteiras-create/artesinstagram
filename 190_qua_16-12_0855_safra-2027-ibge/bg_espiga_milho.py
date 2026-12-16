"""Fundo: espiga de milho em close, perdendo grãos, sobre lavoura ao entardecer."""
import math, random, sys
from pathlib import Path
random.seed(27)
W, H = 1080, 1350
HZ = 425
s = []
a = s.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c131e"/><stop offset=".18" stop-color="#16212f"/><stop offset=".27" stop-color="#3a3326"/><stop offset=".315" stop-color="#6b4f26"/><stop offset=".33" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" gradientUnits="userSpaceOnUse" cx="760" cy="425" r="420"><stop offset="0" stop-color="#e9b860" stop-opacity=".55"/><stop offset=".35" stop-color="#c9a45c" stop-opacity=".2"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="halo" gradientUnits="userSpaceOnUse" cx="560" cy="265" r="430"><stop offset="0" stop-color="#c9a45c" stop-opacity=".16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="soil" gradientUnits="userSpaceOnUse" x1="0" y1="425" x2="0" y2="560"><stop offset="0" stop-color="#241c10"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="1350"><stop offset="0" stop-color="#0a0a0a" stop-opacity=".35"/><stop offset=".12" stop-color="#0a0a0a" stop-opacity="0"/><stop offset=".325" stop-color="#0a0a0a" stop-opacity="0"/><stop offset=".39" stop-color="#0a0a0a" stop-opacity=".9"/><stop offset=".42" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="h1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#56592f"/><stop offset=".55" stop-color="#3b4226"/><stop offset="1" stop-color="#1c2116"/></linearGradient>
<linearGradient id="h2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7c7440"/><stop offset=".6" stop-color="#4c4f2c"/><stop offset="1" stop-color="#23281a"/></linearGradient>
<radialGradient id="k" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="#ffe7a8"/><stop offset=".45" stop-color="#dcae55"/><stop offset="1" stop-color="#8a6124"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .06"/></feComponentTransfer></filter>
</defs>
<rect width="1080" height="1350" fill="url(#sky)"/><rect width="1080" height="1350" fill="url(#sun)"/>''')
# colinas e lavoura
a(f'<path d="M0 {HZ-16} Q200 {HZ-46} 430 {HZ-18} T820 {HZ-20} T1080 {HZ-34} V{HZ+10} H0Z" fill="#14130f"/>')
a(f'<rect y="{HZ}" width="{W}" height="200" fill="url(#soil)"/>')
vx = 760
for i in range(-34, 35):
    x1 = vx + i * 92
    a(f'<line x1="{vx+i*9}" y1="{HZ}" x2="{x1}" y2="600" stroke="#c9a45c" stroke-opacity="{.22 if i%2 else .1}" stroke-width="2"/>')
for x in range(0, W, 9):   # pés de milho no horizonte
    h = random.uniform(7, 15)
    a(f'<path d="M{x} {HZ+3} v{-h:.1f} m0 {h*.45:.1f} q4 -5 7 -2 m-7 1 q-4 -5 -7 -2" stroke="#0b0b09" stroke-width="2" fill="none"/>')
a('<rect width="1080" height="1350" fill="url(#halo)"/>')

# ---------- espiga ----------
L, R, ROT, CX, CY = 600, 84, -13, 560, 268
def rad(t):   # perfil: base cheia, ponta afinada
    return R * (1 - max(0, (t - .42) / .58) ** 2.3 * .74) * (1 - max(0, (.08 - t) / .08) * .18) * math.sqrt(max(.02, 1 - max(0, (t - .9) / .1) ** 2))
def mix(c1, c2, t):
    t = max(0, min(1, t))
    return '#%02x%02x%02x' % tuple(round(p + (q - p) * t) for p, q in zip(c1, c2))
DK, MD, LT = (70, 46, 16), (201, 154, 70), (255, 229, 160)
a(f'<g transform="translate({CX} {CY}) rotate({ROT})">')
# palhas atrás
a(f'<path d="M-330 10 C-300 -120 -150 -175 40 -150 C-70 -110 -130 -70 -190 0Z" fill="url(#h1)"/>')
a(f'<path d="M-330 -5 C-290 120 -130 178 70 140 C-50 112 -120 70 -190 0Z" fill="url(#h1)"/>')
# sabugo
top = [(-L/2 + L*i/60, -rad(i/60)) for i in range(61)]
a('<path d="M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in top) + ' L' + ' L'.join(f'{x:.1f} {-y:.1f}' for x, y in reversed(top)) + 'Z" fill="#4a3216"/>')
rows, n = 11, 31
for r in range(rows):
    th0 = -86 + 172 * r / rows; th1 = -86 + 172 * (r + 1) / rows
    for c in range(n):
        t = (c + .5) / n; x = -L/2 + L * t; q = rad(t)
        y0, y1 = q * math.sin(math.radians(th0)), q * math.sin(math.radians(th1))
        yc, h, w = (y0 + y1) / 2, (y1 - y0) * .95, L / n * .95
        x += w * .22 * math.sin(r * 2.1) * .6
        miss = (t > .70 and yc > -8 and random.random() < (t - .62) * 2.1) 
        if miss:
            a(f'<ellipse cx="{x:.1f}" cy="{yc:.1f}" rx="{w*.36:.1f}" ry="{h*.36:.1f}" fill="#24170a"/>'); continue
        light = math.cos(math.radians((th0 + th1) / 2 + 32))
        light = max(0, light) ** 1.15 * random.uniform(.9, 1.06)
        col = mix(DK, MD, light * 1.5) if light < .66 else mix(MD, LT, (light - .66) * 1.9)
        rx = min(w, h) * .42
        a(f'<rect x="{x-w/2:.1f}" y="{yc-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" fill="{col}" stroke="#3a2610" stroke-width="1"/>')
        if light > .5:
            a(f'<ellipse cx="{x-w*.12:.1f}" cy="{yc-h*.2:.1f}" rx="{w*.22:.1f}" ry="{h*.12:.1f}" fill="#fff4d0" opacity="{(light-.4)*.6:.2f}"/>')
# palhas na frente
def leaf(d, g, veins):
    a(f'<path d="{d}" fill="url(#{g})" stroke="#1a1d10" stroke-width="1.2"/>')
    for v in veins:
        a(f'<path d="{v}" fill="none" stroke="#c9b06c" stroke-opacity=".28" stroke-width="1.3"/>')
leaf('M-345 0 C-330 -95 -240 -112 -60 -118 C-150 -70 -205 -30 -232 8Z', 'h2',
     ['M-338 -4 C-310 -78 -230 -98 -100 -110', 'M-334 0 C-296 -58 -230 -78 -140 -92', 'M-328 2 C-290 -36 -250 -50 -190 -62'])
leaf('M-345 0 C-325 98 -230 122 -30 126 C-140 82 -205 38 -232 -6Z', 'h2',
     ['M-338 6 C-306 80 -220 104 -80 118', 'M-334 4 C-292 60 -224 82 -130 98', 'M-328 2 C-286 40 -244 54 -186 68'])
leaf('M-350 0 C-325 -46 -262 -48 -165 0 C-262 46 -325 44 -350 0Z', 'h1',
     ['M-345 0 H-185', 'M-340 -6 C-300 -30 -260 -28 -205 -6', 'M-340 6 C-300 28 -260 26 -205 6'])
a('<rect x="-392" y="-13" width="56" height="26" rx="10" fill="#5d5a33"/><ellipse cx="-390" cy="0" rx="6" ry="13" fill="#8a8150"/>')
a('</g>')
# grãos que caem
for x, y, r, z in [(742,272,20,1),(792,302,70,.95),(726,322,-30,.9),(838,286,10,.85),(772,352,120,.95),(822,366,40,.8),(706,376,-10,.8),(868,342,80,.75),
                   (748,408,15,.8),(800,418,95,.8),(848,412,-25,.75),(698,424,60,.7),(776,436,5,.8),(826,440,140,.7),(724,444,30,.75),(880,436,70,.65)]:
    a(f'<g transform="translate({x} {y}) rotate({r}) scale({z})"><path d="M0 -12 C9 -12 11 -2 9 6 C7 12 -7 12 -9 6 C-11 -2 -9 -12 0 -12Z" fill="url(#k)" stroke="#5a3d14" stroke-width="1"/><path d="M-3 8 Q0 2 3 8Z" fill="#f6e6bd" opacity=".8"/></g>')
a('<rect width="1080" height="1350" fill="url(#fade)"/><rect width="1080" height="1350" filter="url(#grain)"/></svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text('\n'.join(s))
