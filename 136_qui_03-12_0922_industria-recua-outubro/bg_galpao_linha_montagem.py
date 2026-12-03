"""Fundo: interior de galpão industrial com ponte rolante, braços robóticos e esteira
(produção industrial). Ilustração no terço de cima, chão em perspectiva, metade de baixo em #0a0a0a."""
import random, sys
from pathlib import Path

random.seed(312)
W, H = 1080, 1350
FLOOR = 430  # linha do chão / horizonte
VPX, VPY = 540, 300  # ponto de fuga

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="hall" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d121a"/><stop offset="0.18" stop-color="#151b24"/>
 <stop offset="0.30" stop-color="#1d1e20"/><stop offset="0.34" stop-color="#2a2218"/>
 <stop offset="0.40" stop-color="#110f0c"/><stop offset="0.5" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.235" r="0.42">
 <stop offset="0" stop-color="#e2b86a" stop-opacity="0.30"/>
 <stop offset="0.4" stop-color="#c9a45c" stop-opacity="0.10"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e8c47e" stop-opacity="0.16"/>
 <stop offset="1" stop-color="#e8c47e" stop-opacity="0"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#3a4656"/><stop offset="1" stop-color="#6b5a40"/></linearGradient>
<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1a1712"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.40"/>
 <stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0.04"/>
 <stop offset="0.38" stop-color="#0a0a0a" stop-opacity="0.72"/>
 <stop offset="0.44" stop-color="#0a0a0a" stop-opacity="1"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.27" r="0.85">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
 <stop offset="1" stop-color="#000" stop-opacity="0.65"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="soft"><feGaussianBlur stdDeviation="1.4"/></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#hall)"/>''')

def persp(x, y, z):
    """projeta ponto (x lateral, y altura, z profundidade 0..1) para a tela."""
    k = 1 - z * 0.72
    return VPX + (x - VPX) * k, VPY + (y - VPY) * k

# --- telhado em shed (dentes de serra) com claraboias ---
for i in range(9):
    z0 = i / 9; z1 = (i + 0.55) / 9
    for side in (-1, 1):
        pass
    # claraboia: faixa horizontal no teto entre paredes
    xl0, y0 = persp(-40, 40, z0); xr0, _ = persp(1120, 40, z0)
    xl1, y1 = persp(-40, 40, z1); xr1, _ = persp(1120, 40, z1)
    s.append(f'<polygon fill="url(#sky)" fill-opacity="{0.55 - i*0.04:.2f}" points="{xl0:.1f},{y0:.1f} {xr0:.1f},{y0:.1f} {xr1:.1f},{y1:.1f} {xl1:.1f},{y1:.1f}"/>')
    # treliça da cobertura
    xl2, y2 = persp(-40, 40, (i + 1) / 9); xr2, _ = persp(1120, 40, (i + 1) / 9)
    s.append(f'<line x1="{xl2:.1f}" y1="{y2:.1f}" x2="{xr2:.1f}" y2="{y2:.1f}" stroke="#2c323a" stroke-width="{4 - i*0.35:.1f}"/>')
    # fachos de luz descendo das claraboias
    fl, fy = persp(300, 40, z0); fr, _ = persp(780, 40, z0)
    gl, gy = persp(230, FLOOR, z0 + 0.06); gr, _ = persp(850, FLOOR, z0 + 0.06)
    if i % 2 == 0:
        s.append(f'<polygon fill="url(#beam)" points="{fl:.1f},{fy:.1f} {fr:.1f},{fy:.1f} {gr:.1f},{gy:.1f} {gl:.1f},{gy:.1f}"/>')

s.append('<rect width="100%" height="100%" fill="url(#glow)"/>')

