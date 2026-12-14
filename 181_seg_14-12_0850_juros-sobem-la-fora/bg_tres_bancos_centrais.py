"""Fundo: três bancos centrais (Europa, Reino Unido, Japão) sob um globo, com setas de alta."""
import math, random
random.seed(14)
W, H = 1080, 1350
HZ = 440  # horizonte

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1722"/><stop offset="0.24" stop-color="#18222f"/>
 <stop offset="0.31" stop-color="#2b2a27"/><stop offset="0.335" stop-color="#3b2f20"/>
 <stop offset="0.40" stop-color="#0d0d0d"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.30" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="globe" cx="0.42" cy="0.35" r="0.7">
 <stop offset="0" stop-color="#2a3647" stop-opacity="0.55"/><stop offset="1" stop-color="#0f1620" stop-opacity="0.15"/></radialGradient>
<clipPath id="gclip"><circle cx="540" cy="545" r="400"/></clipPath>
<linearGradient id="stone" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2d33"/><stop offset="1" stop-color="#14161a"/></linearGradient>
<linearGradient id="stoneL" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1c1f24"/><stop offset="0.5" stop-color="#30343b"/><stop offset="1" stop-color="#16181c"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0.05"/><stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

# estrelas
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(0.6,1.6):.2f}" fill="#efe6d6" opacity="{random.uniform(0.15,0.55):.2f}"/>')

# globo (meridianos e paralelos), metade de cima
cx, cy, R = 540, 545, 400
s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#globe)" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.6"/>')
s.append('<g clip-path="url(#gclip)" fill="none" stroke="#c9a45c" stroke-opacity="0.16" stroke-width="1.1">')
tilt = 0.28
for lat in range(-75, 90, 15):
    ry = R * math.cos(math.radians(lat))
    y = cy - R * math.sin(math.radians(lat)) * math.cos(tilt)
    s.append(f'<ellipse cx="{cx}" cy="{y:.1f}" rx="{ry:.1f}" ry="{ry*math.sin(tilt):.1f}"/>')
for lon in range(0, 180, 20):
    rx = R * abs(math.cos(math.radians(lon)))
    s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.1f}" ry="{R}"/>')
s.append('</g>')
# pontos-cidade no globo (luzes)
for (px, py) in [(380, 230), (452, 205), (760, 246), (300, 300), (650, 196), (700, 300)]:
    s.append(f'<circle cx="{px}" cy="{py}" r="9" fill="#c9a45c" opacity="0.18" filter="url(#blur)"/>')
    s.append(f'<circle cx="{px}" cy="{py}" r="2.6" fill="#e8cf96" opacity="0.85"/>')
# arcos de conexão
s.append('<g fill="none" stroke="#c9a45c" stroke-width="1.4" stroke-opacity="0.45" stroke-dasharray="4 7">')
s.append('<path d="M380 230 Q 416 180 452 205"/><path d="M452 205 Q 600 150 760 246"/><path d="M300 300 Q 500 220 700 300"/>')
s.append('</g>')

# cidade distante
pts = [(0, HZ)]; x = 0
while x < W:
    h = random.choice([10, 16, 22, 34, 14, 40, 26]); w = random.randint(24, 60)
    pts += [(x, HZ - h), (x + w, HZ - h)]; x += w
pts += [(W, HZ), (W, HZ + 80), (0, HZ + 80)]
s.append('<polygon fill="#11151b" opacity="0.9" points="' + " ".join(f"{a:.0f},{b:.0f}" for a, b in pts) + '"/>')
for _ in range(60):
    x = random.uniform(0, W); y = random.uniform(HZ - 34, HZ - 4)
    s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="3" height="4" fill="#c9a45c" opacity="{random.uniform(0.15,0.45):.2f}"/>')

def columns(x0, x1, ytop, ybot, n, cw):
    out = []
    step = (x1 - x0 - cw) / (n - 1)
    for i in range(n):
        x = x0 + i * step
        out.append(f'<rect x="{x:.1f}" y="{ytop}" width="{cw}" height="{ybot-ytop}" fill="url(#stoneL)"/>')
        out.append(f'<rect x="{x-3:.1f}" y="{ytop}" width="{cw+6}" height="6" fill="#3a3e45"/>')
        out.append(f'<line x1="{x+cw*0.35:.1f}" y1="{ytop+6}" x2="{x+cw*0.35:.1f}" y2="{ybot}" stroke="#4a4f57" stroke-width="1" opacity="0.6"/>')
    return out

def windows_glow(x0, x1, y0, y1, n):
    out = []
    step = (x1 - x0) / n
    for i in range(n):
        x = x0 + i * step + step * 0.25
        out.append(f'<rect x="{x:.1f}" y="{y0}" width="{step*0.5:.1f}" height="{y1-y0}" fill="#c9a45c" opacity="{random.uniform(0.18,0.38):.2f}"/>')
    return out

