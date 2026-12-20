"""Fundo: semana de Natal (21-25/12/2026). Varal de luzes douradas no alto, cinco
cartões de calendário sobre um aparador: segunda e terça acesos, quarta (IPCA-15, PCE e
PIB dos EUA) em destaque dourado, quinta e sexta apagados (B3 fechada), com laço de
presente no último. Horizonte do aparador em ~y=420; metade de baixo termina em #0a0a0a."""
import math, random, sys
from pathlib import Path

random.seed(2012)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d1420"/><stop offset="0.22" stop-color="#151c27"/>
 <stop offset="0.31" stop-color="#191a1c"/><stop offset="0.40" stop-color="#110e0b"/>
 <stop offset="0.52" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="halo" cx="0.5" cy="0.20" r="0.50">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.13"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="bulb" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#ffe3a3" stop-opacity="0.95"/><stop offset="0.35" stop-color="#e0b765" stop-opacity="0.55"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="card" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1e2530"/><stop offset="1" stop-color="#141a22"/></linearGradient>
<linearGradient id="cardgold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2d2618"/><stop offset="1" stop-color="#1a160f"/></linearGradient>
<linearGradient id="carddim" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#15181d"/><stop offset="1" stop-color="#0f1114"/></linearGradient>
<linearGradient id="shelf" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2b2117"/><stop offset="0.3" stop-color="#17110c"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.40"/><stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.32" stop-color="#0a0a0a" stop-opacity="0.03"/><stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.72"/>
 <stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.26" r="0.80">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.62"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="blur2"><feGaussianBlur stdDeviation="2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#halo)"/>''')

# bokeh ao fundo (luzes desfocadas)
for _ in range(26):
    x, y = random.uniform(0, W), random.uniform(40, 330)
    r = random.uniform(10, 30)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#c9a45c" opacity="{random.uniform(0.03, 0.08):.3f}" filter="url(#blur6)"/>')

# varal de luzes: duas catenárias
def garland(x0, y0, x1, y1, sag, n, phase):
    pts = []
    for i in range(61):
        t = i / 60
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)
        pts.append((x, y))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    s.append(f'<path d="{d}" fill="none" stroke="#3b3326" stroke-width="2"/>')
    for i in range(n):
        t = (i + 0.5 + phase) / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)
        s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y+9:.1f}" stroke="#3b3326" stroke-width="2"/>')
        s.append(f'<circle cx="{x:.1f}" cy="{y+16:.1f}" r="17" fill="url(#bulb)"/>')
        s.append(f'<ellipse cx="{x:.1f}" cy="{y+16:.1f}" rx="4.2" ry="6" fill="#f3d58f"/>')

garland(-20, 128, 560, 150, 58, 9, 0.0)
garland(520, 150, 1100, 124, 54, 9, 0.2)

# cartões de calendário
days = [("SEG", "21", "on"), ("TER", "22", "on"), ("QUA", "23", "gold"), ("QUI", "24", "off"), ("SEX", "25", "off")]
cw, ch, gap = 160, 196, 22
x0 = (W - (5 * cw + 4 * gap)) / 2
ytop = 218
for i, (wd, dn, st) in enumerate(days):
    x = x0 + i * (cw + gap)
    y = ytop - (14 if st == "gold" else 0)
    hh = ch + (14 if st == "gold" else 0)
    fill = {"on": "url(#card)", "gold": "url(#cardgold)", "off": "url(#carddim)"}[st]
    stroke = {"on": "#3a4352", "gold": "#c9a45c", "off": "#23272d"}[st]
    s.append(f'<rect x="{x+6:.0f}" y="{y+12:.0f}" width="{cw}" height="{hh}" fill="#000" opacity="0.55" filter="url(#blur6)"/>')
    if st == "gold":
        s.append(f'<rect x="{x-10:.0f}" y="{y-10:.0f}" width="{cw+20}" height="{hh+20}" rx="10" fill="#c9a45c" opacity="0.10" filter="url(#blur6)"/>')
    s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{cw}" height="{hh}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{2.4 if st == "gold" else 1.6}"/>')
    # argolas do bloco
    for rx in (x + 44, x + cw - 44):
        s.append(f'<rect x="{rx-4:.0f}" y="{y-10:.0f}" width="8" height="22" rx="4" fill="#5a5144" stroke="#2a251e"/>')
    # faixa do dia da semana
    band = {"on": "#252d39", "gold": "#c9a45c", "off": "#191c21"}[st]
    s.append(f'<rect x="{x+1:.0f}" y="{y+16:.0f}" width="{cw-2}" height="36" fill="{band}" opacity="{0.95 if st != "off" else 0.8}"/>')
    tcol = {"on": "#a9b3c2", "gold": "#141109", "off": "#4a4e55"}[st]
    s.append(f'<text x="{x+cw/2:.0f}" y="{y+41:.0f}" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" font-size="17" font-weight="600" letter-spacing="5" fill="{tcol}">{wd}</text>')
    ncol = {"on": "#d9d2c4", "gold": "#e6c47c", "off": "#3a3e44"}[st]
    s.append(f'<text x="{x+cw/2:.0f}" y="{y+134:.0f}" text-anchor="middle" font-family="Georgia, DejaVu Serif, serif" font-size="74" fill="{ncol}">{dn}</text>')
    if st == "gold":
        # mini barras de indicadores no cartão de quarta
        bx = x + 34
        for j, hgt in enumerate((14, 22, 18, 30, 26, 38)):
            s.append(f'<rect x="{bx + j*16:.0f}" y="{y+hh-22-hgt:.0f}" width="9" height="{hgt}" fill="#c9a45c" opacity="0.85"/>')
    elif st == "on":
        for j in range(3):
            s.append(f'<line x1="{x+30:.0f}" y1="{y+156+j*12:.0f}" x2="{x+cw-30-j*18:.0f}" y2="{y+156+j*12:.0f}" stroke="#56606f" stroke-width="2" opacity="0.6"/>')
    else:
        # cartão apagado: traço diagonal discreto
        s.append(f'<line x1="{x+26:.0f}" y1="{y+hh-26:.0f}" x2="{x+cw-26:.0f}" y2="{y+70:.0f}" stroke="#2c3036" stroke-width="2.5"/>')

# laço de presente sobre o cartão de sexta
gx = x0 + 4 * (cw + gap) + cw - 24
gy = ytop - 2
s.append(f'<rect x="{gx-6:.0f}" y="{ytop:.0f}" width="12" height="{ch:.0f}" fill="#8f7440" opacity="0.55"/>')
s.append(f'<path d="M{gx:.0f},{gy:.0f} C{gx-40:.0f},{gy-36:.0f} {gx-52:.0f},{gy+8:.0f} {gx:.0f},{gy:.0f} Z" fill="#b8954f" stroke="#6e5a33" stroke-width="1.5"/>')
s.append(f'<path d="M{gx:.0f},{gy:.0f} C{gx+40:.0f},{gy-36:.0f} {gx+52:.0f},{gy+8:.0f} {gx:.0f},{gy:.0f} Z" fill="#c9a45c" stroke="#6e5a33" stroke-width="1.5"/>')
s.append(f'<path d="M{gx-3:.0f},{gy+2:.0f} L{gx-18:.0f},{gy+38:.0f} L{gx-8:.0f},{gy+34:.0f} Z" fill="#a3843f"/>')
s.append(f'<path d="M{gx+3:.0f},{gy+2:.0f} L{gx+16:.0f},{gy+40:.0f} L{gx+6:.0f},{gy+35:.0f} Z" fill="#a3843f"/>')
s.append(f'<circle cx="{gx:.0f}" cy="{gy:.0f}" r="7" fill="#d8b56c"/>')

# aparador (horizonte ~ y=420)
s.append('<rect x="0" y="418" width="1080" height="220" fill="url(#shelf)"/>')
s.append('<line x1="0" y1="418" x2="1080" y2="418" stroke="#6b5636" stroke-width="2" opacity="0.7"/>')
# reflexo dourado do cartão de quarta no tampo
cx_gold = x0 + 2 * (cw + gap) + cw / 2
s.append(f'<ellipse cx="{cx_gold:.0f}" cy="428" rx="120" ry="10" fill="#c9a45c" opacity="0.18" filter="url(#blur6)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("bg.svg")
out.write_text("\n".join(s))
print(out)
