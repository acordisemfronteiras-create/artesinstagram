"""Fundo Stories: linha estilizada do saldo mensal de empregos, acima de uma linha de zero tracejada,
que mergulha abaixo do zero no último ponto (dourado); silhuetas discretas de guindaste e fábrica ao fundo."""
import random
random.seed(30)
W, H = 1080, 1920
TOP, BOT = 400, 860
ZERO = 700
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#11141a"/><stop offset="0.27" stop-color="#181b22"/>
 <stop offset="0.44" stop-color="#13110d"/><stop offset="0.52" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<radialGradient id="glow" cx="0.88" cy="0.40" r="0.30">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="9"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(50):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.32):.2f}"/>')
# silhuetas ao fundo: fábrica (esquerda) e guindaste (direita), bem apagadas
sil = '#1d1c1a'
s.append(f'<path d="M70 {BOT} V770 L150 730 V770 L230 730 V770 L310 730 V{BOT} Z" fill="{sil}" opacity="0.9"/>')
s.append(f'<rect x="250" y="650" width="22" height="90" fill="{sil}"/><rect x="290" y="672" width="18" height="70" fill="{sil}"/>')
s.append(f'<g stroke="{sil}" stroke-width="7" fill="none"><line x1="860" y1="{BOT}" x2="860" y2="560"/>'
         f'<line x1="700" y1="580" x2="1000" y2="580"/><line x1="860" y1="560" x2="720" y2="580"/>'
         f'<line x1="860" y1="560" x2="980" y2="580"/><line x1="760" y1="580" x2="760" y2="660"/></g>')
s.append(f'<rect x="745" y="660" width="30" height="20" fill="{sil}"/>')
for gy in range(TOP + 50, BOT, 64):
    s.append(f'<line x1="70" y1="{gy}" x2="1010" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.05"/>')
# zero tracejado
s.append(f'<line x1="70" y1="{ZERO}" x2="1010" y2="{ZERO}" stroke="#c9a45c" stroke-width="2.2" stroke-dasharray="12 10" opacity="0.55"/>')
s.append(f'<text x="1010" y="{ZERO-14}" text-anchor="end" font-family="Inter, sans-serif" font-size="22" letter-spacing="4" fill="#8f8a82">ZERO</text>')
# perfil estilizado (sem escala): positivo o ano todo, perdendo força, último ponto abaixo do zero
prof = [0.62, 0.78, 0.70, 0.74, 0.60, 0.52, 0.56, 0.46, 0.38, 0.26, 0.04, -0.12]
n = len(prof); x0, x1 = 100, 960
amp = ZERO - TOP - 40
pts = [(x0 + i * (x1 - x0) / (n - 1), ZERO - p * amp) for i, p in enumerate(prof)]
def smooth(p):
    d = f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(1, len(p)):
        (xa, ya), (xb, yb) = p[i-1], p[i]
        cx = (xa + xb) / 2
        d += f' C{cx:.1f} {ya:.1f} {cx:.1f} {yb:.1f} {xb:.1f} {yb:.1f}'
    return d
line = smooth(pts)
s.append(f'<path d="{line} L{pts[-1][0]:.1f} {ZERO} L{pts[0][0]:.1f} {ZERO} Z" fill="url(#area)"/>')
s.append(f'<path d="{line}" fill="none" stroke="#c9a45c" stroke-width="5" stroke-linecap="round" opacity="0.9"/>')
for (x, y) in pts[:-1]:
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#0a0a0a" stroke="#c9a45c" stroke-width="2.5" opacity="0.75"/>')
lx, ly = pts[-1]
s.append(f'<line x1="{lx:.1f}" y1="{ZERO}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="#e2c27e" stroke-width="2" opacity="0.6"/>')
s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="22" fill="#c9a45c" opacity="0.4" filter="url(#gl)"/>')
s.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="11" fill="#f0d9a2"/>')
s.append(f'<text x="{lx-26:.1f}" y="{ly+52:.1f}" text-anchor="end" font-family="Fraunces, serif" font-size="38" fill="#e2c27e">nov.</text>')
s.append(f'<text x="80" y="{TOP-4}" font-family="Inter, sans-serif" font-size="22" letter-spacing="5" fill="#8f8a82">EMPREGO FORMAL · NOVO CAGED</text>')
s.append(f'<line x1="70" y1="{BOT}" x2="1010" y2="{BOT}" stroke="#2a2824" stroke-width="2"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
