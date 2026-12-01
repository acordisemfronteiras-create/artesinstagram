"""Fundo do post 127: balança das contas públicas.
Prato da esquerda (superávit primário) mais leve e alto; prato da direita
(conta de juros) mais pesado e baixo. Ao fundo, curva da dívida subindo.
Gera bg.svg 1080x1350.
"""
import math, random, sys
from pathlib import Path

random.seed(127)
W, H = 1080, 1350
out = Path(sys.argv[1] if len(sys.argv) > 1 else "bg.svg")
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0f1520"/>
    <stop offset="0.22" stop-color="#18202c"/>
    <stop offset="0.31" stop-color="#2a261f"/>
    <stop offset="0.36" stop-color="#15120e"/>
    <stop offset="0.50" stop-color="#0a0a0a"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <radialGradient id="halo" cx="0.5" cy="0.2" r="0.42">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#e6c887"/>
    <stop offset="0.5" stop-color="#c9a45c"/>
    <stop offset="1" stop-color="#7d6234"/>
  </linearGradient>
  <linearGradient id="goldV" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#6e5530"/>
    <stop offset="0.35" stop-color="#d9b874"/>
    <stop offset="0.6" stop-color="#c9a45c"/>
    <stop offset="1" stop-color="#5e4828"/>
  </linearGradient>
  <linearGradient id="coin" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#6b5330"/>
    <stop offset="0.4" stop-color="#d8b672"/>
    <stop offset="0.7" stop-color="#b8924f"/>
    <stop offset="1" stop-color="#5a4527"/>
  </linearGradient>
  <linearGradient id="coinDark" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#3b3a3c"/>
    <stop offset="0.4" stop-color="#8d8a86"/>
    <stop offset="0.7" stop-color="#6c6966"/>
    <stop offset="1" stop-color="#2e2d2f"/>
  </linearGradient>
  <linearGradient id="curve" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.05"/>
    <stop offset="0.6" stop-color="#c9a45c" stop-opacity="0.35"/>
    <stop offset="1" stop-color="#e6c887" stop-opacity="0.75"/>
  </linearGradient>
  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#c9a45c" stop-opacity="0.14"/>
    <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="table" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#2a2319"/>
    <stop offset="0.25" stop-color="#16130f"/>
    <stop offset="1" stop-color="#0a0a0a"/>
  </linearGradient>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/>
    <stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/>
    <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="0.8"/>
    <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="1"/>
    <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
  </linearGradient>
  <radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
    <stop offset="0.5" stop-color="#000" stop-opacity="0"/>
    <stop offset="1" stop-color="#000" stop-opacity="0.7"/>
  </radialGradient>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#halo)"/>')

# estrelas discretas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    r = random.uniform(0.6, 1.6)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="#efe6d6" opacity="{random.uniform(.12,.45):.2f}"/>')

# grade de gráfico ao fundo
for y in range(150, 440, 48):
    s.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#c9a45c" stroke-opacity="0.06" stroke-width="1"/>')
for x in range(40, W, 80):
    s.append(f'<line x1="{x}" y1="140" x2="{x}" y2="440" stroke="#c9a45c" stroke-opacity="0.04" stroke-width="1"/>')

# curva da dívida subindo (fundo)
pts = []
for i in range(0, 41):
    t = i / 40
    x = -10 + t * (W + 20)
    y = 400 - 230 * (t ** 1.7) + 10 * math.sin(t * 13) * (1 - t)
    pts.append((x, y))
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
s.append(f'<path d="{d} L{W+10},440 L-10,440 Z" fill="url(#area)"/>')
s.append(f'<path d="{d}" fill="none" stroke="url(#curve)" stroke-width="3"/>')
lx, ly = pts[-3]
s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="16" fill="#c9a45c" opacity="0.18" filter="url(#soft)"/>')
s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="5" fill="#e6c887"/>')

# mesa / horizonte
s.append(f'<rect x="0" y="430" width="{W}" height="{H-430}" fill="url(#table)"/>')
s.append(f'<line x1="0" y1="430" x2="{W}" y2="430" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.5"/>')

# ---------- balança ----------
cx = 540
pivot_y = 206
ang = math.radians(-9)  # direita para baixo
arm = 300
dy = arm * math.sin(-ang)
lx_, ly_ = cx - arm * math.cos(ang), pivot_y - dy
rx_, ry_ = cx + arm * math.cos(ang), pivot_y + dy

