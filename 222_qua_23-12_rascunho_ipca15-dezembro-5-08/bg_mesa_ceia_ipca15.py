"""Fundo: mesa da ceia de Natal à noite. Janela ampla ao fundo com céu estrelado e a linha da
inflação desenhada no vidro; luminária pendente dourada; mesa posta com toalha, castiçais,
travessa com assado, taças, frutas e uma etiqueta de preço com o sinal de porcentagem."""
import math, random, sys
from pathlib import Path

random.seed(2312)
W, H = 1080, 1350
HZ = 405  # borda da mesa

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
 <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#120f0c"/><stop offset="0.25" stop-color="#1b1611"/>
  <stop offset="0.33" stop-color="#14110d"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
 <linearGradient id="night" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0b1220"/><stop offset="1" stop-color="#162236"/></linearGradient>
 <radialGradient id="glow" cx="0.5" cy="0.17" r="0.42">
  <stop offset="0" stop-color="#e8c27a" stop-opacity="0.30"/><stop offset="1" stop-color="#e8c27a" stop-opacity="0"/></radialGradient>
 <linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#3a2f24"/><stop offset="1" stop-color="#211b15"/></linearGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#e2c07a"/><stop offset="1" stop-color="#9a7a3c"/></linearGradient>
 <radialGradient id="flame" cx="0.5" cy="0.6" r="0.5">
  <stop offset="0" stop-color="#fff2c8"/><stop offset="0.5" stop-color="#e8b85a"/><stop offset="1" stop-color="#e8b85a" stop-opacity="0"/></radialGradient>
 <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
  <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0.05"/><stop offset="0.37" stop-color="#0a0a0a" stop-opacity="0.72"/>
  <stop offset="0.43" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
 <radialGradient id="vign" cx="0.5" cy="0.25" r="0.8">
  <stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.7"/></radialGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#wall)"/>')

# janela com três folhas
wx0, wy0, wx1, wy1 = 150, 135, 930, 338
s.append(f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="url(#night)"/>')
r = random.Random(7)
for _ in range(70):
    x = r.uniform(wx0+6, wx1-6); y = r.uniform(wy0+6, wy1-60)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(.6,1.6):.1f}" fill="#efe6d6" opacity="{r.uniform(.25,.8):.2f}"/>')
# silhueta de cidade pequena (casas e pinheiros) no pé da janela
x = wx0
while x < wx1:
    w = r.randint(30, 70); h = r.randint(18, 52)
    s.append(f'<rect x="{x}" y="{wy1-h}" width="{w}" height="{h}" fill="#0d1119"/>')
    s.append(f'<polygon points="{x-3},{wy1-h} {x+w/2},{wy1-h-14} {x+w+3},{wy1-h}" fill="#0d1119"/>')
    for _ in range(r.randint(0, 3)):
        lx = x + r.uniform(5, w-10); ly = wy1 - r.uniform(8, h-6)
        s.append(f'<rect x="{lx:.1f}" y="{ly:.1f}" width="5" height="6" fill="#e8c27a" opacity="{r.uniform(.4,.85):.2f}"/>')
    x += w + r.randint(4, 16)
    if r.random() < .5 and x < wx1-20:
        ph = r.randint(26, 44)
        s.append(f'<polygon points="{x},{wy1} {x+11},{wy1-ph} {x+22},{wy1}" fill="#0b0f16"/>')
        x += 26
# linha da inflação riscada no vidro, subindo com pontos
pts = [(wx0+40, 280), (wx0+150, 268), (wx0+260, 276), (wx0+370, 250), (wx0+480, 242),
       (wx0+590, 218), (wx0+700, 194)]
s.append('<polyline points="' + " ".join(f"{a},{b}" for a, b in pts) +
         '" fill="none" stroke="#c9a45c" stroke-width="3" opacity="0.75" stroke-linejoin="round"/>')
for a, b in pts:
    s.append(f'<circle cx="{a}" cy="{b}" r="4.5" fill="#0b1220" stroke="#c9a45c" stroke-width="2" opacity="0.85"/>')
