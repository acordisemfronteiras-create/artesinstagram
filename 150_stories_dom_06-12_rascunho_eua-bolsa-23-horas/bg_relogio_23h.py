"""Fundo Stories: mostrador de 24 horas com 23 segmentos acesos e 1 apagado (pausa), céu noturno."""
import math, random
random.seed(23)
W, H = 1080, 1920
CX, CY, R1, R2 = 540, 625, 215, 165   # anel do mostrador
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0c111b"/><stop offset="0.25" stop-color="#141b28"/>
 <stop offset="0.43" stop-color="#14120f"/><stop offset="0.55" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="halo" cx="0.5" cy="0.325" r="0.3">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.13"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.48" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.50" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="7"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#halo)"/>''')
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(60, 860)
    if math.hypot(x - CX, y - CY) < R1 + 40: continue
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([1,1,1.5])}" fill="#d8d2c4" opacity="{random.uniform(0.1,0.4):.2f}"/>')
# lua crescente no canto superior direito da área
s.append('<circle cx="890" cy="455" r="38" fill="#e9dcbf" opacity="0.85"/><circle cx="906" cy="444" r="34" fill="#141b28"/>')
def pt(r, ang):
    a = math.radians(ang - 90)
    return CX + r * math.cos(a), CY + r * math.sin(a)
GAP = 1.6
PAUSE = 20   # hora 20-21 (Nova York) apagada
for h in range(24):
    a0, a1 = h * 15 + GAP, (h + 1) * 15 - GAP
    x0, y0 = pt(R1, a0); x1, y1 = pt(R1, a1); x2, y2 = pt(R2, a1); x3, y3 = pt(R2, a0)
    d = f"M{x0:.1f},{y0:.1f} A{R1},{R1} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{R2},{R2} 0 0 0 {x3:.1f},{y3:.1f} Z"
    if h == PAUSE:
        s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2" stroke-dasharray="6 6"/>')
    else:
        night = h >= 21 or h < 4
        op = 0.95 if night else 0.55
        s.append(f'<path d="{d}" fill="#c9a45c" opacity="{op*0.35:.2f}" filter="url(#gl)"/>')
        s.append(f'<path d="{d}" fill="{"#e2c27e" if night else "#c9a45c"}" opacity="{op:.2f}"/>')
# marcas internas
for h in range(24):
    xa, ya = pt(R2 - 18, h * 15); xb, yb = pt(R2 - (34 if h % 6 == 0 else 26), h * 15)
    s.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="#c9a45c" stroke-opacity="{0.7 if h%6==0 else 0.3}" stroke-width="{3 if h%6==0 else 2}"/>')
# ponteiro apontando para 21h (início)
xh, yh = pt(105, 21 * 15)
s.append(f'<line x1="{CX}" y1="{CY}" x2="{xh:.1f}" y2="{yh:.1f}" stroke="#f1e1b8" stroke-width="7" stroke-linecap="round"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="14" fill="#f1e1b8"/><circle cx="{CX}" cy="{CY}" r="5" fill="#0a0a0a"/>')
# anel externo fino
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R1+22}" fill="none" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="1.5"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
