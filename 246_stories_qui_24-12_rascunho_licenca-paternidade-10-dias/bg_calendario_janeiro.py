"""Fundo Stories: folha de calendário de janeiro de 2027 com os dias 1 a 10 acesos em dourado
(nova licença-paternidade) e os dias 11 a 20 contornados em tracejado (15 dias em 2028, 20 em 2029).
Sem marcas, sem pessoas."""
import random
random.seed(1224)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#101318"/><stop offset="0.22" stop-color="#17161a"/>
 <stop offset="0.40" stop-color="#1d1912"/><stop offset="0.47" stop-color="#110f0b"/><stop offset="0.52" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.33" r="0.40">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.17"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="paper" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1c1b1d"/><stop offset="1" stop-color="#131214"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.44" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.465" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.48" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="sh"><feGaussianBlur stdDeviation="14"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(40, 360)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.10,0.35):.2f}"/>')

# folha do calendário
X0, Y0, CW, CH = 210, 384, 660, 420
s.append(f'<rect x="{X0+10}" y="{Y0+22}" width="{CW}" height="{CH}" rx="18" fill="#000" opacity="0.55" filter="url(#sh)"/>')
s.append(f'<rect x="{X0}" y="{Y0}" width="{CW}" height="{CH}" rx="18" fill="url(#paper)" stroke="#2e2b27" stroke-width="2"/>')
# barra superior e argolas
s.append(f'<rect x="{X0}" y="{Y0}" width="{CW}" height="70" rx="18" fill="#201d18"/>')
s.append(f'<rect x="{X0}" y="{Y0+52}" width="{CW}" height="18" fill="#201d18"/>')
s.append(f'<line x1="{X0}" y1="{Y0+70}" x2="{X0+CW}" y2="{Y0+70}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
for rx in (X0+150, X0+CW-150):
    s.append(f'<rect x="{rx-9}" y="{Y0-26}" width="18" height="48" rx="9" fill="#0a0a0a" stroke="#8f7a4e" stroke-width="3"/>')
s.append(f'<text x="{X0+CW/2}" y="{Y0+47}" text-anchor="middle" font-family="Georgia, serif" font-size="30" letter-spacing="10" fill="#c9a45c">JANEIRO · 2027</text>')
# cabeçalho dos dias (D S T Q Q S S)
cols, gx0, gy0 = 7, X0+34, Y0+98
cw = (CW-68)/cols
for i, d in enumerate("DSTQQSS"):
    s.append(f'<text x="{gx0+cw*i+cw/2:.1f}" y="{gy0+8}" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="18" letter-spacing="2" fill="#6f6a62">{d}</text>')
# 1/1/2027 = sexta (coluna 5)
rh = 50
start = 5
for day in range(1, 32):
    idx = start + day - 1
    r, c = divmod(idx, 7)
    cx = gx0 + cw*c + cw/2
    cy = gy0 + 38 + r*rh
    bx, by, bw, bh = cx - cw/2 + 6, cy - 20, cw - 12, 40
    if day <= 10:
        s.append(f'<rect x="{bx-4:.1f}" y="{by-4:.1f}" width="{bw+8:.1f}" height="{bh+8:.1f}" rx="10" fill="#c9a45c" opacity="0.30" filter="url(#gl)"/>')
        s.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="8" fill="#d4b06a"/>')
        col = "#141210"
    elif day <= 20:
        op = 0.75 if day <= 15 else 0.45
        s.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="8" fill="none" stroke="#c9a45c" stroke-opacity="{op}" stroke-width="2" stroke-dasharray="7 6"/>')
        col = "#b9a37a"
    else:
        col = "#4a4741"
    s.append(f'<text x="{cx:.1f}" y="{cy+8:.1f}" text-anchor="middle" font-family="Georgia, serif" font-size="22" fill="{col}">{day}</text>')
# esmaecer para a área de texto
s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('</svg>')
open(__file__.rsplit('/',1)[0] + '/bg.svg', 'w').write("\n".join(s))
