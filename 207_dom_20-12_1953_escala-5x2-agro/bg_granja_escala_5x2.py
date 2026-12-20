"""Fundo: granja de suínos no Oeste catarinense ao entardecer, com galpões longos,
silos de ração e a faixa de 7 dias no céu (5 dourados, 2 apagados) = escala 5x2."""
import math, random, sys
from pathlib import Path

random.seed(207)
W, H = 1080, 1350
HZ = 430  # horizonte

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
svg.append('''
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0f1722"/>
    <stop offset="0.16" stop-color="#18212d"/>
    <stop offset="0.27" stop-color="#2d2a28"/>
    <stop offset="0.32" stop-color="#4a3622"/>
    <stop offset="0.36" stop-color="#1a1510"/>
    <stop offset="0.5" stop-color="#0b0b0b"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <radialGradient id="sun" cx="0.70" cy="0.305" r="0.34">
    <stop offset="0" stop-color="#e6b96a" stop-opacity="0.42"/>
    <stop offset="0.35" stop-color="#c9a45c" stop-opacity="0.14"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="roof" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#2a2e33"/>
    <stop offset="1" stop-color="#15181c"/>
  </linearGradient>
  <linearGradient id="silo" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#1b1f24"/>
    <stop offset="0.35" stop-color="#4d535b"/>
    <stop offset="0.55" stop-color="#6b6250"/>
    <stop offset="1" stop-color="#14171b"/>
  </linearGradient>
  <linearGradient id="tileOn" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#d8b46c" stop-opacity="0.95"/>
    <stop offset="1" stop-color="#a9843f" stop-opacity="0.9"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/>
    <stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.31" stop-color="#0a0a0a" stop-opacity="0.04"/>
    <stop offset="0.39" stop-color="#0a0a0a" stop-opacity="0.70"/>
    <stop offset="0.45" stop-color="#0a0a0a" stop-opacity="1"/>
    <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
    <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity="0.6"/>
  </radialGradient>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="11"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
  </filter>
  <filter id="soft"><feGaussianBlur stdDeviation="1.4"/></filter>
  <filter id="glowf"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>
''')

# estrelas discretas no alto
for _ in range(60):
    x, y = random.uniform(0, W), random.uniform(0, 250)
    svg.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(0.5,1.3):.1f}" fill="#efe6d6" fill-opacity="{random.uniform(0.08,0.35):.2f}"/>')

# ---------- faixa de 7 dias no céu: 5 dourados (trabalho) + 2 apagados (descanso) ----------
labels = ["S", "T", "Q", "Q", "S", "S", "D"]
tw, th, gap = 74, 64, 16
total = 7 * tw + 6 * gap
x0 = (W - total) / 2
ty = 168
svg.append(f'<line x1="{x0-40}" y1="{ty+th/2}" x2="{x0-10}" y2="{ty+th/2}" stroke="#c9a45c" stroke-opacity="0.35"/>')
svg.append(f'<line x1="{x0+total+10}" y1="{ty+th/2}" x2="{x0+total+40}" y2="{ty+th/2}" stroke="#c9a45c" stroke-opacity="0.35"/>')
for i, lab in enumerate(labels):
    x = x0 + i * (tw + gap)
    on = i < 5
    if on:
        svg.append(f'<rect x="{x-4}" y="{ty-4}" width="{tw+8}" height="{th+8}" rx="8" fill="#c9a45c" fill-opacity="0.18" filter="url(#glowf)"/>')
        svg.append(f'<rect x="{x}" y="{ty}" width="{tw}" height="{th}" rx="6" fill="url(#tileOn)"/>')
        svg.append(f'<text x="{x+tw/2}" y="{ty+th/2+11}" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#1a140b">{lab}</text>')
    else:
        svg.append(f'<rect x="{x}" y="{ty}" width="{tw}" height="{th}" rx="6" fill="#0f141b" fill-opacity="0.7" stroke="#c9a45c" stroke-opacity="0.45" stroke-dasharray="5 5"/>')
        svg.append(f'<text x="{x+tw/2}" y="{ty+th/2+11}" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#c9a45c" fill-opacity="0.55">{lab}</text>')
