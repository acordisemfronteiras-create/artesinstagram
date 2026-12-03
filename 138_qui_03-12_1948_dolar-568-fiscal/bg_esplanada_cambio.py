"""Fundo: silhueta da Esplanada ao entardecer + gráfico de câmbio subindo no céu (dólar a R$ 5,68, ruído fiscal)."""
import random, math
from pathlib import Path
random.seed(312)
W, H = 1080, 1350
HZ = 418  # horizonte
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e1420"/><stop offset="0.20" stop-color="#18202c"/>
 <stop offset="0.29" stop-color="#2b2a2a"/><stop offset="0.32" stop-color="#4a3622"/>
 <stop offset="0.36" stop-color="#140f0b"/><stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.31" r="0.42">
 <stop offset="0" stop-color="#d9a85a" stop-opacity="0.38"/><stop offset="0.4" stop-color="#c9a45c" stop-opacity="0.10"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</radialGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.26"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.11" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.315" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.37" stop-color="#0a0a0a" stop-opacity="0.8"/>
 <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
</linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<radialGradient id="dot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#f3d79a" stop-opacity="0.95"/><stop offset="0.3" stop-color="#c9a45c" stop-opacity="0.45"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>''')

# estrelas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(10, 230)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.5,1.3):.2f}" fill="#e8dcc4" opacity="{random.uniform(.08,.35):.2f}"/>')

# grade de gráfico no céu
for i in range(7):
    y = 120 + i * 44
    s.append(f'<line x1="70" y1="{y}" x2="1010" y2="{y}" stroke="#8f9bb0" stroke-opacity="0.07" stroke-width="1"/>')
for i in range(13):
    x = 70 + i * 78
    s.append(f'<line x1="{x}" y1="110" x2="{x}" y2="{HZ-20}" stroke="#8f9bb0" stroke-opacity="0.05" stroke-width="1"/>')

# série de câmbio: sobe forte, cai uma semana, repica no fim
random.seed(9)
pts = []
n = 46
for i in range(n):
    t = i / (n - 1)
    base = 330 - 150 * math.sin(min(t, .62) / .62 * math.pi / 2)        # subida até ~62%
    if t > .62: base = 180 + 140 * ((t - .62) / .28) if t < .90 else 320 - 170 * ((t - .90) / .10)
    pts.append((90 + t * 840, base + random.uniform(-9, 9)))
pts[-1] = (930, 150)
line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
s.append(f'<polygon points="{line} 930,{HZ} 90,{HZ}" fill="url(#area)"/>')
s.append(f'<polyline points="{line}" fill="none" stroke="#c9a45c" stroke-width="8" stroke-opacity="0.25" filter="url(#blur)"/>')
s.append(f'<polyline points="{line}" fill="none" stroke="#c9a45c" stroke-width="2.6" stroke-linejoin="round" stroke-opacity="0.9"/>')
# candles discretos sob a linha
for (x, y) in pts[::2]:
    h = random.uniform(10, 26)
    up = random.random() < .55
    s.append(f'<line x1="{x:.1f}" y1="{y+14:.1f}" x2="{x:.1f}" y2="{y+14+h+10:.1f}" stroke="#a9b4c4" stroke-opacity="0.18" stroke-width="1"/>')
    s.append(f'<rect x="{x-4:.1f}" y="{y+18:.1f}" width="8" height="{h:.1f}" fill="{"#c9a45c" if up else "#6d7686"}" opacity="0.16"/>')
# nível tracejado e ponto final brilhando
s.append('<line x1="90" y1="150" x2="1000" y2="150" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="6 8"/>')
s.append('<circle cx="930" cy="150" r="34" fill="url(#dot)"/><circle cx="930" cy="150" r="6" fill="#f3d79a"/>')

# skyline distante (árvores/edifícios baixos)
random.seed(4)
p = [(0, HZ)]
x = 0
while x < W:
    h = random.choice([6, 10, 14, 20, 9, 24]); w = random.randint(30, 80)
    p += [(x, HZ - h), (x + w, HZ - h)]; x += w
p += [(W, HZ), (W, HZ + 80), (0, HZ + 80)]
s.append('<polygon fill="#0b0c0e" points="' + " ".join(f"{a},{b}" for a, b in p) + '"/>')

# Esplanada estilizada: plataforma longa, cúpula, prato invertido e duas torres
cx = 540
plat_y = HZ - 22
s.append(f'<rect x="{cx-330}" y="{plat_y}" width="660" height="22" fill="#08090b"/>')
s.append(f'<line x1="{cx-330}" y1="{plat_y}" x2="{cx+330}" y2="{plat_y}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="1.4"/>')
# janelas acesas na plataforma
for i in range(44):
    xx = cx - 318 + i * 15
    if random.random() < .45:
        s.append(f'<rect x="{xx}" y="{plat_y+7}" width="8" height="5" fill="#e0b56a" opacity="{random.uniform(.25,.6):.2f}"/>')
# cúpula (à esquerda)
s.append(f'<path d="M {cx-230} {plat_y} A 72 46 0 0 1 {cx-86} {plat_y} Z" fill="#090a0c" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.2"/>')
# prato voltado para cima (à direita)
s.append(f'<path d="M {cx+70} {plat_y-52} Q {cx+150} {plat_y+22} {cx+230} {plat_y-52} Z" fill="#090a0c" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.2"/>')
s.append(f'<rect x="{cx+140}" y="{plat_y-16}" width="20" height="16" fill="#08090b"/>')
# torres gêmeas com passarela
th = 210
for dx in (-30, 8):
    s.append(f'<rect x="{cx+dx}" y="{plat_y-th}" width="22" height="{th}" fill="#0a0c0f"/>')
    for k in range(26):
        yy = plat_y - th + 6 + k * 7.8
        if random.random() < .30:
            s.append(f'<rect x="{cx+dx+4}" y="{yy:.1f}" width="14" height="3" fill="#e0b56a" opacity="{random.uniform(.2,.55):.2f}"/>')
s.append(f'<rect x="{cx-8}" y="{plat_y-th+92}" width="16" height="12" fill="#0a0c0f"/>')
s.append(f'<line x1="{cx-30}" y1="{plat_y-th}" x2="{cx+30}" y2="{plat_y-th}" stroke="#c9a45c" stroke-opacity="0.4" stroke-width="1.2"/>')
# espelho d'água
s.append(f'<rect x="{cx-360}" y="{HZ+4}" width="720" height="10" fill="#c9a45c" opacity="0.06"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path("bg.svg").write_text("\n".join(s))
print("bg.svg ok")
