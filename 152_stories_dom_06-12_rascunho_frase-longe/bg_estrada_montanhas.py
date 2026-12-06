"""Fundo Stories de domingo: estrada reta rumo a montanhas distantes ao amanhecer (frase de Confúcio sobre pensar longe)."""
import random
random.seed(12)
W, H = 1080, 1920
HY = 700          # horizonte
VX = 560          # ponto de fuga
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1116"/><stop offset="0.2" stop-color="#18181a"/>
 <stop offset="0.33" stop-color="#2a2118"/><stop offset="0.365" stop-color="#3a2c1a"/><stop offset="0.37" stop-color="#0d0c0b"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.52" cy="0.365" r="0.36">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.40"/><stop offset="0.4" stop-color="#c9a45c" stop-opacity="0.10"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="road" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a241a"/><stop offset="1" stop-color="#121110"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.405" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0.85"/><stop offset="0.465" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#sun)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.3):.2f}"/>')
# sol nascendo atrás das montanhas, no ponto de fuga
s.append(f'<circle cx="{VX}" cy="{HY-40}" r="78" fill="#c9a45c" opacity="0.22"/>')
s.append(f'<circle cx="{VX}" cy="{HY-40}" r="46" fill="#e2c27e" opacity="0.30"/>')
# raios suaves
for a in range(-60, 61, 15):
    import math
    r = math.radians(a - 90)
    x2, y2 = VX + 330 * math.cos(r), HY - 40 + 330 * math.sin(r)
    s.append(f'<line x1="{VX}" y1="{HY-40}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#c9a45c" stroke-width="1" opacity="0.09"/>')
def ridge(base, amp, step, color, stroke=None, op=1):
    pts, x = [], -20
    while x <= W + 40:
        dip = min(1, abs(x - VX) / 260) ** 1.3   # vale no ponto de fuga, onde nasce o sol
        pts.append((x, base - (0.15 + 0.85 * dip) * random.uniform(0.45, 1) * amp))
        x += random.uniform(step * 0.6, step * 1.3)
    d = f"M-20,{HY+2} " + " ".join(f"L{x:.0f},{y:.0f}" for x, y in pts) + f" L{W+40},{HY+2} Z"
    st = f' stroke="{stroke}" stroke-width="1.4" stroke-opacity="0.55"' if stroke else ""
    s.append(f'<path d="{d}" fill="{color}" opacity="{op}"{st}/>')
ridge(HY - 15, 130, 110, "#211b14", "#c9a45c", 0.95)   # serra distante
ridge(HY - 2, 70, 80, "#16130f", "#5a4a30")              # serra próxima
ridge(HY + 2, 30, 60, "#0f0e0c")
# planície
s.append(f'<rect x="0" y="{HY}" width="{W}" height="240" fill="#0d0c0b"/>')
s.append(f'<line x1="0" y1="{HY}" x2="{W}" y2="{HY}" stroke="#c9a45c" stroke-width="1.2" opacity="0.35"/>')
# estrada em perspectiva
BOT = 900
s.append(f'<path d="M{VX-6},{HY} L{VX+6},{HY} L{VX+420},{BOT} L{VX-420},{BOT} Z" fill="url(#road)"/>')
s.append(f'<path d="M{VX-6},{HY} L{VX-420},{BOT}" stroke="#c9a45c" stroke-width="2" opacity="0.55"/>')
s.append(f'<path d="M{VX+6},{HY} L{VX+420},{BOT}" stroke="#c9a45c" stroke-width="2" opacity="0.55"/>')
# faixa central tracejada, encolhendo com a distância
t = 0.0
while t < 1:
    t2 = t + 0.035 + t * 0.10
    y1, y2 = HY + (BOT - HY) * t, HY + (BOT - HY) * min(t2, 1)
    w1, w2 = 1 + 9 * t, 1 + 9 * min(t2, 1)
    s.append(f'<path d="M{VX-w1/2:.1f},{y1:.1f} L{VX+w1/2:.1f},{y1:.1f} L{VX+w2/2:.1f},{y2:.1f} L{VX-w2/2:.1f},{y2:.1f} Z" fill="#e2c27e" opacity="{0.35+0.4*t:.2f}"/>')
    t = t2 + 0.03 + t * 0.10
# campos/linhas de plantio nas laterais
for i in range(1, 9):
    f = i / 9
    y = HY + (BOT - HY) * f ** 1.6
    xl = VX - 6 - 414 * ((y - HY) / (BOT - HY))
    xr = VX + 6 + 414 * ((y - HY) / (BOT - HY))
    s.append(f'<line x1="0" y1="{y:.0f}" x2="{xl-10:.0f}" y2="{y:.0f}" stroke="#8f8a82" stroke-width="1" opacity="{0.08+0.06*f:.2f}"/>')
    s.append(f'<line x1="{xr+10:.0f}" y1="{y:.0f}" x2="{W}" y2="{y:.0f}" stroke="#8f8a82" stroke-width="1" opacity="{0.08+0.06*f:.2f}"/>')
# postes ao longo da estrada (perspectiva)
for t in (0.18, 0.38, 0.66, 1.0):
    y = HY + (BOT - HY) * t * 0.92
    x = VX + 30 + 470 * t * 0.92
    h = 22 + 150 * t
    s.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x:.0f}" y2="{y-h:.0f}" stroke="#2e271c" stroke-width="{1.5+3*t:.1f}"/>')
    s.append(f'<line x1="{x-6-14*t:.0f}" y1="{y-h+6:.0f}" x2="{x+6+14*t:.0f}" y2="{y-h+6:.0f}" stroke="#2e271c" stroke-width="{1+2*t:.1f}"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
