"""Fundo: plataforma de petróleo no mar ao entardecer, com o gráfico da semana
(5 pregões, 4 em queda) desenhado no céu como um painel translúcido."""
import random, sys
from pathlib import Path

random.seed(11)
W, H = 1080, 1350
HZ = 430  # horizonte

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d131c"/><stop offset="0.20" stop-color="#18202b"/>
 <stop offset="0.29" stop-color="#3a3024"/><stop offset="0.318" stop-color="#6b5030"/>
 <stop offset="0.322" stop-color="#1a1d22"/><stop offset="0.55" stop-color="#0b0c0e"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.30" cy="0.315" r="0.32">
 <stop offset="0" stop-color="#e0b56a" stop-opacity="0.55"/><stop offset="0.25" stop-color="#c9a45c" stop-opacity="0.18"/>
 <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#151a20"/><stop offset="1" stop-color="#07080a"/></linearGradient>
<linearGradient id="panel" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e1218" stop-opacity="0.70"/><stop offset="1" stop-color="#0e1218" stop-opacity="0.35"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0.08"/><stop offset="0.41" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.65"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="soft"><feGaussianBlur stdDeviation="1.4"/></filter>
<filter id="glowf"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>''')

# nuvens finas
for _ in range(9):
    y = random.uniform(250, 395); x = random.uniform(-100, 900); w = random.uniform(180, 420)
    s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{random.uniform(2,5):.1f}" rx="2" fill="#c9a45c" fill-opacity="{random.uniform(0.05,0.13):.2f}" filter="url(#soft)"/>')

# ---- painel do gráfico da semana no céu ----
px0, py0, pw, ph = 96, 140, 560, 230
s.append(f'<rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" rx="6" fill="url(#panel)" stroke="#c9a45c" stroke-opacity="0.28"/>')
for k in range(1, 4):
    y = py0 + ph * k / 4
    s.append(f'<line x1="{px0+18}" y1="{y:.0f}" x2="{px0+pw-18}" y2="{y:.0f}" stroke="#8a96a6" stroke-opacity="0.12" stroke-dasharray="3 6"/>')
# variações diárias da semana (seg a sex) -> nível acumulado
moves = [-0.83, -0.68, 0.23, -1.51, -0.24]
lvl = [100.0]
for m in moves:
    lvl.append(lvl[-1] * (1 + m / 100))
lo, hi = min(lvl) - 0.4, max(lvl) + 0.3
def Y(v): return py0 + 26 + (hi - v) / (hi - lo) * (ph - 60)
xs = [px0 + 40 + i * (pw - 80) / 5 for i in range(6)]
pts = [(xs[i], Y(lvl[i])) for i in range(6)]
path = " ".join(f"{'M' if i==0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(pts))
s.append(f'<path d="{path} L{pts[-1][0]:.1f},{py0+ph-14} L{pts[0][0]:.1f},{py0+ph-14} Z" fill="url(#area)"/>')
s.append(f'<path d="{path}" fill="none" stroke="#c9a45c" stroke-width="7" stroke-opacity="0.25" filter="url(#glowf)"/>')
s.append(f'<path d="{path}" fill="none" stroke="#d8b46c" stroke-width="3"/>')
# candles diários
for i, m in enumerate(moves):
    cx = (xs[i] + xs[i+1]) / 2
    a, b = Y(lvl[i]), Y(lvl[i+1])
    top, bot = min(a, b), max(a, b)
    up = m > 0
    s.append(f'<line x1="{cx:.1f}" y1="{top-10:.1f}" x2="{cx:.1f}" y2="{bot+10:.1f}" stroke="#8f8a82" stroke-opacity="0.55"/>')
    s.append(f'<rect x="{cx-9:.1f}" y="{top:.1f}" width="18" height="{max(bot-top,3):.1f}" fill="{"#c9a45c" if up else "#3b3631"}" fill-opacity="0.85" stroke="#c9a45c" stroke-opacity="0.55"/>')
for (x, y) in pts:
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#0d1117" stroke="#d8b46c" stroke-width="2"/>')
s.append(f'<circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="12" fill="#c9a45c" fill-opacity="0.18"/>')
# marcadores de dia (barrinhas, sem texto)
for i in range(5):
    cx = (xs[i] + xs[i+1]) / 2
    s.append(f'<rect x="{cx-12:.1f}" y="{py0+ph-12}" width="24" height="3" fill="#8f8a82" fill-opacity="0.45"/>')

# ---- mar ----
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#sea)"/>')
s.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.35"/>')
# reflexo do sol
for k in range(26):
    y = HZ + 4 + k * 5.5
    w = random.uniform(30, 150) * (1 - k / 34)
    cx = 324 + random.uniform(-30, 30)
    s.append(f'<rect x="{cx-w/2:.0f}" y="{y:.0f}" width="{w:.0f}" height="1.6" fill="#e0b56a" fill-opacity="{0.35*(1-k/26):.2f}"/>')
for _ in range(60):
    y = random.uniform(HZ + 6, HZ + 150); x = random.uniform(0, W)
    s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{random.uniform(10,50):.0f}" height="1" fill="#8a96a6" fill-opacity="{random.uniform(0.04,0.12):.2f}"/>')

# ---- plataforma (silhueta) ----
c = "#06080b"; e = "#2a3038"
bx = 690  # base x
deck_y = HZ - 92
# pernas
for lx in (bx + 20, bx + 90, bx + 190, bx + 260):
    s.append(f'<rect x="{lx}" y="{deck_y+30}" width="14" height="{HZ-deck_y-30+6}" fill="{c}"/>')
s.append(f'<line x1="{bx+27}" y1="{deck_y+40}" x2="{bx+267}" y2="{HZ-6}" stroke="{c}" stroke-width="5"/>')
s.append(f'<line x1="{bx+267}" y1="{deck_y+40}" x2="{bx+27}" y2="{HZ-6}" stroke="{c}" stroke-width="5"/>')
# conveses
s.append(f'<rect x="{bx}" y="{deck_y}" width="300" height="34" fill="{c}"/>')
s.append(f'<rect x="{bx+10}" y="{deck_y-40}" width="200" height="40" fill="{c}"/>')
s.append(f'<rect x="{bx+215}" y="{deck_y-22}" width="70" height="22" fill="{c}"/>')
# heliponto
s.append(f'<polygon points="{bx-30},{deck_y-42} {bx+60},{deck_y-42} {bx+50},{deck_y-34} {bx-20},{deck_y-34}" fill="{c}"/>')
# torre de perfuração (treliça)
tx0, tx1, ttop = bx + 120, bx + 180, deck_y - 175
s.append(f'<polygon points="{tx0},{deck_y-40} {tx1},{deck_y-40} {bx+156},{ttop} {bx+144},{ttop}" fill="none" stroke="{c}" stroke-width="5"/>')
n = 9
for k in range(n):
    t0 = k / n; t1 = (k + 1) / n
    yA = deck_y - 40 - (deck_y - 40 - ttop) * t0; yB = deck_y - 40 - (deck_y - 40 - ttop) * t1
    lA = tx0 + (bx + 144 - tx0) * t0; rA = tx1 - (tx1 - bx - 156) * t0
    lB = tx0 + (bx + 144 - tx0) * t1; rB = tx1 - (tx1 - bx - 156) * t1
    s.append(f'<line x1="{lA:.1f}" y1="{yA:.1f}" x2="{rB:.1f}" y2="{yB:.1f}" stroke="{c}" stroke-width="2.5"/>')
    s.append(f'<line x1="{rA:.1f}" y1="{yA:.1f}" x2="{lB:.1f}" y2="{yB:.1f}" stroke="{c}" stroke-width="2.5"/>')
s.append(f'<rect x="{bx+141}" y="{ttop-14}" width="18" height="14" fill="{c}"/>')
# guindaste
s.append(f'<line x1="{bx+40}" y1="{deck_y-40}" x2="{bx-8}" y2="{deck_y-128}" stroke="{c}" stroke-width="6"/>')
s.append(f'<line x1="{bx-8}" y1="{deck_y-128}" x2="{bx-8}" y2="{deck_y-84}" stroke="{c}" stroke-width="1.5"/>')
# flare (queimador) com chama baixa — petróleo em queda
s.append(f'<line x1="{bx+290}" y1="{deck_y}" x2="{bx+350}" y2="{deck_y-120}" stroke="{c}" stroke-width="6"/>')
s.append(f'<ellipse cx="{bx+352}" cy="{deck_y-130}" rx="9" ry="16" fill="#e0b56a" fill-opacity="0.75" filter="url(#soft)"/>')
s.append(f'<ellipse cx="{bx+352}" cy="{deck_y-130}" rx="26" ry="34" fill="#c9a45c" fill-opacity="0.18" filter="url(#glowf)"/>')
# luzes de navegação
for (lx, ly) in [(bx+150, ttop-16), (bx+5, deck_y+2), (bx+295, deck_y+2), (bx+60, deck_y-38), (bx+240, deck_y-20)]:
    s.append(f'<circle cx="{lx}" cy="{ly}" r="2.6" fill="#e3b96a"/><circle cx="{lx}" cy="{ly}" r="8" fill="#e3b96a" fill-opacity="0.18"/>')
# janelas
for k in range(10):
    if random.random() < 0.6:
        s.append(f'<rect x="{bx+18+k*19}" y="{deck_y-28}" width="9" height="6" fill="#e3b96a" fill-opacity="{random.uniform(0.25,0.6):.2f}"/>')
# reflexo da plataforma
s.append(f'<g opacity="0.16" transform="translate(0,{2*HZ}) scale(1,-1)"><rect x="{bx}" y="{deck_y}" width="300" height="{HZ-deck_y}" fill="#1a2028"/>'
         f'<polygon points="{tx0},{deck_y-40} {tx1},{deck_y-40} {bx+156},{ttop+120} {bx+144},{ttop+120}" fill="#1a2028"/></g>')
# navio-tanque distante
s.append(f'<rect x="120" y="{HZ-14}" width="150" height="14" fill="#0a0c0f"/><rect x="240" y="{HZ-28}" width="24" height="14" fill="#0a0c0f"/>')
s.append(f'<circle cx="252" cy="{HZ-30}" r="2" fill="#e3b96a" fill-opacity="0.8"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
