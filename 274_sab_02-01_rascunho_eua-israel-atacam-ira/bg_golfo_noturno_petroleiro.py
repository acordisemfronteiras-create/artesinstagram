"""Fundo: Golfo à noite — petroleiro e terminal offshore em silhueta, rastros no céu.
Gera bg.svg 1080x1350 (horizonte em y~372; metade de baixo termina em #0a0a0a)."""
import math, random
from pathlib import Path

random.seed(2027)
W, H = 1080, 1350
HZ = 372  # horizonte

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0c121c"/><stop offset="0.20" stop-color="#121a27"/>
  <stop offset="0.262" stop-color="#1e2330"/><stop offset="0.276" stop-color="#3a2e20"/>
  <stop offset="0.286" stop-color="#151515"/><stop offset="0.52" stop-color="#0b0b0b"/>
  <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
 <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#c9a45c" stop-opacity="0.55"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
 <radialGradient id="glowR" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#d9873a" stop-opacity="0.45"/><stop offset="1" stop-color="#d9873a" stop-opacity="0"/></radialGradient>
 <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#151b24"/><stop offset="0.5" stop-color="#0e1116"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
 <linearGradient id="trail" x1="0" y1="1" x2="1" y2="0">
  <stop offset="0" stop-color="#c9a45c" stop-opacity="0"/><stop offset="0.8" stop-color="#c9a45c" stop-opacity="0.55"/><stop offset="1" stop-color="#f1e0b0" stop-opacity="0.9"/></linearGradient>
 <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')

# estrelas
for _ in range(140):
    x, y = random.uniform(0, W), random.uniform(0, HZ - 90)
    r = random.choice([0.6, 0.8, 1.0, 1.3])
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#e8dcc4" opacity="{random.uniform(.15,.55):.2f}"/>')

# grade de radar/mapa muito sutil no céu
cx0, cy0 = 540, HZ
for rr in (180, 300, 420, 540):
    s.append(f'<path d="M {cx0-rr} {cy0} A {rr} {rr} 0 0 1 {cx0+rr} {cy0}" fill="none" stroke="#c9a45c" stroke-opacity="0.07" stroke-width="1.2" stroke-dasharray="3 7"/>')
for ang in range(15, 180, 15):
    a = math.radians(ang)
    s.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0+560*math.cos(a):.1f}" y2="{cy0-560*math.sin(a):.1f}" stroke="#c9a45c" stroke-opacity="0.04" stroke-width="1"/>')

# rastros de trajetória (arcos) — discretos
def arc(x1, y1, x2, y2, lift, w, op):
    mx, my = (x1 + x2) / 2, min(y1, y2) - lift
    s.append(f'<path d="M {x1} {y1} Q {mx} {my} {x2} {y2}" fill="none" stroke="url(#trail)" stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>')
    s.append(f'<circle cx="{x2}" cy="{y2}" r="{w*1.6:.1f}" fill="#f4e6bf" opacity="{op}"/>')
    s.append(f'<circle cx="{x2}" cy="{y2}" r="{w*7:.1f}" fill="url(#glow)" opacity="{op}"/>')
arc(120, HZ - 10, 470, 175, 95, 2.2, 0.85)
arc(60, HZ - 20, 330, 215, 90, 1.5, 0.55)
arc(980, HZ - 15, 700, 185, 120, 1.8, 0.7)
arc(1040, HZ - 30, 860, 250, 60, 1.2, 0.45)

# brilho no horizonte (refinaria/terminal aceso ao longe)
s.append(f'<ellipse cx="880" cy="{HZ-4}" rx="260" ry="48" fill="url(#glowR)"/>')
s.append(f'<ellipse cx="170" cy="{HZ-2}" rx="200" ry="30" fill="url(#glowR)" opacity="0.6"/>')

# costa distante (silhueta baixa) com refinaria
coast = [(0, HZ - 6)]
x = 0
while x < W:
    x += random.uniform(25, 60)
    coast.append((min(x, W), HZ - random.uniform(4, 14)))