# --- paredes laterais com pilares ---
for side in (-1, 1):
    xw = -40 if side < 0 else 1120
    pts = [persp(xw, 40, 0), persp(xw, 40, 1), persp(xw, FLOOR, 1), persp(xw, FLOOR, 0)]
    s.append('<polygon fill="#0c0f13" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')
    for i in range(10):
        z = i / 9.5
        xa, ya = persp(xw, 40, z); xb, yb = persp(xw, FLOOR, z)
        wpx = 26 * (1 - z * 0.72)
        s.append(f'<rect x="{xa - wpx/2:.1f}" y="{ya:.1f}" width="{wpx:.1f}" height="{yb-ya:.1f}" fill="#1c2128"/>')
        s.append(f'<line x1="{xa + side*wpx/2:.1f}" y1="{ya:.1f}" x2="{xb + side*wpx/2:.1f}" y2="{yb:.1f}" stroke="#c9a45c" stroke-opacity="0.10"/>')
        # janelas altas acesas entre pilares
        if i < 9:
            z2 = (i + 0.5) / 9.5
            wx, wy = persp(xw, 120, z2); wx2, wy2 = persp(xw, 210, z2)
            ww = 22 * (1 - z2 * 0.72)
            s.append(f'<rect x="{wx - ww/2:.1f}" y="{wy:.1f}" width="{ww:.1f}" height="{wy2-wy:.1f}" fill="#e3b96a" fill-opacity="{random.uniform(0.10,0.22):.2f}"/>')

