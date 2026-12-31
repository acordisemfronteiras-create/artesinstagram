"""Fundo: skyline noturno genérico com telão anual (curva estilizada do ano) e fogos de ano-novo em dourado."""
import math, random
random.seed(268)
W, H = 1080, 1350
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b1220"/><stop offset="0.20" stop-color="#121b2b"/>
 <stop offset="0.31" stop-color="#1d2330"/><stop offset="0.345" stop-color="#2c2620"/>
 <stop offset="0.40" stop-color="#111"/><stop offset="0.48" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<linearGradient id="bld" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151a22"/><stop offset="1" stop-color="#0b0d11"/></linearGradient>
<linearGradient id="scr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1520"/><stop offset="1" stop-color="#080b10"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a45c" stop-opacity=".30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e8c987" stop-opacity=".55"/><stop offset="1" stop-color="#e8c987" stop-opacity="0"/></radialGradient>
<radialGradient id="haze" cx=".5" cy="1" r=".7"><stop offset="0" stop-color="#7a5a2a" stop-opacity=".35"/><stop offset="1" stop-color="#7a5a2a" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# stars
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(0, 300)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.6):.1f}" fill="#e9e1d2" opacity="{random.uniform(.15,.55):.2f}"/>')
# fireworks
def burst(cx, cy, r, n, op, col="#d9b56e"):
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r*1.3:.0f}" fill="url(#glow)" opacity="{op*.6:.2f}"/>')
    for i in range(n):
        a = 2*math.pi*i/n + random.uniform(-.05, .05)
        r1, r2 = r*random.uniform(.18, .3), r*random.uniform(.82, 1.0)
        x1, y1 = cx+r1*math.cos(a), cy+r1*math.sin(a)
        x2, y2 = cx+r2*math.cos(a), cy+r2*math.sin(a)+r*0.06
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{random.uniform(1.2,2.4):.1f}" stroke-linecap="round" opacity="{op*random.uniform(.55,1):.2f}"/>')
        s.append(f'<circle cx="{x2:.1f}" cy="{y2+3:.1f}" r="{random.uniform(1.4,2.8):.1f}" fill="#f3dca4" opacity="{op:.2f}"/>')
        for k in range(2):
            t = 1.06+k*0.1
            s.append(f'<circle cx="{cx+r2*t*math.cos(a):.1f}" cy="{cy+r2*t*math.sin(a)+r*0.1*(k+1):.1f}" r="1.1" fill="#e8c987" opacity="{op*0.45/(k+1):.2f}"/>')
burst(150, 232, 78, 32, .85)
burst(948, 222, 66, 28, .75)
burst(1030, 330, 34, 18, .45, "#c9a45c")
burst(42, 345, 30, 16, .4, "#b8945a")
# rising trails
for x0, y0, y1 in [(150, 430, 315), (948, 430, 295)]:
    s.append(f'<path d="M{x0} {y0} Q{x0+8} {(y0+y1)/2} {x0} {y1}" stroke="#c9a45c" stroke-width="1.4" fill="none" opacity=".25" stroke-dasharray="2 7"/>')
# horizon haze
s.append('<ellipse cx="540" cy="440" rx="620" ry="120" fill="url(#haze)"/>')
# skyline (generic towers)
x = -10
while x < W+20:
    w = random.choice([46, 58, 70, 84, 96])
    h = random.randint(70, 210)
    if 330 < x < 750: h = random.randint(40, 90)  # lower behind the screen
    top = 440 - h
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h+10}" fill="url(#bld)"/>')
    if random.random() < .3:
        s.append(f'<rect x="{x+w/2-2}" y="{top-26}" width="4" height="26" fill="#151a22"/><circle cx="{x+w/2}" cy="{top-28}" r="2.4" fill="#c9a45c" opacity=".8"/>')
    for wy in range(top+10, 432, 14):
        for wx in range(int(x)+7, int(x+w)-8, 12):
            if random.random() < .22:
                s.append(f'<rect x="{wx}" y="{wy}" width="5" height="7" fill="#d9b56e" opacity="{random.uniform(.18,.6):.2f}"/>')
    x += w + random.randint(2, 10)
# big screen (trading board) on a frame
sx, sy, sw, sh = 300, 158, 480, 250
s.append(f'<rect x="{sx+sw/2-70}" y="{sy+sh}" width="140" height="62" fill="#0d1016"/>')
s.append(f'<rect x="{sx-14}" y="{sy-14}" width="{sw+28}" height="{sh+28}" rx="6" fill="#171b22" stroke="#2c3038" stroke-width="2"/>')
s.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="url(#scr)"/>')
s.append(f'<rect x="{sx-60}" y="{sy-40}" width="{sw+120}" height="{sh+110}" fill="url(#glow)" opacity=".10"/>')
# grid lines
for i in range(1, 5):
    y = sy + 30 + i*(sh-70)/5
    s.append(f'<line x1="{sx+24}" y1="{y:.0f}" x2="{sx+sw-24}" y2="{y:.0f}" stroke="#2a3340" stroke-width="1"/>')
# stylized annual curve: start, Jan jump, peak Oct, drop, end slightly above start
pts_v = [0.30,0.52,0.47,0.55,0.50,0.60,0.66,0.70,0.80,0.88,0.98,0.52,0.42,0.36]
xs = [sx+30 + i*(sw-60)/(len(pts_v)-1) for i in range(len(pts_v))]
ys = [sy+sh-44 - v*(sh-100) for v in pts_v]
d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in zip(xs, ys))
s.append(f'<path d="{d} L{xs[-1]:.1f} {sy+sh-30} L{xs[0]:.1f} {sy+sh-30} Z" fill="url(#area)"/>')
s.append(f'<path d="{d}" stroke="#d9b56e" stroke-width="3.5" fill="none" stroke-linejoin="round"/>')
# start reference dashed line
s.append(f'<line x1="{sx+24}" y1="{ys[0]:.1f}" x2="{sx+sw-24}" y2="{ys[0]:.1f}" stroke="#8f8a82" stroke-width="1.2" stroke-dasharray="5 6" opacity=".7"/>')
pk = 10
s.append(f'<circle cx="{xs[pk]:.1f}" cy="{ys[pk]:.1f}" r="7" fill="#f3dca4"/><circle cx="{xs[pk]:.1f}" cy="{ys[pk]:.1f}" r="16" fill="none" stroke="#f3dca4" stroke-width="1.5" opacity=".5"/>')
s.append(f'<circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="6" fill="#c9a45c"/>')
# month ticks
for i, m in enumerate("JFMAMJJASOND"):
    mx = sx+30 + (i+0.5)*(sw-60)/12
    s.append(f'<text x="{mx:.0f}" y="{sy+sh-12}" font-family="Inter,Arial" font-size="13" fill="#6f747d" text-anchor="middle">{m}</text>')
