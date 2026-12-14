"""Fundo: telão de pregão com 10 velas de dezembro (9 quedas, 1 alta) sobre
uma paisagem noturna de mina a céu aberto com correia transportadora."""
import random
random.seed(14)
W, H = 1080, 1350
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e141d"/><stop offset="0.22" stop-color="#151d29"/>
 <stop offset="0.31" stop-color="#231f1c"/><stop offset="0.345" stop-color="#2e2419"/>
 <stop offset="0.42" stop-color="#0d0d0d"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<linearGradient id="panel" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b1017"/><stop offset="1" stop-color="#121820"/>
</linearGradient>
<pattern id="led" width="6" height="6" patternUnits="userSpaceOnUse">
 <circle cx="3" cy="3" r="0.9" fill="#ffffff" opacity="0.05"/>
</pattern>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
</linearGradient>
<linearGradient id="ore" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a221b"/><stop offset="1" stop-color="#120f0c"/>
</linearGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# estrelas discretas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.5,1.3):.1f}" fill="#efe6d6" opacity="{random.uniform(.08,.35):.2f}"/>')
# brilho atrás do telão
s.append('<ellipse cx="540" cy="285" rx="520" ry="230" fill="url(#glow)"/>')

# ---------- paisagem: bancadas da mina (morros em degraus) ----------
def terraces(x0, x1, base, top, steps, col, op):
    pts = [(x0, base)]
    w = (x1 - x0)
    for i in range(steps):
        t0 = i / steps; t1 = (i + 0.5) / steps
        yy = base - (base - top) * (i + 1) / steps
        pts += [(x0 + w * t0 * 0.5, base - (base - top) * i / steps), (x0 + w * t1 * 0.5, yy)]
    pts += [(x1 - w * 0.5 * (0.5 / steps), top)]
    for i in reversed(range(steps)):
        t0 = i / steps
        yy = base - (base - top) * i / steps
        pts += [(x1 - w * t0 * 0.5 - w*0.25/steps, base - (base - top) * (i + 1) / steps), (x1 - w * t0 * 0.5, yy)]
    pts += [(x1, base)]
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'
    s.append(f'<path d="{d}" fill="{col}" opacity="{op}"/>')
    # linhas das bancadas
    for i in range(1, steps):
        yy = base - (base - top) * i / steps
        s.append(f'<line x1="{x0 + w*(i/steps)*0.5:.1f}" y1="{yy:.1f}" x2="{x1 - w*(i/steps)*0.5:.1f}" y2="{yy:.1f}" stroke="#c9a45c" stroke-opacity="0.10" stroke-width="1.2"/>')

terraces(-80, 420, 470, 370, 5, '#1d1813', 1)
terraces(640, 1160, 470, 355, 6, '#1b1610', 1)
terraces(250, 830, 475, 405, 3, '#100e0c', 1)

# pilha de minério à direita + correia transportadora
s.append('<path d="M760,470 Q850,392 945,470 Z" fill="url(#ore)"/>')
s.append('<path d="M780,470 Q850,410 925,470" fill="none" stroke="#c9a45c" stroke-opacity="0.12" stroke-width="1.5"/>')
# correia
s.append('<line x1="852" y1="408" x2="1060" y2="330" stroke="#3a3128" stroke-width="7" stroke-linecap="round"/>')
for i in range(8):
    x = 870 + i * 25; y = 408 - (x - 852) * 78 / 208
    s.append(f'<line x1="{x:.1f}" y1="{y+3:.1f}" x2="{x:.1f}" y2="472" stroke="#2a241e" stroke-width="2.5"/>')
s.append('<circle cx="1060" cy="330" r="6" fill="#c9a45c" opacity="0.55"/>')
# luzes de trabalho na mina
for (x, y) in [(120, 400), (205, 383), (300, 455), (690, 420), (735, 398), (980, 368), (60, 430), (560, 462)]:
    s.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#c9a45c" opacity="0.10"/><circle cx="{x}" cy="{y}" r="1.8" fill="#e8cf96" opacity="0.8"/>')
# caminhão fora-de-estrada estilizado (silhueta) na bancada da esquerda
s.append('<g transform="translate(40,420)" fill="#0c0a08"><rect x="0" y="-16" width="46" height="14" rx="2"/><path d="M-4,-16 L48,-16 L56,-30 L4,-30 Z"/><rect x="46" y="-22" width="14" height="20" rx="2"/><circle cx="10" cy="0" r="7"/><circle cx="46" cy="0" r="7"/></g>')
s.append('<circle cx="98" cy="408" r="2" fill="#e8cf96" opacity="0.9"/>')

