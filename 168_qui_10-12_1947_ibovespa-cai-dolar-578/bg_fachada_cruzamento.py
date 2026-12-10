"""Fundo: fachada neoclássica genérica de uma bolsa à noite, com um gráfico em X à frente:
candles da bolsa em queda cruzando a linha dourada do dólar em alta (sem marcas, sem pessoas)."""
import random
random.seed(101226)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b0d12"/><stop offset="0.22" stop-color="#131419"/>
 <stop offset="0.32" stop-color="#1a1612"/><stop offset="0.40" stop-color="#0c0b0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="stone" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2620"/><stop offset="1" stop-color="#15130f"/></linearGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#16140f"/><stop offset="0.35" stop-color="#3a342a"/><stop offset="0.6" stop-color="#2a261f"/><stop offset="1" stop-color="#121009"/></linearGradient>
<linearGradient id="usd" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.26"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.2" r="0.6">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.15"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="xglow" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#f3dca4" stop-opacity="0.45"/><stop offset="1" stop-color="#f3dca4" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.3"/><stop offset="0.07" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.355" stop-color="#0a0a0a" stop-opacity="0.78"/>
 <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.05"/></feComponentTransfer></filter>
</defs>''')
s.append('<rect width="100%" height="100%" fill="url(#sky)"/>')
s.append('<rect width="100%" height="100%" fill="url(#glow)"/>')
# faint stars / city haze
for _ in range(60):
    x, y = random.uniform(0, W), random.uniform(20, 150)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(0.6,1.4):.1f}" fill="#efe6d6" opacity="{random.uniform(0.08,0.3):.2f}"/>')

# --- neoclassical façade (generic) ---
FX0, FX1 = 150, 930
base_y = 432
# pediment
s.append(f'<path d="M{FX0-20},{205} L{(FX0+FX1)/2},{142} L{FX1+20},{205} Z" fill="url(#stone)" stroke="#c9a45c" stroke-opacity="0.22"/>')
s.append(f'<path d="M{FX0+30},{198} L{(FX0+FX1)/2},{158} L{FX1-30},{198} Z" fill="none" stroke="#c9a45c" stroke-opacity="0.12"/>')
# entablature
s.append(f'<rect x="{FX0-26}" y="205" width="{FX1-FX0+52}" height="34" fill="url(#stone)" stroke="#c9a45c" stroke-opacity="0.2"/>')
for x in range(FX0 - 20, FX1 + 20, 22):
    s.append(f'<rect x="{x}" y="230" width="10" height="7" fill="#c9a45c" opacity="0.10"/>')
# columns
ncol = 8
span = (FX1 - FX0)
for i in range(ncol):
    cx = FX0 + 30 + i * (span - 60) / (ncol - 1)
    cw = 46
    s.append(f'<rect x="{cx-cw/2-6:.1f}" y="239" width="{cw+12}" height="10" fill="#2a261f"/>')
    s.append(f'<rect x="{cx-cw/2:.1f}" y="249" width="{cw}" height="{base_y-249-18}" fill="url(#col)"/>')
    for f in range(1, 5):
        fx = cx - cw / 2 + f * cw / 5
        s.append(f'<line x1="{fx:.1f}" y1="252" x2="{fx:.1f}" y2="{base_y-20}" stroke="#0a0907" stroke-opacity="0.55"/>')
    s.append(f'<rect x="{cx-cw/2-7:.1f}" y="{base_y-18}" width="{cw+14}" height="10" fill="#2a261f"/>')
# steps
for k in range(3):
    s.append(f'<rect x="{FX0-40-k*22}" y="{base_y-8+k*6}" width="{FX1-FX0+80+k*44}" height="6" fill="#1d1a15" stroke="#c9a45c" stroke-opacity="0.08"/>')
# dark interior between columns, dim warm light
s.append(f'<rect x="{FX0+40}" y="252" width="{span-80}" height="160" fill="#c9a45c" opacity="0.04" filter="url(#soft)"/>')

# --- crossing chart in front ---
CX0, CX1 = 90, 990
n = 30
step = (CX1 - CX0) / n
# dollar: rising gold line from y≈372 to y≈178
usd = []
y = 372
for k in range(n + 1):
    x = CX0 + k * step
    target = 372 - (372 - 178) * (k / n) ** 1.15
    y = target + random.uniform(-9, 9)
    usd.append((x, y))
# bolsa candles: falling from y≈190 to y≈372
price = 192
cand = []
for k in range(n):
    target = 192 + (372 - 192) * ((k + 1) / n) ** 1.1
    o = price
    c = target + random.uniform(-10, 10)
    hi = min(o, c) - random.uniform(4, 12); lo = max(o, c) + random.uniform(4, 12)
    cand.append((CX0 + k * step + step / 2, o, c, hi, lo)); price = c
# dark backing band to lift the chart off the façade
s.append(f'<rect x="{CX0-20}" y="160" width="{CX1-CX0+40}" height="236" fill="#0a0a0a" opacity="0.42" rx="4"/>')
for gy in range(176, 392, 36):
    s.append(f'<line x1="{CX0}" y1="{gy}" x2="{CX1}" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.07" stroke-dasharray="3 6"/>')
for cx, o, c, hi, lo in cand:
    up = c < o
    col = "#c9a45c" if up else "#b0583f"
    s.append(f'<line x1="{cx:.1f}" y1="{hi:.1f}" x2="{cx:.1f}" y2="{lo:.1f}" stroke="{col}" stroke-width="1.6" opacity="0.8"/>')
    top, h = min(o, c), max(abs(c - o), 3)
    fill = "none" if up else col
    s.append(f'<rect x="{cx-step*0.3:.1f}" y="{top:.1f}" width="{step*0.6:.1f}" height="{h:.1f}" fill="{fill}" stroke="{col}" stroke-width="1.6" opacity="0.85"/>')
# dollar line with area and glow
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in usd)
s.append(f'<path d="{d} L{CX1},396 L{CX0},396 Z" fill="url(#usd)"/>')
s.append(f'<path d="{d}" fill="none" stroke="#e8c47a" stroke-width="6" opacity="0.35" filter="url(#gl)"/>')
s.append(f'<path d="{d}" fill="none" stroke="#e8c47a" stroke-width="3"/>')
# crossing glow at the middle
mx, my = usd[n // 2]
s.append(f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="60" fill="url(#xglow)"/>')
# end markers: dollar coin top-right, down arrow at last candle
ex, ey = usd[-1]
s.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="26" fill="#0a0a0a" stroke="#e8c47a" stroke-width="3"/>')
s.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="40" fill="#e8c47a" opacity="0.18" filter="url(#gl)"/>')
s.append(f'<text x="{ex:.0f}" y="{ey+11:.0f}" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#e8c47a">$</text>')
lx, _, lc, _, _ = cand[-1]
s.append(f'<path d="M{lx-14:.0f},{lc+18:.0f} l28,0 l-14,20 z" fill="#b0583f"/>')
s.append(f'<circle cx="{lx:.0f}" cy="{lc+24:.0f}" r="22" fill="#b0583f" opacity="0.22" filter="url(#gl)"/>')

# ground line and reflection
s.append(f'<rect x="0" y="{base_y+8}" width="1080" height="2" fill="#c9a45c" opacity="0.16"/>')
s.append(f'<rect x="{FX0}" y="{base_y+14}" width="{span}" height="26" fill="#c9a45c" opacity="0.05" filter="url(#gl)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("ok")
