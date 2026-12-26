"""Fundo Stories: ranking horizontal das economias 8ª a 11ª (PIB jan–set/2026, em US$), barras em escala desde zero;
a barra do Brasil (10º) em dourado, quase do tamanho da Itália (9º)."""
import random
random.seed(26)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#11141b"/><stop offset="0.26" stop-color="#15181f"/>
 <stop offset="0.43" stop-color="#13110d"/><stop offset="0.52" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.18" cy="0.36" r="0.34">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.14"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#8f7440"/><stop offset="1" stop-color="#e2c27e"/></linearGradient>
<linearGradient id="grey" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#26241f"/><stop offset="1" stop-color="#4a453b"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.44" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.9"/><stop offset="0.50" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="9"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(60):
    x, y = random.uniform(0, W), random.uniform(40, 370)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([0.8,1,1.3])}" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')
X0, XMAX = 210, 1000
rows = [("8º", "RÚSSIA", 2.130), ("9º", "ITÁLIA", 1.989), ("10º", "BRASIL", 1.977), ("11º", "CANADÁ", 1.842)]
scale = (XMAX - X0) / 2.130
for gx in range(X0, XMAX + 1, 130):
    s.append(f'<line x1="{gx}" y1="420" x2="{gx}" y2="840" stroke="#c9a45c" stroke-opacity="0.05"/>')
s.append(f'<line x1="{X0}" y1="415" x2="{X0}" y2="845" stroke="#3a362e" stroke-width="2"/>')
y = 440; bh = 62; gap = 106
for pos, name, v in rows:
    w = v * scale
    br = name == "BRASIL"
    fill = "url(#gold)" if br else "url(#grey)"
    if br:
        s.append(f'<rect x="{X0}" y="{y}" width="{w:.1f}" height="{bh}" rx="4" fill="#c9a45c" opacity="0.22" filter="url(#gl)"/>')
    s.append(f'<rect x="{X0}" y="{y}" width="{w:.1f}" height="{bh}" rx="4" fill="{fill}" opacity="{0.98 if br else 0.85}"/>')
    col = "#e2c27e" if br else "#8a8478"
    s.append(f'<text x="{X0-26}" y="{y+bh/2+15}" text-anchor="end" font-family="Fraunces, serif" font-size="44" fill="{col}">{pos}</text>')
    tcol = "#0a0a0a" if br else "#cfc7b8"
    s.append(f'<text x="{X0+26}" y="{y+bh/2+9}" font-family="Inter, sans-serif" font-size="25" font-weight="600" letter-spacing="6" fill="{tcol}">{name}</text>')
    if name == "ITÁLIA": yi = y
    if br: yb, wb = y, w
    y += gap
# marcador da distância entre Itália e Brasil (pontas das barras)
xe = X0 + 1.989 * scale
s.append(f'<line x1="{xe+14:.0f}" y1="{yi+bh/2:.0f}" x2="{xe+14:.0f}" y2="{yb+bh/2:.0f}" stroke="#c9a45c" stroke-width="2.5" stroke-dasharray="6 6"/>')
for yy in (yi + bh/2, yb + bh/2):
    s.append(f'<line x1="{xe+4:.0f}" y1="{yy:.0f}" x2="{xe+24:.0f}" y2="{yy:.0f}" stroke="#c9a45c" stroke-width="2.5"/>')
s.append(f'<line x1="70" y1="860" x2="1010" y2="860" stroke="#2a2824" stroke-width="2"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