# ---------- telão (painel de cotações) ----------
px0, py0, px1, py1 = 170, 150, 910, 372
s.append(f'<rect x="{px0-14}" y="{py0-14}" width="{px1-px0+28}" height="{py1-py0+28}" rx="6" fill="#1a1612" stroke="#3b3125" stroke-width="2"/>')
s.append(f'<rect x="{px0}" y="{py0}" width="{px1-px0}" height="{py1-py0}" fill="url(#panel)"/>')
# pernas do telão
for x in (300, 780):
    s.append(f'<rect x="{x-7}" y="{py1+14}" width="14" height="{470-py1-14}" fill="#14110e"/>')
# grade
for i in range(1, 5):
    y = py0 + (py1 - py0) * i / 5
    s.append(f'<line x1="{px0}" y1="{y:.1f}" x2="{px1}" y2="{y:.1f}" stroke="#efe6d6" stroke-opacity="0.06"/>')
for i in range(1, 10):
    x = px0 + (px1 - px0) * i / 10
    s.append(f'<line x1="{x:.1f}" y1="{py0}" x2="{x:.1f}" y2="{py1}" stroke="#efe6d6" stroke-opacity="0.035"/>')
# velas: 30/11 -> 14/12 (aprox. ilustrativo), D D D D D D U D D D
closes = [178.3, 176.4, 174.6, 172.6, 170.3, 169.2, 168.0, 168.9, 165.6, 165.2, 163.6]
lo, hi = 161.5, 180.0
def yv(v):
    return py1 - 18 - (v - lo) / (hi - lo) * (py1 - py0 - 36)
n = 10; slot = (px1 - px0 - 40) / n
mids = []
for i in range(n):
    o, c = closes[i], closes[i + 1]
    xc = px0 + 20 + slot * (i + 0.5)
    up = c > o
    col = '#c9a45c' if up else '#8c3a34'
    top, bot = yv(max(o, c)), yv(min(o, c))
    s.append(f'<line x1="{xc:.1f}" y1="{top-9:.1f}" x2="{xc:.1f}" y2="{bot+9:.1f}" stroke="{col}" stroke-width="2"/>')
    s.append(f'<rect x="{xc-15:.1f}" y="{top:.1f}" width="30" height="{max(bot-top,4):.1f}" fill="{col}" opacity="0.92"/>')
    mids.append((xc, yv(c)))
# linha dourada de fechamento
d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in mids)
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-width="2.2" stroke-opacity="0.75" stroke-dasharray="6 5"/>')
lx, ly = mids[-1]
s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="12" fill="#c9a45c" opacity="0.18"/><circle cx="{lx:.1f}" cy="{ly:.1f}" r="5" fill="#e8cf96"/>')
# faixa de cotações (blocos abstratos) no pé do telão
y = py1 + 2
s.append(f'<rect x="{px0}" y="{py1-1}" width="{px1-px0}" height="0" />')
s.append(f'<rect x="{px0}" y="{py0}" width="{px1-px0}" height="{py1-py0}" fill="url(#led)"/>')
x = px0 + 16
while x < px1 - 60:
    w = random.choice([38, 52, 64])
    col = random.choice(['#8c3a34', '#8c3a34', '#8c3a34', '#c9a45c'])
    s.append(f'<rect x="{x}" y="{py0+12}" width="{w}" height="6" rx="2" fill="{col}" opacity="0.55"/>')
    x += w + 18
# reflexo do telão no chão
s.append(f'<rect x="{px0}" y="476" width="{px1-px0}" height="60" fill="#c9a45c" opacity="0.035"/>')
# chão
s.append('<rect x="0" y="470" width="1080" height="880" fill="#0c0b0a"/>')
s.append('<line x1="0" y1="470.5" x2="1080" y2="470.5" stroke="#c9a45c" stroke-opacity="0.18"/>')
s.append('<rect x="0" y="420" width="1080" height="220" fill="url(#fade)"/>')
s.append('<rect x="0" y="640" width="1080" height="710" fill="#0a0a0a"/>')
s.append('</svg>')
open('bg.svg', 'w').write('\n'.join(s))
print('ok')
