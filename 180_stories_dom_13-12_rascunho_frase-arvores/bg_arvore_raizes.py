"""Fundo Stories de domingo 13/12/2026: árvore frondosa com raízes à mostra e uma muda ao lado, ao entardecer
(frase sobre plantar árvores que servirão à próxima geração)."""
import random, math
random.seed(13)
W, H = 1080, 1920
GY = 730  # linha do chão
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1116"/><stop offset="0.2" stop-color="#1a1a1c"/>
 <stop offset="0.36" stop-color="#2a2117"/><stop offset="0.38" stop-color="#1c1711"/><stop offset="0.46" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.42" cy="0.29" r="0.36">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/><stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.07"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.425" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.455" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.47" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#14110c"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 340)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.3):.2f}"/>')
# sol baixo atrás das colinas
s.append(f'<circle cx="840" cy="{GY-10}" r="70" fill="#c9a45c" opacity="0.16"/>')
# colinas ao fundo
s.append(f'<path d="M0,{GY-40} Q180,{GY-95} 380,{GY-55} T760,{GY-60} T1080,{GY-70} L1080,{GY} L0,{GY} Z" fill="#15120d" opacity="0.9"/>')
s.append(f'<path d="M0,{GY-15} Q260,{GY-45} 540,{GY-20} T1080,{GY-25} L1080,{GY} L0,{GY} Z" fill="#100e0a"/>')
# solo
s.append(f'<rect x="0" y="{GY}" width="{W}" height="200" fill="url(#soil)"/>')
s.append(f'<line x1="0" y1="{GY}" x2="{W}" y2="{GY}" stroke="#c9a45c" stroke-width="1.4" opacity="0.5"/>')

TX = 400  # tronco da árvore grande
def root(x, y, ang, length, width, depth):
    if depth == 0 or length < 10 or y > GY + 150:
        return
    x2 = x + math.cos(ang) * length
    y2 = min(y + math.sin(ang) * length, GY + 150)
    cx = (x + x2) / 2 + random.uniform(-14, 14); cy = (y + y2) / 2 + random.uniform(-6, 10)
    op = 0.55 - (y - GY) / 400
    s.append(f'<path d="M{x:.0f},{y:.0f} Q{cx:.0f},{cy:.0f} {x2:.0f},{y2:.0f}" fill="none" stroke="#c9a45c" stroke-width="{width:.1f}" stroke-linecap="round" opacity="{max(op,0.12):.2f}"/>')
    for _ in range(2):
        root(x2, y2, ang + random.uniform(-0.55, 0.55), length * random.uniform(0.6, 0.78), width * 0.62, depth - 1)
for a in (2.55, 2.05, 1.62, 1.18, 0.62):
    root(TX + (a - 1.6) * 18, GY + 2, a, random.uniform(55, 85), 5.5, 5)

def branch(x, y, ang, length, width, depth, out):
    x2 = x + math.cos(ang) * length; y2 = y + math.sin(ang) * length
    s.append(f'<path d="M{x:.0f},{y:.0f} L{x2:.0f},{y2:.0f}" stroke="#16130e" stroke-width="{width:.1f}" stroke-linecap="round"/>')
    if depth == 0:
        out.append((x2, y2)); return
    for d in (-0.42, 0.38):
        branch(x2, y2, ang + d + random.uniform(-0.12, 0.12), length * 0.74, width * 0.66, depth - 1, out)

# tronco e galhos
ends = []
s.append(f'<path d="M{TX-30},{GY} Q{TX-16},{GY-80} {TX-14},{GY-150} L{TX+14},{GY-150} Q{TX+16},{GY-80} {TX+30},{GY} Z" fill="#16130e" stroke="#c9a45c" stroke-width="1.5" stroke-opacity="0.55"/>')
branch(TX, GY - 145, -math.pi / 2, 70, 18, 3, ends)
# copa: massa escura com contorno dourado
canopy = [(TX, 495, 120), (TX - 128, 528, 88), (TX + 132, 525, 90), (TX - 62, 455, 88), (TX + 72, 452, 88), (TX, 540, 92)]
for cx, cy, r in canopy:
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r+2}" fill="none" stroke="#c9a45c" stroke-width="2" opacity="0.45"/>')
for cx, cy, r in canopy:
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#12100c"/>')
# folhas iluminadas
for _ in range(200):
    cx, cy, r = random.choice(canopy)
    t = random.uniform(0, 2 * math.pi); d = r * math.sqrt(random.uniform(0.2, 1))
    x, y = cx + math.cos(t) * d, cy + math.sin(t) * d
    lit = max(0.0, (600 - y) / 230) * 0.38 + 0.05
    s.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="7" ry="3.5" transform="rotate({random.uniform(0,180):.0f} {x:.0f} {y:.0f})" fill="#c9a45c" opacity="{lit:.2f}"/>')
# muda (próxima geração) à direita
MX = 760
s.append(f'<path d="M{MX},{GY} Q{MX+4},{GY-40} {MX},{GY-78}" fill="none" stroke="#c9a45c" stroke-width="3" opacity="0.85"/>')
for (dx, dy, rot) in ((-22, -60, -35), (22, -70, 35), (-16, -34, -25), (18, -44, 30)):
    s.append(f'<ellipse cx="{MX+dx}" cy="{GY+dy}" rx="18" ry="7" transform="rotate({rot} {MX+dx} {GY+dy})" fill="#c9a45c" opacity="0.75"/>')
s.append(f'<ellipse cx="{MX}" cy="{GY-84}" rx="7" ry="11" fill="#c9a45c" opacity="0.9"/>')
s.append(f'<circle cx="{MX}" cy="{GY-60}" r="46" fill="#e2c27e" opacity="0.07"/>')
for a in (2.2, 1.57, 0.95):
    root(MX, GY + 1, a, 26, 2.2, 3)
# grama baixa ao longo do chão
for _ in range(90):
    x = random.uniform(0, W); h = random.uniform(5, 13)
    s.append(f'<line x1="{x:.0f}" y1="{GY}" x2="{x+random.uniform(-3,3):.0f}" y2="{GY-h:.0f}" stroke="#3a3122" stroke-width="1.5"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
