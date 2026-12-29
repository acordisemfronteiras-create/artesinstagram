"""Fundo: bairro residencial vertical à noite na virada do ano (prédios com janelas acesas,
placa genérica de aluguel e chave dourada pendurada), fogos discretos no céu e uma folha
de calendário de dezembro virando. Sem marcas nem pessoas."""
import random, math, sys
random.seed(2912)
W, H = 1080, 1350
HZ = 440
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0c1018"/><stop offset="0.18" stop-color="#141a26"/>
  <stop offset="0.29" stop-color="#2b2419"/><stop offset="0.33" stop-color="#16130f"/>
  <stop offset="0.45" stop-color="#0b0b0b"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
 <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.3"/><stop offset="0.10" stop-color="#0a0a0a" stop-opacity="0"/>
  <stop offset="0.27" stop-color="#0a0a0a" stop-opacity="0.04"/><stop offset="0.345" stop-color="#0a0a0a" stop-opacity="0.75"/>
  <stop offset="0.40" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
 <radialGradient id="vign" cx="0.5" cy="0.25" r="0.8">
  <stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.7"/></radialGradient>
 <linearGradient id="tower" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#151820"/><stop offset="0.6" stop-color="#1d212a"/><stop offset="1" stop-color="#101217"/></linearGradient>
 <linearGradient id="towerB" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#0f1116"/><stop offset="1" stop-color="#171a21"/></linearGradient>
 <radialGradient id="fw" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#e8c27a" stop-opacity="0.35"/><stop offset="1" stop-color="#e8c27a" stop-opacity="0"/></radialGradient>
 <linearGradient id="paper" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2a2620"/><stop offset="1" stop-color="#1a1814"/></linearGradient>
 <radialGradient id="win" cx="0.5" cy="0.5" r="0.7">
  <stop offset="0" stop-color="#f0c97e"/><stop offset="1" stop-color="#b98a40"/></radialGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# stars
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.5,1.4):.2f}" fill="#d9d2c4" opacity="{random.uniform(.15,.55):.2f}"/>')
# fireworks (discretos)
def firework(cx, cy, r, n, op):
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r*1.3}" fill="url(#fw)" opacity="{op}"/>')
    for i in range(n):
        a = 2*math.pi*i/n + random.uniform(-.05,.05)
        r1, r2 = r*0.25, r*random.uniform(.85,1.05)
        x1, y1 = cx+r1*math.cos(a), cy+r1*math.sin(a)
        x2, y2 = cx+r2*math.cos(a), cy+r2*math.sin(a)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#e3bd72" stroke-width="1.6" stroke-linecap="round" opacity="{op*0.9:.2f}"/>')
        s.append(f'<circle cx="{x2+3*math.cos(a):.1f}" cy="{y2+3*math.sin(a)+2:.1f}" r="1.8" fill="#f2d79a" opacity="{op:.2f}"/>')
firework(165, 200, 62, 26, 0.7)
firework(950, 175, 40, 20, 0.5)
# skyline far
x = -20
while x < W:
    w = random.randint(50, 110); h = random.randint(60, 170)
    s.append(f'<rect x="{x}" y="{HZ-h}" width="{w}" height="{h}" fill="#0e1015"/>')
    for wy in range(HZ-h+10, HZ-6, 16):
        for wx in range(x+8, x+w-8, 14):
            if random.random() < 0.22:
                s.append(f'<rect x="{wx}" y="{wy}" width="6" height="8" fill="#c9a45c" opacity="{random.uniform(.15,.4):.2f}"/>')
    x += w + random.randint(2, 10)
# main residential towers with balconies
def tower(x, top, w, fill, floors_h=26, lit=0.45, balc=True):
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="{HZ-top}" fill="url(#{fill})"/>')
    s.append(f'<rect x="{x-4}" y="{top-8}" width="{w+8}" height="10" fill="#22262f"/>')
    cols = max(2, w//58)
    cw = w/cols
    for fy in range(top+16, HZ-20, floors_h):
        if balc:
            s.append(f'<rect x="{x+3}" y="{fy+floors_h-8}" width="{w-6}" height="3" fill="#2c313b"/>')
        for c in range(cols):
            wx = x + c*cw + cw*0.16
            ww = cw*0.68
            on = random.random() < lit
            op = random.uniform(.55,.95) if on else 0.9
            col = "url(#win)" if on else "#0b0d12"
            s.append(f'<rect x="{wx:.1f}" y="{fy}" width="{ww:.1f}" height="{floors_h-12}" fill="{col}" opacity="{op:.2f}"/>')
            if on:
                s.append(f'<rect x="{wx:.1f}" y="{fy}" width="{ww*0.12:.1f}" height="{floors_h-12}" fill="#5a4626" opacity="0.6"/>')
    # balcony glass railing lines
tower(40, 250, 180, "towerB", 24, 0.35)
tower(250, 300, 150, "tower", 24, 0.5)
tower(830, 230, 200, "tower", 26, 0.42)
tower(650, 320, 150, "towerB", 22, 0.38)
# central building with rent sign
bx, btop, bw = 430, 270, 200
tower(bx, btop, bw, "tower", 28, 0.55)
# hanging sign + key on central building facade, low on building
sx, sy = bx+30, HZ-118
s.append(f'<line x1="{sx+20}" y1="{sy-20}" x2="{sx+20}" y2="{sy}" stroke="#8c7444" stroke-width="2"/>')
s.append(f'<line x1="{sx+120}" y1="{sy-20}" x2="{sx+120}" y2="{sy}" stroke="#8c7444" stroke-width="2"/>')
s.append(f'<rect x="{sx-6}" y="{sy-24}" width="152" height="6" fill="#3a3126"/>')
s.append(f'<rect x="{sx}" y="{sy}" width="140" height="44" rx="3" fill="#0f0e0c" stroke="#c9a45c" stroke-width="2"/>')
s.append(f'<text x="{sx+70}" y="{sy+29}" text-anchor="middle" font-family="Helvetica,Arial,sans-serif" font-weight="700" font-size="19" letter-spacing="3" fill="#c9a45c">ALUGA-SE</text>')
# golden key hanging from sign
kx, ky = sx+70, sy+44
s.append(f'<line x1="{kx}" y1="{ky}" x2="{kx}" y2="{ky+12}" stroke="#c9a45c" stroke-width="1.6"/>')
s.append(f'<g transform="translate({kx},{ky+12}) rotate(8)">'
         '<circle cx="0" cy="10" r="10" fill="none" stroke="#e0b96a" stroke-width="4"/>'
         '<rect x="-2.5" y="20" width="5" height="30" fill="#e0b96a"/>'
         '<rect x="2.5" y="38" width="8" height="4" fill="#e0b96a"/><rect x="2.5" y="45" width="6" height="4" fill="#e0b96a"/></g>')
# calendar sheet (dezembro virando) - top right area, away from kicker
cx0, cy0 = 655, 140
s.append(f'<g transform="translate({cx0},{cy0}) rotate(-6) scale(0.72)" opacity="0.95">')
s.append('<rect x="0" y="0" width="190" height="200" rx="8" fill="url(#paper)" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.5"/>')
s.append('<rect x="0" y="0" width="190" height="48" rx="8" fill="#c9a45c" opacity="0.85"/>')
s.append('<rect x="0" y="36" width="190" height="12" fill="#c9a45c" opacity="0.85"/>')
for i in range(2):
    s.append(f'<rect x="{50+i*80}" y="-12" width="10" height="26" rx="4" fill="#8c7444"/>')
s.append('<text x="95" y="33" text-anchor="middle" font-family="Georgia,serif" font-size="24" letter-spacing="6" fill="#0a0a0a">DEZ</text>')
for r in range(5):
    for c in range(7):
        d = r*7+c-1
        if 0 <= d < 31:
            x, y = 16+c*24.5, 72+r*25
            hl = d == 30
            s.append(f'<rect x="{x}" y="{y}" width="16" height="14" rx="2" fill="{"#c9a45c" if hl else "#4a4338"}" opacity="{1 if hl else 0.55}"/>')
s.append('</g>')
# page turning (curl) behind
s.append(f'<path transform="translate({cx0},{cy0}) scale(0.72) translate({-cx0},{-cy0})" d="M{cx0+178},{cy0+12} q38,40 26,120 q-6,40 -40,60 l-6,-4 q30,-30 20,-80 q-6,-40 0,-96z" fill="#3a332a" opacity="0.6"/>')
# street & ground
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="6" fill="#1b1812"/>')
for i in range(10):
    lx = 60 + i*110
    s.append(f'<line x1="{lx}" y1="{HZ}" x2="{lx}" y2="{HZ-70}" stroke="#25221c" stroke-width="3"/>')
    s.append(f'<circle cx="{lx}" cy="{HZ-72}" r="4" fill="#e8c27a" opacity="0.8"/>')
    s.append(f'<ellipse cx="{lx}" cy="{HZ+4}" rx="40" ry="5" fill="#c9a45c" opacity="0.10"/>')
# reflection glow on wet street
s.append(f'<rect x="0" y="{HZ+6}" width="{W}" height="60" fill="#c9a45c" opacity="0.03"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append('</svg>')
open(sys.argv[1] if len(sys.argv) > 1 else "bg.svg", "w").write("\n".join(s))
