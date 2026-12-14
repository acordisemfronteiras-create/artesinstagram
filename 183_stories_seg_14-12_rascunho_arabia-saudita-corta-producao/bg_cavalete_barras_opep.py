"""Fundo Stories: cavalete de bombeio no deserto + duas colunas (out. x nov.) com o degrau da queda da produção saudita."""
import math, random
random.seed(1412)
W, H = 1080, 1920
GROUND = 850
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#100f12"/><stop offset="0.22" stop-color="#1c1813"/>
 <stop offset="0.40" stop-color="#211a10"/><stop offset="0.47" stop-color="#0d0c0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.30" cy="0.40" r="0.30">
 <stop offset="0" stop-color="#e2b866" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.55"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0.08"/></linearGradient>
<linearGradient id="barold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#8f8a82" stop-opacity="0.30"/><stop offset="1" stop-color="#8f8a82" stop-opacity="0.05"/></linearGradient>
<pattern id="hatch" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
 <line x1="0" y1="0" x2="0" y2="14" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.35"/></pattern>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/>''')
# sol baixo atrás do cavalete
s.append('<rect width="100%" height="100%" fill="url(#sun)"/>')
s.append('<circle cx="330" cy="700" r="120" fill="#c9a45c" opacity="0.10"/>')
s.append('<circle cx="330" cy="700" r="78" fill="#d9b46a" opacity="0.14"/>')
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(80, 420)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')
# dunas
def dune(y0, amp, ph, col, op):
    pts = [(x, y0 - amp*math.sin(x/170+ph) - amp*0.45*math.sin(x/63+ph*2)) for x in range(0, W+20, 20)]
    d = "M0,%d " % (H) + " ".join(f"L{x},{y:.1f}" for x, y in pts) + f" L{W},{H} Z"
    s.append(f'<path d="{d}" fill="{col}" opacity="{op}"/>')
dune(800, 16, 0.4, "#2a2116", 0.85)
dune(835, 10, 2.1, "#1a1611", 1)
s.append(f'<line x1="60" y1="{GROUND}" x2="1020" y2="{GROUND}" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="2"/>')
# cavalete de bombeio (silhueta em traço dourado)
g = '#d9b46a'
px, py = 300, GROUND
# base e torre (A-frame)
s.append(f'<path d="M{px-150},{py} L{px+170},{py} L{px+170},{py-14} L{px-150},{py-14} Z" fill="#14110d" stroke="{g}" stroke-width="2.5" stroke-opacity="0.8"/>')
s.append(f'<path d="M{px-30},{py-14} L{px+20},{py-250} L{px+70},{py-14}" fill="none" stroke="{g}" stroke-width="5" stroke-linejoin="round"/>')
s.append(f'<line x1="{px-5}" y1="{py-130}" x2="{px+45}" y2="{py-130}" stroke="{g}" stroke-width="3" opacity="0.7"/>')
# viga (inclinada) com cabeça de cavalo à esquerda
ang = math.radians(-9)
cx, cy = px+20, py-258
def rot(dx, dy):
    return cx + dx*math.cos(ang) - dy*math.sin(ang), cy + dx*math.sin(ang) + dy*math.cos(ang)
b1, b2 = rot(-215, 0), rot(175, 0)
s.append(f'<line x1="{b1[0]:.0f}" y1="{b1[1]:.0f}" x2="{b2[0]:.0f}" y2="{b2[1]:.0f}" stroke="{g}" stroke-width="12" stroke-linecap="round" opacity="0.25" filter="url(#gl)"/>')
s.append(f'<line x1="{b1[0]:.0f}" y1="{b1[1]:.0f}" x2="{b2[0]:.0f}" y2="{b2[1]:.0f}" stroke="{g}" stroke-width="10" stroke-linecap="round"/>')
h1, h2, h3, h4 = rot(-215, -38), rot(-185, -38), rot(-185, 70), rot(-215, 92)
s.append(f'<path d="M{h1[0]:.0f},{h1[1]:.0f} Q{h1[0]-34:.0f},{(h1[1]+h4[1])/2:.0f} {h4[0]:.0f},{h4[1]:.0f} L{h3[0]:.0f},{h3[1]:.0f} L{h2[0]:.0f},{h2[1]:.0f} Z" fill="#14110d" stroke="{g}" stroke-width="4"/>')
# cabo até o poço
hx = h4[0]-6
s.append(f'<line x1="{hx:.0f}" y1="{h4[1]:.0f}" x2="{hx:.0f}" y2="{py-40}" stroke="{g}" stroke-width="2.5"/>')
s.append(f'<rect x="{hx-14:.0f}" y="{py-42}" width="28" height="28" fill="#14110d" stroke="{g}" stroke-width="2.5"/>')
# pitman e contrapeso
t1 = rot(150, 0)
s.append(f'<line x1="{t1[0]:.0f}" y1="{t1[1]:.0f}" x2="{px+140}" y2="{py-95}" stroke="{g}" stroke-width="4"/>')
s.append(f'<circle cx="{px+140}" cy="{py-80}" r="44" fill="#14110d" stroke="{g}" stroke-width="4"/>')
s.append(f'<circle cx="{px+140}" cy="{py-80}" r="7" fill="{g}"/>')
s.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="9" fill="#f1e1b8"/>')
# colunas out x nov (escala: 10,56 -> 400 px)
scale = 400/10.56
bw = 120
x_out, x_nov = 650, 830
h_out, h_nov = 10.56*scale, 9.30*scale
y_out, y_nov = GROUND - h_out, GROUND - h_nov
s.append(f'<rect x="{x_out}" y="{y_out:.0f}" width="{bw}" height="{h_out:.0f}" fill="url(#barold)" stroke="#8f8a82" stroke-opacity="0.6" stroke-width="2"/>')
s.append(f'<rect x="{x_nov}" y="{y_nov:.0f}" width="{bw}" height="{h_nov:.0f}" fill="url(#bar)" stroke="#e2c27e" stroke-width="2.5"/>')
# degrau da queda (hachurado) + tracejado no nível de outubro
s.append(f'<rect x="{x_nov}" y="{y_out:.0f}" width="{bw}" height="{h_out-h_nov:.0f}" fill="url(#hatch)"/>')
s.append(f'<line x1="{x_out}" y1="{y_out:.0f}" x2="{x_nov+bw+40}" y2="{y_out:.0f}" stroke="#c9a45c" stroke-width="2.5" stroke-dasharray="12 9" opacity="0.85"/>')
ax = x_nov + bw + 26
s.append(f'<line x1="{ax}" y1="{y_out+10:.0f}" x2="{ax}" y2="{y_nov-16:.0f}" stroke="#e2c27e" stroke-width="3"/>')
s.append(f'<path d="M{ax-10},{y_nov-22:.0f} L{ax},{y_nov-4:.0f} L{ax+10},{y_nov-22:.0f}" fill="none" stroke="#e2c27e" stroke-width="3"/>')
s.append(f'<circle cx="{x_nov+bw/2:.0f}" cy="{y_nov:.0f}" r="22" fill="#c9a45c" opacity="0.2"/>')
s.append(f'<circle cx="{x_nov+bw/2:.0f}" cy="{y_nov:.0f}" r="7" fill="#f1e1b8"/>')
for x, lab, col in ((x_out, "OUT", "#8f8a82"), (x_nov, "NOV", "#c9a45c")):
    s.append(f'<text x="{x+bw/2}" y="{GROUND-22}" text-anchor="middle" font-family="Inter, sans-serif" font-size="24" letter-spacing="5" fill="{col}">{lab}</text>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
