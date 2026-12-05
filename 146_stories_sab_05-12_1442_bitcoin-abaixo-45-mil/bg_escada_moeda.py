"""Fundo Stories notícia: moeda caindo por uma escada de degraus descendentes, atravessando a linha
tracejada de US$ 45 mil. Bitcoin cai abaixo de US$ 45 mil no sábado (05/12/2026)."""
import math, random
random.seed(512)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1219"/><stop offset="0.28" stop-color="#171b24"/>
 <stop offset="0.43" stop-color="#14120e"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.70" cy="0.36" r="0.28">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.15"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="step" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a261f"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="coin" cx="0.38" cy="0.32" r="0.75">
 <stop offset="0" stop-color="#f3dfa8"/><stop offset="0.55" stop-color="#c9a45c"/><stop offset="1" stop-color="#7d6234"/></radialGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.43" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.455" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 370)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.32):.2f}"/>')
# escada: degraus descendo da esquerda para a direita
n = 8; x0, sw = 70, 118; y0, sh = 440, 52
for i in range(n):
    x = x0 + i * sw; y = y0 + i * sh
    s.append(f'<rect x="{x}" y="{y}" width="{sw}" height="{880-y}" fill="url(#step)"/>')
    s.append(f'<line x1="{x}" y1="{y}" x2="{x+sw}" y2="{y}" stroke="#c9a45c" stroke-width="2.5" stroke-opacity="{0.35+0.06*i:.2f}"/>')
    s.append(f'<line x1="{x}" y1="{y-sh if i else y}" x2="{x}" y2="{y}" stroke="#c9a45c" stroke-width="1.5" stroke-opacity="0.25"/>')
# linha tracejada de US$ 45 mil
L = 640
s.append(f'<line x1="60" y1="{L}" x2="1020" y2="{L}" stroke="#c9a45c" stroke-width="2.5" stroke-dasharray="14 10" opacity="0.85"/>')
s.append(f'<text x="80" y="{L-18}" font-family="Inter, sans-serif" font-size="26" letter-spacing="5" fill="#c9a45c">US$ 45 MIL</text>')
# trajetória da moeda: quica pelos degraus (pontilhada)
path = []
for i in range(1, 7):
    xa = x0 + i * sw + sw * 0.5; ya = y0 + i * sh
    path.append((xa, ya - 6))
d = f"M{x0+sw*0.5:.0f},{y0-35:.0f}"
px, py = x0 + sw * 0.5, y0 - 35
for xa, ya in path:
    cx, cy = (px + xa) / 2, min(py, ya) - 70
    d += f" Q{cx:.0f},{cy:.0f} {xa:.0f},{ya:.0f}"
    px, py = xa, ya
s.append(f'<path d="{d}" fill="none" stroke="#d9b770" stroke-width="2.5" stroke-dasharray="2 9" stroke-linecap="round" opacity="0.8"/>')
# moeda (abaixo da linha, em queda), levemente inclinada
mx, my, r = 900, 720, 62
s.append(f'<circle cx="{mx}" cy="{my}" r="{r+30}" fill="#c9a45c" opacity="0.22" filter="url(#gl)"/>')
s.append(f'<g transform="rotate(-18 {mx} {my})">')
s.append(f'<ellipse cx="{mx+7}" cy="{my}" rx="{r*0.82}" ry="{r}" fill="#6e5530"/>')
s.append(f'<ellipse cx="{mx}" cy="{my}" rx="{r*0.82}" ry="{r}" fill="url(#coin)" stroke="#f1e1b8" stroke-width="2"/>')
s.append(f'<ellipse cx="{mx}" cy="{my}" rx="{r*0.62}" ry="{r*0.78}" fill="none" stroke="#7d6234" stroke-width="2.5"/>')
s.append(f'<text x="{mx}" y="{my+24}" text-anchor="middle" font-family="Inter, sans-serif" font-weight="700" font-size="70" fill="#5c4524">₿</text>')
s.append('</g>')
# riscos de movimento acima da moeda
for k, (dx, ln) in enumerate([(-34, 60), (0, 85), (34, 55)]):
    s.append(f'<line x1="{mx+dx-10}" y1="{my-r-24-ln}" x2="{mx+dx}" y2="{my-r-20}" stroke="#c9a45c" stroke-width="2.5" stroke-linecap="round" opacity="{0.25+0.1*k:.2f}"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
