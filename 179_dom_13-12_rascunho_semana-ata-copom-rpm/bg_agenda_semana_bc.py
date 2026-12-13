"""Fundo: painel de agenda da semana (14-18/12) na parede de uma sala de reunião,
com terça (ata do Copom) e quinta (RPM) destacadas em dourado; mesa com documentos e caneta."""
import random, sys
from pathlib import Path
random.seed(13)
W, H = 1080, 1350
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#10161f"/><stop offset="0.30" stop-color="#18202b"/>
 <stop offset="0.36" stop-color="#1d1f22"/><stop offset="0.42" stop-color="#14110d"/>
 <stop offset="0.55" stop-color="#0b0b0b"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="lamp" cx="0.16" cy="0.05" r="0.55">
 <stop offset="0" stop-color="#e3b96a" stop-opacity="0.20"/><stop offset="1" stop-color="#e3b96a" stop-opacity="0"/></radialGradient>
<radialGradient id="glow" cx="0.5" cy="0.2" r="0.45">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.10"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="board" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#1a212b"/><stop offset="1" stop-color="#11161d"/></linearGradient>
<linearGradient id="goldcell" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0.04"/></linearGradient>
<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2016"/><stop offset="0.25" stop-color="#17120d"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#d9d0c0" stop-opacity="0.55"/><stop offset="1" stop-color="#8c8476" stop-opacity="0.35"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.45"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.31" stop-color="#0a0a0a" stop-opacity="0.04"/><stop offset="0.40" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.28" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.65"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/>
 <feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="soft"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="shadow"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#wall)"/>
