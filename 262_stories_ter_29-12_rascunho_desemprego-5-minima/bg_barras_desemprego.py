"""Fundo Stories: barras estilizadas da taxa de desemprego subindo e depois descendo até a menor barra, dourada, sobre a linha de mínima."""
import random
random.seed(29)
W, H = 1080, 1920
TOP, BOT = 400, 860
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#10151c"/><stop offset="0.27" stop-color="#171d26"/>
 <stop offset="0.44" stop-color="#14120e"/><stop offset="0.52" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#3a3630"/><stop offset="1" stop-color="#1b1a17"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#f0d9a2"/><stop offset="1" stop-color="#a7843f"/></linearGradient>
<radialGradient id="glow" cx="0.86" cy="0.42" r="0.32">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="10"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')
for gy in range(TOP + 60, BOT, 66):
    s.append(f'<line x1="70" y1="{gy}" x2="1010" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.06"/>')
# perfil estilizado (sem escala): sobe, fica alto, desce até a mínima
prof = [0.42, 0.40, 0.45, 0.58, 0.80, 0.88, 0.84, 0.80, 0.98, 0.92, 0.66, 0.48, 0.40, 0.33, 0.27]
n = len(prof); x0, x1 = 80, 1000; gap = 14
bw = (x1 - x0 - gap * (n - 1)) / n
maxh = BOT - TOP - 70
low = BOT - prof[-1] * maxh
s.append(f'<line x1="70" y1="{low:.0f}" x2="1010" y2="{low:.0f}" stroke="#c9a45c" stroke-width="2.2" stroke-dasharray="12 10" opacity="0.6"/>')
for i, p in enumerate(prof):
    h = p * maxh; x = x0 + i * (bw + gap); y = BOT - h
    if i == n - 1:
        s.append(f'<rect x="{x-6:.1f}" y="{y-6:.1f}" width="{bw+12:.1f}" height="{h+6:.1f}" fill="#c9a45c" opacity="0.35" filter="url(#gl)"/>')
        s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="3" fill="url(#gold)"/>')
        s.append(f'<text x="{x+bw/2:.1f}" y="{y-22:.1f}" text-anchor="middle" font-family="Fraunces, serif" font-size="40" fill="#e2c27e">5,0%</text>')
    else:
        op = 0.55 + 0.45 * (i / n)
        s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="3" fill="url(#bar)" stroke="#c9a45c" stroke-opacity="0.18" opacity="{op:.2f}"/>')
s.append(f'<text x="80" y="{TOP-4}" font-family="Inter, sans-serif" font-size="22" letter-spacing="5" fill="#8f8a82">DESEMPREGO · PNAD DESDE 2012</text>')
s.append(f'<line x1="70" y1="{BOT}" x2="1010" y2="{BOT}" stroke="#2a2824" stroke-width="2"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
