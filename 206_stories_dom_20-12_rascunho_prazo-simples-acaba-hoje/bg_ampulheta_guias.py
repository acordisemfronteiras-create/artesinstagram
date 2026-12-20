"""Fundo Stories: ampulheta com a areia quase no fim e duas guias de tributo (IBS e CBS) sobre a mesa: prazo que termina hoje."""
import random
random.seed(206)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121016"/><stop offset="0.26" stop-color="#1c1a21"/><stop offset="0.42" stop-color="#14120f"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="700" cy="600" r="520"><stop offset="0" stop-color="#c9a45c" stop-opacity="0.24"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6dcc8"/><stop offset="1" stop-color="#a89c84"/></linearGradient>
<linearGradient id="paper2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#cfc4ae"/><stop offset="1" stop-color="#8c8270"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6e5222"/><stop offset="0.35" stop-color="#f0d89c"/><stop offset="0.7" stop-color="#b58e47"/><stop offset="1" stop-color="#4e3914"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d8e2ea" stop-opacity="0.05"/><stop offset="0.3" stop-color="#ffffff" stop-opacity="0.20"/><stop offset="0.6" stop-color="#d8e2ea" stop-opacity="0.06"/><stop offset="1" stop-color="#ffffff" stop-opacity="0.14"/></linearGradient>
<linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8c77e"/><stop offset="1" stop-color="#a77f38"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="800" x2="0" y2="880"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter></defs>
<rect width="1080" height="1920" fill="url(#sky)"/><rect width="1080" height="1920" fill="url(#glow)"/>''')
for _ in range(55):
    s.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(50,390):.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(.12,.4):.2f}"/>')
# mesa
s.append('<ellipse cx="540" cy="818" rx="500" ry="20" fill="#000" opacity="0.55" filter="url(#sh)"/>')
s.append('<line x1="60" y1="820" x2="1020" y2="820" stroke="#c9a45c" stroke-opacity="0.28" stroke-width="2"/>')
# guias de tributo (à esquerda), levemente giradas
def guia(x, y, rot, tag, fill):
    g = [f'<g transform="translate({x} {y}) rotate({rot})">',
         '<rect x="6" y="10" width="300" height="370" rx="8" fill="#000" opacity="0.45" filter="url(#sh)"/>',
         f'<rect x="0" y="0" width="300" height="370" rx="8" fill="url(#{fill})"/>',
         '<rect x="0" y="0" width="300" height="70" rx="8" fill="#2a251c"/><rect x="0" y="50" width="300" height="20" fill="#2a251c"/>',
         f'<text x="30" y="48" text-anchor="start" font-family="Inter, sans-serif" font-weight="600" font-size="34" letter-spacing="8" fill="#c9a45c">{tag}</text>']
    for i, w in enumerate((220, 180, 240, 150, 200, 120)):
        g.append(f'<rect x="28" y="{100+i*38}" width="{w}" height="10" rx="5" fill="#3b342a" opacity="0.35"/>')
    g.append('<rect x="28" y="330" width="120" height="14" rx="4" fill="#3b342a" opacity="0.5"/><rect x="180" y="322" width="92" height="28" rx="4" fill="none" stroke="#3b342a" stroke-opacity="0.55" stroke-width="2"/>')
    g.append('</g>')
    return ''.join(g)
s.append(guia(100, 446, -8, 'CBS', 'paper2'))
s.append(guia(250, 452, 5, 'IBS', 'paper'))
# ampulheta (à direita)
cx, top, bot = 790, 400, 812
s.append(f'<ellipse cx="{cx}" cy="{bot}" rx="150" ry="18" fill="#000" opacity="0.6" filter="url(#sh)"/>')
# tampas
s.append(f'<rect x="{cx-150}" y="{top}" width="300" height="30" rx="8" fill="url(#gold)"/>')
s.append(f'<rect x="{cx-150}" y="{bot-30}" width="300" height="30" rx="8" fill="url(#gold)"/>')
# colunas
for dx in (-128, 116):
    s.append(f'<rect x="{cx+dx}" y="{top+30}" width="12" height="{bot-top-60}" rx="4" fill="url(#gold)"/>')
# vidro
gt, gb, mid = top+34, bot-34, (top+bot)//2
s.append(f'<path d="M{cx-100} {gt} C{cx-100} {mid-90} {cx-14} {mid-30} {cx-12} {mid} C{cx-14} {mid+30} {cx-100} {mid+90} {cx-100} {gb} L{cx+100} {gb} C{cx+100} {mid+90} {cx+14} {mid+30} {cx+12} {mid} C{cx+14} {mid-30} {cx+100} {mid-90} {cx+100} {gt} Z" fill="url(#glass)" stroke="#e9e3d6" stroke-opacity="0.35" stroke-width="2.5"/>')
# areia de cima quase acabando (pequeno resto no gargalo)
s.append(f'<path d="M{cx-34} {mid-44} Q{cx} {mid-56} {cx+34} {mid-44} C{cx+22} {mid-26} {cx+12} {mid-10} {cx+8} {mid} L{cx-8} {mid} C{cx-12} {mid-10} {cx-22} {mid-26} {cx-34} {mid-44} Z" fill="url(#sand)"/>')
# fio de areia caindo
s.append(f'<rect x="{cx-2}" y="{mid}" width="4" height="{gb-mid-92}" fill="#e2c07a" opacity="0.9"/>')
# monte de baixo, quase cheio
s.append(f'<path d="M{cx-98} {gb} C{cx-96} {gb-40} {cx-60} {gb-70} {cx} {gb-94} C{cx+60} {gb-70} {cx+96} {gb-40} {cx+98} {gb} Z" fill="url(#sand)"/>')
for _ in range(40):
    x = random.uniform(cx-80, cx+80); y = random.uniform(gb-60, gb-6)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.6" fill="#fff3d1" opacity="{random.uniform(.15,.45):.2f}"/>')
# reflexo
s.append(f'<path d="M{cx-78} {gt+20} C{cx-76} {mid-90} {cx-40} {mid-50} {cx-30} {mid-26}" fill="none" stroke="#ffffff" stroke-opacity="0.28" stroke-width="5" stroke-linecap="round"/>')
s.append('<rect y="800" width="1080" height="80" fill="url(#fade)"/><rect y="879" width="1080" height="1041" fill="#0a0a0a"/></svg>')
open("bg.svg", "w").write("\n".join(s))