# header strip on screen
s.append(f'<rect x="{sx+24}" y="{sy+16}" width="90" height="8" fill="#c9a45c" opacity=".7"/><rect x="{sx+124}" y="{sy+16}" width="50" height="8" fill="#4a5260"/>')
s.append(f'<text x="{sx+sw-26}" y="{sy+26}" font-family="Inter,Arial" font-size="15" fill="#c9a45c" text-anchor="end" letter-spacing="3">2026</text>')
# side ticker panels
for px in (sx-150, sx+sw+40):
    continue
    s.append(f'<rect x="{px}" y="{sy+70}" width="110" height="150" fill="#0e131a" stroke="#262b33"/>')
    for r in range(6):
        yy = sy+88+r*22
        s.append(f'<rect x="{px+12}" y="{yy}" width="{random.randint(34,52)}" height="7" fill="#5a6270"/>')
        s.append(f'<rect x="{px+72}" y="{yy}" width="26" height="7" fill="{random.choice(["#c9a45c","#8a6b3a","#6f747d"])}"/>')
# ground / reflection
s.append('<rect x="0" y="438" width="1080" height="4" fill="#c9a45c" opacity=".12"/>')
s.append('<rect x="0" y="380" width="1080" height="200" fill="url(#fade)"/>')
s.append('<rect x="0" y="575" width="1080" height="775" fill="#0a0a0a"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
