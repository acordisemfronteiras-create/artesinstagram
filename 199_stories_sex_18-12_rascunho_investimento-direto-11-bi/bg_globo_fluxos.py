"""Fundo Stories: globo em linhas (sem mapa real) com fluxos dourados de capital entrando, e duas colunas: entrada (alta, dourada) maior que a saída (baixa, cinza)."""
import math, random
random.seed(199)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1219"/><stop offset="0.26" stop-color="#151b24"/><stop offset="0.42" stop-color="#13110e"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="760" cy="620" r="480"><stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="globe" gradientUnits="userSpaceOnUse" cx="250" cy="560" r="230"><stop offset="0" stop-color="#1f2733"/><stop offset="1" stop-color="#0d1117"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d6c31"/><stop offset="0.45" stop-color="#e6c784"/><stop offset="1" stop-color="#9b7a3a"/></linearGradient>
<linearGradient id="grey" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3833"/><stop offset="0.45" stop-color="#6d6961"/><stop offset="1" stop-color="#3a3833"/></linearGradient>
<linearGradient id="flow" gradientUnits="userSpaceOnUse" x1="300" y1="0" x2="760" y2="0"><stop offset="0" stop-color="#c9a45c" stop-opacity="0.1"/><stop offset="1" stop-color="#e2c27e" stop-opacity="0.95"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="800" x2="0" y2="880"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<clipPath id="gc"><circle cx="250" cy="600" r="200"/></clipPath>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter>
<marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#e2c27e"/></marker></defs>
<rect width="1080" height="1920" fill="url(#sky)"/><rect width="1080" height="1920" fill="url(#glow)"/>''')
for _ in range(55):
    s.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(50,380):.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(.12,.4):.2f}"/>')
# globo wireframe
cx, cy, r = 250, 600, 200
s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#globe)" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="2"/>')
s.append('<g clip-path="url(#gc)" fill="none" stroke="#c9a45c" stroke-opacity="0.28" stroke-width="1.6">')
for lat in (-60, -30, 0, 30, 60):
    y = cy + r * math.sin(math.radians(lat))
    rx = r * math.cos(math.radians(lat))
    s.append(f'<ellipse cx="{cx}" cy="{y:.1f}" rx="{rx:.1f}" ry="{rx*0.12:.1f}"/>')
for lon in (-70, -40, -12, 18, 48, 76):
    rx = abs(r * math.sin(math.radians(lon)))
    s.append(f'<ellipse cx="{cx + r*0 :.1f}" cy="{cy}" rx="{rx:.1f}" ry="{r}" transform="rotate(0)"/>')
s.append('</g>')
# pontos de luz no globo
for _ in range(14):
    a = random.uniform(0, 2*math.pi); d = random.uniform(30, 175)
    s.append(f'<circle cx="{cx+d*math.cos(a):.0f}" cy="{cy+d*math.sin(a):.0f}" r="{random.uniform(2.5,4.5):.1f}" fill="#e2c27e" opacity="{random.uniform(.4,.85):.2f}"/>')
# fluxos de entrada (curvas douradas para a coluna alta)
for i, (y0, bend, w) in enumerate([(470, -120, 5), (540, -60, 4), (610, -10, 6), (680, 40, 4), (740, 90, 3)]):
    x0 = cx + math.sqrt(max(r*r - (y0-cy)**2, 0)) - 6
    s.append(f'<path d="M{x0:.0f} {y0} C {x0+170:.0f} {y0+bend}, 600 {470+i*30}, 700 {470+i*30}" fill="none" stroke="url(#flow)" stroke-width="{w}" stroke-linecap="round" marker-end="url(#ah)"/>')
# chão
s.append('<ellipse cx="800" cy="820" rx="240" ry="18" fill="#000" opacity="0.55" filter="url(#sh)"/>')
s.append('<line x1="60" y1="822" x2="1020" y2="822" stroke="#c9a45c" stroke-opacity="0.28" stroke-width="2"/>')
# coluna alta (entrada) e baixa (saída)
s.append('<rect x="718" y="430" width="120" height="392" rx="6" fill="url(#gold)"/><rect x="718" y="430" width="120" height="10" rx="4" fill="#f3dfa9" opacity="0.8"/>')
s.append('<rect x="872" y="672" width="90" height="150" rx="6" fill="url(#grey)"/><rect x="872" y="672" width="90" height="8" rx="4" fill="#8f8a82" opacity="0.8"/>')
s.append('<text x="778" y="410" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" letter-spacing="5" fill="#c9a45c">ENTRADA</text>')
s.append('<text x="917" y="650" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" letter-spacing="5" fill="#8f8a82">DÉFICIT</text>')
s.append('<rect y="800" width="1080" height="80" fill="url(#fade)"/><rect y="879" width="1080" height="1041" fill="#0a0a0a"/></svg>')
open("bg.svg", "w").write("\n".join(s))
