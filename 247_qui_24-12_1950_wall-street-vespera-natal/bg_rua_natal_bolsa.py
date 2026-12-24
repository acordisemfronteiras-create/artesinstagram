"""Fundo: rua estreita entre arranha-céus genéricos à noite (vista em perspectiva),
cordões de luzes de Natal atravessando a rua, neve caindo e uma linha dourada
de pregão subindo no céu, com um telão de cotações genérico no fim da rua.
Sem marcas, letreiros ou prédios reconhecíveis."""
import random, math
from pathlib import Path

random.seed(2412)
W, H = 1080, 1350
VPX, VPY = 540, 430          # ponto de fuga / horizonte
o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
o.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d1420"/><stop offset="0.22" stop-color="#151d2a"/>
 <stop offset="0.31" stop-color="#2a2620"/><stop offset="0.36" stop-color="#14110d"/>
 <stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.30" r="0.35">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="bL" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#07090d"/><stop offset="1" stop-color="#151a22"/></linearGradient>
<linearGradient id="bR" x1="1" y1="0" x2="0" y2="0">
 <stop offset="0" stop-color="#07090d"/><stop offset="1" stop-color="#151a22"/></linearGradient>
<linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.15"/><stop offset="0.6" stop-color="#c9a45c" stop-opacity="0.85"/>
 <stop offset="1" stop-color="#f0d394"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.28" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.37" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.44" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.85">
 <stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.7"/></radialGradient>
