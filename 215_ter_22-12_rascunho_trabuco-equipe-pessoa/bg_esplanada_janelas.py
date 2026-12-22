"""Fundo: blocos de ministério da Esplanada em perspectiva, ao anoitecer,
com algumas janelas acesas em dourado (equipe sendo montada)."""
import random
from pathlib import Path
random.seed(2212)
W, H = 1080, 1350
HZ = 440  # horizonte / chão dos prédios

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1622"/><stop offset="0.20" stop-color="#18212e"/>
 <stop offset="0.30" stop-color="#2b2a2a"/><stop offset="0.335" stop-color="#4a3824"/>
 <stop offset="0.36" stop-color="#1a1714"/><stop offset="0.5" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.18" cy="0.325" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="face" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1c232d"/><stop offset="1" stop-color="#0e1116"/></linearGradient>
<linearGradient id="side" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#0b0d11"/><stop offset="1" stop-color="#161b22"/></linearGradient>
<linearGradient id="lawn" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#15170f"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.31" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.39" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.45" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.85">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>''')

# estrelas discretas
for _ in range(40):
    x, y = random.uniform(0, W), random.uniform(130, 300)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.3):.1f}" fill="#d9cdb4" opacity="{random.uniform(.15,.45):.2f}"/>')

# cúpulas e torres do Congresso, ao fundo à esquerda, bem discretas
cx = 150
s.append(f'<g opacity="0.55" fill="#12161c">'
         f'<rect x="{cx-10}" y="{HZ-150}" width="14" height="128"/><rect x="{cx+10}" y="{HZ-150}" width="14" height="128"/>'
         f'<rect x="{cx-12}" y="{HZ-92}" width="38" height="6"/>'
         f'<rect x="40" y="{HZ-24}" width="260" height="10"/>'
         f'<path d="M70 {HZ-24} Q105 {HZ-58} 140 {HZ-24} Z"/>'
         f'<path d="M190 {HZ-34} Q225 {HZ-6} 260 {HZ-34} Z"/></g>')

# linha de prédios de ministério em perspectiva (ponto de fuga à esquerda)
VPX, VPY = 120, HZ - 40
def P(x, y, t):
    """interpola ponto rumo ao ponto de fuga (t=0 perto, 1 no ponto)."""
    return x + (VPX - x) * t, y + (VPY - y) * t

# bloco próximo: face lateral longa recuando + face frontal curta à direita
def bloco(xr, yt, yb, width_t0, width_t1, floors, cols, lit, front_w):
    # face lateral (longa) entre t0 e t1
    xa, ya_t = P(xr, yt, width_t0); xa2, ya_b = P(xr, yb, width_t0)
    xb, yb_t = P(xr, yt, width_t1); xb2, yb_b = P(xr, yb, width_t1)
    s.append(f'<polygon points="{xa:.1f},{ya_t:.1f} {xb:.1f},{yb_t:.1f} {xb2:.1f},{yb_b:.1f} {xa2:.1f},{ya_b:.1f}" fill="url(#face)" stroke="#2a2f37" stroke-width="1"/>')
    # janelas
    for c in range(cols):
        t0 = width_t0 + (width_t1 - width_t0) * (c + .12) / cols
        t1 = width_t0 + (width_t1 - width_t0) * (c + .88) / cols
        for f in range(floors):
            fy0 = yt + (yb - yt) * (f + .18) / floors
            fy1 = yt + (yb - yt) * (f + .80) / floors
            p1 = P(xr, fy0, t0); p2 = P(xr, fy0, t1); p3 = P(xr, fy1, t1); p4 = P(xr, fy1, t0)
            on = (c, f) in lit
            col = "#e0b867" if on else random.choice(["#1f2833", "#222c38", "#1a222c", "#263241"])
            op = 0.95 if on else random.uniform(.55, .9)
            pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in (p1, p2, p3, p4))
            if on:
                s.append(f'<polygon points="{pts}" fill="#c9a45c" opacity="0.55" filter="url(#glow)"/>')
            s.append(f'<polygon points="{pts}" fill="{col}" opacity="{op:.2f}"/>')
    # face frontal (empena)
    if front_w:
        s.append(f'<polygon points="{xa:.1f},{ya_t:.1f} {xa+front_w:.1f},{ya_t+6:.1f} {xa2+front_w:.1f},{ya_b:.1f} {xa2:.1f},{ya_b:.1f}" fill="url(#side)" stroke="#2a2f37" stroke-width="1"/>')
    # cobertura
    s.append(f'<line x1="{xa:.1f}" y1="{ya_t-4:.1f}" x2="{xb:.1f}" y2="{yb_t-2:.1f}" stroke="#3a3f47" stroke-width="3"/>')
    # pilotis
    for k in range(14):
        t = width_t0 + (width_t1 - width_t0) * k / 13
        x1, y1 = P(xr, yb, t); x2, y2 = P(xr, yb + 26, t)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#20252c" stroke-width="{max(1.2, 4*(1-t)):.1f}"/>')

# blocos mais distantes primeiro
lit_far = {(1, 2), (3, 5)}
bloco(940, HZ - 250, HZ - 26, 0.72, 0.86, 10, 6, lit_far, 0)
bloco(940, HZ - 250, HZ - 26, 0.50, 0.68, 10, 8, {(2, 3), (6, 1)}, 0)
# bloco principal (Fazenda imaginária), mais perto
lit_main = {(1, 2), (4, 2), (7, 2), (2, 5), (9, 4), (5, 7), (11, 3)}
bloco(1010, HZ - 300, HZ - 26, 0.00, 0.45, 10, 14, lit_main, 70)

# chão / gramado e espelho d'água
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#lawn)"/>')
s.append(f'<polygon points="0,{HZ+18} {W},{HZ+6} {W},{HZ+22} 0,{HZ+40}" fill="#c9a45c" opacity="0.04"/>')
# reflexos dourados no espelho d'água
for _ in range(18):
    x = random.uniform(380, 1000); y = random.uniform(HZ + 10, HZ + 34)
    s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{random.uniform(8,26):.0f}" height="1.5" fill="#e0b867" opacity="{random.uniform(.15,.4):.2f}"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path("bg.svg").write_text("\n".join(s))
print("bg.svg ok")
