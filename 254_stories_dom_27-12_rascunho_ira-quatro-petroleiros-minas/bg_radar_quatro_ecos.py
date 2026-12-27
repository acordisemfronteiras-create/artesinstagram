"""Fundo Stories notícia: tela de radar marítimo vista de cima, com a varredura dourada,
grade de anéis e quatro ecos em forma de casco de petroleiro (vista superior), além de
minas navais estilizadas em contorno. Sem fogo nem explosão (o incidente é uma afirmação
do Irã, sem confirmação independente). Sem mapa real, marcas ou bandeiras."""
import math, random
random.seed(2712)
W, H = 1080, 1920
CX, CY, R = 540, 600, 220
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append(f'''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0c1016"/><stop offset="0.25" stop-color="#121820"/>
 <stop offset="0.42" stop-color="#0f1012"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="scope" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#1a1d1c"/><stop offset="0.85" stop-color="#111312"/><stop offset="1" stop-color="#0c0d0d"/></radialGradient>
<radialGradient id="halo" cx="{CX/W}" cy="{CY/H}" r="0.22">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.10"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.48" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="4"/></filter>
<clipPath id="cl"><circle cx="{CX}" cy="{CY}" r="{R}"/></clipPath>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#halo)"/>''')
for _ in range(40):
    x, y = random.uniform(0, W), random.uniform(60, 360)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.08,0.3):.2f}"/>')
# moldura do radar
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R+18}" fill="none" stroke="#2a2824" stroke-width="2"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#scope)" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
for k in range(72):
    a = math.radians(k * 5); r1 = R + 6; r2 = R + (16 if k % 6 == 0 else 11)
    s.append(f'<line x1="{CX+r1*math.cos(a):.1f}" y1="{CY+r1*math.sin(a):.1f}" x2="{CX+r2*math.cos(a):.1f}" y2="{CY+r2*math.sin(a):.1f}" stroke="#c9a45c" stroke-opacity="{0.5 if k%6==0 else 0.22}" stroke-width="1.5"/>')
g = [f'<g clip-path="url(#cl)">']
for rr in (60, 120, 180):
    g.append(f'<circle cx="{CX}" cy="{CY}" r="{rr}" fill="none" stroke="#c9a45c" stroke-opacity="0.13" stroke-width="1.2"/>')
g.append(f'<line x1="{CX-R}" y1="{CY}" x2="{CX+R}" y2="{CY}" stroke="#c9a45c" stroke-opacity="0.12"/>')
g.append(f'<line x1="{CX}" y1="{CY-R}" x2="{CX}" y2="{CY+R}" stroke="#c9a45c" stroke-opacity="0.12"/>')
# faixa de navegação genérica (tracejada), cortando o radar em diagonal
g.append(f'<path d="M{CX-R} {CY+90} C {CX-80} {CY+40}, {CX+60} {CY-30}, {CX+R} {CY-110}" fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="10 9"/>')
# varredura (setor com degradê por fatias)
ang0 = -38
for i in range(40):
    a1 = math.radians(ang0 - i * 1.6); a2 = math.radians(ang0 - (i + 1) * 1.6)
    op = 0.30 * (1 - i / 40) ** 1.6
    g.append(f'<path d="M{CX},{CY} L{CX+R*math.cos(a1):.1f},{CY+R*math.sin(a1):.1f} A{R},{R} 0 0 0 {CX+R*math.cos(a2):.1f},{CY+R*math.sin(a2):.1f} Z" fill="#c9a45c" fill-opacity="{op:.3f}"/>')
a = math.radians(ang0)
g.append(f'<line x1="{CX}" y1="{CY}" x2="{CX+R*math.cos(a):.1f}" y2="{CY+R*math.sin(a):.1f}" stroke="#e2c27e" stroke-width="2.5"/>')
# ruído de fundo
for _ in range(70):
    rr = random.uniform(10, R); t = random.uniform(0, 2 * math.pi)
    g.append(f'<circle cx="{CX+rr*math.cos(t):.1f}" cy="{CY+rr*math.sin(t):.1f}" r="{random.uniform(0.8,1.8):.1f}" fill="#c9a45c" opacity="{random.uniform(0.05,0.22):.2f}"/>')

def hull(x, y, L, ang):
    """casco de petroleiro visto de cima: retângulo alongado com proa afilada e superestrutura."""
    w = L * 0.18
    pts = [(-L/2, -w/2), (L*0.32, -w/2), (L/2, 0), (L*0.32, w/2), (-L/2, w/2)]
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    tp = lambda px, py: (x + px*ca - py*sa, y + px*sa + py*ca)
    d = "M" + " L".join(f"{tp(*p)[0]:.1f},{tp(*p)[1]:.1f}" for p in pts) + " Z"
    sx, sy = tp(-L*0.38, 0)
    return (f'<path d="{d}" fill="#c9a45c" fill-opacity="0.16" stroke="#e2c27e" stroke-width="2" stroke-opacity="0.85"/>'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{w*0.28:.1f}" fill="#e2c27e" opacity="0.8"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{L*0.62:.1f}" fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.4" stroke-dasharray="4 6"/>')

ships = [(CX-140, CY+66, 58, -18), (CX-38, CY+16, 62, -24), (CX+64, CY-28, 56, -30), (CX+148, CY-72, 52, -28)]
for x, y, L, ang in ships:
    g.append(f'<circle cx="{x}" cy="{y}" r="{L*0.5:.0f}" fill="#c9a45c" opacity="0.10" filter="url(#gl)"/>')
    g.append(hull(x, y, L, ang))

def mine(x, y, r, op):
    p = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c9a45c" fill-opacity="{op*0.5:.2f}" stroke="#c9a45c" stroke-opacity="{op}" stroke-width="1.6"/>']
    for k in range(8):
        a = math.radians(k * 45)
        p.append(f'<line x1="{x+r*math.cos(a):.1f}" y1="{y+r*math.sin(a):.1f}" x2="{x+(r+4)*math.cos(a):.1f}" y2="{y+(r+4)*math.sin(a):.1f}" stroke="#c9a45c" stroke-opacity="{op}" stroke-width="1.6"/>')
    return "".join(p)
for x, y in [(CX-85, CY-110), (CX+40, CY+100), (CX-160, CY-10), (CX+140, CY+40), (CX+20, CY-155), (CX-55, CY+155)]:
    g.append(mine(x, y, 7, 0.45))
g.append('</g>')
s += g
s.append(f'<circle cx="{CX}" cy="{CY}" r="4" fill="#e2c27e"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
