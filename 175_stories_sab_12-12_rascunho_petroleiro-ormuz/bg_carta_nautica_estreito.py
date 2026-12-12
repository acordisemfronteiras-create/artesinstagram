"""Fundo Stories notícia: carta náutica estilizada de um estreito genérico (duas costas,
grade de coordenadas, faixas de navegação tracejadas), um petroleiro em silhueta no canal
sul e anéis dourados marcando o ponto relatado. Sem fogo nem explosão desenhados (o
incidente é uma afirmação do Irã, sem confirmação independente). Sem mapa real exato."""
import math, random
random.seed(1212)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e1218"/><stop offset="0.30" stop-color="#121820"/>
 <stop offset="0.445" stop-color="#0f1114"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.56" cy="0.36" r="0.30">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="land" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1c1a16"/><stop offset="1" stop-color="#15130f"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter>
<clipPath id="chart"><rect x="0" y="380" width="1080" height="470"/></clipPath>
<linearGradient id="fade" x1="0" y1="380" x2="0" y2="850" gradientUnits="userSpaceOnUse">
 <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.16" stop-color="#fff" stop-opacity="1"/><stop offset="0.84" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect x="0" y="380" width="1080" height="470" fill="url(#fade)"/></mask>
</defs>
<rect width="100%" height="100%" fill="url(#sea)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
g = ['<g clip-path="url(#chart)" mask="url(#m)">']
# grade de coordenadas
for x in range(60, W, 120):
    g.append(f'<line x1="{x}" y1="380" x2="{x}" y2="850" stroke="#2a3038" stroke-width="1" opacity="0.6"/>')
for y in range(420, 850, 80):
    g.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#2a3038" stroke-width="1" opacity="0.6"/>')
# costa norte (descendo para formar o estreito) e costa sul (com península subindo)
def coast(pts):
    return " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
north = [(0, 360)]
for i in range(0, 23):
    x = i * 50
    y = 470 + 70 * math.exp(-((x - 640) / 260) ** 2) + 12 * math.sin(i * 1.7) + random.uniform(-6, 6)
    north.append((x, y))
north += [(1100, 360)]
g.append(f'<polygon points="{coast(north)}" fill="url(#land)" stroke="#4a4234" stroke-width="2"/>')
south = [(0, 880)]
for i in range(0, 23):
    x = i * 50
    y = 820 - 140 * math.exp(-((x - 720) / 170) ** 2) + 10 * math.sin(i * 2.3) + random.uniform(-6, 6)
    south.append((x, y))
south += [(1100, 880)]
g.append(f'<polygon points="{coast(south)}" fill="url(#land)" stroke="#4a4234" stroke-width="2"/>')
# linhas de profundidade junto às costas
for off in (18, 36):
    g.append(f'<polyline points="{coast([(x, y + off) for x, y in north[1:-1]])}" fill="none" stroke="#2f3a44" stroke-width="1" stroke-dasharray="3 7"/>')
    g.append(f'<polyline points="{coast([(x, y - off) for x, y in south[1:-1]])}" fill="none" stroke="#2f3a44" stroke-width="1" stroke-dasharray="3 7"/>')
# faixas de navegação (tracejadas)
def lane(y0, amp):
    return " ".join(f"{x},{y0 + amp*math.exp(-((x-660)/300)**2):.0f}" for x in range(0, 1100, 20))
g.append(f'<polyline points="{lane(585, 40)}" fill="none" stroke="#6b6250" stroke-width="2" stroke-dasharray="14 12"/>')
g.append(f'<polyline points="{lane(640, 20)}" fill="none" stroke="#6b6250" stroke-width="2" stroke-dasharray="14 12"/>')
# navios pequenos ao longe (pontos)
for x, y in [(150, 590), (300, 640), (930, 585), (1010, 640)]:
    g.append(f'<rect x="{x-9}" y="{y-3}" width="18" height="6" rx="3" fill="#5c5547"/>')
# ponto relatado: anéis dourados
cx, cy = 610, 658
for r, op in [(120, 0.10), (88, 0.18), (58, 0.30)]:
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#c9a45c" stroke-width="2" opacity="{op}"/>')
g.append(f'<circle cx="{cx}" cy="{cy}" r="60" fill="#c9a45c" opacity="0.10" filter="url(#gl)"/>')
# petroleiro em silhueta (casco longo, superestrutura na popa)
sx, sy = cx - 110, cy - 6
g.append(f'<path d="M{sx},{sy} L{sx+205},{sy} L{sx+228},{sy+11} L{sx+205},{sy+22} L{sx+8},{sy+22} L{sx-6},{sy+11} Z" fill="#c9a45c" opacity="0.92"/>')
g.append(f'<rect x="{sx+6}" y="{sy-22}" width="30" height="22" fill="#c9a45c" opacity="0.92"/>')
g.append(f'<rect x="{sx+14}" y="{sy-34}" width="8" height="12" fill="#c9a45c" opacity="0.92"/>')
for k in range(5):
    g.append(f'<rect x="{sx+50+k*30}" y="{sy-6}" width="20" height="6" rx="2" fill="#c9a45c" opacity="0.7"/>')
g.append(f'<line x1="{sx-10}" y1="{sy+26}" x2="{sx+240}" y2="{sy+26}" stroke="#c9a45c" stroke-width="1.5" opacity="0.35"/>')
g.append('</g>')
s += g
# rosa dos ventos discreta
rx, ry = 960, 470
s.append(f'<circle cx="{rx}" cy="{ry}" r="34" fill="none" stroke="#5c5547" stroke-width="1.5"/>')
s.append(f'<path d="M{rx},{ry-44} L{rx+7},{ry} L{rx},{ry+44} L{rx-7},{ry} Z" fill="#8f8a82" opacity="0.8"/>')
s.append(f'<text x="{rx}" y="{ry-52}" text-anchor="middle" font-family="Inter,sans-serif" font-size="18" fill="#8f8a82">N</text>')
s.append('<line x1="70" y1="858" x2="1010" y2="858" stroke="#3a362e" stroke-width="1.5"/>')
s.append(f'<rect y="859" width="1080" height="{H-859}" fill="#0a0a0a"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
