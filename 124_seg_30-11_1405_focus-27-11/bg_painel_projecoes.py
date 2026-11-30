import random, sys
from pathlib import Path
random.seed(27)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#111720"/><stop offset="0.25" stop-color="#191e26"/>
 <stop offset="0.32" stop-color="#2a241d"/><stop offset="0.38" stop-color="#0d0c0b"/>
 <stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.22" r="0.5">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.13"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="flap" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1d222a"/><stop offset="0.49" stop-color="#15191f"/>
 <stop offset="0.51" stop-color="#0c0e12"/><stop offset="1" stop-color="#13161b"/></linearGradient>
<linearGradient id="frame" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1a1e25"/><stop offset="1" stop-color="#0e1014"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.3"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.29" stop-color="#0a0a0a" stop-opacity="0.03"/><stop offset="0.355" stop-color="#0a0a0a" stop-opacity="0.8"/>
 <stop offset="0.41" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.25" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9"/><feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="soft"><feGaussianBlur stdDeviation="2"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')

# painel de embarque (split-flap) com as direções das projeções
x0, y0, x1, y1 = 60, 140, 1020, 432
s.append(f'<rect x="{x0-6}" y="{y0-6}" width="{x1-x0+12}" height="{y1-y0+12}" rx="14" fill="#07080a"/>')
s.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="url(#frame)" stroke="#c9a45c" stroke-opacity="0.18"/>')
# cabeçalho
hy = y0 + 34
font = 'font-family="Helvetica,Arial,sans-serif" font-weight="700"'
s.append(f'<text x="{x0+40}" y="{hy}" {font} font-size="17" letter-spacing="5" fill="#c9a45c" fill-opacity="0.75">PROJEÇÕES</text>')
for cx, lab in ((700, "2026"), (870, "2027")):
    s.append(f'<text x="{cx}" y="{hy}" text-anchor="middle" {font} font-size="17" letter-spacing="5" fill="#c9a45c" fill-opacity="0.75">{lab}</text>')
s.append(f'<line x1="{x0+30}" y1="{hy+14}" x2="{x1-30}" y2="{hy+14}" stroke="#c9a45c" stroke-opacity="0.15"/>')

rows = [("IPCA", "up", "up"), ("PIB", "eq", "down"), ("CÂMBIO", "up", "eq"), ("SELIC", "eq", "eq")]
rh = 46
def flapbox(x, y, w, h):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="url(#flap)" stroke="#000" stroke-opacity="0.6"/>')
    s.append(f'<line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="#000" stroke-width="1.6" stroke-opacity="0.9"/>')
def symbol(kind, cx, cy):
    if kind == "up":
        s.append(f'<polygon points="{cx-11},{cy+8} {cx+11},{cy+8} {cx},{cy-11}" fill="#c9a45c"/>')
    elif kind == "down":
        s.append(f'<polygon points="{cx-11},{cy-8} {cx+11},{cy-8} {cx},{cy+11}" fill="#b5523f"/>')
    else:
        s.append(f'<rect x="{cx-11}" y="{cy-6}" width="22" height="4" fill="#d9d2c4" fill-opacity="0.8"/>')
        s.append(f'<rect x="{cx-11}" y="{cy+3}" width="22" height="4" fill="#d9d2c4" fill-opacity="0.8"/>')
for i, (lab, a, b) in enumerate(rows):
    y = hy + 28 + i * (rh + 8)
    # letras em placas individuais
    for k in range(7):
        bx = x0 + 40 + k * 46
        flapbox(bx, y, 40, rh)
        if k < len(lab):
            s.append(f'<text x="{bx+20}" y="{y+rh/2+10}" text-anchor="middle" {font} font-size="27" fill="#efe6d6" fill-opacity="0.9">{lab[k]}</text>')
    for cx, kind in ((700, a), (870, b)):
        flapbox(cx - 50, y, 100, rh)
        symbol(kind, cx, y + rh / 2)
    # luz de status
    s.append(f'<circle cx="{x1-40}" cy="{y+rh/2}" r="5" fill="#c9a45c" fill-opacity="{0.8 if i==0 else 0.25}"/>')
# reflexo de luz no painel
s.append(f'<rect x="{x0+10}" y="{y0+6}" width="{x1-x0-20}" height="40" rx="8" fill="#ffffff" fill-opacity="0.025"/>')
# cabos/suportes do painel
for sx in (200, 880):
    s.append(f'<line x1="{sx}" y1="0" x2="{sx}" y2="{y0-6}" stroke="#2a3038" stroke-width="4"/>')
# brilho embaixo do painel
s.append(f'<ellipse cx="540" cy="{y1+20}" rx="420" ry="24" fill="#c9a45c" fill-opacity="0.08" filter="url(#soft)"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
