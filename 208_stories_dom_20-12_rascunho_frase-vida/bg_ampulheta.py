"""Fundo Stories de domingo 20/12/2026: ampulheta com areia dourada caindo diante de um mostrador de relógio
(frase sobre adiar e a vida passar)."""
import random, math
random.seed(20)
W, H = 1080, 1920
CX, CY = 540, 610          # centro da ampulheta / mostrador
TOP, BOT = 408, 812        # placas de cima e de baixo
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1015"/><stop offset="0.22" stop-color="#18171a"/>
 <stop offset="0.40" stop-color="#1d1913"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.32" r="0.34">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.26"/><stop offset="0.55" stop-color="#c9a45c" stop-opacity="0.06"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#e2c27e" stop-opacity="0.10"/><stop offset="0.3" stop-color="#e2c27e" stop-opacity="0.02"/>
 <stop offset="0.75" stop-color="#e2c27e" stop-opacity="0.01"/><stop offset="1" stop-color="#e2c27e" stop-opacity="0.08"/></linearGradient>
<linearGradient id="sand" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e2c27e"/><stop offset="1" stop-color="#a8853f"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.44" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.465" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.475" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(50):
    x, y = random.uniform(0, W), random.uniform(60, 330)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.28):.2f}"/>')
# mostrador de relógio ao fundo: anel e 60 marcas
R = 250
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R+18}" fill="none" stroke="#c9a45c" stroke-width="1" opacity="0.18"/>')
s.append(f'<circle cx="{CX}" cy="{CY}" r="{R-30}" fill="none" stroke="#c9a45c" stroke-width="0.8" opacity="0.10"/>')
for i in range(60):
    a = i * math.pi / 30
    big = i % 5 == 0
    r1 = R - (22 if big else 10)
    x1, y1 = CX + math.cos(a) * r1, CY + math.sin(a) * r1
    x2, y2 = CX + math.cos(a) * R, CY + math.sin(a) * R
    s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#c9a45c" stroke-width="{3 if big else 1.3}" opacity="{0.42 if big else 0.22}"/>')
# superfície (mesa) em perspectiva
s.append(f'<path d="M0,{BOT+14} L{W},{BOT+14} L{W},{BOT+90} L0,{BOT+90} Z" fill="#110f0b"/>')
s.append(f'<line x1="60" y1="{BOT+14}" x2="{W-60}" y2="{BOT+14}" stroke="#c9a45c" stroke-width="1.3" opacity="0.45"/>')
s.append(f'<ellipse cx="{CX}" cy="{BOT+18}" rx="190" ry="10" fill="#000" opacity="0.5"/>')
# vidro: dois bulbos que se encontram no gargalo
NW, BW = 10, 120  # meia-largura do gargalo e do bulbo
def bulb(y0, y1, up):
    # y0 = placa, y1 = gargalo
    m = (y0 + y1) / 2
    return (f'M{CX-BW},{y0} C{CX-BW-8},{m} {CX-NW-18},{y1-(30 if up else -30)} {CX-NW},{y1} '
            f'L{CX+NW},{y1} C{CX+NW+18},{y1-(30 if up else -30)} {CX+BW+8},{m} {CX+BW},{y0}')
GT, GB = TOP + 16, BOT - 2
s.append(f'<path d="{bulb(GT, CY, True)} Z" fill="url(#glass)" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.7"/>')
s.append(f'<path d="{bulb(GB, CY, False)} Z" fill="url(#glass)" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.7"/>')
# areia no bulbo de cima (pouca, afunilando no gargalo)
ST = 530
s.append(f'<path d="M{CX-78},{ST} Q{CX},{ST+16} {CX+78},{ST} C{CX+60},{ST+40} {CX+24},{CY-22} {CX+NW-2},{CY} L{CX-NW+2},{CY} C{CX-24},{CY-22} {CX-60},{ST+40} {CX-78},{ST} Z" fill="url(#sand)" opacity="0.9"/>')
# fio de areia caindo
s.append(f'<line x1="{CX}" y1="{CY}" x2="{CX}" y2="{GB-62}" stroke="#e2c27e" stroke-width="3" opacity="0.9"/>')
for _ in range(14):
    y = random.uniform(CY + 10, GB - 70)
    s.append(f'<circle cx="{CX+random.uniform(-4,4):.1f}" cy="{y:.0f}" r="1.6" fill="#e2c27e" opacity="0.7"/>')
# monte de areia embaixo (já acumulado: a maior parte do tempo passou)
s.append(f'<path d="M{CX-112},{GB-2} C{CX-90},{GB-40} {CX-30},{GB-66} {CX},{GB-66} C{CX+30},{GB-66} {CX+90},{GB-40} {CX+112},{GB-2} Z" fill="url(#sand)" opacity="0.92"/>')
s.append(f'<circle cx="{CX}" cy="{GB-40}" r="80" fill="#e2c27e" opacity="0.06"/>')
# reflexo no vidro
s.append(f'<path d="M{CX-92},{GT+18} C{CX-96},{GT+70} {CX-70},{GT+130} {CX-40},{CY-40}" fill="none" stroke="#f1e8d8" stroke-width="3" opacity="0.18" stroke-linecap="round"/>')
s.append(f'<path d="M{CX-40},{CY+44} C{CX-70},{CY+90} {CX-96},{GB-120} {CX-94},{GB-30}" fill="none" stroke="#f1e8d8" stroke-width="2.5" opacity="0.12" stroke-linecap="round"/>')
# armação: placas e colunas
for y in (TOP, BOT - 2):
    s.append(f'<rect x="{CX-158}" y="{y}" width="316" height="16" rx="3" fill="#16130e" stroke="#c9a45c" stroke-width="1.5" stroke-opacity="0.75"/>')
for dx in (-142, 142):
    s.append(f'<rect x="{CX+dx-6}" y="{TOP+16}" width="12" height="{BOT-TOP-18}" fill="#16130e" stroke="#c9a45c" stroke-width="1.2" stroke-opacity="0.6"/>')
    for y in (TOP + 16, BOT - 2):
        s.append(f'<circle cx="{CX+dx}" cy="{y}" r="9" fill="#16130e" stroke="#c9a45c" stroke-width="1.2" stroke-opacity="0.7"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
