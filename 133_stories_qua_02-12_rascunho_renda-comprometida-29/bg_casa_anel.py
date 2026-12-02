"""Fundo Stories notícia: casa em traço à esquerda e anel (rosca) à direita com 29% em dourado,
a parcela da renda das famílias comprometida com dívidas (BC, setembro de 2026, máxima da série)."""
import math, random, sys
random.seed(212)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#11141b"/><stop offset="0.3" stop-color="#171a22"/>
 <stop offset="0.44" stop-color="#13110e"/><stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.70" cy="0.36" r="0.36">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.18"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#211f1a"/><stop offset="1" stop-color="#121110"/></linearGradient>
<linearGradient id="win" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e9cf8f" stop-opacity="0.55"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0.15"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="sh"><feGaussianBlur stdDeviation="10"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 420)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')

GROUND = 858
# --- casa (esquerda)
hx, hw, hy = 110, 360, 620          # corpo da casa: x 110..470, topo 620
s.append(f'<rect x="{hx+10}" y="{hy+16}" width="{hw}" height="{GROUND-hy}" fill="#000" opacity="0.5" filter="url(#sh)"/>')
s.append(f'<rect x="{hx}" y="{hy}" width="{hw}" height="{GROUND-hy}" fill="url(#wall)" stroke="#4a4234" stroke-width="2"/>')
# telhado
s.append(f'<path d="M {hx-30} {hy+4} L {hx+hw/2} {hy-170} L {hx+hw+30} {hy+4}" fill="#16150f" stroke="#c9a45c" stroke-width="3" stroke-linejoin="round" opacity="0.95"/>')
# chaminé
s.append(f'<rect x="{hx+hw-95}" y="{hy-150}" width="38" height="80" fill="#16150f" stroke="#4a4234" stroke-width="2"/>')
# janelas acesas
for wx in (hx+40, hx+hw-130):
    s.append(f'<rect x="{wx}" y="{hy+50}" width="90" height="80" fill="url(#win)" stroke="#5a5244" stroke-width="2"/>')
    s.append(f'<line x1="{wx+45}" y1="{hy+50}" x2="{wx+45}" y2="{hy+130}" stroke="#5a5244" stroke-width="2"/>')
    s.append(f'<line x1="{wx}" y1="{hy+90}" x2="{wx+90}" y2="{hy+90}" stroke="#5a5244" stroke-width="2"/>')
# porta
s.append(f'<rect x="{hx+hw/2-40}" y="{GROUND-130}" width="80" height="130" fill="#0e0d0b" stroke="#5a5244" stroke-width="2"/>')
s.append(f'<circle cx="{hx+hw/2+24}" cy="{GROUND-62}" r="4" fill="#c9a45c"/>')
# janela redonda no sótão
s.append(f'<circle cx="{hx+hw/2}" cy="{hy-55}" r="22" fill="url(#win)" stroke="#5a5244" stroke-width="2"/>')

# --- anel com 29% (direita)
cx, cy, R, SW = 790, 640, 165, 34
pct = 0.29
s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#24221d" stroke-width="{SW}"/>')
# marcas em volta
for i in range(40):
    a = -math.pi/2 + i * 2*math.pi/40
    r1, r2 = R + SW/2 + 10, R + SW/2 + (22 if i % 5 == 0 else 15)
    s.append(f'<line x1="{cx+r1*math.cos(a):.1f}" y1="{cy+r1*math.sin(a):.1f}" x2="{cx+r2*math.cos(a):.1f}" y2="{cy+r2*math.sin(a):.1f}" stroke="#4a4234" stroke-width="{2 if i%5==0 else 1.2}"/>')
a0, a1 = -math.pi/2, -math.pi/2 + pct*2*math.pi
x0, y0 = cx + R*math.cos(a0), cy + R*math.sin(a0)
x1, y1 = cx + R*math.cos(a1), cy + R*math.sin(a1)
arc = f'M {x0:.1f} {y0:.1f} A {R} {R} 0 0 1 {x1:.1f} {y1:.1f}'
s.append(f'<path d="{arc}" fill="none" stroke="#c9a45c" stroke-width="{SW+18}" opacity="0.30" filter="url(#gl)"/>')
s.append(f'<path d="{arc}" fill="none" stroke="#d9b770" stroke-width="{SW}" stroke-linecap="butt"/>')
s.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="9" fill="#f1dfae"/>')
s.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="88" fill="#e2c47f">29%</text>')
s.append(f'<text x="{cx}" y="{cy+66}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" letter-spacing="4" fill="#8f8a82">DA RENDA</text>')
# ligação casa -> anel (linha pontilhada)
s.append(f'<path d="M {hx+hw+20} {hy+80} C 540 {hy+60}, 560 {cy+40}, {cx-R-SW/2-14} {cy+30}" fill="none" stroke="#c9a45c" stroke-width="2" stroke-dasharray="4 10" stroke-linecap="round" opacity="0.6"/>')

# chão
s.append(f'<line x1="70" y1="{GROUND}" x2="1010" y2="{GROUND}" stroke="#2a2824" stroke-width="1.5"/>')
s.append(f'<rect y="{GROUND}" width="1080" height="{H-GROUND}" fill="#0a0a0a"/>')
s.append('</svg>')
open(sys.argv[1] if len(sys.argv) > 1 else "bg.svg", "w").write("\n".join(s))
