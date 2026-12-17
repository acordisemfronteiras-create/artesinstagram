"""Fundo Stories: folha de calendário (1º de janeiro de 2027) e martelo de juiz erguido, ainda sem bater (decisão pendente)."""
import random
random.seed(195)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f141d"/><stop offset="0.26" stop-color="#171f2a"/><stop offset="0.42" stop-color="#14120f"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" gradientUnits="userSpaceOnUse" cx="330" cy="600" r="520"><stop offset="0" stop-color="#c9a45c" stop-opacity="0.24"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6dcc8"/><stop offset="1" stop-color="#a89c84"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9b86f"/><stop offset="1" stop-color="#8d6c31"/></linearGradient>
<linearGradient id="head" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5f35"/><stop offset="0.3" stop-color="#b98550"/><stop offset="0.62" stop-color="#6b4524"/><stop offset="1" stop-color="#2e1c0e"/></linearGradient>
<linearGradient id="band" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a45c"/><stop offset="0.3" stop-color="#f3dfa9"/><stop offset="0.65" stop-color="#a9823f"/><stop offset="1" stop-color="#4e3914"/></linearGradient>
<linearGradient id="block" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a2412"/><stop offset="0.35" stop-color="#8e6239"/><stop offset="1" stop-color="#2a190c"/></linearGradient>
<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="800" x2="0" y2="880"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter></defs>
<rect width="1080" height="1920" fill="url(#sky)"/><rect width="1080" height="1920" fill="url(#glow)"/>''')
for _ in range(55):
    s.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(50,390):.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(.12,.4):.2f}"/>')
# mesa
s.append('<ellipse cx="540" cy="818" rx="500" ry="20" fill="#000" opacity="0.55" filter="url(#sh)"/>')
s.append('<line x1="60" y1="820" x2="1020" y2="820" stroke="#c9a45c" stroke-opacity="0.28" stroke-width="2"/>')
# calendário
s.append('<g><rect x="112" y="424" width="400" height="396" rx="14" fill="#000" opacity="0.5" filter="url(#sh)"/>')
for k in (14, 7):
    s.append(f'<rect x="{110+k}" y="{416+k}" width="390" height="{404-k}" rx="12" fill="#7d735f"/>')
s.append('<rect x="110" y="416" width="390" height="400" rx="12" fill="url(#paper)"/>')
s.append('<path d="M110 428a12 12 0 0 1 12-12h366a12 12 0 0 1 12 12v74h-390z" fill="url(#gold)"/>')
s.append('<text x="305" y="477" text-anchor="middle" font-family="Inter, sans-serif" font-weight="600" font-size="31" letter-spacing="7" fill="#1b150a">JANEIRO 2027</text>')
for x in (190, 420):
    s.append(f'<circle cx="{x}" cy="430" r="9" fill="#1a150c"/><rect x="{x-6}" y="396" width="12" height="38" rx="6" fill="#d8d2c4"/>')
s.append('<text x="305" y="742" text-anchor="middle" font-family="DejaVu Serif, Georgia, serif" font-size="250" fill="#1f1a12">1º</text>')
s.append('<line x1="160" y1="772" x2="450" y2="772" stroke="#1f1a12" stroke-opacity="0.25" stroke-width="2"/></g>')
# base do martelo
s.append('<path d="M640 786v26a130 20 0 0 0 260 0v-26z" fill="url(#block)"/><ellipse cx="770" cy="786" rx="130" ry="20" fill="#9a6c40"/><ellipse cx="770" cy="786" rx="98" ry="13" fill="none" stroke="#e2c27e" stroke-opacity="0.6" stroke-width="2"/>')
# martelo erguido (não toca a base)
s.append('<g transform="translate(752 590) rotate(-24)">')
s.append('<rect x="20" y="-13" width="290" height="26" rx="12" fill="url(#head)"/><rect x="286" y="-18" width="30" height="36" rx="12" fill="url(#band)"/><rect x="56" y="-16" width="14" height="32" rx="4" fill="url(#band)"/>')
s.append('</g><g transform="translate(752 590) rotate(66)">')
s.append('<rect x="-122" y="-54" width="244" height="108" rx="16" fill="url(#head)"/><rect x="-134" y="-62" width="34" height="124" rx="9" fill="url(#head)"/><rect x="100" y="-62" width="34" height="124" rx="9" fill="url(#head)"/><rect x="-92" y="-57" width="16" height="114" fill="url(#band)"/><rect x="76" y="-57" width="16" height="114" fill="url(#band)"/></g>')
s.append('<rect y="800" width="1080" height="80" fill="url(#fade)"/><rect y="879" width="1080" height="1041" fill="#0a0a0a"/></svg>')
open("bg.svg", "w").write("\n".join(s))
