import random, sys, math
from pathlib import Path
random.seed(30)
W, H = 1080, 1350
HZ = 360   # horizonte
VPX = 540  # ponto de fuga
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b1220"/><stop offset="0.55" stop-color="#1a2230"/>
 <stop offset="0.86" stop-color="#3b3022"/><stop offset="1" stop-color="#5a4128"/></linearGradient>
<linearGradient id="field" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2a2a1a"/><stop offset="0.5" stop-color="#17170f"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="1" r="0.6"><stop offset="0" stop-color="#e0b468" stop-opacity="0.45"/><stop offset="1" stop-color="#e0b468" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.37" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.45" stop-color="#0a0a0a" stop-opacity="0.8"/><stop offset="0.52" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8"><stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>
<filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0.5 0 0 0 0 0.5 0 0 0 0 0.5 0 0 0 0.05 0"/></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="#0a0a0a"/>')
s.append(f'<rect width="{W}" height="{HZ}" fill="url(#sky)"/>')
s.append(f'<ellipse cx="{VPX}" cy="{HZ}" rx="620" ry="160" fill="url(#glow)"/>')
# estrelas
for _ in range(90):
    x, y = random.uniform(0, W), random.uniform(0, HZ-170)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.5,1.5):.1f}" fill="#efe6d6" fill-opacity="{random.uniform(.15,.6):.2f}"/>')
# orbita + satelite
s.append('<path d="M -40 300 Q 540 120 1120 230" fill="none" stroke="#c9a45c" stroke-opacity="0.22" stroke-dasharray="3 9"/>')
sx, sy = 850, 190
s.append(f'<polygon points="{sx-6},{sy+18} {sx+6},{sy+18} {sx+250},{HZ} {sx-330},{HZ}" fill="url(#beam)"/>')
s.append(f'<g transform="translate({sx},{sy}) rotate(-14)">'
         '<rect x="-56" y="-9" width="40" height="18" fill="#1d2634" stroke="#c9a45c" stroke-opacity=".7"/>'
         '<rect x="16" y="-9" width="40" height="18" fill="#1d2634" stroke="#c9a45c" stroke-opacity=".7"/>'
         + ''.join(f'<line x1="{x}" y1="-9" x2="{x}" y2="9" stroke="#c9a45c" stroke-opacity=".35"/>' for x in (-46,-36,-26,26,36,46)) +
         '<line x1="-16" y1="0" x2="16" y2="0" stroke="#8f8a82" stroke-width="2"/>'
         '<rect x="-11" y="-13" width="22" height="26" rx="3" fill="#2b2f36" stroke="#d9b26c" stroke-width="1.5"/>'
         '<circle cx="0" cy="17" r="4" fill="#e3b96a"/></g>')
# floresta no horizonte (silhueta de copas)
def treeline(y0, amp, col, op, step):
    pts = [f"0,{HZ+10}"]
    x = 0
    while x <= W:
        h = y0 - random.uniform(0, amp)
        pts.append(f"{x:.0f},{h:.0f}")
        x += random.uniform(step*0.6, step*1.4)
    pts.append(f"{W},{HZ+10}")
    s.append(f'<polygon points="{" ".join(pts)}" fill="{col}" fill-opacity="{op}"/>')
treeline(HZ-18, 26, "#1a2a20", 0.9, 14)
treeline(HZ-6, 20, "#0f1a13", 1, 10)
# copas arredondadas a esquerda e direita
for _ in range(60):
    side = random.choice((0,1))
    x = random.uniform(0, 300) if side == 0 else random.uniform(780, W)
    r = random.uniform(10, 22)
    s.append(f'<circle cx="{x:.0f}" cy="{HZ-8-random.uniform(0,22):.0f}" r="{r:.0f}" fill="#0d1811"/>')
# campo
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="url(#field)"/>')
# linhas de plantio convergindo ao ponto de fuga
for i in range(-30, 31):
    xb = VPX + i * 70
    s.append(f'<line x1="{VPX + i*3:.0f}" y1="{HZ+2}" x2="{xb}" y2="{H*0.62:.0f}" stroke="#4d5a2c" stroke-opacity="{0.55 - abs(i)*0.012:.2f}" stroke-width="1.6"/>')
# linhas transversais (perspectiva)
def yp(t):  # t 0..1 de profundidade
    return HZ + (t**2.2) * (H*0.62 - HZ)
for k in range(1, 18):
    y = yp(k/17)
    s.append(f'<line x1="0" y1="{y:.1f}" x2="{W}" y2="{y:.1f}" stroke="#3b4424" stroke-opacity="0.35"/>')
# talhoes georreferenciados (poligonos dourados tracejados)
def P(u, t):  # u: -1..1 lateral, t profundidade
    y = yp(t)
    half = 30 + (t**2.2) * 1400
    return VPX + u*half, y
plots = [((-0.95,-0.4),(0.28,0.5)), ((-0.3,0.2),(0.2,0.44)), ((0.3,0.95),(0.3,0.52))]
for (u0,u1),(t0,t1) in plots:
    a,b,c,d = P(u0,t0),P(u1,t0),P(u1,t1),P(u0,t1)
    pts = " ".join(f"{x:.0f},{y:.0f}" for x,y in (a,b,c,d))
    s.append(f'<polygon points="{pts}" fill="#c9a45c" fill-opacity="0.07" stroke="#d9b26c" stroke-opacity="0.8" stroke-width="2" stroke-dasharray="10 6"/>')
    for x,y in (a,b,c,d):
        s.append(f'<rect x="{x-4:.0f}" y="{y-4:.0f}" width="8" height="8" fill="#0a0a0a" stroke="#e3b96a" stroke-width="1.5"/>')
# pinos de geolocalizacao
def pin(x, y, sc):
    s.append(f'<ellipse cx="{x}" cy="{y}" rx="{14*sc:.0f}" ry="{5*sc:.0f}" fill="#e3b96a" fill-opacity="0.25" filter="url(#soft)"/>')
    s.append(f'<path transform="translate({x},{y}) scale({sc})" d="M0 0 C -6 -14 -18 -22 -18 -36 A 18 18 0 1 1 18 -36 C 18 -22 6 -14 0 0 Z" fill="#c9a45c" stroke="#f1d79a" stroke-width="1.2"/>')
    s.append(f'<circle cx="{x}" cy="{y-36*sc:.0f}" r="{7*sc:.1f}" fill="#0a0a0a"/>')
pin(*[round(v) for v in ((P(-0.66,0.45)))], 1.0)
pin(*[round(v) for v in ((P(-0.05,0.38)))], 0.8)
pin(*[round(v) for v in ((P(0.62,0.47)))], 1.1)
# coordenadas ficticias discretas
s.append('<text x="96" y="250" font-family="monospace" font-size="15" fill="#c9a45c" fill-opacity="0.45">LAT −27.10 · LON −52.61</text>')
s.append('<text x="96" y="272" font-family="monospace" font-size="15" fill="#c9a45c" fill-opacity="0.35">CORTE 31.12.2020</text>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect width="{W}" height="{H}" filter="url(#grain)"/>')
s.append('</svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text("\n".join(s))
print("ok")