<filter id="blur"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>''')
o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
o.append(f'<rect width="{W}" height="700" fill="url(#glow)"/>')

# estrelas tênues
for _ in range(60):
    x, y = random.uniform(300, 780), random.uniform(10, 200)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.4,1.1):.2f}" fill="#d8d2c4" opacity="{random.uniform(.15,.5):.2f}"/>')

# prédios ao fundo (no fim da rua), baixos e enevoados
x = 420
while x < 660:
    w = random.uniform(18, 34); h = random.uniform(40, 120)
    o.append(f'<rect x="{x:.1f}" y="{VPY-h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#1a1f28" opacity="0.9"/>')
    for wy in range(int(VPY-h)+6, VPY-4, 9):
        for wx in range(int(x)+3, int(x+w)-3, 6):
            if random.random() < .35:
                o.append(f'<rect x="{wx}" y="{wy}" width="2.4" height="3.4" fill="#e9c77f" opacity="{random.uniform(.25,.7):.2f}"/>')
    x += w + random.uniform(1, 4)

# telão genérico de cotações no fim da rua
tx, ty, tw, th = 462, 300, 156, 76
o.append(f'<rect x="{tx-6}" y="{ty-6}" width="{tw+12}" height="{th+12}" fill="#c9a45c" opacity="0.10" filter="url(#blur6)"/>')
o.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="#0b0d10" stroke="#3a342a" stroke-width="1.5"/>')
for r in range(3):
    yy = ty + 14 + r*22
    for c in range(4):
        xx = tx + 10 + c*37
        o.append(f'<rect x="{xx}" y="{yy}" width="{random.uniform(14,24):.0f}" height="5" fill="#d8d2c4" opacity="0.45"/>')
        o.append(f'<path d="M{xx+2} {yy+14} l5 -6 l5 6 z" fill="#c9a45c" opacity="0.9"/>')
        o.append(f'<rect x="{xx+12}" y="{yy+9}" width="12" height="4" fill="#c9a45c" opacity="0.7"/>')

# linha de pregão subindo no céu
pts = []
n = 26
for i in range(n):
    t = i/(n-1)
    px = 70 + t*940
    base = 330 - t*215
    py = base + math.sin(i*1.7)*14 + random.uniform(-10, 10)
    if i == n-1: py = base - 14
    pts.append((px, py))
d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
o.append(f'<path d="{d} L{pts[-1][0]:.1f} 430 L{pts[0][0]:.1f} 430 Z" fill="url(#area)"/>')
o.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-width="7" opacity="0.25" filter="url(#blur)"/>')
o.append(f'<path d="{d}" fill="none" stroke="url(#line)" stroke-width="3" stroke-linejoin="round"/>')
ex, ey = pts[-1]
o.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="16" fill="#f0d394" opacity="0.25" filter="url(#blur)"/>')
o.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="5.5" fill="#f3dca6"/>')

# prédios laterais em perspectiva (rua-cânion)
def side(left=True):
    edge_near = 0 if left else W
    # cada prédio: faixa entre profundidades
    depths = [0.0, 0.22, 0.40, 0.55, 0.68, 0.78, 0.86]
    for k in range(len(depths)-1):
        a, b = depths[k], depths[k+1]
        def X(t):
            xn = 250 if left else W-250
            return xn + (VPX + (-70 if left else 70) - xn)*t
        def Yt(t, top):
            return top + (VPY-60 - top)*t*0.9
        top = random.uniform(-40, 120)
        xa, xb = X(a), X(b)
        ya_top, yb_top = Yt(a, top), Yt(b, top)
        ya_bot = 900 + (VPY - 900)*a
        yb_bot = 900 + (VPY - 900)*b
        fill = "url(#bL)" if left else "url(#bR)"
        o.append(f'<polygon points="{xa:.1f},{ya_top:.1f} {xb:.1f},{yb_top:.1f} {xb:.1f},{yb_bot:.1f} {xa:.1f},{ya_bot:.1f}" fill="{fill}" stroke="#05070a" stroke-width="2"/>')
        # janelas em fileiras
        rows = 16
        cols = max(2, int(9*(1-a)))
        for r in range(rows):
            for c in range(cols):
                u0 = (c+0.25)/cols; u1 = (c+0.65)/cols
                v0 = (r+0.3)/rows;  v1 = (r+0.62)/rows
                if random.random() < 0.42:
                    def P(u, v):
                        t = a + (b-a)*u
                        xx = X(t); yt = Yt(t, top); yb = 900 + (VPY-900)*t
                        return xx, yt + (yb-yt)*v
                    p = [P(u0,v0), P(u1,v0), P(u1,v1), P(u0,v1)]
                    col = "#e9c77f" if random.random() < .8 else "#c7d3e6"
                    o.append('<polygon points="' + " ".join(f"{q[0]:.1f},{q[1]:.1f}" for q in p) +
                             f'" fill="{col}" opacity="{random.uniform(.12,.55):.2f}"/>')
    # fachada frontal próxima (plano, sai da tela)
    xn = 250 if left else W-250
    xr0, xr1 = (0, xn) if left else (xn, W)
    o.append(f'<rect x="{xr0}" y="-10" width="{xr1-xr0}" height="920" fill="#06080b"/>')
    for r in range(14):
        for c in range(4):
            if random.random() < .5:
                wx = xr0 + 22 + c*58; wy = 20 + r*62
                o.append(f'<rect x="{wx}" y="{wy}" width="30" height="36" fill="#e9c77f" opacity="{random.uniform(.04,.14):.2f}"/>')
    # coluna/pilastra
    pe = xn - 14 if left else xn
    o.append(f'<rect x="{pe}" y="-10" width="14" height="920" fill="#11151b"/>')
side(True); side(False)

# cordões de luzes de Natal atravessando a rua
for j, (yl, sag, xl, xr) in enumerate([(150, 70, 236, 844), (250, 46, 330, 750), (318, 28, 398, 682), (362, 16, 446, 634)]):
    path = f"M{xl} {yl} Q{VPX} {yl+sag*2} {xr} {yl}"
    o.append(f'<path d="{path}" fill="none" stroke="#2c2a26" stroke-width="{2.2-j*0.4:.1f}"/>')
    nb = 30 - j*5
    for i in range(1, nb):
        t = i/nb
        bx = (1-t)**2*xl + 2*(1-t)*t*VPX + t**2*xr
        by = (1-t)**2*yl + 2*(1-t)*t*(yl+sag*2) + t**2*yl
        r = 4.2 - j*0.8
        col = "#f3d595" if i % 3 else "#fff1cf"
        o.append(f'<circle cx="{bx:.1f}" cy="{by+3:.1f}" r="{r*3:.1f}" fill="#e9c77f" opacity="0.18" filter="url(#blur)"/>')
        o.append(f'<circle cx="{bx:.1f}" cy="{by+3:.1f}" r="{r:.1f}" fill="{col}"/>')

# guirlandas de luzes nas pilastras próximas
for xn in (236, W-236):
    for i in range(18):
        yy = 60 + i*45
        o.append(f'<circle cx="{xn + (6 if i%2 else -6)}" cy="{yy}" r="10" fill="#e9c77f" opacity="0.15" filter="url(#blur)"/>')
        o.append(f'<circle cx="{xn + (6 if i%2 else -6)}" cy="{yy}" r="3.4" fill="#f6dfa8"/>')

# rua e calçada com reflexo
o.append(f'<polygon points="250,900 {VPX-70},{VPY} {VPX+70},{VPY} {W-250},900" fill="#0d0e10"/>')
o.append(f'<polygon points="{VPX-6},{VPY} {VPX+6},{VPY} 600,900 480,900" fill="#c9a45c" opacity="0.05"/>')

# neve caindo
for _ in range(230):
    x = random.uniform(0, W); y = random.uniform(0, 520)
    r = random.uniform(0.7, 2.6)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="#efe9dc" opacity="{random.uniform(.25,.8):.2f}"/>')
for _ in range(22):
    x = random.uniform(0, W); y = random.uniform(0, 460)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(3.5,6):.1f}" fill="#efe9dc" opacity="0.18" filter="url(#blur)"/>')

o.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
o.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
o.append(f'<rect y="760" width="{W}" height="590" fill="#0a0a0a"/>')
o.append('</svg>')
Path(__file__).with_name("bg.svg").write_text("\n".join(o))
print("ok")
