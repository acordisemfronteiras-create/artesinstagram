"""Fundo Stories: balança das contas públicas (pacote fiscal) com linha do dólar em queda ao fundo."""
import random, math
random.seed(207)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#121418"/><stop offset="0.25" stop-color="#1a1a1d"/>
 <stop offset="0.43" stop-color="#14110c"/><stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.29" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#ecd295"/><stop offset="1" stop-color="#9c7a38"/></linearGradient>
<linearGradient id="goldh" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#9c7a38"/><stop offset="0.5" stop-color="#ecd295"/><stop offset="1" stop-color="#9c7a38"/></linearGradient>
<linearGradient id="col" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0.02"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.44" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(60, 370)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.3):.2f}"/>')
base = 860
# colunatas clássicas discretas nas laterais (prédio público genérico)
for x0 in (60, 820):
    s.append(f'<path d="M{x0-10},{560} L{x0+100},{520} L{x0+210},{560} Z" fill="none" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="2"/>')
    s.append(f'<rect x="{x0-10}" y="560" width="220" height="10" fill="#c9a45c" fill-opacity="0.15"/>')
    for k in range(4):
        cx = x0 + 10 + k*58
        s.append(f'<rect x="{cx}" y="575" width="22" height="{base-585}" fill="url(#col)" stroke="#c9a45c" stroke-opacity="0.18"/>')
    s.append(f'<rect x="{x0-20}" y="{base-10}" width="240" height="10" fill="#c9a45c" fill-opacity="0.15"/>')
# linha do dólar em queda, discreta, ao fundo (sobe um pouco e depois cai)
pts = [(60,520),(160,500),(250,470),(340,455),(430,470),(520,505),(610,540),(700,560),(790,600),(880,630),(1000,650)]
d = "M" + " L".join(f"{x},{y}" for x,y in pts)
s.append(f'<path d="{d}" fill="none" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="4" stroke-linejoin="round"/>')
s.append(f'<path d="{d} L1000,{base} L60,{base} Z" fill="#c9a45c" fill-opacity="0.04"/>')
s.append('<circle cx="1000" cy="650" r="9" fill="#e8cc8c"/>')
s.append('<circle cx="1000" cy="650" r="20" fill="none" stroke="#e8cc8c" stroke-opacity="0.4" stroke-width="2"/>')
s.append(f'<line x1="40" y1="{base}" x2="1040" y2="{base}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="2"/>')
# balança
cx, top = 540, 450
s.append(f'<rect x="{cx-7}" y="{top}" width="14" height="{base-top-40}" fill="url(#goldh)"/>')
s.append(f'<path d="M{cx-90},{base} L{cx+90},{base} L{cx+55},{base-40} L{cx-55},{base-40} Z" fill="url(#gold)"/>')
s.append(f'<circle cx="{cx}" cy="{top}" r="18" fill="url(#gold)"/>')
ang = math.radians(-6)  # leve inclinação, sem sugerir resultado
L = 290
lx, ly = cx - L*math.cos(ang), top - L*math.sin(ang)
rx, ry = cx + L*math.cos(ang), top + L*math.sin(ang)
s.append(f'<line x1="{lx:.0f}" y1="{ly:.0f}" x2="{rx:.0f}" y2="{ry:.0f}" stroke="url(#goldh)" stroke-width="12" stroke-linecap="round"/>')
def prato(px, py):
    d = 170
    out = []
    for dx in (-95, 95):
        out.append(f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{px+dx:.0f}" y2="{py+d:.0f}" stroke="#c9a45c" stroke-opacity="0.8" stroke-width="2"/>')
    out.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="8" fill="url(#gold)"/>')
    out.append(f'<path d="M{px-115:.0f},{py+d:.0f} Q{px:.0f},{py+d+60:.0f} {px+115:.0f},{py+d:.0f} Z" fill="url(#gold)"/>')
    return out, py + d
o, pl = prato(lx, ly); s += o
o, pr = prato(rx, ry); s += o
# moedas empilhadas nos dois pratos
def pilha(px, py, n):
    for k in range(n):
        y = py - 4 - k*13
        s.append(f'<ellipse cx="{px:.0f}" cy="{y:.0f}" rx="46" ry="10" fill="#b8954f" stroke="#ecd295" stroke-width="1.5"/>')
pilha(lx-40, pl, 5); pilha(lx+42, pl, 3)
pilha(rx-30, pr, 4); pilha(rx+45, pr, 2)
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
