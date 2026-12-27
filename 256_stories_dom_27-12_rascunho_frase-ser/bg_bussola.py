"""Fundo Stories de domingo 27/12/2026: bússola sobre um mapa antigo, agulha apontando para a estrela-guia
(frase de Epicteto: decidir quem se quer ser e depois agir de acordo)."""
import random, math
random.seed(27)
W, H = 1080, 1920
CX, CY, R = 540, 655, 165
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1015"/><stop offset="0.22" stop-color="#17171b"/>
 <stop offset="0.40" stop-color="#1c1813"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.33" r="0.32">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="0.6" stop-color="#c9a45c" stop-opacity="0.05"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="star" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#f1e8d8" stop-opacity="0.9"/><stop offset="0.25" stop-color="#e2c27e" stop-opacity="0.35"/><stop offset="1" stop-color="#e2c27e" stop-opacity="0"/></radialGradient>
<radialGradient id="face" cx="0.45" cy="0.4" r="0.7">
 <stop offset="0" stop-color="#1e1a13"/><stop offset="1" stop-color="#100e0a"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e2c27e"/><stop offset="1" stop-color="#a8853f"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.44" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.465" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.475" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(60):
    x, y = random.uniform(0, W), random.uniform(60, 360)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.28):.2f}"/>')
# mapa antigo: grade de meridianos/paralelos e linhas de rumo
for i in range(-6, 7):
    x = CX + i * 95
    s.append(f'<line x1="{x}" y1="360" x2="{x}" y2="880" stroke="#c9a45c" stroke-width="0.7" opacity="0.08"/>')
for y in range(380, 880, 80):
    s.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#c9a45c" stroke-width="0.7" opacity="0.08"/>')
for k in range(16):
    a = k * math.pi / 8
    x2, y2 = CX + math.cos(a) * 700, CY + math.sin(a) * 700
    s.append(f'<line x1="{CX}" y1="{CY}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#c9a45c" stroke-width="0.8" opacity="{0.12 if k%2==0 else 0.06}"/>')
# costa sugerida no mapa (contorno suave à esquerda e à direita)
s.append('<path d="M0,520 C60,500 110,560 150,600 C190,640 170,700 220,740 C260,770 240,830 300,880" fill="none" stroke="#c9a45c" stroke-width="1.2" opacity="0.18" stroke-dasharray="4 6"/>')
s.append('<path d="M1080,450 C1010,480 990,540 940,560 C890,580 910,650 860,700 C820,740 850,810 800,880" fill="none" stroke="#c9a45c" stroke-width="1.2" opacity="0.18" stroke-dasharray="4 6"/>')
# estrela-guia acima da bússola
SX, SY = CX, 372
s.append(f'<circle cx="{SX}" cy="{SY}" r="46" fill="url(#star)"/>')
def starpath(cx, cy, r1, r2, n=4):
    pts = []
    for i in range(n * 2):
        a = -math.pi / 2 + i * math.pi / n
        r = r1 if i % 2 == 0 else r2
        pts.append(f'{cx+math.cos(a)*r:.1f},{cy+math.sin(a)*r:.1f}')
    return 'M' + ' L'.join(pts) + ' Z'
s.append(f'<path d="{starpath(SX, SY, 30, 5)}" fill="#f1e8d8" opacity="0.95"/>')
s.append(f'<line x1="{CX}" y1="{SY+38}" x2="{CX}" y2="{CY-R-24}" stroke="#e2c27e" stroke-width="1" opacity="0.35" stroke-dasharray="2 6"/>')
# sombra da bússola
s.append(f'<ellipse cx="{CX+10}" cy="{CY+R+28}" rx="{R+10}" ry="18" fill="#000" opacity="0.45"/>')
# caixa da bússola
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R+22}" fill="#16130e" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.8"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R+10}" fill="none" stroke="#c9a45c" stroke-width="1" stroke-opacity="0.4"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#face)" stroke="#c9a45c" stroke-width="1.2" stroke-opacity="0.55"/>')
# argola no topo
s.append(f'<rect x="{CX-16}" y="{CY-R-40}" width="32" height="20" rx="6" fill="#16130e" stroke="#c9a45c" stroke-width="1.5" stroke-opacity="0.8"/>')
s.append(f'<circle cx="{CX}" cy="{CY-R-50}" r="14" fill="none" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.75"/>')
# marcas de graus
for i in range(72):
    a = i * math.pi / 36
    big = i % 9 == 0
    r1 = R - (20 if big else 9)
    s.append(f'<line x1="{CX+math.cos(a)*r1:.1f}" y1="{CY+math.sin(a)*r1:.1f}" x2="{CX+math.cos(a)*(R-2):.1f}" y2="{CY+math.sin(a)*(R-2):.1f}" stroke="#c9a45c" stroke-width="{2.4 if big else 1}" opacity="{0.6 if big else 0.3}"/>')
# rosa dos ventos
def ray(a, L, w, fill, op):
    tip = (CX + math.cos(a) * L, CY + math.sin(a) * L)
    l = (CX + math.cos(a - math.pi/2) * w, CY + math.sin(a - math.pi/2) * w)
    r = (CX + math.cos(a + math.pi/2) * w, CY + math.sin(a + math.pi/2) * w)
    return f'<path d="M{l[0]:.1f},{l[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} L{r[0]:.1f},{r[1]:.1f} Z" fill="{fill}" opacity="{op}" stroke="#c9a45c" stroke-width="0.8" stroke-opacity="0.5"/>'
for k in range(4):
    s.append(ray(math.pi/4 + k*math.pi/2, R*0.52, 14, "#1d1912", 1))
for k in range(4):
    s.append(ray(k*math.pi/2, R*0.74, 20, "#221d14", 1))
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R*0.36:.0f}" fill="none" stroke="#c9a45c" stroke-width="0.8" opacity="0.3"/>')
# letras N L S O
for txt, dx, dy in (("N", 0, -R+30), ("L", R-40, 0), ("S", 0, R-26), ("O", -R+40, 0)):
    s.append(f'<text x="{CX+dx}" y="{CY+dy+9}" text-anchor="middle" font-family="Georgia,serif" font-size="26" fill="#c9a45c" opacity="{0.95 if txt=="N" else 0.55}">{txt}</text>')
# agulha: norte dourado apontando para a estrela
s.append(f'<path d="M{CX},{CY-R*0.68:.0f} L{CX+13},{CY} L{CX-13},{CY} Z" fill="url(#gold)"/>')
s.append(f'<path d="M{CX},{CY+R*0.56:.0f} L{CX+13},{CY} L{CX-13},{CY} Z" fill="#3a3329" stroke="#c9a45c" stroke-width="0.8" stroke-opacity="0.5"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="9" fill="#16130e" stroke="#e2c27e" stroke-width="2"/>')
# reflexo no vidro
s.append(f'<path d="M{CX-R*0.7:.0f},{CY-R*0.45:.0f} A{R*0.85:.0f},{R*0.85:.0f} 0 0 1 {CX-R*0.1:.0f},{CY-R*0.86:.0f}" fill="none" stroke="#f1e8d8" stroke-width="4" opacity="0.14" stroke-linecap="round"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
