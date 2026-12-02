"""Fundo: rua à noite com fachada de restaurante (toldo dourado, janelas acesas), pedestal de valet com chave
e sedã genérico com faróis acesos, postes com bokeh. Sem marcas, placas legíveis ou pessoas."""
import random
random.seed(1212)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b0e13"/><stop offset="0.2" stop-color="#12151b"/>
 <stop offset="0.32" stop-color="#211a12"/><stop offset="0.40" stop-color="#0c0b0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#171a20"/><stop offset="1" stop-color="#0d0f13"/></linearGradient>
<linearGradient id="awn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b46a"/><stop offset="1" stop-color="#8a6a31"/></linearGradient>
<linearGradient id="win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d79a" stop-opacity="0.95"/><stop offset="1" stop-color="#c9964a" stop-opacity="0.75"/></linearGradient>
<linearGradient id="car" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262a31"/><stop offset="1" stop-color="#0e1014"/></linearGradient>
<radialGradient id="hl" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff1c9" stop-opacity="0.85"/><stop offset="1" stop-color="#fff1c9" stop-opacity="0"/></radialGradient>
<radialGradient id="lamp" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#e8c47a" stop-opacity="0.55"/><stop offset="1" stop-color="#e8c47a" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.25"/><stop offset="0.07" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.30" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.355" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.05"/></feComponentTransfer></filter>
</defs>''')
s.append('<rect width="100%" height="100%" fill="url(#sky)"/>')

# background bokeh lights
for _ in range(26):
    x = random.randint(0, W); y = random.randint(150, 330); r = random.randint(8, 22)
    s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8c47a" opacity="{random.uniform(0.05,0.16):.2f}" filter="url(#gl)"/>')

# restaurant building (left/center)
s.append('<rect x="40" y="190" width="620" height="250" fill="url(#wall)" stroke="#c9a45c" stroke-opacity="0.12"/>')
s.append('<rect x="40" y="190" width="620" height="10" fill="#0b0c0f"/>')
# awning with scalloped edge
s.append('<path d="M70,238 L630,238 L650,300 L50,300 Z" fill="url(#awn)" opacity="0.92"/>')
for i in range(14):
    x = 50 + i * (600 / 14)
    s.append(f'<path d="M{x:.1f},300 q{600/28:.1f},26 {600/14:.1f},0 z" fill="#b48a43"/>')
for i in range(0, 15):
    x = 70 + i * 40
    s.append(f'<line x1="{x}" y1="238" x2="{x - 14 + i*0.5:.1f}" y2="300" stroke="#0a0a0a" stroke-opacity="0.18" stroke-width="3"/>')
# sign board without text (abstract plaque)
s.append('<rect x="260" y="205" width="180" height="26" rx="3" fill="#0b0b0c" stroke="#c9a45c" stroke-opacity="0.6"/>')
s.append('<rect x="290" y="215" width="120" height="6" rx="3" fill="#c9a45c" opacity="0.7"/>')
# windows and door
for wx in (80, 190, 440, 550):
    s.append(f'<rect x="{wx}" y="330" width="80" height="95" fill="url(#win)"/>')
    s.append(f'<rect x="{wx}" y="330" width="80" height="95" fill="none" stroke="#0a0a0a" stroke-width="4"/>')
    s.append(f'<line x1="{wx+40}" y1="330" x2="{wx+40}" y2="425" stroke="#0a0a0a" stroke-width="3"/>')
    s.append(f'<ellipse cx="{wx+40}" cy="440" rx="60" ry="10" fill="#e8c47a" opacity="0.12" filter="url(#gl)"/>')
s.append('<rect x="310" y="322" width="80" height="118" fill="url(#win)" stroke="#0a0a0a" stroke-width="4"/>')
s.append('<circle cx="378" cy="385" r="3.5" fill="#0a0a0a"/>')
# string lights
for i in range(22):
    x = 60 + i * 28
    y = 310 + (6 if i % 2 else 0)
    s.append(f'<circle cx="{x}" cy="{y+22}" r="3" fill="#fff1c9" opacity="0.9"/><circle cx="{x}" cy="{y+22}" r="10" fill="#e8c47a" opacity="0.3" filter="url(#gl)"/>')

# right: street lamp
s.append('<rect x="1006" y="150" width="7" height="290" fill="#15171b"/>')
s.append('<circle cx="1010" cy="146" r="9" fill="#fff1c9"/><circle cx="1010" cy="146" r="90" fill="url(#lamp)"/>')

# sidewalk + street
s.append('<rect x="0" y="440" width="1080" height="14" fill="#1a1713"/>')
s.append('<rect x="0" y="454" width="1080" height="2" fill="#c9a45c" opacity="0.18"/>')

# valet podium + key hook (center-left of sidewalk)
px = 600
s.append(f'<rect x="{px}" y="392" width="58" height="48" rx="3" fill="#15161a" stroke="#c9a45c" stroke-opacity="0.55"/>')
s.append(f'<rect x="{px-6}" y="384" width="70" height="10" rx="2" fill="#2a2620" stroke="#c9a45c" stroke-opacity="0.5"/>')
s.append(f'<rect x="{px+16}" y="402" width="26" height="4" rx="2" fill="#c9a45c" opacity="0.7"/>')
# key on podium
s.append(f'<g transform="translate({px+40},381) rotate(-14)"><rect x="-9" y="-16" width="18" height="16" rx="5" fill="#101114" stroke="#e8c47a" stroke-width="1.6"/>'
         f'<circle cx="0" cy="-8" r="2.2" fill="#e8c47a"/><rect x="-2" y="0" width="4" height="10" fill="#c9a45c"/></g>')
s.append(f'<ellipse cx="{px+32}" cy="440" rx="60" ry="9" fill="#e8c47a" opacity="0.14" filter="url(#gl)"/>')

# car (generic sedan, side-front 3/4 simplified), right side
cx0 = 722
s.append(f'<ellipse cx="{cx0+120}" cy="440" rx="190" ry="14" fill="#000" opacity="0.6" filter="url(#gl)"/>')
s.append(f'<path d="M{cx0-50},430 L{cx0-45},392 Q{cx0-40},372 {cx0-10},366 L{cx0+55},352 Q{cx0+95},316 {cx0+170},312 L{cx0+255},314 Q{cx0+300},320 {cx0+330},362 L{cx0+346},376 Q{cx0+360},384 {cx0+360},410 L{cx0+358},430 Z" fill="url(#car)" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.5"/>')
# windows
s.append(f'<path d="M{cx0+80},352 Q{cx0+108},326 {cx0+170},322 L{cx0+250},324 Q{cx0+282},330 {cx0+306},358 Z" fill="#0b0d11" stroke="#c9a45c" stroke-opacity="0.3"/>')
s.append(f'<line x1="{cx0+180}" y1="323" x2="{cx0+184}" y2="357" stroke="#1c2027" stroke-width="3"/>')
# body highlight line
s.append(f'<path d="M{cx0-30},398 L{cx0+340},392" stroke="#e8c47a" stroke-opacity="0.35" stroke-width="2" fill="none"/>')
# headlight (left front) glow
s.append(f'<ellipse cx="{cx0-26}" cy="396" rx="14" ry="8" fill="#fff1c9"/>')
s.append(f'<ellipse cx="{cx0-26}" cy="398" rx="120" ry="46" fill="url(#hl)" opacity="0.8"/>')
s.append(f'<path d="M{cx0-34},396 L{cx0-330},372 L{cx0-330},432 Z" fill="#fff1c9" opacity="0.07"/>')
# tail light
s.append(f'<rect x="{cx0+340}" y="384" width="16" height="9" rx="3" fill="#c0503a" opacity="0.9"/>')
# wheels
for wx in (cx0+40, cx0+280):
    s.append(f'<circle cx="{wx}" cy="432" r="30" fill="#07080a" stroke="#2a2d33" stroke-width="3"/>')
    s.append(f'<circle cx="{wx}" cy="432" r="14" fill="#1a1c21" stroke="#c9a45c" stroke-opacity="0.45"/>')
    for a in range(5):
        s.append(f'<line x1="{wx}" y1="432" x2="{wx + 12*__import__("math").cos(a*1.2566):.1f}" y2="{432 + 12*__import__("math").sin(a*1.2566):.1f}" stroke="#c9a45c" stroke-opacity="0.4"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("ok")
