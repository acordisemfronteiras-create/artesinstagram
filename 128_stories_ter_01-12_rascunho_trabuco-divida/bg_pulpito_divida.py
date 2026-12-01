"""Fundo Stories: púlpito com microfones (1º discurso de Trabuco) diante de colunas de dívida em alta."""
import random
random.seed(112)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#12141a"/><stop offset="0.25" stop-color="#1b1b1e"/>
 <stop offset="0.43" stop-color="#15120d"/><stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.27" r="0.4">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.17"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e8cc8c"/><stop offset="1" stop-color="#9c7a38"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#2a2318"/><stop offset="0.5" stop-color="#3a2f1f"/><stop offset="1" stop-color="#211b12"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.55"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0.05"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.44" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(50):
    x, y = random.uniform(0, W), random.uniform(60, 370)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.32):.2f}"/>')
# colunas de dívida ao fundo, subindo da esquerda para a direita (só alta, sem sugerir estabilização)
base = 860
n = 12
for i in range(n):
    x = 70 + i*80
    h = 150 + i*24 + random.uniform(-8, 8)
    if 330 < x < 730: continue
    s.append(f'<rect x="{x}" y="{base-h:.0f}" width="52" height="{h:.0f}" fill="url(#bar)" rx="3"/>')
    s.append(f'<rect x="{x}" y="{base-h:.0f}" width="52" height="3" fill="#e8cc8c" opacity="0.55"/>')
s.append(f'<line x1="50" y1="{base}" x2="1030" y2="{base}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="2"/>')
# halo atrás do púlpito
# púlpito
cx = 540
s.append(f'<path d="M{cx-175},600 L{cx+175},600 L{cx+150},{base} L{cx-150},{base} Z" fill="url(#wood)" stroke="#c9a45c" stroke-opacity="0.7" stroke-width="2.5"/>')
s.append(f'<path d="M{cx-195},578 L{cx+195},578 L{cx+175},604 L{cx-175},604 Z" fill="url(#gold)"/>')
s.append(f'<rect x="{cx-110}" y="660" width="220" height="130" fill="none" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
s.append(f'<rect x="{cx-90}" y="680" width="180" height="90" fill="none" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1.5"/>')
# papéis do discurso
s.append(f'<path d="M{cx-70},572 L{cx+60},572 L{cx+72},580 L{cx-58},580 Z" fill="#efe6d6" opacity="0.85"/>')
# microfones
for dx, lean in ((-38, -14), (38, 14)):
    x0, y0 = cx + dx*0.6, 578
    x1, y1 = cx + dx + lean, 470
    s.append(f'<path d="M{x0:.0f},{y0} Q{x0+lean*0.2:.0f},{(y0+y1)/2:.0f} {x1:.0f},{y1}" fill="none" stroke="#bfb4a0" stroke-width="5" stroke-linecap="round"/>')
    s.append(f'<ellipse cx="{x1:.0f}" cy="{y1-24}" rx="15" ry="27" fill="#2c2a26" stroke="#c9a45c" stroke-width="2.5"/>')
    for k in range(4):
        s.append(f'<line x1="{x1-12:.0f}" y1="{y1-40+k*10}" x2="{x1+12:.0f}" y2="{y1-40+k*10}" stroke="#c9a45c" stroke-opacity="0.4" stroke-width="1.5"/>')
# ondas sonoras discretas
for r, op in ((70, 0.35), (110, 0.22), (150, 0.12)):
    s.append(f'<path d="M{cx-r},{430} A{r},{r} 0 0 1 {cx+r},{430}" fill="none" stroke="#c9a45c" stroke-opacity="{op}" stroke-width="2.5"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
