"""Fundo: pilhas de moedas que sobem até um pico (com bandeira dourada) e descem
levemente, sobre grade de gráfico. Tema: projeção da dívida bruta (Tesouro, dez/2026).
Ilustrativo: as alturas não são dados."""
import random, sys, math
from pathlib import Path

random.seed(260)
W, H = 1080, 1350
BASE = 438                 # chão das pilhas
xs0, step, n = 150, 78, 11  # 11 pilhas (2026 a 2036, só estilizado)
COIN_W, COIN_T = 58, 8.6
# perfil ilustrativo: sobe até a 6ª pilha e desce suave
profile = [0.58, 0.70, 0.78, 0.86, 0.93, 1.00, 0.97, 0.92, 0.87, 0.83, 0.80]
MAXH = 262
PEAK = 5

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1621"/><stop offset="0.22" stop-color="#16202d"/>
 <stop offset="0.31" stop-color="#1d222a"/><stop offset="0.35" stop-color="#2b261f"/>
 <stop offset="0.40" stop-color="#0d0d0d"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<radialGradient id="glow" cx="0.56" cy="0.17" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</radialGradient>
<linearGradient id="side" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#3a2f1d"/><stop offset="0.35" stop-color="#6e5a36"/>
 <stop offset="0.6" stop-color="#4c3e27"/><stop offset="1" stop-color="#241d12"/>
</linearGradient>
<linearGradient id="sideG" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#6b5326"/><stop offset="0.35" stop-color="#d8b56a"/>
 <stop offset="0.6" stop-color="#a7843f"/><stop offset="1" stop-color="#4a3817"/>
</linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/>
 <stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.325" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.37" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.41" stop-color="#0a0a0a" stop-opacity="1"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
</linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.25" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/>
</radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
</filter>
<filter id="blur"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

# grade de gráfico ao fundo
for i, y in enumerate(range(150, BASE, 48)):
    s.append(f'<line x1="70" y1="{y}" x2="1010" y2="{y}" stroke="#8fa0b5" stroke-opacity="0.07" stroke-width="1"/>')
for i in range(n):
    x = xs0 + i * step
    s.append(f'<line x1="{x}" y1="140" x2="{x}" y2="{BASE}" stroke="#8fa0b5" stroke-opacity="0.035" stroke-width="1" stroke-dasharray="2 6"/>')

# colunata clássica distante (silhueta do "tesouro") atrás das pilhas
cx0, cx1, ctop = 250, 830, 300
s.append(f'<polygon points="{cx0-30},{ctop} {(cx0+cx1)/2},{ctop-62} {cx1+30},{ctop}" fill="#141a22" fill-opacity="0.85"/>')
s.append(f'<rect x="{cx0-30}" y="{ctop}" width="{cx1-cx0+60}" height="14" fill="#161c25"/>')
for i in range(10):
    x = cx0 + i * (cx1 - cx0) / 9
    s.append(f'<rect x="{x-11:.1f}" y="{ctop+14}" width="22" height="{BASE-ctop-14}" fill="#121820" fill-opacity="0.9"/>')
s.append(f'<rect x="{cx0-40}" y="{BASE-12}" width="{cx1-cx0+80}" height="12" fill="#151b23"/>')

# chão / reflexo
s.append(f'<rect x="0" y="{BASE}" width="{W}" height="70" fill="#100f0d"/>')
s.append(f'<line x1="0" y1="{BASE}" x2="{W}" y2="{BASE}" stroke="#c9a45c" stroke-opacity="0.18"/>')

def stack(cx, h, gold):
    out = []
    k = int(h / COIN_T)
    rx, ry = COIN_W / 2, 7.5
    fill = "url(#sideG)" if gold else "url(#side)"
    rim = "#e2c27a" if gold else "#8a7348"
    face = "#caa65e" if gold else "#5f4e30"
    for j in range(k):
        y = BASE - j * COIN_T
        jit = random.uniform(-1.6, 1.6) if j else 0
        x = cx + jit
        out.append(f'<path d="M{x-rx:.1f},{y-COIN_T:.1f} L{x-rx:.1f},{y:.1f} A{rx},{ry} 0 0 0 {x+rx:.1f},{y:.1f} L{x+rx:.1f},{y-COIN_T:.1f} Z" fill="{fill}"/>')
        out.append(f'<path d="M{x-rx:.1f},{y:.1f} A{rx},{ry} 0 0 0 {x+rx:.1f},{y:.1f}" fill="none" stroke="#000" stroke-opacity="0.45" stroke-width="1"/>')
    ytop = BASE - k * COIN_T
    out.append(f'<ellipse cx="{cx}" cy="{ytop:.1f}" rx="{rx}" ry="{ry}" fill="{face}" stroke="{rim}" stroke-width="1.2"/>')
    out.append(f'<ellipse cx="{cx}" cy="{ytop:.1f}" rx="{rx-9}" ry="{ry-2.6}" fill="none" stroke="{rim}" stroke-opacity="0.55" stroke-width="1"/>')
    return out, ytop

tops = []
body = []
for i, p in enumerate(profile):
    cx = xs0 + i * step
    o, yt = stack(cx, MAXH * p, i == PEAK)
    body += o
    tops.append((cx, yt))

# reflexo das pilhas no chão
s.append('<g opacity="0.16" filter="url(#blur)">')
for cx, yt in tops:
    hh = min(60, (BASE - yt) * 0.25)
    s.append(f'<rect x="{cx-27}" y="{BASE+2}" width="54" height="{hh:.1f}" fill="#6e5a36"/>')
s.append('</g>')

# brilho atrás do pico
pcx, pyt = tops[PEAK]
s.append(f'<ellipse cx="{pcx}" cy="{pyt+40}" rx="120" ry="150" fill="#c9a45c" fill-opacity="0.10" filter="url(#blur6)"/>')
s += body

# linha de tendência que liga os topos
d = "M" + " L".join(f"{x:.1f},{y-16:.1f}" for x, y in tops)
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-opacity="0.85" stroke-width="2.2" stroke-linejoin="round"/>')
for i, (x, y) in enumerate(tops):
    r = 6 if i == PEAK else 3.2
    s.append(f'<circle cx="{x}" cy="{y-16:.1f}" r="{r}" fill="{"#e6c57d" if i == PEAK else "#c9a45c"}" fill-opacity="{1 if i == PEAK else 0.8}"/>')
# bandeira no pico
fy = pyt - 16
s.append(f'<line x1="{pcx}" y1="{fy:.1f}" x2="{pcx}" y2="{fy-58:.1f}" stroke="#e6c57d" stroke-width="2"/>')
s.append(f'<path d="M{pcx},{fy-58:.1f} L{pcx+40},{fy-48:.1f} L{pcx},{fy-38:.1f} Z" fill="#c9a45c"/>')

# poeira dourada
for _ in range(70):
    x, y = random.uniform(60, 1020), random.uniform(130, 420)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.6,1.6):.1f}" fill="#e6c57d" fill-opacity="{random.uniform(0.08,0.35):.2f}"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
out = Path(sys.argv[1] if len(sys.argv) > 1 else "bg.svg")
out.write_text("\n".join(s))
print("ok", out)