s.append(f'<line x1="{wx0+20}" y1="232" x2="{wx1-20}" y2="232" stroke="#efe6d6" stroke-width="1.2" stroke-dasharray="6 7" opacity="0.28"/>')
# caixilhos
s.append(f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="none" stroke="#2c241b" stroke-width="12"/>')
for xx in (wx0 + (wx1-wx0)/3, wx0 + 2*(wx1-wx0)/3):
    s.append(f'<rect x="{xx-5:.0f}" y="{wy0}" width="10" height="{wy1-wy0}" fill="#2c241b"/>')
s.append(f'<rect x="{wx0}" y="{(wy0+wy1)/2-4:.0f}" width="{wx1-wx0}" height="8" fill="#2c241b" opacity="0.9"/>')
s.append(f'<rect x="{wx0-20}" y="{wy1+4}" width="{wx1-wx0+40}" height="10" fill="#2a2219"/>')

# luminária pendente
s.append(f'<rect width="{W}" height="700" fill="url(#glow)"/>')
s.append('<line x1="540" y1="0" x2="540" y2="58" stroke="#5a4a30" stroke-width="2"/>')
s.append('<path d="M478 92 Q540 40 602 92 Z" fill="url(#gold)"/>')
s.append('<ellipse cx="540" cy="92" rx="62" ry="7" fill="#f3d99a" opacity="0.9"/>')

# mesa (perspectiva leve)
top_y = 350
s.append(f'<polygon points="60,{HZ} 1020,{HZ} 930,{top_y} 150,{top_y}" fill="url(#cloth)"/>')
s.append(f'<polygon points="150,{top_y} 930,{top_y} 935,{top_y+4} 145,{top_y+4}" fill="#4a3d2e"/>')
s.append(f'<rect x="60" y="{HZ}" width="960" height="34" fill="#1a1510"/>')
s.append(f'<rect x="60" y="{HZ}" width="960" height="3" fill="#5a4a36" opacity="0.8"/>')
# caminho de mesa dourado
s.append(f'<polygon points="420,{HZ} 660,{HZ} 615,{top_y} 465,{top_y}" fill="#c9a45c" opacity="0.18"/>')

# pratos e taças nas laterais
for px in (205, 330, 750, 875):
    s.append(f'<ellipse cx="{px}" cy="{HZ-18}" rx="46" ry="10" fill="#d9d0bf" opacity="0.85"/>')
    s.append(f'<ellipse cx="{px}" cy="{HZ-18}" rx="32" ry="6.5" fill="#bfb5a2" opacity="0.8"/>')
    tx = px + 44
    s.append(f'<path d="M{tx-10} {HZ-74} Q{tx-11} {HZ-50} {tx} {HZ-46} Q{tx+11} {HZ-50} {tx+10} {HZ-74} Z" fill="#efe6d6" opacity="0.22" stroke="#efe6d6" stroke-opacity="0.45"/>')
    s.append(f'<path d="M{tx-8} {HZ-60} Q{tx} {HZ-55} {tx+8} {HZ-60} Q{tx+7} {HZ-50} {tx} {HZ-48} Q{tx-7} {HZ-50} {tx-8} {HZ-60} Z" fill="#7a2230" opacity="0.85"/>')
    s.append(f'<line x1="{tx}" y1="{HZ-46}" x2="{tx}" y2="{HZ-26}" stroke="#efe6d6" stroke-opacity="0.5" stroke-width="2"/>')
    s.append(f'<ellipse cx="{tx}" cy="{HZ-25}" rx="9" ry="2.5" fill="#efe6d6" opacity="0.45"/>')

# castiçais
for cx in (455, 625):
    s.append(f'<rect x="{cx-4}" y="{HZ-92}" width="8" height="50" fill="#efe6d6" opacity="0.9"/>')
    s.append(f'<ellipse cx="{cx}" cy="{HZ-108}" rx="9" ry="16" fill="url(#flame)"/>')
    s.append(f'<circle cx="{cx}" cy="{HZ-110}" r="40" fill="#e8c27a" opacity="0.08"/>')
    s.append(f'<path d="M{cx-14} {HZ-42} h28 l-6 10 h-16 Z" fill="url(#gold)"/>')
    s.append(f'<rect x="{cx-3}" y="{HZ-32}" width="6" height="14" fill="url(#gold)"/>')
    s.append(f'<ellipse cx="{cx}" cy="{HZ-18}" rx="16" ry="4" fill="url(#gold)"/>')

# travessa com assado no centro
s.append(f'<ellipse cx="540" cy="{HZ-22}" rx="78" ry="16" fill="#cfc5b2"/>')
s.append(f'<ellipse cx="540" cy="{HZ-24}" rx="64" ry="11" fill="#a89d88"/>')
s.append(f'<path d="M488 {HZ-30} Q490 {HZ-74} 540 {HZ-78} Q592 {HZ-74} 594 {HZ-30} Z" fill="#7a4a24"/>')
s.append(f'<path d="M500 {HZ-46} Q540 {HZ-80} 584 {HZ-50}" stroke="#a8683a" stroke-width="6" fill="none" opacity="0.7"/>')
for gx2 in (500, 520, 560, 580):
    s.append(f'<circle cx="{gx2}" cy="{HZ-30}" r="6" fill="#4a6a32"/>')
    s.append(f'<circle cx="{gx2+8}" cy="{HZ-29}" r="4" fill="#8a2a2a"/>')
# etiqueta de preço pendurada no assado
s.append(f'<path d="M566 {HZ-66} Q600 {HZ-96} 618 {HZ-118}" stroke="#c9a45c" stroke-width="1.6" fill="none"/>')
s.append(f'<g transform="translate(606 {HZ-160}) rotate(-12)">'
         '<path d="M0 0 h58 l14 18 l-14 18 h-58 Z" fill="#c9a45c"/>'
         '<circle cx="62" cy="18" r="4" fill="#1a1510"/>'
         '<text x="27" y="27" font-family="Georgia,serif" font-size="27" font-weight="bold" text-anchor="middle" fill="#1a1510">%</text>'
         '</g>')

# fruteira e panetone (sem marca)
s.append(f'<ellipse cx="270" cy="{HZ-48}" rx="0" ry="0"/>')
fx = 395
s.append(f'<path d="M{fx-34} {HZ-40} Q{fx} {HZ-16} {fx+34} {HZ-40} Z" fill="url(#gold)"/>')
for (dx, dy, c) in [(-18, -46, "#8a2a2a"), (0, -50, "#c98a2a"), (18, -46, "#4a6a32"), (-8, -58, "#6a2a4a"), (10, -58, "#8a2a2a")]:
    s.append(f'<circle cx="{fx+dx}" cy="{HZ+dy}" r="10" fill="{c}"/>')
px2 = 688
s.append(f'<rect x="{px2-26}" y="{HZ-62}" width="52" height="36" rx="4" fill="#3a2a1c"/>')
s.append(f'<path d="M{px2-28} {HZ-60} Q{px2} {HZ-92} {px2+28} {HZ-60} Z" fill="#8a5a2a"/>')
s.append(f'<rect x="{px2-26}" y="{HZ-46}" width="52" height="5" fill="#c9a45c" opacity="0.8"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect x="0" y="590" width="{W}" height="{H-590}" fill="#0a0a0a"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else "bg.svg").write_text("\n".join(s))
