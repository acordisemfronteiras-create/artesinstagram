"""Fundo Stories notícia: cavalo de pau (bomba de petróleo) ao entardecer, barris empilhados e uma folha de calendário marcando domingo, 29 (reunião da Opep+)."""
import random
random.seed(29)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1115"/><stop offset="0.22" stop-color="#1c1a17"/>
 <stop offset="0.40" stop-color="#2a2016"/><stop offset="0.455" stop-color="#14110d"/><stop offset="0.50" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.30" cy="0.43" r="0.30">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/><stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.08"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.462" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.475" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<linearGradient id="barrel" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#15130f"/><stop offset="0.35" stop-color="#2b2419"/><stop offset="0.6" stop-color="#1d1912"/><stop offset="1" stop-color="#0f0e0b"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="6"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#sun)"/>''')
for _ in range(50):
    x, y = random.uniform(0, W), random.uniform(60, 360)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.32):.2f}"/>')
# sol baixo
s.append('<circle cx="330" cy="790" r="120" fill="#c9a45c" opacity="0.10"/><circle cx="330" cy="790" r="74" fill="#c9a45c" opacity="0.16"/>')
# horizonte e chão
GY = 852
s.append(f'<path d="M0,{GY} L1080,{GY} L1080,1000 L0,1000 Z" fill="#0b0b0a"/>')
s.append(f'<line x1="0" y1="{GY}" x2="1080" y2="{GY}" stroke="#c9a45c" stroke-width="1.6" opacity="0.45"/>')
# cavalos de pau distantes (pequenos)
def pump(x, y, k, op, col="#0c0b09", gold=False):
    st = f'fill="{col}" opacity="{op}"'
    g = []
    # base e tripé
    g.append(f'<path d="M{x-70*k},{y} L{x+90*k},{y} L{x+90*k},{y-8*k} L{x-70*k},{y-8*k} Z" {st}/>')
    g.append(f'<path d="M{x-28*k},{y-8*k} L{x},{y-150*k} L{x+28*k},{y-8*k} L{x+16*k},{y-8*k} L{x},{y-120*k} L{x-16*k},{y-8*k} Z" {st}/>')
    # balancim inclinado
    g.append(f'<g transform="rotate(-9 {x} {y-150*k})"><rect x="{x-150*k}" y="{y-162*k}" width="{250*k}" height="{18*k}" rx="{4*k}" {st}/>'
             f'<path d="M{x-150*k},{y-175*k} Q{x-195*k},{y-150*k} {x-150*k},{y-110*k} L{x-140*k},{y-110*k} L{x-140*k},{y-175*k} Z" {st}/></g>')
    # contrapeso e manivela
    g.append(f'<circle cx="{x+70*k}" cy="{y-48*k}" r="{30*k}" {st}/>')
    g.append(f'<rect x="{x+55*k}" y="{y-60*k}" width="{40*k}" height="{52*k}" {st}/>')
    g.append(f'<line x1="{x+86*k}" y1="{y-150*k+(-14)*k}" x2="{x+70*k}" y2="{y-48*k}" stroke="{col}" stroke-width="{6*k}" opacity="{op}"/>')
    # haste do poço
    g.append(f'<line x1="{x-168*k}" y1="{y-118*k}" x2="{x-168*k}" y2="{y-8*k}" stroke="{col}" stroke-width="{4*k}" opacity="{op}"/>')
    g.append(f'<rect x="{x-182*k}" y="{y-20*k}" width="{28*k}" height="{12*k}" {st}/>')
    if gold:
        g.append(f'<g transform="rotate(-9 {x} {y-150*k})"><line x1="{x-148*k}" y1="{y-162*k}" x2="{x+98*k}" y2="{y-162*k}" stroke="#c9a45c" stroke-width="2" opacity="0.55"/></g>')
    return "".join(g)
s.append(pump(760, GY, 0.55, 0.85, "#16130f"))
s.append(pump(930, GY, 0.38, 0.75, "#16130f"))
s.append(pump(120, GY, 0.32, 0.7, "#16130f"))
# cavalo de pau principal (silhueta contra o sol)
s.append(pump(420, GY, 1.85, 1, "#0a0908", gold=True))
# barris empilhados à direita
def barrel(x, y, w=96, h=128):
    r = w / 2
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="url(#barrel)" stroke="#3a3122" stroke-width="1.5"/>']
    for f in (0.22, 0.78):
        out.append(f'<line x1="{x+2}" y1="{y+h*f:.0f}" x2="{x+w-2}" y2="{y+h*f:.0f}" stroke="#c9a45c" stroke-width="2" opacity="0.45"/>')
    out.append(f'<ellipse cx="{x+r}" cy="{y+4}" rx="{r-3}" ry="6" fill="#221d15" stroke="#3a3122" stroke-width="1"/>')
    return "".join(out)
bx = 800
for i in range(2):
    s.append(barrel(bx + i * 104, GY - 128))
# folha de calendário: domingo, 29
cx, cy, cw, ch = 790, 410, 200, 230
s.append(f'<rect x="{cx-8}" y="{cy+10}" width="{cw}" height="{ch}" rx="14" fill="#000" opacity="0.35"/>')
s.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="#14120f" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.75"/>')
s.append(f'<path d="M{cx},{cy+14} Q{cx},{cy} {cx+14},{cy} L{cx+cw-14},{cy} Q{cx+cw},{cy} {cx+cw},{cy+14} L{cx+cw},{cy+58} L{cx},{cy+58} Z" fill="#c9a45c" opacity="0.92"/>')
s.append(f'<text x="{cx+cw/2}" y="{cy+40}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" font-weight="600" letter-spacing="6" fill="#0a0a0a">DOMINGO</text>')
s.append(f'<text x="{cx+cw/2}" y="{cy+170}" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="110" fill="#f1e8d8">29</text>')
s.append(f'<text x="{cx+cw/2}" y="{cy+210}" text-anchor="middle" font-family="Inter, sans-serif" font-size="18" letter-spacing="6" fill="#8f8a82">NOV</text>')
for k in (0.3, 0.7):
    s.append(f'<rect x="{cx+cw*k-5:.0f}" y="{cy-14}" width="10" height="28" rx="5" fill="#8f8a82"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
