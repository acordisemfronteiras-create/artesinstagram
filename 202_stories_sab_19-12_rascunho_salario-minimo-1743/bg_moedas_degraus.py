"""Fundo Stories: duas pilhas de moedas (2026 menor, 2027 maior) com seta dourada e calendário de 1º de janeiro."""
import random
random.seed(19)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#11151c"/><stop offset="0.25" stop-color="#1a1d22"/>
 <stop offset="0.44" stop-color="#14120e"/><stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.66" cy="0.33" r="0.32">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.18"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="side" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#6e5629"/><stop offset="0.35" stop-color="#b8924c"/><stop offset="0.6" stop-color="#d9b874"/><stop offset="1" stop-color="#5e4822"/></linearGradient>
<linearGradient id="sideDim" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#3a342a"/><stop offset="0.5" stop-color="#6b6253"/><stop offset="1" stop-color="#2f2a22"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="7"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')
FLOOR = 840
s.append(f'<ellipse cx="540" cy="{FLOOR+6}" rx="470" ry="26" fill="#c9a45c" opacity="0.05"/>')
s.append(f'<line x1="70" y1="{FLOOR}" x2="1010" y2="{FLOOR}" stroke="#2a2824" stroke-width="2"/>')

def stack(cx, n, rx, ry, th, bright):
    out = []
    for i in range(n):
        y = FLOOR - 14 - i * th
        jitter = random.uniform(-3, 3)
        x = cx + jitter
        fill = "url(#side)" if bright else "url(#sideDim)"
        out.append(f'<path d="M{x-rx:.1f},{y:.1f} L{x-rx:.1f},{y+th-2:.1f} A{rx},{ry} 0 0 0 {x+rx:.1f},{y+th-2:.1f} L{x+rx:.1f},{y:.1f} Z" fill="{fill}"/>')
        top_col = "#e6c98a" if bright else "#7b7262"
        out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{top_col}" opacity="{0.95 if i==n-1 else 0.55}"/>')
        out.append(f'<path d="M{x-rx:.1f},{y+th/2:.1f} A{rx},{ry} 0 0 0 {x+rx:.1f},{y+th/2:.1f}" fill="none" stroke="#0a0a0a" stroke-opacity="0.25" stroke-width="1.2"/>')
    ytop = FLOOR - 14 - (n - 1) * th
    return out, ytop

# pilha 2026 (menor, apagada) e 2027 (maior, dourada)
a, ya = stack(330, 13, 120, 30, 22, False)
b, yb = stack(720, 14, 120, 30, 22, True)
s += a
s.append(f'<ellipse cx="720" cy="{yb}" rx="160" ry="60" fill="#c9a45c" opacity="0.18" filter="url(#gl)"/>')
s += b
# brilho no topo da pilha maior
s.append(f'<ellipse cx="720" cy="{yb:.0f}" rx="82" ry="18" fill="none" stroke="#f3e2b4" stroke-opacity="0.6" stroke-width="2"/>')
# rótulos de ano
s.append(f'<text x="330" y="{FLOOR+0-0:.0f}" dy="-0" text-anchor="middle" font-family="Inter, sans-serif" font-size="1" fill="none"></text>')
s.append(f'<text x="330" y="{ya-56:.0f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="26" letter-spacing="6" fill="#8f8a82">2026</text>')
s.append(f'<text x="720" y="{yb-56:.0f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="26" letter-spacing="6" fill="#c9a45c">2027</text>')
# seta curva de uma pilha à outra
sx, sy = 400, ya - 110
ex, ey = 640, yb - 110
s.append(f'<path d="M{sx},{sy} Q{(sx+ex)/2},{min(sy,ey)-110} {ex},{ey}" fill="none" stroke="#c9a45c" stroke-width="3" stroke-dasharray="12 9" opacity="0.85"/>')
s.append(f'<path d="M{ex-22},{ey-16} L{ex},{ey} L{ex-26},{ey+8}" fill="none" stroke="#c9a45c" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>')
# folha de calendário "1 JAN"
cx0, cy0 = 860, 430
s.append(f'<g transform="rotate(6 {cx0+70} {cy0+80})" opacity="0.9">'
         f'<rect x="{cx0}" y="{cy0}" width="140" height="150" rx="10" fill="#16150f" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="2"/>'
         f'<rect x="{cx0}" y="{cy0}" width="140" height="40" rx="10" fill="#c9a45c" opacity="0.85"/>'
         f'<rect x="{cx0}" y="{cy0+26}" width="140" height="14" fill="#c9a45c" opacity="0.85"/>'
         f'<text x="{cx0+70}" y="{cy0+29}" text-anchor="middle" font-family="Inter, sans-serif" font-size="20" font-weight="600" letter-spacing="5" fill="#0a0a0a">JAN</text>'
         f'<text x="{cx0+70}" y="{cy0+122}" text-anchor="middle" font-family="Georgia, serif" font-size="70" fill="#efe6d6">1</text>'
         f'<circle cx="{cx0+40}" cy="{cy0-2}" r="6" fill="#0a0a0a" stroke="#c9a45c" stroke-opacity="0.6"/>'
         f'<circle cx="{cx0+100}" cy="{cy0-2}" r="6" fill="#0a0a0a" stroke="#c9a45c" stroke-opacity="0.6"/></g>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