coast += [(W, HZ), (0, HZ)]
s.append('<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in coast) + '" fill="#0d0f13"/>')
# torres e tanques da refinaria à direita
for i, tx in enumerate([790, 820, 905, 960]):
    hgt = [46, 62, 38, 54][i]
    s.append(f'<rect x="{tx}" y="{HZ-10-hgt}" width="7" height="{hgt}" fill="#0f1115"/>')
    s.append(f'<circle cx="{tx+3.5}" cy="{HZ-12-hgt}" r="1.8" fill="#e0a552" opacity="0.9"/>')
for tx in (850, 875, 930):
    s.append(f'<rect x="{tx}" y="{HZ-24}" width="20" height="16" rx="3" fill="#101216"/>')
# chama da tocha
s.append(f'<path d="M 823.5 {HZ-74} q -5 -10 0 -22 q 6 12 0 22 z" fill="#e6a548" opacity="0.9"/>')
s.append(f'<circle cx="823.5" cy="{HZ-86}" r="26" fill="url(#glowR)"/>')

# mar
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#sea)"/>')
# reflexos horizontais
for _ in range(70):
    y = random.uniform(HZ + 4, HZ + 120)
    x = random.uniform(0, W)
    ln = random.uniform(10, 60) * (1 + (y - HZ) / 80)
    col = "#e0a552" if abs(x - 870) < 220 else "#8fa0b4"
    s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+ln:.1f}" y2="{y:.1f}" stroke="{col}" stroke-opacity="{random.uniform(.05,.22):.2f}" stroke-width="1"/>')

# plataforma/terminal offshore à esquerda
px, py = 150, HZ + 6
s.append(f'<g fill="#07080a">'
         f'<rect x="{px-60}" y="{py-42}" width="120" height="10"/>'
         f'<rect x="{px-52}" y="{py-66}" width="60" height="24"/>'
         f'<rect x="{px+18}" y="{py-118}" width="6" height="76"/>'
         f'<polygon points="{px+21},{py-118} {px+70},{py-96} {px+24},{py-104}"/>'
         f'<rect x="{px-48}" y="{py-32}" width="5" height="40"/><rect x="{px+40}" y="{py-32}" width="5" height="40"/>'
         f'<rect x="{px-4}" y="{py-32}" width="5" height="40"/></g>')
for lx in (px - 46, px - 30, px - 14, px + 30, px + 50):
    s.append(f'<circle cx="{lx}" cy="{py-37}" r="1.6" fill="#e0a552" opacity="0.85"/>')

# petroleiro em silhueta (centro)
sx, sy, L = 380, HZ + 32, 440
hull = (f'M {sx} {sy-30} L {sx+L} {sy-30} L {sx+L-22} {sy} L {sx+26} {sy} Q {sx+6} {sy-8} {sx} {sy-30} Z')
s.append(f'<path d="{hull}" fill="#050607"/>')
s.append(f'<rect x="{sx+10}" y="{sy-36}" width="{L-20}" height="6" fill="#08090b"/>')
# tubulações no convés
for k in range(8):
    xx = sx + 70 + k * 42
    s.append(f'<rect x="{xx}" y="{sy-44}" width="3" height="8" fill="#08090b"/>')
s.append(f'<rect x="{sx+60}" y="{sy-44}" width="{L-170}" height="2.5" fill="#0b0c0f"/>')
# castelo de popa
bx = sx + L - 100
s.append(f'<rect x="{bx}" y="{sy-96}" width="78" height="60" fill="#06070a"/>')
s.append(f'<rect x="{bx-8}" y="{sy-104}" width="94" height="10" fill="#06070a"/>')
s.append(f'<rect x="{bx+46}" y="{sy-136}" width="16" height="34" fill="#06070a"/>')
s.append(f'<rect x="{bx+20}" y="{sy-128}" width="3" height="24" fill="#06070a"/>')
for wy in (sy - 86, sy - 70, sy - 54):
    for wx in range(bx + 8, bx + 72, 14):
        if random.random() < 0.55:
            s.append(f'<rect x="{wx}" y="{wy}" width="7" height="5" fill="#d9a352" opacity="{random.uniform(.5,.95):.2f}"/>')
s.append(f'<circle cx="{bx+54}" cy="{sy-140}" r="2.2" fill="#e8b868"/>')
s.append(f'<circle cx="{sx+14}" cy="{sy-38}" r="1.8" fill="#e8b868" opacity="0.8"/>')
# reflexo do navio
s.append(f'<rect x="{sx+30}" y="{sy+2}" width="{L-60}" height="26" fill="#050607" opacity="0.5"/>')
for k in range(10):
    yy = sy + 6 + k * 5
    s.append(f'<line x1="{bx+6}" y1="{yy}" x2="{bx+66 - k*3}" y2="{yy}" stroke="#d9a352" stroke-opacity="{0.22 - k*0.02:.2f}" stroke-width="1.4"/>')

# fade para preto e base
s.append(f'<rect x="0" y="{HZ+40}" width="{W}" height="220" fill="url(#fade)"/>')
s.append(f'<rect x="0" y="{HZ+258}" width="{W}" height="{H-HZ-258}" fill="#0a0a0a"/>')
# vinheta superior
s.append('<linearGradient id="vig" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0.5"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="0"/></linearGradient>')
s.append(f'<rect x="0" y="0" width="{W}" height="200" fill="url(#vig)"/>')
s.append('</svg>')
Path(__file__).with_name("bg.svg").write_text("\n".join(s))
print("bg.svg ok")
