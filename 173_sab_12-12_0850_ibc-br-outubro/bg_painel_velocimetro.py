"""Fundo: painel/velocímetro da economia sobre um horizonte industrial e uma rodovia ao entardecer.
Tema: IBC-Br de outubro, atividade perdendo fôlego."""
import math, random
from pathlib import Path

random.seed(1212)
W, H = 1080, 1350
HZ = 432                     # linha do horizonte
CX, CY, R = 540, 440, 292    # mostrador

s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0d131c"/>
  <stop offset="0.20" stop-color="#151d29"/>
  <stop offset="0.29" stop-color="#2a2a2b"/>
  <stop offset="0.32" stop-color="#4a3724"/>
  <stop offset="0.335" stop-color="#1a1510"/>
  <stop offset="0.45" stop-color="#0b0b0b"/>
  <stop offset="1" stop-color="#0a0a0a"/>
 </linearGradient>
 <radialGradient id="sun" cx="0.5" cy="0.32" r="0.42">
  <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/>
  <stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.08"/>
  <stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
 </radialGradient>
 <radialGradient id="dial" cx="0.5" cy="1" r="1">
  <stop offset="0" stop-color="#0a0c10" stop-opacity="0.92"/>
  <stop offset="0.75" stop-color="#121820" stop-opacity="0.78"/>
  <stop offset="1" stop-color="#1c2430" stop-opacity="0.70"/>
 </radialGradient>
 <linearGradient id="goldArc" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#7a6235"/>
  <stop offset="1" stop-color="#e3c27e"/>
 </linearGradient>
 <linearGradient id="road" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#1a1a1c"/>
  <stop offset="1" stop-color="#0a0a0a"/>
 </linearGradient>
 <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.30"/>
  <stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
  <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/>
  <stop offset="0.39" stop-color="#0a0a0a" stop-opacity="0.75"/>
  <stop offset="0.44" stop-color="#0a0a0a" stop-opacity="1"/>
  <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
 </linearGradient>
 <radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
  <stop offset="0.55" stop-color="#000" stop-opacity="0"/>
  <stop offset="1" stop-color="#000" stop-opacity="0.6"/>
 </radialGradient>
 <filter id="blur"><feGaussianBlur stdDeviation="3"/></filter>
 <filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
 <filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
  <feColorMatrix type="saturate" values="0"/>
  <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
 </filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>
