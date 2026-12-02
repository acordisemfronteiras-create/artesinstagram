"""Fundo: mesa de operacoes vista de frente, com tres monitores diante de uma janela
noturna da cidade. Esquerda: barras trimestrais do PIB (a ultima abaixo de zero, em dourado).
Centro: candles em queda fechando na minima. Direita: linha quase reta (cambio estavel).
Uso: python3 bg_mesa_tres_monitores.py bg.svg
"""
import random, sys
from pathlib import Path

random.seed(212)
W, H = 1080, 1350
DESK = 432  # tampo da mesa (horizonte)
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d131d"/><stop offset="0.22" stop-color="#151d29"/>
 <stop offset="0.30" stop-color="#1f2028"/><stop offset="0.33" stop-color="#16130f"/>
 <stop offset="0.40" stop-color="#0c0c0b"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<linearGradient id="scr" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#121a24"/><stop offset="1" stop-color="#0a0f15"/>
</linearGradient>
<linearGradient id="bezel" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2f36"/><stop offset="1" stop-color="#15181c"/>
</linearGradient>
<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a241a"/><stop offset="0.05" stop-color="#17140f"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.22" r="0.5">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</radialGradient>
<radialGradient id="pool" cx="0.5" cy="0" r="0.6">
 <stop offset="0" stop-color="#7f9bb8" stop-opacity="0.10"/><stop offset="1" stop-color="#7f9bb8" stop-opacity="0"/>
</radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
</linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/>
</radialGradient>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="bl2"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7"/>
 <feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.05 0"/></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')

# Janela ao fundo: caixilhos e cidade desfocada
s.append('<g opacity="0.9">')
for x in range(0, W, 4):
    pass
# predios distantes (silhuetas)
x = -10
while x < W:
    w = random.randint(40, 95)
    h = random.randint(70, 230)
    top = DESK - 40 - h
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h+40}" fill="#111721" fill-opacity="{random.uniform(0.6,0.95):.2f}"/>')
    for wy in range(top + 10, DESK - 40, 14):
        for wx in range(x + 6, x + w - 8, 12):
            if random.random() < 0.18:
                s.append(f'<rect x="{wx}" y="{wy}" width="5" height="6" fill="#e3b96a" fill-opacity="{random.uniform(0.15,0.45):.2f}"/>')
    x += w + random.randint(2, 14)
s.append('</g>')
s.append(f'<rect x="0" y="0" width="{W}" height="{DESK}" fill="#0a0d12" fill-opacity="0.35" filter="url(#bl2)"/>')
# caixilhos da janela
for mx in (270, 540, 810):
    s.append(f'<rect x="{mx-4}" y="0" width="8" height="{DESK}" fill="#07090c"/>')
s.append(f'<rect x="0" y="118" width="{W}" height="6" fill="#07090c"/>')
s.append(f'<rect width="{W}" height="{DESK}" fill="url(#glow)"/>')

# Monitores
MON = [(70, 330), (375, 705), (750, 1010)]  # x0, x1
MT, MB = 165, 368


