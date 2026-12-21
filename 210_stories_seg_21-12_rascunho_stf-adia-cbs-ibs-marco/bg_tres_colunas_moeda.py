"""Fundo Stories: três colunas clássicas (JAN, FEV, MAR); a moeda dos novos tributos sai da coluna de janeiro (contorno vazio) e pousa na de março, num arco tracejado."""
import math, random
random.seed(210)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1219"/><stop offset="0.26" stop-color="#161c26"/><stop offset="0.41" stop-color="#14110d"/><stop offset="0.458" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="850" cy="500" r="430"><stop offset="0" stop-color="#c9a45c" stop-opacity="0.34"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="g0" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#23262b"/><stop offset="0.4" stop-color="#4a4d52"/><stop offset="1" stop-color="#1c1e22"/></linearGradient>
<linearGradient id="g1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d602c"/><stop offset="0.42" stop-color="#e6c784"/><stop offset="1" stop-color="#7a5d2a"/></linearGradient>
<radialGradient id="coin" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stop-color="#f7e6b8"/><stop offset="0.5" stop-color="#d6b26a"/><stop offset="1" stop-color="#8a6a32"/></radialGradient>
<linearGradient id="arc" gradientUnits="userSpaceOnUse" x1="230" y1="0" x2="850" y2="0"><stop offset="0" stop-color="#c9a45c" stop-opacity="0.25"/><stop offset="1" stop-color="#ecd092"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="780" x2="0" y2="878"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="b" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="16"/></filter></defs>
<rect width="1080" height="1920" fill="url(#sky)"/><rect width="1080" height="1920" fill="url(#glow)"/>''')
for _ in range(60):
    s.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(40,400):.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(.12,.4):.2f}"/>')
s.append('<rect y="780" width="1080" height="100" fill="url(#fade)"/>')
BASE = 800
def column(cx, top, grad, lab, col, op=1):
    w = 112
    s.append(f'<ellipse cx="{cx}" cy="{BASE+8}" rx="120" ry="12" fill="#000" opacity="0.6" filter="url(#b)"/><g opacity="{op}">')
    # capitel
    s.append(f'<rect x="{cx-86}" y="{top}" width="172" height="16" rx="2" fill="url(#{grad})"/>')
    s.append(f'<path d="M{cx-76} {top+16} H{cx+76} Q{cx+70} {top+36} {cx+58} {top+38} H{cx-58} Q{cx-70} {top+36} {cx-76} {top+16}Z" fill="url(#{grad})" opacity="0.85"/>')
    # fuste com caneluras
    s.append(f'<rect x="{cx-w/2}" y="{top+38}" width="{w}" height="{BASE-28-top-38}" fill="url(#{grad})"/>')
    for i in range(1, 7):
        x = cx - w/2 + i*w/7
        s.append(f'<line x1="{x:.1f}" y1="{top+48}" x2="{x:.1f}" y2="{BASE-34}" stroke="#0a0a0a" stroke-opacity="0.42" stroke-width="4" stroke-linecap="round"/>')
    # base
    s.append(f'<rect x="{cx-70}" y="{BASE-28}" width="140" height="12" rx="5" fill="url(#{grad})"/><rect x="{cx-86}" y="{BASE-16}" width="172" height="16" rx="2" fill="url(#{grad})"/></g>')
    s.append(f'<text x="{cx+4}" y="{BASE+44}" text-anchor="middle" font-family="Inter, sans-serif" font-size="24" font-weight="500" letter-spacing="8" fill="{col}">{lab}</text>')
T = 590
column(230, T, "g0", "JAN", "#8f8a82")
column(540, T, "g0", "FEV", "#8f8a82")
column(850, T, "g1", "MAR", "#e2c27e")
s.append(f'<line x1="70" y1="{BASE}" x2="1010" y2="{BASE}" stroke="#c9a45c" stroke-opacity="0.3" stroke-width="2"/>')
R = 56
cy = T - R
# lugar vazio em janeiro
s.append(f'<circle cx="230" cy="{cy}" r="{R}" fill="#0a0a0a" fill-opacity="0.35" stroke="#a9a39a" stroke-opacity="0.7" stroke-width="2.5" stroke-dasharray="9 9"/>')
# arco
s.append(f'<path d="M282 {cy-44} C 400 390, 640 372, 776 {cy-52}" fill="none" stroke="url(#arc)" stroke-width="4" stroke-dasharray="3 15" stroke-linecap="round"/>')
a = math.degrees(math.atan2((cy-52)-372, 776-640))
s.append(f'<path d="M-20 -11 L2 0 L-20 11" transform="translate(782 {cy-47}) rotate({a:.1f})" fill="none" stroke="#ecd092" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
# moeda em março
s.append(f'<circle cx="850" cy="{cy}" r="78" fill="#e2c27e" opacity="0.28" filter="url(#b)"/><circle cx="850" cy="{cy}" r="{R}" fill="url(#coin)"/><circle cx="850" cy="{cy}" r="{R-9}" fill="none" stroke="#6f5426" stroke-opacity="0.6" stroke-width="2"/>')
s.append(f'<text x="850" y="{cy+18}" text-anchor="middle" font-family="Inter, sans-serif" font-weight="600" font-size="50" fill="#4e3a18">%</text>')
s.append('<rect y="879" width="1080" height="1041" fill="#0a0a0a"/></svg>')
open("bg.svg", "w").write("\n".join(s))
