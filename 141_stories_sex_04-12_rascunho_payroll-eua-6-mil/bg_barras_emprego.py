"""Fundo Stories notícia: silhueta de prédios comerciais com janelas acesas ao fundo e um gráfico de barras
de criação de vagas (abstrato, sem dados por barra) que perde força e cuja última barra, dourada, cruza a
linha do zero para baixo. Payroll de novembro dos EUA: −6 mil vagas (04/12/2026)."""
import random, sys
random.seed(412)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1219"/><stop offset="0.3" stop-color="#151922"/>
 <stop offset="0.43" stop-color="#12100d"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.80" cy="0.40" r="0.28">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.15"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3428"/><stop offset="1" stop-color="#1c1a16"/></linearGradient>
<linearGradient id="neg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2c47f"/><stop offset="1" stop-color="#a8853f"/></linearGradient>
<linearGradient id="veil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.35" stop-color="#0a0a0a" stop-opacity="0.4"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="0.6"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(60, 360)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.28):.2f}"/>')
# prédios ao fundo
GROUND = 860
bx = 40
while bx < 1040:
    bw = random.choice([90, 110, 130]); bh = random.uniform(220, 430)
    top = GROUND - bh
    s.append(f'<rect x="{bx}" y="{top:.0f}" width="{bw}" height="{bh:.0f}" fill="#12131a" stroke="#1d1e24" stroke-width="1"/>')
    for wy in range(int(top) + 22, GROUND - 20, 30):
        for wx in range(bx + 14, bx + bw - 14, 22):
            lit = random.random() < 0.16
            s.append(f'<rect x="{wx}" y="{wy}" width="10" height="14" fill="{"#6b5a37" if lit else "#191a20"}" opacity="{0.55 if lit else 1}"/>')
    bx += bw + random.choice([14, 20, 26])
# véu escuro para destacar as barras
s.append(f'<rect x="0" y="380" width="{W}" height="{GROUND-380}" fill="url(#veil)"/>')
# barras (abstratas) perdendo força
ZERO = 760
xs = [130, 230, 330, 430, 530, 630, 730]
hs = [230, 195, 250, 160, 120, 70, 20]
bwid = 64
for x, h in zip(xs, hs):
    s.append(f'<rect x="{x}" y="{ZERO-h}" width="{bwid}" height="{h}" rx="4" fill="url(#bar)" stroke="#4a4232" stroke-width="1.5"/>')
# última barra abaixo do zero (dourada)
nx, nh = 830, 62
s.append(f'<rect x="{nx-10}" y="{ZERO-6}" width="{bwid+20}" height="{nh+18}" fill="#c9a45c" opacity="0.35" filter="url(#gl)"/>')
s.append(f'<rect x="{nx}" y="{ZERO}" width="{bwid}" height="{nh}" rx="4" fill="url(#neg)"/>')
# tendência
pts = " ".join(f"{x+bwid/2:.0f},{ZERO-h-18}" for x, h in zip(xs, hs)) + f" {nx+bwid/2:.0f},{ZERO+nh+14}"
s.append(f'<polyline points="{pts}" fill="none" stroke="#d9b770" stroke-width="2.5" stroke-dasharray="2 9" stroke-linecap="round" opacity="0.85"/>')
s.append(f'<path d="M {nx+bwid/2-12} {ZERO+nh+4} L {nx+bwid/2} {ZERO+nh+24} L {nx+bwid/2+12} {ZERO+nh+4}" fill="none" stroke="#d9b770" stroke-width="3" stroke-linecap="round"/>')
# linha do zero
s.append(f'<line x1="90" y1="{ZERO}" x2="1000" y2="{ZERO}" stroke="#c9a45c" stroke-width="2" stroke-dasharray="10 10" opacity="0.8"/>')
s.append(f'<text x="1000" y="{ZERO-16}" text-anchor="end" font-family="Inter, sans-serif" font-size="19" letter-spacing="4" fill="#a9905e">ZERO</text>')
s.append(f'<rect y="{GROUND}" width="1080" height="{H-GROUND}" fill="#0a0a0a"/>')
s.append('</svg>')
open(sys.argv[1] if len(sys.argv) > 1 else "bg.svg", "w").write("\n".join(s))