<rect width="100%" height="100%" fill="url(#lamp)"/>
<rect width="100%" height="100%" fill="url(#glow)"/>''')

# wall paneling verticals
for x in range(0, W, 90):
    s.append(f'<line x1="{x}" y1="0" x2="{x}" y2="430" stroke="#2a3240" stroke-opacity="0.18" stroke-width="1"/>')

# board (week planner)
bx0, bx1, by0, by1 = 110, 970, 150, 392
s.append(f'<rect x="{bx0+8}" y="{by0+14}" width="{bx1-bx0}" height="{by1-by0}" fill="#000" opacity="0.55" filter="url(#shadow)"/>')
s.append(f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" rx="4" fill="url(#board)" stroke="#3a4352" stroke-width="2"/>')
# header strip
s.append(f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="46" fill="#0d1117" opacity="0.9"/>')
s.append(f'<line x1="{bx0}" y1="{by0+46}" x2="{bx1}" y2="{by0+46}" stroke="#c9a45c" stroke-opacity="0.35"/>')
days = [("SEG", "14"), ("TER", "15"), ("QUA", "16"), ("QUI", "17"), ("SEX", "18")]
cw = (bx1 - bx0) / 5
hi = {1, 3}
for i, (d, n) in enumerate(days):
    x0 = bx0 + i * cw
    cx = x0 + cw / 2
    if i:
        s.append(f'<line x1="{x0:.1f}" y1="{by0}" x2="{x0:.1f}" y2="{by1}" stroke="#3a4352" stroke-opacity="0.7"/>')
    gold = i in hi
    col = "#c9a45c" if gold else "#7d8794"
    s.append(f'<text x="{cx:.1f}" y="{by0+31}" text-anchor="middle" font-family="Inter, DejaVu Sans, sans-serif" font-size="17" letter-spacing="5" fill="{col}" fill-opacity="{0.95 if gold else 0.7}">{d} {n}</text>')
    cy0 = by0 + 46
    if gold:
        s.append(f'<rect x="{x0+6:.1f}" y="{cy0+6}" width="{cw-12:.1f}" height="{by1-cy0-12}" fill="url(#goldcell)" stroke="#c9a45c" stroke-opacity="0.75" stroke-width="2"/>')
        # document card pinned
        dx, dy, dw, dh = cx - 52, cy0 + 26, 104, 136
        s.append(f'<g transform="rotate({-3 if i==1 else 2.5} {cx:.1f} {dy+dh/2})">')
        s.append(f'<rect x="{dx+4:.1f}" y="{dy+5}" width="{dw}" height="{dh}" fill="#000" opacity="0.5" filter="url(#soft)"/>')
        s.append(f'<rect x="{dx:.1f}" y="{dy}" width="{dw}" height="{dh}" fill="#e7dcc6" fill-opacity="0.82"/>')
        s.append(f'<polygon points="{dx+dw-22:.1f},{dy} {dx+dw:.1f},{dy+22} {dx+dw-22:.1f},{dy+22}" fill="#b8ad98"/>')
        s.append(f'<rect x="{dx+12:.1f}" y="{dy+16}" width="{dw*0.5:.1f}" height="7" fill="#1b2230" fill-opacity="0.85"/>')
        for k in range(7):
            ww = dw - 24 - (random.randint(0, 3) * 9 if k % 3 == 2 else 0)
            s.append(f'<rect x="{dx+12:.1f}" y="{dy+36+k*12}" width="{ww:.1f}" height="3.5" fill="#3a4150" fill-opacity="0.55"/>')
        if i == 3:  # small chart on the report
            pts = " ".join(f"{dx+14+j*12:.1f},{dy+118-v}" for j, v in enumerate([4, 9, 7, 13, 11, 16, 19]))
            s.append(f'<polyline points="{pts}" fill="none" stroke="#9a7a3c" stroke-width="2.4"/>')
        else:  # seal on the minutes
            s.append(f'<circle cx="{dx+dw-26:.1f}" cy="{dy+dh-22}" r="13" fill="none" stroke="#9a7a3c" stroke-width="2.2"/>')
            s.append(f'<circle cx="{dx+dw-26:.1f}" cy="{dy+dh-22}" r="7" fill="#9a7a3c" fill-opacity="0.7"/>')
        # pin
        s.append(f'<circle cx="{cx:.1f}" cy="{dy+2}" r="6" fill="#c9a45c"/><circle cx="{cx-1.5:.1f}" cy="{dy}" r="2" fill="#f2deb0"/>')
        s.append('</g>')
    else:
        # faint handwritten-like task lines
        for k in range(random.randint(2, 4)):
            yy = cy0 + 34 + k * 30
            ww = random.uniform(0.45, 0.8) * (cw - 40)
            s.append(f'<rect x="{x0+20:.1f}" y="{yy}" width="{ww:.1f}" height="4" rx="2" fill="#7d8794" fill-opacity="0.22"/>')
            s.append(f'<rect x="{x0+20:.1f}" y="{yy+11}" width="{ww*0.6:.1f}" height="3" rx="1.5" fill="#7d8794" fill-opacity="0.12"/>')

# board top rail and clips
s.append(f'<rect x="{bx0-10}" y="{by0-10}" width="{bx1-bx0+20}" height="8" fill="#2a2f36"/>')
s.append(f'<line x1="{bx0-10}" y1="{by0-2}" x2="{bx1+10}" y2="{by0-2}" stroke="#c9a45c" stroke-opacity="0.3"/>')

# desk surface (horizon ~ 430)
dy0 = 420
s.append(f'<polygon points="0,{dy0} {W},{dy0} {W},{H} 0,{H}" fill="url(#desk)"/>')
s.append(f'<line x1="0" y1="{dy0}" x2="{W}" y2="{dy0}" stroke="#c9a45c" stroke-opacity="0.28" stroke-width="1.5"/>')
# stack of papers on desk (left) and a pen (right)
for k in range(4):
    s.append(f'<polygon points="{150+k*3},{dy0+10-k*3} {390+k*2},{dy0+6-k*3} {410+k*2},{dy0+40-k*3} {140+k*3},{dy0+46-k*3}" fill="url(#paper)" opacity="{0.12+k*0.06:.2f}"/>')
s.append(f'<line x1="620" y1="{dy0+40}" x2="900" y2="{dy0+18}" stroke="#0e0e0e" stroke-width="13" stroke-linecap="round"/>')
s.append(f'<line x1="620" y1="{dy0+40}" x2="900" y2="{dy0+18}" stroke="#2b2b2e" stroke-width="10" stroke-linecap="round"/>')
s.append(f'<line x1="840" y1="{dy0+22.7}" x2="900" y2="{dy0+18}" stroke="#c9a45c" stroke-width="10" stroke-opacity="0.8" stroke-linecap="round"/>')
s.append(f'<line x1="700" y1="{dy0+30}" x2="760" y2="{dy0+25}" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.7"/>')

s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