# pequena marca "5 + 2" abaixo dos blocos
bx5 = x0 + (5 * tw + 4 * gap) / 2
bx2 = x0 + 5 * (tw + gap) + (2 * tw + gap) / 2
for bx, w in ((bx5, 5 * tw + 4 * gap), (bx2, 2 * tw + gap)):
    yb = ty + th + 14
    svg.append(f'<path d="M{bx-w/2:.0f},{yb} v6 H{bx+w/2:.0f} v-6" fill="none" stroke="#c9a45c" stroke-opacity="0.4"/>')

# ---------- colinas ao fundo (relevo do Oeste) ----------
def hill(base, amp, freq, phase, color, op):
    pts = []
    for x in range(0, W + 21, 20):
        y = base - amp * (0.6 * math.sin(x * freq + phase) + 0.4 * math.sin(x * freq * 2.3 + phase * 1.7))
        pts.append(f"{x},{y:.1f}")
    return f'<polygon points="0,{H} {" ".join(pts)} {W},{H}" fill="{color}" fill-opacity="{op}"/>'

svg.append(hill(HZ - 70, 26, 0.006, 1.2, "#1d222a", 0.95))
svg.append(hill(HZ - 42, 22, 0.008, 3.1, "#161a20", 1))
# linhas de lavoura nas colinas médias
for k in range(9):
    y = HZ - 34 + k * 5
    svg.append(f'<path d="M{40+k*6},{y} Q 300,{y-14} 560,{y-2} T 1060,{y-8}" fill="none" stroke="#c9a45c" stroke-opacity="{0.05+0.012*k:.3f}" stroke-width="1"/>')

# araucárias no horizonte (silhuetas)
def araucaria(cx, base, h, op=1):
    s = [f'<g fill="#0d1014" fill-opacity="{op}">']
    s.append(f'<rect x="{cx-2}" y="{base-h}" width="4" height="{h}"/>')
    top = base - h
    for j in range(5):
        yy = top + j * h * 0.11
        ww = 18 + j * 11
        s.append(f'<path d="M{cx-ww},{yy+10} Q{cx},{yy-8} {cx+ww},{yy+10} Q{cx},{yy+2} {cx-ww},{yy+10}Z"/>')
    s.append('</g>')
    return "".join(s)

for cx, h in ((70, 120), (128, 92), (965, 128), (1020, 96), (905, 74)):
    svg.append(araucaria(cx, HZ - 30, h))