# sombra no chão
s.append(f'<ellipse cx="{cx}" cy="434" rx="190" ry="14" fill="#000" opacity="0.55" filter="url(#soft)"/>')
# base
s.append(f'<path d="M{cx-120},432 Q{cx-118},408 {cx-70},402 L{cx+70},402 Q{cx+118},408 {cx+120},432 Z" fill="url(#goldV)"/>')
s.append(f'<rect x="{cx-80}" y="392" width="160" height="12" rx="3" fill="url(#goldV)"/>')
s.append(f'<rect x="{cx-40}" y="378" width="80" height="16" rx="3" fill="url(#goldV)"/>')
# coluna
s.append(f'<path d="M{cx-14},380 L{cx-9},{pivot_y+20} L{cx+9},{pivot_y+20} L{cx+14},380 Z" fill="url(#goldV)"/>')
for yy in range(pivot_y + 40, 380, 34):
    s.append(f'<line x1="{cx-11}" y1="{yy}" x2="{cx+11}" y2="{yy}" stroke="#5e4828" stroke-width="1.2" opacity="0.7"/>')
# pináculo
s.append(f'<circle cx="{cx}" cy="{pivot_y}" r="15" fill="url(#gold)" stroke="#5e4828" stroke-width="1.5"/>')
s.append(f'<path d="M{cx-8},{pivot_y-12} L{cx},{pivot_y-46} L{cx+8},{pivot_y-12} Z" fill="url(#gold)"/>')
s.append(f'<circle cx="{cx}" cy="{pivot_y-50}" r="6" fill="#e6c887"/>')
# travessão
s.append(f'<line x1="{lx_:.1f}" y1="{ly_:.1f}" x2="{rx_:.1f}" y2="{ry_:.1f}" stroke="url(#gold)" stroke-width="10" stroke-linecap="round"/>')
s.append(f'<line x1="{lx_:.1f}" y1="{ly_-3:.1f}" x2="{rx_:.1f}" y2="{ry_-3:.1f}" stroke="#f0d9a2" stroke-width="2" stroke-linecap="round" opacity="0.6"/>')
for (ex, ey) in [(lx_, ly_), (rx_, ry_)]:
    s.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="8" fill="url(#gold)" stroke="#5e4828"/>')
# fiel (ponteiro)
s.append(f'<line x1="{cx}" y1="{pivot_y}" x2="{cx + 70*math.sin(-ang):.1f}" y2="{pivot_y + 70*math.cos(ang):.1f}" stroke="#e6c887" stroke-width="3"/>')


def pan(px, py, drop, coins, dark=False):
    """prato pendurado em (px,py), descendo 'drop' px; pilha de moedas."""
    by = py + drop
    # correntes
    for off in (-78, 0, 78):
        s.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px+off:.1f}" y2="{by:.1f}" stroke="#b8924f" stroke-width="1.6" opacity="0.85"/>')
    # prato
    s.append(f'<path d="M{px-92:.1f},{by:.1f} Q{px:.1f},{by+46:.1f} {px+92:.1f},{by:.1f} Z" fill="url(#gold)"/>')
    s.append(f'<ellipse cx="{px:.1f}" cy="{by:.1f}" rx="92" ry="9" fill="#e6c887" opacity="0.9"/>')
    s.append(f'<ellipse cx="{px:.1f}" cy="{by:.1f}" rx="84" ry="6" fill="#7d6234" opacity="0.6"/>')
    # moedas: colunas
    grad = "coinDark" if dark else "coin"
    rim = "#bdb8b1" if dark else "#f0d9a2"
    cols = [(-44, coins[0]), (0, coins[1]), (44, coins[2])]
    for off, n in cols:
        x0 = px + off
        for k in range(n):
            y = by - 6 - k * 9
            s.append(f'<rect x="{x0-20:.1f}" y="{y-6:.1f}" width="40" height="8" rx="2" fill="url(#{grad})"/>')
            s.append(f'<ellipse cx="{x0:.1f}" cy="{y-6:.1f}" rx="20" ry="4" fill="{rim}" opacity="0.85"/>')
    return by


# esquerda (primário): leve, alta
pan(lx_, ly_, 100, (3, 5, 2))
# direita (juros): pesada, baixa, moedas escuras
pan(rx_, ry_, 100, (8, 11, 7), dark=True)

# brilho e poeira dourada
for _ in range(40):
    x, y = random.uniform(120, 960), random.uniform(60, 420)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.8,2):.1f}" fill="#e6c887" opacity="{random.uniform(.15,.5):.2f}"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect x="0" y="700" width="{W}" height="{H-700}" fill="#0a0a0a"/>')
s.append('</svg>')
out.write_text("\n".join(s))
print(out)