def arrow_up(x, y, size=34):
    return (f'<g transform="translate({x},{y})">'
            f'<circle r="{size*0.95}" fill="#c9a45c" opacity="0.10" filter="url(#blur)"/>'
            f'<path d="M0 {-size*0.6} L {size*0.45} {-size*0.05} L {size*0.17} {-size*0.05} L {size*0.17} {size*0.55} L {-size*0.17} {size*0.55} L {-size*0.17} {-size*0.05} L {-size*0.45} {-size*0.05} Z" fill="#c9a45c"/></g>')

base = HZ + 8
# --- prédio 1 (esquerda): templo com frontão
L0, L1 = 70, 350
s.append(f'<rect x="{L0-14}" y="{base-12}" width="{L1-L0+28}" height="12" fill="#2a2d33"/>')
s.append(f'<rect x="{L0-24}" y="{base}" width="{L1-L0+48}" height="10" fill="#1d2025"/>')
s += windows_glow(L0 + 10, L1 - 10, 330, base - 14, 6)
s += columns(L0 + 6, L1 - 6, 322, base - 12, 7, 20)
s.append(f'<rect x="{L0-8}" y="300" width="{L1-L0+16}" height="22" fill="url(#stone)"/>')
s.append(f'<polygon points="{L0-16},300 {(L0+L1)/2},236 {L1+16},300" fill="#23262c" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.5"/>')
s.append(f'<polygon points="{L0+20},294 {(L0+L1)/2},248 {L1-20},294" fill="none" stroke="#c9a45c" stroke-opacity="0.22" stroke-width="1"/>')
s.append(arrow_up((L0 + L1) / 2, 196))

# --- prédio 2 (centro): cúpula
C0, C1 = 410, 670; cx2 = (C0 + C1) / 2
s.append(f'<rect x="{C0-16}" y="{base}" width="{C1-C0+32}" height="10" fill="#1d2025"/>')
s.append(f'<rect x="{C0}" y="300" width="{C1-C0}" height="{base-300}" fill="url(#stone)"/>')
s += windows_glow(C0 + 14, C1 - 14, 318, 352, 7)
s += windows_glow(C0 + 14, C1 - 14, 372, base - 10, 7)
s.append(f'<rect x="{C0-8}" y="290" width="{C1-C0+16}" height="12" fill="#30343b"/>')
s.append(f'<rect x="{cx2-80}" y="246" width="160" height="44" fill="url(#stoneL)"/>')
for i in range(9):
    x = cx2 - 72 + i * 18
    s.append(f'<rect x="{x:.0f}" y="252" width="6" height="36" fill="#14161a"/>')
s.append(f'<path d="M{cx2-86} 248 A 86 74 0 0 1 {cx2+86} 248 Z" fill="#262a30" stroke="#c9a45c" stroke-opacity="0.4" stroke-width="1.5"/>')
for k in (-50, -20, 20, 50):
    s.append(f'<path d="M{cx2+k} 248 Q {cx2+k*0.55} 196 {cx2} 175" fill="none" stroke="#c9a45c" stroke-opacity="0.2" stroke-width="1"/>')
s.append(f'<rect x="{cx2-9}" y="160" width="18" height="18" fill="#30343b"/>')
s.append(arrow_up(cx2, 134, 28))

# --- prédio 3 (direita): telhados sobrepostos em curva
R0, R1 = 730, 1010; cx3 = (R0 + R1) / 2
s.append(f'<rect x="{R0-16}" y="{base}" width="{R1-R0+32}" height="10" fill="#1d2025"/>')
s.append(f'<rect x="{R0+14}" y="352" width="{R1-R0-28}" height="{base-352}" fill="url(#stone)"/>')
s += windows_glow(R0 + 26, R1 - 26, 368, base - 10, 7)
def roof(y, half, h):
    return (f'<path d="M{cx3-half-26} {y} Q {cx3-half} {y-6} {cx3-half+18} {y-h} L {cx3+half-18} {y-h} '
            f'Q {cx3+half} {y-6} {cx3+half+26} {y} Z" fill="#23262c" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.5"/>')
s.append(roof(354, 150, 22))
s.append(f'<rect x="{cx3-110}" y="300" width="220" height="34" fill="url(#stone)"/>')
s += windows_glow(cx3 - 100, cx3 + 100, 308, 328, 6)
s.append(roof(302, 120, 20))
s.append(f'<rect x="{cx3-70}" y="258" width="140" height="26" fill="url(#stone)"/>')
s.append(roof(260, 86, 18))
s.append(arrow_up(cx3, 206))

# linha dourada de alta ligando os três
s.append('<path d="M 40 410 C 200 400 220 330 340 318 S 520 250 600 232 S 820 210 1040 150" fill="none" stroke="#c9a45c" stroke-width="2.2" opacity="0.55"/>')

# reflexo/chão
s.append(f'<rect x="0" y="{base+10}" width="{W}" height="120" fill="#0c0d10"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open('bg.svg', 'w').write("\n".join(s))
print('ok')
