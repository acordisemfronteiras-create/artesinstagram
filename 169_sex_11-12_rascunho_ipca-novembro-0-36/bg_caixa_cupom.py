"""Fundo: caixa de supermercado à noite. Uma registradora genérica imprime um cupom fiscal
longo que sobe em curva, com linhas de itens e o total em dourado; ao lado, uma cesta de compras
com produtos sem marca e, ao fundo, a parede com luminárias e uma faixa com a linha da inflação."""
import math, random, sys
from pathlib import Path

random.seed(1112)
VISOR = sys.argv[2] if len(sys.argv) > 2 else "0,00"
W, H = 1080, 1350
HZ = 420  # tampo do balcão

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
 <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0e1218"/><stop offset="0.18" stop-color="#161b22"/>
  <stop offset="0.30" stop-color="#1b1a18"/><stop offset="0.36" stop-color="#121110"/>
  <stop offset="0.46" stop-color="#0b0b0b"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
 <radialGradient id="glow" cx="0.62" cy="0.16" r="0.42">
  <stop offset="0" stop-color="#e2bd72" stop-opacity="0.22"/><stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.06"/>
  <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
 <linearGradient id="paper" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#cfc6b4"/><stop offset="0.5" stop-color="#efe6d6"/><stop offset="1" stop-color="#bdb3a0"/></linearGradient>
 <linearGradient id="paperFade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#efe6d6" stop-opacity="0"/><stop offset="0.25" stop-color="#efe6d6" stop-opacity="1"/></linearGradient>
 <linearGradient id="counter" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2a2722"/><stop offset="0.08" stop-color="#1a1815"/><stop offset="1" stop-color="#0d0c0b"/></linearGradient>
 <linearGradient id="reg" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#262a30"/><stop offset="1" stop-color="#15181c"/></linearGradient>
 <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
  <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.36" stop-color="#0a0a0a" stop-opacity="0.75"/>
  <stop offset="0.41" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
 <radialGradient id="vign" cx="0.5" cy="0.25" r="0.8">
  <stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.7"/></radialGradient>
 <radialGradient id="cone" cx="0.5" cy="0" r="1">
  <stop offset="0" stop-color="#e8c27a" stop-opacity="0.18"/><stop offset="1" stop-color="#e8c27a" stop-opacity="0"/></radialGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#wall)"/>')
s.append(f'<rect width="{W}" height="650" fill="url(#glow)"/>')

# painéis da parede (ripas verticais)
for x in range(0, W, 36):
    s.append(f'<line x1="{x}" y1="140" x2="{x}" y2="{HZ-60}" stroke="#1f242b" stroke-width="1" opacity="0.7"/>')

# luminárias pendentes com cones de luz
for lx in (250, 560, 860):
    s.append(f'<line x1="{lx}" y1="0" x2="{lx}" y2="150" stroke="#2c2e31" stroke-width="2"/>')
    s.append(f'<path d="M{lx-34},176 L{lx-18},150 L{lx+18},150 L{lx+34},176 Z" fill="#1d1f22" stroke="#3a372f" stroke-width="1"/>')
    s.append(f'<ellipse cx="{lx}" cy="177" rx="30" ry="4" fill="#e8c27a" opacity="0.75"/>')
    s.append(f'<path d="M{lx-30},177 L{lx-150},{HZ} L{lx+150},{HZ} L{lx+30},177 Z" fill="url(#cone)"/>')

# balcão do caixa
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#counter)"/>')
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="3" fill="#4a4235" opacity="0.8"/>')
# esteira
s.append(f'<rect x="0" y="{HZ+6}" width="560" height="22" fill="#151515"/>')
for x in range(0, 560, 18):
    s.append(f'<line x1="{x}" y1="{HZ+6}" x2="{x+8}" y2="{HZ+28}" stroke="#222" stroke-width="2"/>')

# cesta de compras (esquerda)
cx, cy = 120, HZ - 4
r = random.Random(7)
# produtos dentro da cesta
prods = [("box", 140, 300, 60, 110, "#3b3328"), ("bottle", 205, 270, 30, 140, "#2b3a33"),
         ("box", 245, 320, 70, 90, "#40372a"), ("can", 320, 345, 40, 65, "#5b4a2e"),
         ("bottle", 362, 285, 26, 125, "#3a2e2a"), ("fruit", 300, 330, 24, 0, "#6e5a2c")]
