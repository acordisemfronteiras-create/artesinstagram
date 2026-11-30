"""Fundo Stories: balança quase em equilíbrio (admissões x desligamentos no Caged de outubro)."""
import math, random
random.seed(30)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#11151c"/><stop offset="0.25" stop-color="#1a1d22"/>
 <stop offset="0.43" stop-color="#14120e"/><stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.3" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.15"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e8cc8c"/><stop offset="1" stop-color="#a8843f"/></linearGradient>
<linearGradient id="pan" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#d9b874"/><stop offset="1" stop-color="#7a5f2c"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.44" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="7"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')
# linha de chão / horizonte nivelado (referência de equilíbrio)
s.append('<line x1="120" y1="500" x2="960" y2="500" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="10 10"/>')
cx, py = 540, 500           # pivô
ang = math.radians(0.7)      # inclinação mínima: lado das admissões levemente mais baixo
half = 330
lx, ly = cx - half*math.cos(ang), py + half*math.sin(ang)
rx, ry = cx + half*math.cos(ang), py - half*math.sin(ang)
# coluna e base
s.append(f'<rect x="{cx-9}" y="{py}" width="18" height="330" fill="url(#gold)" opacity="0.9"/>')
s.append(f'<path d="M{cx-120},846 L{cx+120},846 L{cx+80},826 L{cx-80},826 Z" fill="url(#gold)" opacity="0.85"/>')
s.append(f'<rect x="{cx-150}" y="846" width="300" height="12" rx="4" fill="#8f7038"/>')
# travessão
s.append(f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="#c9a45c" stroke-width="22" stroke-opacity="0.25" filter="url(#gl)"/>')
s.append(f'<line x1="{lx:.1f}" y1="{ly:.1f}" x2="{rx:.1f}" y2="{ry:.1f}" stroke="url(#gold)" stroke-width="12" stroke-linecap="round"/>')
s.append(f'<circle cx="{cx}" cy="{py}" r="20" fill="#e8cc8c"/><circle cx="{cx}" cy="{py}" r="8" fill="#0f0f0f"/>')
s.append(f'<path d="M{cx},{py-44} L{cx-10},{py-20} L{cx+10},{py-20} Z" fill="#e8cc8c"/>')
def pan(x, y, label):
    py2 = y + 210
    for dx in (-110, 110):
        s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+dx:.1f}" y2="{py2:.1f}" stroke="#c9a45c" stroke-width="2.4" stroke-opacity="0.8"/>')
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#e8cc8c"/>')
    s.append(f'<path d="M{x-130:.1f},{py2:.1f} Q{x:.1f},{py2+95:.1f} {x+130:.1f},{py2:.1f} Z" fill="url(#pan)"/>')
    s.append(f'<ellipse cx="{x:.1f}" cy="{py2:.1f}" rx="130" ry="13" fill="#e8cc8c"/>')
    # pilha de "fichas" (pessoas/vagas) quase iguais
    for i in range(7):
        for j in range(3 - (i % 2)):
            pass
    for k in range(5):
        w = 150 - k*14
        s.append(f'<rect x="{x-w/2:.1f}" y="{py2-14-k*16:.1f}" width="{w}" height="13" rx="6" fill="#c9a45c" opacity="{0.55+k*0.08:.2f}" stroke="#0a0a0a" stroke-width="1.5"/>')
    s.append(f'<text x="{x:.1f}" y="{py2+92:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" letter-spacing="6" fill="#c9a45c" opacity="0.9">{label}</text>')
pan(lx, ly, "ADMISSÕES")
pan(rx, ry, "DESLIGAMENTOS")
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
