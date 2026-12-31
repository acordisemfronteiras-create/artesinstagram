"""Fundo: fachada neoclássica genérica de uma bolsa (frontão liso, seis colunas,
escadaria) à noite, vista de frente entre prédios escuros. No céu, a linha dourada
do ano: sobe ao longo de 2026 e termina com quatro candles vermelhos de queda.
Faixa de cotações genérica acima da porta. Sem logos, letreiros ou marcas reais."""
import random, math
from pathlib import Path

random.seed(3112)
W, H = 1080, 1350
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
o.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b111c"/><stop offset="0.2" stop-color="#121a27"/>
 <stop offset="0.31" stop-color="#1d1b19"/><stop offset="0.38" stop-color="#100f0d"/>
 <stop offset="0.52" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.27" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="stone" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2b2925"/><stop offset="1" stop-color="#151412"/></linearGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1a1917"/><stop offset="0.35" stop-color="#3a362f"/>
 <stop offset="0.6" stop-color="#2a2723"/><stop offset="1" stop-color="#121110"/></linearGradient>
<linearGradient id="door" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.55"/><stop offset="1" stop-color="#6b5530" stop-opacity="0.25"/></linearGradient>
<linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.1"/><stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.8"/>
 <stop offset="1" stop-color="#f0d394"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="fadeB" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<linearGradient id="fadeT" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.55"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="0"/></linearGradient>
</defs>''')
o.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>')
# estrelas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.4,1.3):.2f}" fill="#efe6d6" opacity="{random.uniform(.12,.45):.2f}"/>')
# linha do ano no céu (sobe, oscila, termina com queda)
pts = []
n = 48
val = 0.0
for i in range(n):
    x = 70 + i * (940 / (n - 1))
    if i < 40:
        val += random.uniform(-0.6, 1.05)
    else:
        val -= random.uniform(0.4, 1.0)
    pts.append((x, val))
vmin, vmax = min(v for _, v in pts), max(v for _, v in pts)
def ymap(v): return 262 - (v - vmin) / (vmax - vmin) * 104
P = [(x, ymap(v)) for x, v in pts]
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in P)
o.append(f'<path d="{d} L{P[-1][0]:.1f},300 L{P[0][0]:.1f},300 Z" fill="url(#area)"/>')
o.append(f'<path d="{d}" fill="none" stroke="url(#line)" stroke-width="3" stroke-linejoin="round"/>')
# quatro candles de queda no fim
cx0 = P[-1][0] + 2
for k in range(4):
    x = 860 + k * 38
    top = 162 + k * 13
    o.append(f'<line x1="{x+9}" y1="{top-10}" x2="{x+9}" y2="{top+44}" stroke="#b4483e" stroke-width="2" opacity=".9"/>')
    o.append(f'<rect x="{x}" y="{top}" width="18" height="30" fill="#b4483e" opacity=".85"/>')
o.append(f'<circle cx="{P[39][0]:.1f}" cy="{P[39][1]:.1f}" r="6" fill="#f0d394"/><circle cx="{P[39][0]:.1f}" cy="{P[39][1]:.1f}" r="14" fill="#f0d394" opacity=".18"/>')
# grade discreta
for gy in (160, 210, 260):
    o.append(f'<line x1="70" y1="{gy}" x2="1010" y2="{gy}" stroke="#efe6d6" stroke-opacity=".05"/>')
# prédios laterais
def tower(x, w, top, base=500):
    o.append(f'<rect x="{x}" y="{top}" width="{w}" height="{base-top}" fill="#0c0e12"/>')
    for wy in range(top + 16, base - 20, 22):
        for wx in range(x + 10, x + w - 12, 18):
            if random.random() < 0.28:
                o.append(f'<rect x="{wx}" y="{wy}" width="7" height="10" fill="#d9b874" opacity="{random.uniform(.15,.55):.2f}"/>')
tower(0, 120, 250); tower(110, 90, 300); tower(950, 130, 240); tower(880, 80, 310)
# fachada
FX0, FX1 = 210, 870
o.append('<g transform="translate(0,30)">')
o.append(f'<polygon points="{FX0-20},258 540,188 {FX1+20},258" fill="url(#stone)" stroke="#4a443a" stroke-width="2"/>')
o.append(f'<polygon points="{FX0+30},250 540,204 {FX1-30},250" fill="none" stroke="#5a5244" stroke-width="1.2" opacity=".7"/>')
o.append(f'<rect x="{FX0-24}" y="258" width="{FX1-FX0+48}" height="20" fill="#2e2b26" stroke="#4a443a"/>')
o.append(f'<rect x="{FX0-10}" y="278" width="{FX1-FX0+20}" height="16" fill="#23211d"/>')
# faixa de cotações genérica (arquitrave)
o.append(f'<rect x="{FX0}" y="280" width="{FX1-FX0}" height="12" fill="#0a0a0a" opacity=".6"/>')
for i in range(26):
    x = FX0 + 8 + i * 25
    c = "#b4483e" if random.random() < 0.65 else "#c9a45c"
    o.append(f'<rect x="{x}" y="284" width="{random.randint(10,18)}" height="4" fill="{c}" opacity=".8"/>')
# paredes atrás das colunas e porta iluminada
o.append(f'<rect x="{FX0}" y="294" width="{FX1-FX0}" height="140" fill="#100f0e"/>')
for dx in (300, 486, 672):
    o.append(f'<rect x="{dx}" y="330" width="108" height="104" fill="url(#door)"/>')
    o.append(f'<rect x="{dx}" y="330" width="108" height="104" fill="none" stroke="#c9a45c" stroke-opacity=".35"/>')
# colunas
ncol = 6
for i in range(ncol):
    cx = FX0 + 30 + i * ((FX1 - FX0 - 60) / (ncol - 1))
    o.append(f'<rect x="{cx-22}" y="294" width="44" height="10" fill="#36322c"/>')
    o.append(f'<rect x="{cx-17}" y="304" width="34" height="122" fill="url(#col)"/>')
    for f in (-9, -3, 3, 9):
        o.append(f'<line x1="{cx+f}" y1="306" x2="{cx+f}" y2="424" stroke="#0a0a0a" stroke-opacity=".35"/>')
    o.append(f'<rect x="{cx-22}" y="424" width="44" height="10" fill="#36322c"/>')
# escadaria
for s in range(5):
    y = 434 + s * 8
    o.append(f'<rect x="{FX0-40-s*18}" y="{y}" width="{FX1-FX0+80+s*36}" height="8" fill="{["#24221e","#1e1c19","#191815","#141311","#100f0e"][s]}"/>')
o.append('</g>')
o.append(f'<rect x="0" y="500" width="{W}" height="{H-470}" fill="#0a0a0a"/>')
o.append(f'<rect x="0" y="410" width="{W}" height="100" fill="url(#fadeB)"/>')
o.append(f'<rect x="0" y="0" width="{W}" height="140" fill="url(#fadeT)"/>')
o.append('</svg>')
Path(__file__).with_name("bg.svg").write_text("\n".join(o))
print("bg.svg ok")
