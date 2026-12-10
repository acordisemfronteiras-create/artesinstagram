"""Fundo Stories notícia: hemiciclo genérico de plenário com 81 cadeiras (Senado),
placar do 2º turno da PEC do ajuste fiscal: 66 sim (dourado), 8 não (cinza-avermelhado),
7 sem voto (contorno). Sem prédio real, sem símbolo de aprovação definitiva."""
import math, random
random.seed(1012)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#11131a"/><stop offset="0.28" stop-color="#181b22"/>
 <stop offset="0.43" stop-color="#14120e"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.43" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="seat" cx="0.4" cy="0.35" r="0.7">
 <stop offset="0" stop-color="#f3dda0"/><stop offset="1" stop-color="#9c7c3e"/></radialGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(40):
    x, y = random.uniform(0, W), random.uniform(60, 360)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.3):.2f}"/>')

# hemiciclo: 81 cadeiras em fileiras concêntricas
CX, CY = 540, 850
rows = [(250, 10), (305, 14), (360, 17), (415, 19), (468, 21)]  # soma 81
assert sum(n for _, n in rows) == 81
seats = []
for r, n in rows:
    for i in range(n):
        a = math.pi - (i + 0.5) * math.pi / n  # da esquerda (pi) para a direita (0)
        seats.append((a, r))
seats.sort(key=lambda t: (-t[0], t[1]))  # varre da esquerda para a direita
# arcos-guia das bancadas
for r, _ in rows:
    s.append(f'<path d="M {CX-r} {CY} A {r} {r} 0 0 1 {CX+r} {CY}" fill="none" stroke="#2a2824" stroke-width="22" opacity="0.55" stroke-linecap="round"/>')
for k, (a, r) in enumerate(seats):
    x, y = CX + r * math.cos(a), CY - r * math.sin(a)
    if k < 66:
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#c9a45c" opacity="0.35" filter="url(#gl)"/>')
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="url(#seat)"/>')
    elif k < 74:
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="#6e4a44"/>')
    else:
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="none" stroke="#5a554c" stroke-width="2"/>')
# mesa diretora genérica no centro
s.append(f'<rect x="{CX-120}" y="{CY-62}" width="240" height="44" rx="6" fill="#1d1b18" stroke="#4a4234" stroke-width="1.5"/>')
s.append(f'<rect x="{CX-150}" y="{CY-18}" width="300" height="18" fill="#26231e" stroke="#3a362e" stroke-width="1"/>')
# placar
s.append(f'<text x="{CX}" y="{CY-95}" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="80" fill="#e2c47f">66 × 8</text>')
s.append(f'<text x="{CX}" y="{CY-175}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="600" letter-spacing="6" fill="#a9a39a">2º TURNO</text>')
s.append(f'<line x1="70" y1="{CY+20}" x2="1010" y2="{CY+20}" stroke="#3a362e" stroke-width="1.5"/>')
s.append(f'<rect y="{CY+20}" width="1080" height="{H-CY-30}" fill="#0a0a0a"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("bg.svg ok")
