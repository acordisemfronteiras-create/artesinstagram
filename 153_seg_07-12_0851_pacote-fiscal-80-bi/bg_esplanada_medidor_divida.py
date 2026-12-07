"""Fundo: Esplanada dos Ministérios ao amanhecer com um medidor (manômetro) da dívida no céu.
Tema: 2ª etapa do ajuste fiscal, gasto atrelado à trajetória da dívida."""
import math, random, sys
from pathlib import Path

random.seed(1207)
W, H = 1080, 1350
HZ = 432  # horizonte

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1621"/><stop offset="0.20" stop-color="#162030"/>
 <stop offset="0.30" stop-color="#26262a"/><stop offset="0.335" stop-color="#3b2e20"/>
 <stop offset="0.36" stop-color="#121110"/><stop offset="0.5" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="dawn" cx="0.5" cy="0.32" r="0.5">
 <stop offset="0" stop-color="#d9ad62" stop-opacity="0.30"/><stop offset="0.5" stop-color="#d9ad62" stop-opacity="0.06"/>
 <stop offset="1" stop-color="#d9ad62" stop-opacity="0"/></radialGradient>
<linearGradient id="blk" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#0c0f14"/><stop offset="0.5" stop-color="#151b24"/><stop offset="1" stop-color="#0b0d11"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="0.85"/><stop offset="0.5" stop-color="#0a0a0a" stop-opacity="1"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/>
 <feColorMatrix values="0 0 0 0 0.5 0 0 0 0 0.5 0 0 0 0 0.5 0 0 0 0.05 0"/></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#dawn)"/>')

# estrelas discretas
for _ in range(60):
    x, y = random.uniform(0, W), random.uniform(0, 250)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.4):.1f}" fill="#efe6d6" fill-opacity="{random.uniform(.08,.35):.2f}"/>')

# ---------- Medidor da dívida (arco no céu) ----------
cx, cy, R = 540, 400, 255
def pt(r, ang):
    a = math.radians(ang)
    return cx + r * math.cos(a), cy - r * math.sin(a)
# arco base
x0, y0 = pt(R, 180); x1, y1 = pt(R, 0)
s.append(f'<path d="M{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="#2c3440" stroke-width="16" stroke-opacity="0.75"/>')
# faixa de alerta dourada (trecho final do arco)
a0, a1 = 52, 8
xa, ya = pt(R, a0); xb, yb = pt(R, a1)
s.append(f'<path d="M{xa:.1f},{ya:.1f} A{R},{R} 0 0 1 {xb:.1f},{yb:.1f}" fill="none" stroke="#c9a45c" stroke-width="16" stroke-opacity="0.55"/>')
# graduações
for i in range(0, 41):
    ang = 180 - i * 4.5
    big = i % 5 == 0
    r0 = R - (34 if big else 22)
    xa, ya = pt(R - 12, ang); xb, yb = pt(r0, ang)
    s.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="#c9a45c" stroke-opacity="{0.55 if big else 0.25}" stroke-width="{2.2 if big else 1.2}"/>')
# arco interno fino
ri = R - 52
x0, y0 = pt(ri, 180); x1, y1 = pt(ri, 0)
s.append(f'<path d="M{x0:.1f},{y0:.1f} A{ri},{ri} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="1.2" stroke-dasharray="3 7"/>')
# ponteiro (perto da zona dourada)
ang = 40
xn, yn = pt(R - 40, ang)
s.append(f'<line x1="{cx}" y1="{cy}" x2="{xn:.1f}" y2="{yn:.1f}" stroke="#e3c27a" stroke-width="9" stroke-opacity="0.35" filter="url(#glow)"/>')
s.append(f'<line x1="{cx}" y1="{cy}" x2="{xn:.1f}" y2="{yn:.1f}" stroke="#e3c27a" stroke-width="3.5" stroke-linecap="round"/>')
s.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="#11151b" stroke="#c9a45c" stroke-width="2.5"/>')

# linha de tendência subindo, por trás, tênue
pts = []
for i in range(23):
    x = 70 + i * 43
    y = 330 - i * 6.2 + random.uniform(-10, 10)
    pts.append(f'{x:.0f},{y:.0f}')
s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#c9a45c" stroke-opacity="0.16" stroke-width="2"/>')

# ---------- Esplanada: blocos de ministérios em perspectiva ----------
vx = 540  # ponto de fuga
def bloco(xc, w, h, depth_alpha):
    x = xc - w / 2
    y = HZ - h
    s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="url(#blk)" opacity="{depth_alpha:.2f}"/>')
    s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+w:.1f}" y2="{y:.1f}" stroke="#c9a45c" stroke-opacity="{0.35*depth_alpha:.2f}"/>')
    # janelas em faixas horizontais
    rows = max(3, int(h / 11))
    for r in range(rows):
        yy = y + 6 + r * (h - 10) / rows
        s.append(f'<line x1="{x+3:.1f}" y1="{yy:.1f}" x2="{x+w-3:.1f}" y2="{yy:.1f}" stroke="#3a4350" stroke-opacity="{0.6*depth_alpha:.2f}" stroke-width="1"/>')
        for _ in range(int(w / 26)):
            if random.random() < 0.18:
                wx = random.uniform(x + 4, x + w - 12)
                s.append(f'<rect x="{wx:.1f}" y="{yy-5:.1f}" width="8" height="4" fill="#e3b96a" fill-opacity="{random.uniform(.25,.6)*depth_alpha:.2f}"/>')

# dois corredores de blocos convergindo ao centro
for side in (-1, 1):
    for k in range(9):
        t = k / 8
        xc = vx + side * (470 - 330 * t ** 0.85)
        w = 74 - 46 * t
        h = 120 - 74 * t
        bloco(xc, w, h, 1 - 0.45 * t)

# Congresso estilizado ao fundo (duas torres + cúpulas), pequeno, sem detalhes de marca
tx = vx
s.append(f'<rect x="{tx-12}" y="{HZ-118}" width="10" height="92" fill="#1a212b"/>')
s.append(f'<rect x="{tx+2}" y="{HZ-118}" width="10" height="92" fill="#1a212b"/>')
s.append(f'<rect x="{tx-46}" y="{HZ-30}" width="92" height="8" fill="#1a212b"/>')
s.append(f'<path d="M{tx-44},{HZ-30} A20,9 0 0 1 {tx-14},{HZ-30} Z" fill="#1a212b"/>')
s.append(f'<path d="M{tx+14},{HZ-30} A16,11 0 0 0 {tx+44},{HZ-30} Z" fill="#1a212b"/>')
s.append(f'<rect x="{tx-30}" y="{HZ-26}" width="60" height="26" fill="url(#blk)"/>')

# gramado central / eixo monumental
s.append(f'<polygon points="0,{H} {W},{H} {vx+60},{HZ} {vx-60},{HZ}" fill="#0b0d0c"/>')
s.append(f'<polygon points="{vx-260},{H} {vx+260},{H} {vx+18},{HZ} {vx-18},{HZ}" fill="#0e110f" opacity="0.9"/>')
s.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.22"/>')
# brilho do amanhecer no horizonte
s.append(f'<ellipse cx="{vx}" cy="{HZ}" rx="380" ry="22" fill="#d9ad62" fill-opacity="0.10" filter="url(#soft)"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect width="{W}" height="{H}" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