for kind, x, y, w, h, c in prods:
    if kind == "box":
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#0a0a0a" stroke-width="1"/>')
        s.append(f'<rect x="{x+8}" y="{y+16}" width="{w-16}" height="18" fill="#c9a45c" opacity="0.35"/>')
        s.append(f'<rect x="{x+8}" y="{y+42}" width="{w-26}" height="5" fill="#efe6d6" opacity="0.15"/>')
    elif kind == "bottle":
        s.append(f'<rect x="{x+w*0.35:.0f}" y="{y}" width="{w*0.3:.0f}" height="22" fill="{c}"/>')
        s.append(f'<path d="M{x+w*0.35:.0f},{y+22} L{x},{y+48} L{x},{y+h} L{x+w},{y+h} L{x+w},{y+48} L{x+w*0.65:.0f},{y+22} Z" fill="{c}"/>')
        s.append(f'<rect x="{x}" y="{y+70}" width="{w}" height="30" fill="#c9a45c" opacity="0.3"/>')
        s.append(f'<rect x="{x+4}" y="{y+50}" width="4" height="{h-60}" fill="#efe6d6" opacity="0.12"/>')
    elif kind == "can":
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{c}"/>')
        s.append(f'<ellipse cx="{x+w/2}" cy="{y}" rx="{w/2}" ry="5" fill="#7a6640"/>')
        s.append(f'<rect x="{x}" y="{y+22}" width="{w}" height="14" fill="#0f0f0f" opacity="0.5"/>')
    else:
        s.append(f'<circle cx="{x}" cy="{y}" r="{w}" fill="{c}"/><circle cx="{x-7}" cy="{y-7}" r="6" fill="#efe6d6" opacity="0.15"/>')
# corpo da cesta (trapézio aramado)
bxl, bxr, btop, bbot = 110, 430, 345, HZ - 2
s.append(f'<path d="M{bxl},{btop} L{bxr},{btop} L{bxr-28},{bbot} L{bxl+28},{bbot} Z" fill="#141210" opacity="0.88" stroke="#7a6a4a" stroke-width="3"/>')
for i in range(1, 12):
    x1 = bxl + i * (bxr - bxl) / 12
    x2 = bxl + 28 + i * (bxr - bxl - 56) / 12
    s.append(f'<line x1="{x1:.0f}" y1="{btop}" x2="{x2:.0f}" y2="{bbot}" stroke="#7a6a4a" stroke-width="1.5" opacity="0.6"/>')
for j in range(1, 4):
    y = btop + j * (bbot - btop) / 4
    off = 28 * j / 4
    s.append(f'<line x1="{bxl+off:.0f}" y1="{y:.0f}" x2="{bxr-off:.0f}" y2="{y:.0f}" stroke="#7a6a4a" stroke-width="1.5" opacity="0.6"/>')
s.append(f'<path d="M{bxl+40},{btop} Q{(bxl+bxr)/2},{btop-110} {bxr-40},{btop}" fill="none" stroke="#8a7650" stroke-width="5"/>')
# etiqueta de preço pendurada na alça
tx, ty = (bxl + bxr) / 2 + 60, btop - 70
s.append(f'<line x1="{tx}" y1="{ty-12}" x2="{tx+4}" y2="{ty+8}" stroke="#c9a45c" stroke-width="1.5"/>')
s.append(f'<path d="M{tx-6},{ty+8} L{tx+56},{ty+8} L{tx+56},{ty+44} L{tx-6},{ty+44} L{tx-18},{ty+26} Z" fill="#c9a45c"/>')
s.append(f'<circle cx="{tx-6}" cy="{ty+26}" r="3" fill="#0a0a0a"/>')
s.append(f'<text x="{tx+25}" y="{ty+33}" text-anchor="middle" font-family="Georgia,serif" font-size="19" font-weight="bold" fill="#0a0a0a">+%</text>')

# registradora (direita)
rx, ry = 760, HZ - 150
s.append(f'<path d="M{rx},{HZ} L{rx+20},{ry+40} L{rx+240},{ry+40} L{rx+262},{HZ} Z" fill="url(#reg)" stroke="#33373d" stroke-width="1.5"/>')
# teclado
for i in range(4):
    for j in range(5):
        kx = rx + 50 + j * 34 + i * 4
        ky = ry + 62 + i * 18
        s.append(f'<rect x="{kx}" y="{ky}" width="26" height="12" rx="2" fill="#2f343b" stroke="#0e0f11" stroke-width="1"/>')
