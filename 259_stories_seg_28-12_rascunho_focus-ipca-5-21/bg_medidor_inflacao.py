"""Fundo Stories notícia: medidor semicircular (mostrador de inflação) com a banda da meta
(1,5% a 4,5%) em tom apagado, o trecho acima do teto em dourado e o ponteiro na projeção
do Focus para o IPCA de 2026 (5,21%). Sem logos, marcas ou pessoas."""
import math, random
random.seed(2812)
W, H = 1080, 1920
CX, CY, R = 540, 700, 290
VMAX = 7.0
def ang(v):  # 0% à esquerda (180°), 7% à direita (0°)
    return math.radians(180 - v / VMAX * 180)
def pt(v, r):
    a = ang(v); return CX + r * math.cos(a), CY - r * math.sin(a)
def arc(v1, v2, r):
    x1, y1 = pt(v1, r); x2, y2 = pt(v2, r)
    large = 1 if (v2 - v1) / VMAX * 180 > 180 else 0
    return f"M{x1:.1f},{y1:.1f} A{r},{r} 0 {large} 1 {x2:.1f},{y2:.1f}"
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#100e0b"/><stop offset="0.25" stop-color="#16130e"/>
 <stop offset="0.42" stop-color="#0f0e0c"/><stop offset="0.46" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="halo" cx="0.62" cy="0.33" r="0.25">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.12"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#halo)"/>''')
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.06,0.25):.2f}"/>')
# moldura
s.append(f'<path d="{arc(0, VMAX, R+34)}" fill="none" stroke="#2a2824" stroke-width="2"/>')
# trilho base
s.append(f'<path d="{arc(0, VMAX, R)}" fill="none" stroke="#1e1c19" stroke-width="44"/>')
# banda da meta 1,5–4,5 (apagada)
s.append(f'<path d="{arc(1.5, 4.5, R)}" fill="none" stroke="#5a5040" stroke-opacity="0.55" stroke-width="44"/>')
# acima do teto até 7 (dourado em degradê por fatias)
n = 30
for i in range(n):
    v1 = 4.5 + (VMAX - 4.5) * i / n; v2 = 4.5 + (VMAX - 4.5) * (i + 1) / n + 0.01
    op = 0.25 + 0.6 * (i / n)
    s.append(f'<path d="{arc(v1, v2, R)}" fill="none" stroke="#c9a45c" stroke-opacity="{op:.2f}" stroke-width="44"/>')
# marcas
for k in range(0, 71):
    v = k / 10
    major = k % 10 == 0; half = k % 5 == 0
    r1 = R + 26; r2 = R + (46 if major else 38 if half else 32)
    x1, y1 = pt(v, r1); x2, y2 = pt(v, r2)
    s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#c9a45c" stroke-opacity="{0.6 if major else 0.32 if half else 0.16}" stroke-width="{2 if major else 1.4}"/>')
for v in range(0, 8):
    x, y = pt(v, R + 76)
    s.append(f'<text x="{x:.1f}" y="{y+9:.1f}" text-anchor="middle" font-family="DejaVu Serif, Georgia, serif" font-size="26" fill="#8f8a82">{v}%</text>')
# teto 4,5 tracejado
x1, y1 = pt(4.5, R - 60); x2, y2 = pt(4.5, R + 30)
s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#efe6d6" stroke-opacity="0.75" stroke-width="2.5" stroke-dasharray="8 7"/>')
lx, ly = pt(4.5, R - 92)
s.append(f'<text x="{lx:.1f}" y="{ly+8:.1f}" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="21" letter-spacing="4" fill="#d4cdc2" opacity="0.85">TETO</text>')
# ponteiro em 5,21
tx, ty = pt(5.21, R - 10)
a = ang(5.21); px, py = -math.sin(a), -math.cos(a)  # perpendicular
bx1, by1 = CX + 14 * px, CY + 14 * py; bx2, by2 = CX - 14 * px, CY - 14 * py
s.append(f'<line x1="{CX}" y1="{CY}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#c9a45c" stroke-width="12" opacity="0.35" filter="url(#gl)"/>')
s.append(f'<path d="M{bx1:.1f},{by1:.1f} L{tx:.1f},{ty:.1f} L{bx2:.1f},{by2:.1f} Z" fill="#e2c27e"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="30" fill="#141210" stroke="#c9a45c" stroke-width="3"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="9" fill="#e2c27e"/>')
gx, gy = pt(5.21, R)
s.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="30" fill="#e2c27e" opacity="0.35" filter="url(#gl)"/>')
# linha de base
s.append(f'<line x1="{CX-R-60}" y1="{CY+44}" x2="{CX+R+60}" y2="{CY+44}" stroke="#2a2824" stroke-width="1.5"/>')
# esmaecer abaixo
s.append('''<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>''')
s.append(f'<rect x="0" y="800" width="{W}" height="80" fill="url(#fd)"/><rect x="0" y="880" width="{W}" height="{H-880}" fill="#0a0a0a"/>')
s.append('</svg>')
open(__file__.replace("bg_medidor_inflacao.py", "bg.svg"), "w").write("\n".join(s))