# parede do fundo com portão iluminado
bx0, by0 = persp(-40, 40, 1); bx1, by1 = persp(1120, FLOOR, 1)
s.append(f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{bx1-bx0:.1f}" height="{by1-by0:.1f}" fill="#141210"/>')
gx0, gy0 = persp(430, 240, 1); gx1, gy1 = persp(650, FLOOR, 1)
s.append(f'<rect x="{gx0:.1f}" y="{gy0:.1f}" width="{gx1-gx0:.1f}" height="{gy1-gy0:.1f}" fill="#e2b86a" fill-opacity="0.55"/>')
s.append(f'<rect x="{gx0-30:.1f}" y="{gy0-30:.1f}" width="{gx1-gx0+60:.1f}" height="{gy1-gy0+40:.1f}" fill="#e2b86a" fill-opacity="0.25" filter="url(#blur6)"/>')

# --- piso em perspectiva com faixas de segurança ---
fp = [persp(-40, FLOOR, 0), persp(1120, FLOOR, 0), persp(1120, FLOOR, 1), persp(-40, FLOOR, 1)]
s.append(f'<polygon fill="url(#floorg)" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in [(-40, FLOOR + 400), (1120, FLOOR + 400), fp[2], fp[3]]) + '"/>')
for xlane in (250, 830):
    a = persp(xlane, FLOOR, 0.0); b = persp(xlane, FLOOR, 1)
    s.append(f'<line x1="{a[0]:.1f}" y1="{FLOOR + 160}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#c9a45c" stroke-opacity="0.22" stroke-width="3" stroke-dasharray="18 14"/>')

# --- ponte rolante (viga amarela-dourada atravessando) ---
for zc, op in ((0.40, 0.9), (0.70, 0.7)):
    xl, yl = persp(-40, 70, zc); xr, yr = persp(1120, 70, zc)
    th = 22 * (1 - zc * 0.72)
    s.append(f'<rect x="{xl:.1f}" y="{yl:.1f}" width="{xr-xl:.1f}" height="{th:.1f}" fill="#8a6f3c" fill-opacity="{op}"/>')
    s.append(f'<line x1="{xl:.1f}" y1="{yl:.1f}" x2="{xr:.1f}" y2="{yl:.1f}" stroke="#e0bd77" stroke-opacity="0.6" stroke-width="1.2"/>')
    # treliça em X
    n = 16
    for k in range(n):
        x0 = xl + (xr - xl) * k / n; x1 = xl + (xr - xl) * (k + 1) / n
        s.append(f'<line x1="{x0:.1f}" y1="{yl:.1f}" x2="{x1:.1f}" y2="{yl+th:.1f}" stroke="#3b2f19" stroke-width="1"/>')
    # carro + gancho com carga
    if zc < 0.5:
        cx = 720; cxp, cyp = persp(cx, 70, zc)
        s.append(f'<rect x="{cxp-26:.1f}" y="{cyp+th-2:.1f}" width="52" height="18" fill="#2a2620"/>')
        s.append(f'<line x1="{cxp:.1f}" y1="{cyp+th+16:.1f}" x2="{cxp:.1f}" y2="{cyp+120:.1f}" stroke="#6c6250" stroke-width="2"/>')
        s.append(f'<path d="M{cxp-8:.1f},{cyp+120:.1f} q8,14 16,0" fill="none" stroke="#8a7b5e" stroke-width="3"/>')
        s.append(f'<rect x="{cxp-44:.1f}" y="{cyp+128:.1f}" width="88" height="54" fill="#1d1f22" stroke="#c9a45c" stroke-opacity="0.35"/>')
        s.append(f'<line x1="{cxp-44:.1f}" y1="{cyp+146:.1f}" x2="{cxp+44:.1f}" y2="{cyp+146:.1f}" stroke="#c9a45c" stroke-opacity="0.18"/>')

# --- esteira central em perspectiva com caixas ---
def conveyor(xc, width):
    a = persp(xc - width/2, FLOOR - 40, 0.05); b = persp(xc + width/2, FLOOR - 40, 0.05)
    c = persp(xc + width/2, FLOOR - 40, 0.95); d = persp(xc - width/2, FLOOR - 40, 0.95)
    s.append(f'<polygon fill="#22252a" points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {d[0]:.1f},{d[1]:.1f}"/>')
    s.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{d[0]:.1f}" y2="{d[1]:.1f}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="1.5"/>')
    s.append(f'<line x1="{b[0]:.1f}" y1="{b[1]:.1f}" x2="{c[0]:.1f}" y2="{c[1]:.1f}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="1.5"/>')
    # lateral (saia) da esteira
    a2 = persp(xc - width/2, FLOOR, 0.05); d2 = persp(xc - width/2, FLOOR, 0.95)
    b2 = persp(xc + width/2, FLOOR, 0.05); c2 = persp(xc + width/2, FLOOR, 0.95)
    s.append(f'<polygon fill="#111316" points="{a[0]:.1f},{a[1]:.1f} {d[0]:.1f},{d[1]:.1f} {d2[0]:.1f},{d2[1]:.1f} {a2[0]:.1f},{a2[1]:.1f}"/>')
    s.append(f'<polygon fill="#111316" points="{b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}"/>')
    # roletes
    for k in range(26):
        z = 0.05 + 0.9 * k / 25
        p, q = persp(xc - width/2, FLOOR - 40, z), persp(xc + width/2, FLOOR - 40, z)
        s.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#3a3f46" stroke-width="{1.4*(1-z*0.6):.2f}"/>')
    # caixas (do fundo para frente)
    for k in range(7, -1, -1):
        z = 0.12 + k * 0.11
        sc = 1 - z * 0.72
        cx, cy = persp(xc, FLOOR - 40, z)
        bw, bh = 120 * sc, 70 * sc
        top = 22 * sc
        s.append(f'<rect x="{cx-bw/2:.1f}" y="{cy-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#3a2f22"/>')
        s.append(f'<polygon fill="#5a4730" points="{cx-bw/2:.1f},{cy-bh:.1f} {cx+bw/2:.1f},{cy-bh:.1f} {cx+bw/2-top*0.6:.1f},{cy-bh-top:.1f} {cx-bw/2+top*0.6:.1f},{cy-bh-top:.1f}"/>')
        s.append(f'<line x1="{cx:.1f}" y1="{cy-bh-top:.1f}" x2="{cx:.1f}" y2="{cy-bh*0.55:.1f}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="{2*sc:.1f}"/>')
        s.append(f'<rect x="{cx-bw/2:.1f}" y="{cy-bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="none" stroke="#c9a45c" stroke-opacity="0.22"/>')

conveyor(540, 200)

# --- braços robóticos dos dois lados da esteira ---
def robot(bx, by, sc, flip, ang):
    f = -1 if flip else 1
    g = [f'<g transform="translate({bx:.1f},{by:.1f}) scale({sc*f:.3f},{sc:.3f})">']
    g.append('<rect x="-38" y="-18" width="76" height="18" fill="#1b1e22"/>')
    g.append('<rect x="-26" y="-46" width="52" height="30" rx="6" fill="#2a2e34"/>')
    g.append('<circle cx="0" cy="-58" r="18" fill="#33383f" stroke="#c9a45c" stroke-opacity="0.5" stroke-width="2"/>')
    g.append(f'<g transform="translate(0,-58) rotate({ang})">')
    g.append('<rect x="-12" y="-150" width="24" height="150" rx="10" fill="#8a6f3c"/>')
    g.append('<rect x="-12" y="-150" width="7" height="150" rx="3" fill="#e0bd77" fill-opacity="0.35"/>')
    g.append('<circle cx="0" cy="-150" r="15" fill="#33383f" stroke="#c9a45c" stroke-opacity="0.5" stroke-width="2"/>')
    g.append('<g transform="translate(0,-150) rotate(118)">')
    g.append('<rect x="-9" y="-120" width="18" height="120" rx="8" fill="#8a6f3c"/>')
    g.append('<rect x="-9" y="-120" width="5" height="120" rx="3" fill="#e0bd77" fill-opacity="0.35"/>')
    g.append('<circle cx="0" cy="-120" r="10" fill="#33383f"/>')
    g.append('<path d="M-10,-128 l-6,-22 M10,-128 l6,-22" stroke="#9aa3ad" stroke-width="5" stroke-linecap="round"/>')
    g.append('</g></g></g>')
    s.append("".join(g))

for z, side, ang in ((0.78, -1, 24), (0.78, 1, 24), (0.48, -1, 30), (0.48, 1, 30), (0.18, -1, 20), (0.18, 1, 20)):
    x = 540 + side * 190
    bx, by = persp(x, FLOOR, z)
    robot(bx, by, (1 - z * 0.72) * 0.95, side > 0, ang)
    # faísca de solda
    if z == 0.48:
        sx, sy = bx - side * 95 * (1 - z * 0.72), by - 150 * (1 - z * 0.72)
        s.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="14" fill="#ffd98a" fill-opacity="0.35" filter="url(#blur6)"/>')
        for _ in range(7):
            dx, dy = random.uniform(-26, 26), random.uniform(-6, 24)
            s.append(f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{sx+dx:.1f}" y2="{sy+dy:.1f}" stroke="#ffe3a6" stroke-opacity="0.7" stroke-width="1.2"/>')

# luminárias pendentes
for z in (0.15, 0.4, 0.65):
    for xx in (280, 800):
        px, py = persp(xx, 40, z); qx, qy = persp(xx, 150, z)
        sc = 1 - z * 0.72
        s.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{qx:.1f}" y2="{qy:.1f}" stroke="#3a3f46" stroke-width="1.2"/>')
        s.append(f'<path d="M{qx-24*sc:.1f},{qy+12*sc:.1f} L{qx-10*sc:.1f},{qy:.1f} L{qx+10*sc:.1f},{qy:.1f} L{qx+24*sc:.1f},{qy+12*sc:.1f} Z" fill="#2a2e34"/>')
        s.append(f'<ellipse cx="{qx:.1f}" cy="{qy+14*sc:.1f}" rx="{30*sc:.1f}" ry="{8*sc:.1f}" fill="#ffd98a" fill-opacity="0.45" filter="url(#soft)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