<rect width="100%" height="100%" fill="url(#sun)"/>''')

# estrelas discretas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 260)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.5,1.3):.1f}" fill="#efe6d6" opacity="{random.uniform(.12,.45):.2f}"/>')

# ---- horizonte distante: galpões, chaminés, silos, torres ----
def far_skyline(base, color, hmin, hmax, seed):
    rnd = random.Random(seed)
    pts = [(0, base)]
    x = 0
    while x < W:
        kind = rnd.random()
        w = rnd.randint(30, 80)
        h = rnd.randint(hmin, hmax)
        if kind < 0.25:   # galpão com telhado dente-de-serra
            teeth = max(2, w // 18)
            tw = w / teeth
            for i in range(teeth):
                pts += [(x + i*tw, base - h), (x + (i+1)*tw, base - h - 9)]
            pts += [(x + w, base - h)]
        else:
            pts += [(x, base - h), (x + w, base - h)]
        x += w
    pts += [(W, base), (W, base + 40), (0, base + 40)]
    return '<polygon fill="%s" points="%s"/>' % (color, " ".join(f"{a:.0f},{b:.0f}" for a, b in pts))

s.append(far_skyline(HZ - 4, "#16161a", 10, 40, 3))
s.append(far_skyline(HZ + 2, "#0d0e11", 6, 26, 9))

# chaminés com fumaça tênue (dos dois lados, fora do mostrador)
for cx_, h_ in [(70, 120), (112, 92), (196, 140), (884, 130), (930, 104), (1010, 150)]:
    s.append(f'<rect x="{cx_-7}" y="{HZ-h_}" width="14" height="{h_}" fill="#0f1013"/>')
    s.append(f'<rect x="{cx_-9}" y="{HZ-h_}" width="18" height="5" fill="#1d1e22"/>')
    s.append(f'<circle cx="{cx_}" cy="{HZ-h_-6}" r="2.2" fill="#c9a45c" opacity="0.8"/>')
    for k in range(5):
        s.append(f'<circle cx="{cx_ + 10 + k*16:.0f}" cy="{HZ-h_-20 - k*14:.0f}" r="{10 + k*6}" '
                 f'fill="#6a6660" opacity="{0.09 - k*0.014:.3f}" filter="url(#blur)"/>')

# silos (aceno ao agro) à esquerda e direita
for sx, sh in [(270, 96), (300, 110), (770, 104), (802, 88)]:
    s.append(f'<rect x="{sx-14}" y="{HZ-sh}" width="28" height="{sh}" fill="#121318"/>')
    s.append(f'<path d="M{sx-14},{HZ-sh} Q{sx},{HZ-sh-20} {sx+14},{HZ-sh} Z" fill="#17181d"/>')
    for yy in range(HZ - sh + 12, HZ, 14):
        s.append(f'<line x1="{sx-14}" y1="{yy}" x2="{sx+14}" y2="{yy}" stroke="#23242a" stroke-width="1"/>')

# janelinhas acesas nos galpões
for _ in range(60):
    x = random.choice([random.uniform(0, 250), random.uniform(830, W)])
    y = random.uniform(HZ - 30, HZ - 6)
    s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="3" height="2" fill="#c9a45c" opacity="{random.uniform(.25,.7):.2f}"/>')

# ---- rodovia em perspectiva com rastros de luz ----
vx = CX
s.append(f'<polygon fill="url(#road)" points="{vx-6},{HZ+4} {vx+6},{HZ+4} {vx+520},{HZ+170} {vx-520},{HZ+170}"/>')
for side in (-1, 1):
    s.append(f'<line x1="{vx+side*6}" y1="{HZ+4}" x2="{vx+side*520}" y2="{HZ+170}" stroke="#3a3833" stroke-width="2"/>')
# faixas centrais tracejadas
for i in range(9):
    t0 = (i / 9) ** 1.7; t1 = ((i + 0.45) / 9) ** 1.7
    y0, y1 = HZ + 4 + t0 * 166, HZ + 4 + t1 * 166
    s.append(f'<line x1="{vx}" y1="{y0:.1f}" x2="{vx}" y2="{y1:.1f}" stroke="#8f8a82" stroke-opacity="0.35" stroke-width="{1+t1*5:.1f}"/>')
# rastros: faróis (claro) de um lado, lanternas (dourado/âmbar) do outro
for lane, col, op in [(-0.55, "#efe6d6", 0.55), (-0.30, "#efe6d6", 0.40), (0.30, "#c9a45c", 0.65), (0.58, "#b0703a", 0.55)]:
    x1 = vx + lane * 12; x2 = vx + lane * 980
    s.append(f'<line x1="{x1:.0f}" y1="{HZ+6}" x2="{x2:.0f}" y2="{HZ+170}" stroke="{col}" stroke-opacity="{op}" stroke-width="2.4" filter="url(#soft)"/>')
    s.append(f'<line x1="{x1:.0f}" y1="{HZ+6}" x2="{x2:.0f}" y2="{HZ+170}" stroke="{col}" stroke-opacity="{op*0.35}" stroke-width="9" filter="url(#blur)"/>')

# ---- mostrador (velocímetro) ----
def pol(ang_deg, r):
    a = math.radians(ang_deg)
    return CX + r * math.cos(a), CY - r * math.sin(a)

def arc(r, a0, a1):
    x0, y0 = pol(a0, r); x1, y1 = pol(a1, r)
    large = 1 if abs(a0 - a1) > 180 else 0
    return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 {large} 1 {x1:.1f},{y1:.1f}"

# corpo do mostrador (semicírculo vítreo)
x0, y0 = pol(180, R + 18); x1, y1 = pol(0, R + 18)
s.append(f'<path d="M{x0:.1f},{CY} A{R+18},{R+18} 0 0 1 {x1:.1f},{CY} Z" fill="url(#dial)"/>')
s.append(f'<path d="{arc(R+18,180,0)}" fill="none" stroke="#2f3540" stroke-width="2"/>')
s.append(f'<path d="{arc(R+26,180,0)}" fill="none" stroke="#c9a45c" stroke-opacity="0.22" stroke-width="1"/>')

# trilha do arco e faixas
s.append(f'<path d="{arc(R-20,176,4)}" fill="none" stroke="#262a31" stroke-width="16" stroke-linecap="round"/>')
s.append(f'<path d="{arc(R-20,176,100)}" fill="none" stroke="url(#goldArc)" stroke-width="16" stroke-linecap="round" opacity="0.9"/>')
s.append(f'<path d="{arc(R-20,176,100)}" fill="none" stroke="#c9a45c" stroke-width="30" opacity="0.10" filter="url(#blur)"/>')

# marcações
for i in range(0, 41):
    ang = 176 - i * (172 / 40)
    major = i % 5 == 0
    r_out = R - 40
    r_in = r_out - (26 if major else 12)
    xa, ya = pol(ang, r_out); xb, yb = pol(ang, r_in)
    col = "#c9a45c" if ang >= 100 else "#6b6860"
    s.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" stroke="{col}" stroke-width="{3 if major else 1.4}" stroke-opacity="{0.95 if major else 0.6}"/>')

# arco interno fino e mini-escala decorativa
s.append(f'<path d="{arc(R-110,176,4)}" fill="none" stroke="#3a3f48" stroke-width="1.2" stroke-dasharray="2 7"/>')
s.append(f'<path d="{arc(R-150,176,4)}" fill="none" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="1"/>')

# ponteiro: parado logo após a metade esquerda (perdendo fôlego)
NA = 100
tipx, tipy = pol(NA, R - 52)
bl = pol(NA + 90, 10); br = pol(NA - 90, 10); tail = pol(NA + 180, 40)
s.append(f'<polygon points="{tipx:.1f},{tipy:.1f} {bl[0]:.1f},{bl[1]:.1f} {tail[0]:.1f},{tail[1]:.1f} {br[0]:.1f},{br[1]:.1f}" fill="#000" opacity="0.5" transform="translate(4,5)" filter="url(#soft)"/>')
s.append(f'<polygon points="{tipx:.1f},{tipy:.1f} {bl[0]:.1f},{bl[1]:.1f} {tail[0]:.1f},{tail[1]:.1f} {br[0]:.1f},{br[1]:.1f}" fill="#e3c27e"/>')
s.append(f'<line x1="{CX}" y1="{CY}" x2="{tipx:.1f}" y2="{tipy:.1f}" stroke="#fff3d6" stroke-opacity="0.55" stroke-width="1.2"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="26" fill="#14171c" stroke="#c9a45c" stroke-width="2"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="9" fill="#c9a45c"/>')

# pequeno visor digital com linha de atividade (sem números)
vx0, vy0, vw, vh = CX + 46, CY - 128, 150, 52
s.append(f'<rect x="{vx0}" y="{vy0}" width="{vw}" height="{vh}" rx="6" fill="#07090c" stroke="#2f3540"/>')
pts = []
vals = [0.55, 0.62, 0.58, 0.70, 0.66, 0.60, 0.52, 0.47, 0.45, 0.48, 0.42, 0.44]
for i, v in enumerate(vals):
    pts.append(f"{vx0 + 12 + i*(vw-24)/(len(vals)-1):.1f},{vy0 + vh - 8 - v*(vh-18):.1f}")
s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#c9a45c" stroke-width="2.2" stroke-linejoin="round"/>')
lx, ly = pts[-1].split(",")
s.append(f'<circle cx="{lx}" cy="{ly}" r="3.5" fill="#e3c27e"/>')

# camadas finais
s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)" opacity="0.9"/>')
s.append('</svg>')

Path("bg.svg").write_text("\n".join(s))
print("bg.svg ok")
