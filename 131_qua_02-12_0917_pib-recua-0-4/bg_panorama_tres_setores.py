"""Fundo: panorama da economia em tres setores (lavoura e silos, fabrica, cidade)
com uma linha dourada de trimestres por cima, cujo ultimo trecho muda de direcao.
Uso: python3 bg_panorama_tres_setores.py bg.svg [down|up|flat]
"""
import math, random, sys

random.seed(21)
W, H = 1080, 1350
HZ = 430  # horizonte
mode = sys.argv[2] if len(sys.argv) > 2 else "down"
out = sys.argv[1] if len(sys.argv) > 1 else "bg.svg"

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1622"/><stop offset="0.20" stop-color="#18212d"/>
 <stop offset="0.30" stop-color="#2a2a2a"/><stop offset="0.325" stop-color="#3b3020"/>
 <stop offset="0.36" stop-color="#0d0d0c"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.32" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.26"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</radialGradient>
<linearGradient id="silo" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#14171b"/><stop offset="0.45" stop-color="#2b2f35"/><stop offset="1" stop-color="#0e1013"/>
</linearGradient>
<linearGradient id="bld" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#10141a"/><stop offset="0.5" stop-color="#1b222c"/><stop offset="1" stop-color="#0c0f13"/>
</linearGradient>
<linearGradient id="fab" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1d2026"/><stop offset="1" stop-color="#101216"/>
</linearGradient>
<linearGradient id="field" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2417"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<linearGradient id="smoke" x1="0" y1="1" x2="0" y2="0">
 <stop offset="0" stop-color="#8c8a86" stop-opacity="0.22"/><stop offset="1" stop-color="#8c8a86" stop-opacity="0"/>
</linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.335" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.45" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
</linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/>
</radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
</filter>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="glow"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>''')

# estrelas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(10, 300)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([0.7,0.9,1.2])}" fill="#e8dcc4" opacity="{random.uniform(0.15,0.5):.2f}"/>')

# grade fina no ceu (papel de grafico)
for gy in range(150, HZ, 50):
    s.append(f'<line x1="60" y1="{gy}" x2="1020" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.05" stroke-width="1"/>')

# morros distantes
pts = [(0, HZ)]
for x in range(0, W + 40, 40):
    pts.append((x, HZ - 18 - 10 * math.sin(x / 140) - 6 * math.sin(x / 47)))
pts += [(W, HZ)]
s.append('<polygon fill="#0b0e12" points="' + " ".join(f"{a:.0f},{b:.0f}" for a, b in pts) + '"/>')

# ---------- ESQUERDA: lavoura + silos ----------
# fileiras da lavoura em perspectiva (do horizonte para baixo)
for i in range(-14, 6):
    x0 = 200 + i * 22
    s.append(f'<line x1="{x0}" y1="{HZ}" x2="{200 + i * 110}" y2="{HZ + 140}" stroke="#c9a45c" stroke-opacity="0.10" stroke-width="1.2"/>')

def silo(cx, w, h):
    top = HZ - h
    s.append(f'<rect x="{cx-w/2}" y="{top}" width="{w}" height="{h}" fill="url(#silo)"/>')
    for k in range(1, int(h / 14)):
        s.append(f'<line x1="{cx-w/2}" y1="{top + k*14}" x2="{cx+w/2}" y2="{top + k*14}" stroke="#9aa3ad" stroke-opacity="0.10"/>')
    s.append(f'<path d="M{cx-w/2-3},{top} L{cx},{top-w*0.42} L{cx+w/2+3},{top} Z" fill="#23272d"/>')
    s.append(f'<path d="M{cx},{top-w*0.42} L{cx+w/2+3},{top}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="1.4"/>')
    return top - w * 0.42

t1 = silo(110, 58, 150)
t2 = silo(178, 58, 172)
t3 = silo(246, 50, 128)
# passarela e elevador de graos
s.append(f'<rect x="296" y="{HZ-220}" width="12" height="220" fill="#15181c"/>')
s.append(f'<line x1="178" y1="{t2+2}" x2="302" y2="{HZ-212}" stroke="#2c3036" stroke-width="5"/>')
s.append(f'<line x1="110" y1="{t1+2}" x2="178" y2="{t2+6}" stroke="#2c3036" stroke-width="4"/>')
s.append(f'<rect x="288" y="{HZ-232}" width="28" height="16" fill="#1e2227"/>')
s.append(f'<circle cx="302" cy="{HZ-236}" r="2.2" fill="#e9c77d"/>')
# graos no chao (pequenos tracos)
for _ in range(60):
    x = random.uniform(20, 360); y = random.uniform(HZ + 6, HZ + 60)
    s.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x:.0f}" y2="{y-random.uniform(4,10):.0f}" stroke="#c9a45c" stroke-opacity="{random.uniform(0.08,0.22):.2f}"/>')

# ---------- CENTRO: fabrica ----------
fx0, fx1 = 390, 680
# telhado shed (dentes de serra)
saw = [(fx0, HZ - 90)]
n = 6
step = (fx1 - fx0) / n
for k in range(n):
    a = fx0 + k * step
    saw += [(a, HZ - 90), (a, HZ - 130), (a + step, HZ - 90)]
saw += [(fx1, HZ), (fx0, HZ)]
s.append('<polygon fill="url(#fab)" points="' + " ".join(f"{a:.0f},{b:.0f}" for a, b in saw) + '"/>')
for k in range(n):
    a = fx0 + k * step
    s.append(f'<line x1="{a:.0f}" y1="{HZ-130}" x2="{a:.0f}" y2="{HZ-90}" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="2"/>')
    s.append(f'<rect x="{a+4:.0f}" y="{HZ-122}" width="5" height="30" fill="#e9c77d" opacity="0.18"/>')
# janelas da fabrica
for r in range(2):
    for k in range(12):
        x = fx0 + 14 + k * 22.5
        y = HZ - 76 + r * 28
        lit = random.random() < 0.42
        s.append(f'<rect x="{x:.0f}" y="{y}" width="13" height="16" fill="{"#e9c77d" if lit else "#0b0d10"}" opacity="{0.75 if lit else 0.9}"/>')
# chamines
for cx, h in ((450, 250), (520, 290), (590, 230)):
    s.append(f'<rect x="{cx-11}" y="{HZ-h}" width="22" height="{h-90}" fill="#181b20"/>')
    for b in (0.12, 0.2):
        s.append(f'<rect x="{cx-11}" y="{HZ-h+h*b:.0f}" width="22" height="4" fill="#c9a45c" opacity="0.35"/>')
    s.append(f'<ellipse cx="{cx+24}" cy="{HZ-h-38}" rx="34" ry="40" fill="url(#smoke)" filter="url(#blur)"/>')
    s.append(f'<ellipse cx="{cx+58}" cy="{HZ-h-80}" rx="44" ry="38" fill="url(#smoke)" filter="url(#blur)" opacity="0.7"/>')
    s.append(f'<circle cx="{cx}" cy="{HZ-h-3}" r="2" fill="#e05a3a" opacity="0.8"/>')

# ---------- DIREITA: cidade (servicos) ----------
blds = [(700, 52, 180), (756, 64, 250), (824, 46, 205), (874, 70, 262), (948, 54, 220), (1006, 74, 165)]
for x, w, h in blds:
    s.append(f'<rect x="{x}" y="{HZ-h}" width="{w}" height="{h}" fill="url(#bld)"/>')
    s.append(f'<line x1="{x}" y1="{HZ-h}" x2="{x+w}" y2="{HZ-h}" stroke="#c9a45c" stroke-opacity="0.3"/>')
    cols = max(2, w // 14)
    for yy in range(HZ - h + 14, HZ - 8, 16):
        for c in range(cols):
            if random.random() < 0.24:
                xx = x + 6 + c * (w - 12) / cols
                s.append(f'<rect x="{xx:.0f}" y="{yy}" width="6" height="8" fill="#e9c77d" opacity="{random.uniform(0.35,0.8):.2f}"/>')
s.append(f'<line x1="911" y1="{HZ-262}" x2="911" y2="{HZ-292}" stroke="#2a2f36" stroke-width="3"/>')
s.append(f'<circle cx="911" cy="{HZ-294}" r="3" fill="#e05a3a" opacity="0.85"/>')

# chao / reflexo
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="2" fill="#c9a45c" opacity="0.28"/>')
s.append(f'<rect x="0" y="{HZ+2}" width="{W}" height="90" fill="#0b0b0b" opacity="0.6"/>')

# ---------- linha dourada de trimestres ----------
# 12 pontos subindo levemente; o ultimo segue o modo
xs = [80 + i * 82 for i in range(12)]
base = [272, 262, 258, 246, 240, 232, 222, 216, 206, 198, 190]
last = {"down": 222, "up": 176, "flat": 189}[mode]
ys = base + [last]
path = "M" + " L".join(f"{x},{y}" for x, y in zip(xs[:-1], ys[:-1]))
s.append(f'<path d="{path}" fill="none" stroke="#c9a45c" stroke-width="7" stroke-opacity="0.22" filter="url(#glow)"/>')
s.append(f'<path d="{path}" fill="none" stroke="#c9a45c" stroke-width="2.6" stroke-opacity="0.9"/>')
for x, y in zip(xs[:-1], ys[:-1]):
    s.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#0f1622" stroke="#c9a45c" stroke-width="2"/>')
# ultimo trecho destacado
x1, y1, x2, y2 = xs[-2], ys[-2], xs[-1], ys[-1]
col = "#e9c77d"
s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="3" stroke-dasharray="7 6"/>')
s.append(f'<circle cx="{x2}" cy="{y2}" r="16" fill="#c9a45c" opacity="0.18"/>')
s.append(f'<circle cx="{x2}" cy="{y2}" r="7" fill="{col}"/>')
# marcadores verticais tenues
for x in xs:
    s.append(f'<line x1="{x}" y1="{HZ-4}" x2="{x}" y2="{HZ+6}" stroke="#c9a45c" stroke-opacity="0.35"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open(out, "w").write("\n".join(s))
print("ok", out, mode)