# ---------- galpões longos da granja (perspectiva) ----------
def shed(x_left, y_base, length, depth_h, roof_h, lights, alpha=1.0):
    """galpão visto de lado, em leve perspectiva"""
    g = [f'<g opacity="{alpha}">']
    wall_h = depth_h
    # telhado
    g.append(f'<polygon points="{x_left},{y_base-wall_h} {x_left+length},{y_base-wall_h-6} {x_left+length-10},{y_base-wall_h-6-roof_h} {x_left+14},{y_base-wall_h-roof_h}" fill="url(#roof)"/>')
    g.append(f'<line x1="{x_left+14}" y1="{y_base-wall_h-roof_h}" x2="{x_left+length-10}" y2="{y_base-wall_h-6-roof_h}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.2"/>')
    # parede com cortina
    g.append(f'<polygon points="{x_left},{y_base} {x_left+length},{y_base-6} {x_left+length},{y_base-wall_h-6} {x_left},{y_base-wall_h}" fill="#101318"/>')
    # janelas/cortina iluminadas
    n = int(length // 26)
    for k in range(n):
        xx = x_left + 10 + k * 26
        t = (xx - x_left) / length
        yy = y_base - wall_h + 6 - 6 * t
        if random.random() < lights:
            g.append(f'<rect x="{xx}" y="{yy:.1f}" width="16" height="{wall_h*0.38:.1f}" fill="#e3b96a" fill-opacity="{random.uniform(0.22,0.55):.2f}"/>')
        else:
            g.append(f'<rect x="{xx}" y="{yy:.1f}" width="16" height="{wall_h*0.38:.1f}" fill="#1b2027"/>')
    # oitão (frente)
    g.append(f'<polygon points="{x_left-30},{y_base+4} {x_left},{y_base} {x_left},{y_base-wall_h} {x_left+14},{y_base-wall_h-roof_h} {x_left-16},{y_base-wall_h-roof_h+4} {x_left-30},{y_base-wall_h+4}" fill="#171b20"/>')
    g.append(f'<rect x="{x_left-24}" y="{y_base-wall_h*0.7}" width="14" height="{wall_h*0.7}" fill="#e3b96a" fill-opacity="0.28"/>')
    g.append('</g>')
    return "".join(g)

def feed_silo(cx, base, h, r):
    s = []
    # pernas
    for dx in (-r + 3, r - 3):
        s.append(f'<line x1="{cx+dx}" y1="{base-h*0.32}" x2="{cx+dx*1.15}" y2="{base}" stroke="#3a3f46" stroke-width="3"/>')
    # funil
    s.append(f'<polygon points="{cx-r},{base-h*0.42} {cx+r},{base-h*0.42} {cx+4},{base-h*0.22} {cx-4},{base-h*0.22}" fill="url(#silo)"/>')
    # corpo
    s.append(f'<rect x="{cx-r}" y="{base-h}" width="{2*r}" height="{h*0.58}" fill="url(#silo)"/>')
    for k in range(1, 5):
        yy = base - h + k * h * 0.58 / 5
        s.append(f'<line x1="{cx-r}" y1="{yy:.1f}" x2="{cx+r}" y2="{yy:.1f}" stroke="#0c0e11" stroke-opacity="0.6"/>')
    # tampa cônica
    s.append(f'<polygon points="{cx-r},{base-h} {cx},{base-h-r*0.9} {cx+r},{base-h}" fill="#5b5f66"/>')
    s.append(f'<line x1="{cx-r}" y1="{base-h}" x2="{cx}" y2="{base-h-r*0.9}" stroke="#c9a45c" stroke-opacity="0.45"/>')
    # rosca de ração até o galpão
    return "".join(s)

# galpões de trás (menores) e da frente
svg.append(shed(560, HZ - 22, 400, 24, 16, 0.45, 0.85))
svg.append(shed(150, HZ - 6, 470, 30, 20, 0.5, 0.95))
svg.append(shed(470, HZ + 26, 560, 38, 26, 0.6, 1.0))

# silos de ração ao lado dos galpões
svg.append(feed_silo(452, HZ + 26, 118, 17))
svg.append(feed_silo(490, HZ + 22, 104, 15))
svg.append(feed_silo(130, HZ - 6, 92, 13))
svg.append(f'<line x1="490" y1="{HZ+22-104*0.3:.0f}" x2="540" y2="{HZ+26-44:.0f}" stroke="#4a4f57" stroke-width="3"/>')

# estrada de terra e cerca
svg.append(f'<path d="M0,{HZ+62} C 260,{HZ+40} 380,{HZ+52} 470,{HZ+40}" fill="none" stroke="#3b3022" stroke-width="5" stroke-opacity="0.8"/>')
for k in range(16):
    x = 20 + k * 28
    y = HZ + 60 - k * 1.3
    svg.append(f'<line x1="{x}" y1="{y:.0f}" x2="{x}" y2="{y-14:.0f}" stroke="#2a2a2a" stroke-width="2"/>')
svg.append(f'<line x1="20" y1="{HZ+50}" x2="440" y2="{HZ+30}" stroke="#2a2a2a" stroke-width="1"/>')

# chão escuro e linha dourada do horizonte
svg.append(f'<defs><linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient></defs>')
svg.append(f'<rect x="0" y="{HZ+40}" width="{W}" height="70" fill="url(#ground)"/>')
svg.append(f'<rect x="0" y="{HZ+110}" width="{W}" height="{H}" fill="#0a0a0a"/>')

svg.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
svg.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
svg.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
svg.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(svg))
print("ok")