def monitor(x0, x1, top, bot):
    s.append(f'<rect x="{x0-8}" y="{top-8}" width="{x1-x0+16}" height="{bot-top+16}" rx="8" fill="url(#bezel)"/>')
    s.append(f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="{bot-top}" rx="3" fill="url(#scr)"/>')
    # grade discreta
    for gy in range(top + 25, bot, 34):
        s.append(f'<line x1="{x0+12}" y1="{gy}" x2="{x1-12}" y2="{gy}" stroke="#8fa3b8" stroke-opacity="0.07"/>')
    # cabecalho
    s.append(f'<rect x="{x0+14}" y="{top+12}" width="{(x1-x0)*0.32:.0f}" height="6" rx="3" fill="#8fa3b8" fill-opacity="0.22"/>')
    s.append(f'<rect x="{x1-60}" y="{top+12}" width="44" height="6" rx="3" fill="#8fa3b8" fill-opacity="0.14"/>')
    # pe do monitor
    cx = (x0 + x1) / 2
    s.append(f'<rect x="{cx-9}" y="{bot+8}" width="18" height="{DESK-bot-16}" fill="#1a1d22"/>')
    s.append(f'<rect x="{cx-48}" y="{DESK-10}" width="96" height="10" rx="3" fill="#1f2328"/>')
    # brilho da tela na mesa
    s.append(f'<ellipse cx="{cx}" cy="{DESK+18}" rx="{(x1-x0)*0.6:.0f}" ry="26" fill="#7f9bb8" fill-opacity="0.06" filter="url(#soft)"/>')


# Monitor central um pouco mais alto
monitor(MON[0][0], MON[0][1], MT + 22, MB)
monitor(MON[1][0], MON[1][1], MT, MB)
monitor(MON[2][0], MON[2][1], MT + 22, MB)

# Esquerda: barras trimestrais, a ultima negativa (dourada)
x0, x1 = MON[0]
base = 300
vals = [0.55, 0.75, 0.6, 0.9, 0.7, 0.85, 0.45, 0.3, -0.42]
bw = (x1 - x0 - 40) / len(vals)
s.append(f'<line x1="{x0+14}" y1="{base}" x2="{x1-14}" y2="{base}" stroke="#d4cdc2" stroke-opacity="0.35" stroke-width="1.5"/>')
for i, v in enumerate(vals):
    bx = x0 + 22 + i * bw
    h = abs(v) * 80
    if v >= 0:
        s.append(f'<rect x="{bx:.1f}" y="{base-h:.1f}" width="{bw*0.62:.1f}" height="{h:.1f}" fill="#6f8296" fill-opacity="0.55"/>')
    else:
        s.append(f'<rect x="{bx:.1f}" y="{base+1}" width="{bw*0.62:.1f}" height="{h:.1f}" fill="#c9a45c"/>')
        s.append(f'<rect x="{bx-4:.1f}" y="{base-3}" width="{bw*0.62+8:.1f}" height="{h+8:.1f}" fill="#c9a45c" fill-opacity="0.25" filter="url(#soft)"/>')

# Centro: candles em queda, fechando na minima
x0, x1 = MON[1]
n = 16
cw = (x1 - x0 - 50) / n
price = 205
pts = []
for i in range(n):
    if i < 4:
        d = random.uniform(-6, 9)
    else:
        d = random.uniform(4, 14) if random.random() < 0.8 else random.uniform(-7, 0)
    o = price
    c = price + d
    hi = min(o, c) - random.uniform(3, 10)
    lo = max(o, c) + random.uniform(3, 10)
    if i == n - 1:
        lo = max(o, c) + 0.5  # fecha na minima
    cx = x0 + 28 + i * cw + cw / 2
    down = c > o
    col = "#c9a45c" if down else "#7f93a8"
    s.append(f'<line x1="{cx:.1f}" y1="{hi:.1f}" x2="{cx:.1f}" y2="{lo:.1f}" stroke="{col}" stroke-width="1.6" stroke-opacity="0.85"/>')
    s.append(f'<rect x="{cx-cw*0.32:.1f}" y="{min(o,c):.1f}" width="{cw*0.64:.1f}" height="{max(abs(c-o),2):.1f}" fill="{col}" fill-opacity="{0.95 if down else 0.6}"/>')
    pts.append((cx, c))
    price = c
# linha de minima tracejada
s.append(f'<line x1="{x0+16}" y1="{price+0.5:.1f}" x2="{x1-16}" y2="{price+0.5:.1f}" stroke="#c9a45c" stroke-opacity="0.45" stroke-dasharray="5 6"/>')
s.append(f'<circle cx="{pts[-1][0]:.1f}" cy="{price:.1f}" r="5" fill="#c9a45c"/>')
s.append(f'<circle cx="{pts[-1][0]:.1f}" cy="{price:.1f}" r="13" fill="#c9a45c" fill-opacity="0.25" filter="url(#soft)"/>')

# Direita: linha quase reta (cambio estavel)
x0, x1 = MON[2]
y = 268
path = []
for i in range(41):
    xx = x0 + 18 + i * (x1 - x0 - 36) / 40
    yy = y + random.uniform(-9, 9) * (1 if 8 < i < 32 else 0.4)
    path.append(f'{xx:.1f},{yy:.1f}')
s.append(f'<polyline points="{" ".join(path)}" fill="none" stroke="#d4cdc2" stroke-opacity="0.75" stroke-width="2.2"/>')
s.append(f'<line x1="{x0+14}" y1="{y}" x2="{x1-14}" y2="{y}" stroke="#d4cdc2" stroke-opacity="0.18" stroke-dasharray="4 6"/>')

# Mesa
s.append(f'<rect x="0" y="{DESK}" width="{W}" height="{H-DESK}" fill="url(#desk)"/>')
s.append(f'<line x1="0" y1="{DESK}" x2="{W}" y2="{DESK}" stroke="#c9a45c" stroke-opacity="0.30" stroke-width="1.5"/>')
s.append(f'<rect x="0" y="{DESK}" width="{W}" height="160" fill="url(#pool)"/>')
# teclado e xicara (silhuetas discretas)
s.append(f'<rect x="420" y="{DESK+14}" width="240" height="20" rx="4" fill="#15181c" fill-opacity="0.9"/>')
for k in range(14):
    s.append(f'<rect x="{428+k*16.5:.1f}" y="{DESK+18}" width="12" height="4" rx="1" fill="#2a2f36"/>')
s.append(f'<rect x="710" y="{DESK+12}" width="28" height="30" rx="4" fill="#15181c"/>')
s.append(f'<path d="M738 {DESK+18} q14 2 0 16" fill="none" stroke="#15181c" stroke-width="4"/>')
s.append(f'<ellipse cx="200" cy="{DESK+26}" rx="70" ry="10" fill="#15181c" fill-opacity="0.7"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect width="{W}" height="{H}" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else "bg.svg").write_text("\n".join(s))
print("ok")
