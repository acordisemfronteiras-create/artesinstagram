import random, sys, math
from pathlib import Path
random.seed(30)
W, H = 1080, 1350
HZ = 430  # horizonte
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#10151d"/><stop offset="0.22" stop-color="#1a1f27"/>
 <stop offset="0.30" stop-color="#2d2620"/><stop offset="0.34" stop-color="#14110e"/>
 <stop offset="0.45" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.62" cy="0.30" r="0.45">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="smoke" x1="0" y1="1" x2="0" y2="0">
 <stop offset="0" stop-color="#9aa3ad" stop-opacity="0.22"/><stop offset="1" stop-color="#9aa3ad" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.28" stop-color="#0a0a0a" stop-opacity="0.04"/><stop offset="0.36" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.42" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.65"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')

# --- gráfico do PMI no céu: linha oscilando em torno de 50 e terminando abaixo ---
gx0, gx1 = 120, 960
y50 = 190
s.append(f'<line x1="{gx0}" y1="{y50}" x2="{gx1}" y2="{y50}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="1.4" stroke-dasharray="7 9"/>')
s.append(f'<text x="{gx1+8}" y="{y50+6}" font-family="Georgia,serif" font-size="20" fill="#c9a45c" fill-opacity="0.6">50</text>')
vals = [49.5,49.2,49.0,49.3,49.8,50.3,49.7,49.4,49.1,49.5,49.8,49.6,50.1,49.3,49.4]
pts = []
for i, v in enumerate(vals):
    x = gx0 + (gx1 - gx0) * i / (len(vals) - 1)
    y = y50 - (v - 50) * 70
    pts.append((x, y))
path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
area = path + f" L{gx1},{HZ-120} L{gx0},{HZ-120} Z"
s.append(f'<path d="{area}" fill="#c9a45c" fill-opacity="0.04"/>')
s.append(f'<path d="{path}" fill="none" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="7" filter="url(#soft)"/>')
s.append(f'<path d="{path}" fill="none" stroke="#c9a45c" stroke-opacity="0.6" stroke-width="2" stroke-linejoin="round"/>')
lx, ly = pts[-1]
s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="16" fill="#c9a45c" fill-opacity="0.15"/>')
s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="6" fill="#c9a45c"/>')
# grade vertical tênue
for i in range(len(vals)):
    x = gx0 + (gx1 - gx0) * i / (len(vals) - 1)
    s.append(f'<line x1="{x:.1f}" y1="{y50-80}" x2="{x:.1f}" y2="{y50+90}" stroke="#8796a8" stroke-opacity="0.05"/>')

# --- skyline distante ---
p = [(0, HZ)]; x = 0
while x < W:
    h = random.choice([20, 34, 48, 26, 60, 40, 14]); w = random.randint(26, 60)
    p += [(x, HZ - 40 - h), (x + w, HZ - 40 - h)]; x += w
p += [(W, HZ), (0, HZ)]
s.append('<polygon fill="#0c0f13" points="' + " ".join(f"{a},{b}" for a, b in p) + '"/>')

# --- chaminés com fumaça ---
for cx, top, wd in ((215, 250, 26), (262, 280, 20), (812, 238, 28), (866, 292, 18)):
    s.append(f'<polygon fill="#15191f" points="{cx-wd/2},{HZ-30} {cx-wd/2+3},{top} {cx+wd/2-3},{top} {cx+wd/2},{HZ-30}"/>')
    for k in (18, 40):
        s.append(f'<rect x="{cx-wd/2+3}" y="{top+k}" width="{wd-6}" height="4" fill="#c9a45c" fill-opacity="0.22"/>')
    s.append(f'<circle cx="{cx}" cy="{top-4}" r="2.4" fill="#e05a3a" fill-opacity="0.8"/>')
    d = f"M{cx-wd/2+4},{top} C{cx-30},{top-60} {cx+50},{top-90} {cx+110},{top-150} L{cx+170},{top-140} C{cx+90},{top-80} {cx+30},{top-40} {cx+wd/2-4},{top} Z"
    s.append(f'<path d="{d}" fill="url(#smoke)" filter="url(#blur)"/>')

# --- galpões com telhado shed (dente de serra) ---
def shed(x0, x1, base, h, teeth, tone):
    tw = (x1 - x0) / teeth
    pts = [(x0, base), (x0, base - h)]
    for t in range(teeth):
        a = x0 + t * tw
        pts += [(a, base - h), (a + tw * 0.25, base - h - 30), (a + tw, base - h)]
    pts += [(x1, base)]
    s.append(f'<polygon fill="{tone}" points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '"/>')
    for t in range(teeth):  # vidros do shed acesos
        a = x0 + t * tw
        s.append(f'<polygon fill="#e3b96a" fill-opacity="{random.uniform(0.18,0.42):.2f}" points="{a+2:.1f},{base-h-2:.1f} {a+tw*0.25:.1f},{base-h-27:.1f} {a+tw*0.25+2:.1f},{base-h-2:.1f}"/>')
    s.append(f'<line x1="{x0}" y1="{base-h}" x2="{x1}" y2="{base-h}" stroke="#c9a45c" stroke-opacity="0.22"/>')
    # janelas na fachada
    y = base - h + 18
    while y < base - 14:
        xx = x0 + 12
        while xx < x1 - 20:
            if random.random() < 0.38:
                s.append(f'<rect x="{xx:.1f}" y="{y:.1f}" width="14" height="8" fill="#e3b96a" fill-opacity="{random.uniform(0.12,0.38):.2f}"/>')
            xx += 24
        y += 20
shed(60, 470, HZ - 18, 78, 7, "#101317")
shed(560, 1020, HZ - 18, 92, 8, "#111418")
shed(380, 690, HZ - 6, 54, 5, "#0d1014")

# --- pilhas de contêineres e esteira ---
cols = ["#3a2a22", "#23303a", "#2c2a22", "#1f2a24", "#33261f"]
for i in range(9):
    for j in range(random.randint(1, 3)):
        x = 30 + i * 38; y = HZ + 2 - (j + 1) * 20
        if x > 360: break
        s.append(f'<rect x="{x}" y="{y}" width="36" height="19" fill="{random.choice(cols)}" stroke="#0a0a0a" stroke-width="1"/>')
        s.append(f'<line x1="{x+12}" y1="{y+3}" x2="{x+12}" y2="{y+16}" stroke="#000" stroke-opacity="0.3"/>')
# esteira inclinada
s.append(f'<line x1="700" y1="{HZ-10}" x2="860" y2="{HZ-120}" stroke="#2a3038" stroke-width="9"/>')
s.append(f'<line x1="700" y1="{HZ-10}" x2="860" y2="{HZ-120}" stroke="#c9a45c" stroke-opacity="0.3" stroke-width="1.2" stroke-dasharray="4 10"/>')

# --- trilho com vagões ---
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="70" fill="#08090b"/>')
s.append(f'<line x1="0" y1="{HZ+20}" x2="{W}" y2="{HZ+20}" stroke="#c9a45c" stroke-opacity="0.2"/>')
for k in range(11):
    x = 420 + k * 58
    s.append(f'<rect x="{x}" y="{HZ+2}" width="52" height="16" rx="2" fill="#161a1f"/>')
    s.append(f'<circle cx="{x+12}" cy="{HZ+19}" r="3" fill="#2a3038"/><circle cx="{x+40}" cy="{HZ+19}" r="3" fill="#2a3038"/>')
s.append(f'<rect x="0" y="{HZ+2}" width="{W}" height="22" fill="#d9ad62" fill-opacity="0.05" filter="url(#soft)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