s.append(f'<rect x="{rx+228}" y="{ry+62}" width="20" height="66" rx="3" fill="#c9a45c" opacity="0.6"/>')
# visor
s.append(f'<rect x="{rx+60}" y="{ry-30}" width="14" height="70" fill="#1b1e22"/>')
s.append(f'<rect x="{rx+10}" y="{ry-82}" width="140" height="56" rx="4" fill="#15181c" stroke="#3a3e44" stroke-width="2"/>')
s.append(f'<rect x="{rx+20}" y="{ry-72}" width="120" height="36" rx="2" fill="#0d1210"/>')
s.append(f'<text x="{rx+132}" y="{ry-45}" text-anchor="end" font-family="Courier New,monospace" font-size="24" font-weight="bold" fill="#e2bd72" opacity="0.95">{VISOR}</text>')
s.append(f'<rect x="{rx+20}" y="{ry-72}" width="120" height="36" rx="2" fill="#e2bd72" opacity="0.06"/>')
# impressora do cupom
px = rx + 170
s.append(f'<rect x="{px}" y="{ry+8}" width="80" height="34" rx="3" fill="#20242a" stroke="#3a3e44" stroke-width="1.5"/>')
s.append(f'<rect x="{px+10}" y="{ry+6}" width="60" height="5" fill="#0a0a0a"/>')

# cupom fiscal saindo da impressora e subindo em curva
pw = 54
sx = px + 13
segs = []
# caminho: sobe reto, curva para a esquerda, desce ondulando
path_pts = []
for t in range(0, 101):
    u = t / 100
    y = ry + 8 - 150 * math.sin(u * math.pi) + 120 * u
    x = sx + 135 * u
    path_pts.append((x, y))
for i in range(len(path_pts) - 1):
    (x1, y1), (x2, y2) = path_pts[i], path_pts[i + 1]
    shade = 0.75 + 0.25 * math.cos(i / 6)
    s.append(f'<path d="M{x1:.1f},{y1:.1f} L{x1+pw:.1f},{y1:.1f} L{x2+pw:.1f},{y2:.1f} L{x2:.1f},{y2:.1f} Z" fill="#efe6d6" opacity="{shade:.2f}"/>')
# linhas de itens sobre o cupom
for i in range(4, len(path_pts) - 4, 4):
    x, y = path_pts[i]
    total = i in (8, 12)
    if total:
        s.append(f'<rect x="{x+6:.1f}" y="{y-2:.1f}" width="{pw-12}" height="4" fill="#c9a45c"/>')
    else:
        w1 = r.randint(14, 26)
        s.append(f'<rect x="{x+6:.1f}" y="{y-1:.1f}" width="{w1}" height="2" fill="#3a3530" opacity="0.7"/>')
        s.append(f'<rect x="{x+pw-16:.1f}" y="{y-1:.1f}" width="10" height="2" fill="#3a3530" opacity="0.7"/>')
# borda serrilhada no topo do cupom
xt, yt = path_pts[-1]
zz = "M" + " L".join(f"{xt + k*6:.1f},{yt - (4 if k % 2 else 0):.1f}" for k in range(0, 10))
s.append(f'<path d="{zz} L{xt+pw:.1f},{yt+4:.1f} L{xt:.1f},{yt+4:.1f} Z" fill="#efe6d6" opacity="0.9"/>')

# moedas no balcão
for (mx, my, mr) in [(600, HZ + 2, 16), (628, HZ - 4, 14), (650, HZ + 3, 15)]:
    s.append(f'<ellipse cx="{mx}" cy="{my}" rx="{mr}" ry="{mr*0.35:.1f}" fill="#8a6f3c"/>')
    s.append(f'<ellipse cx="{mx}" cy="{my-3}" rx="{mr}" ry="{mr*0.35:.1f}" fill="#c9a45c"/>')
    s.append(f'<ellipse cx="{mx}" cy="{my-3}" rx="{mr*0.65:.1f}" ry="{mr*0.22:.1f}" fill="none" stroke="#8a6f3c" stroke-width="1"/>')

# partículas de luz
for _ in range(30):
    x, y = random.uniform(0, W), random.uniform(100, HZ - 20)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.6):.1f}" fill="#e2bd72" opacity="{random.uniform(.1,.35):.2f}"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect x="0" y="560" width="{W}" height="{H-560}" fill="#0a0a0a"/>')
s.append('</svg>')

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("bg.svg")
out.write_text("\n".join(s))
print(out)
