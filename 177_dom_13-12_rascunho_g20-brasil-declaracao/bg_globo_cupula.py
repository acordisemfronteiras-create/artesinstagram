"""Fundo: globo em malha dourada com arcos de conexão entre 20 pontos,
nascendo atrás de um horizonte com pavilhão com colunata e palmeiras (Miami)."""
import math, random
random.seed(20)
W, H = 1080, 1350
HZ = 430  # horizonte
cx, cy, R = 540, 470, 330  # globo
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d1420"/><stop offset="0.22" stop-color="#16202e"/>
 <stop offset="0.30" stop-color="#2a2a2e"/><stop offset="0.33" stop-color="#3b2f22"/>
 <stop offset="0.40" stop-color="#0c0c0c"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="halo" cx="0.5" cy="0.33" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="ball" cx="0.42" cy="0.32" r="0.75">
 <stop offset="0" stop-color="#22303f"/><stop offset="0.6" stop-color="#111923"/><stop offset="1" stop-color="#090c11"/></radialGradient>
<clipPath id="sky_clip"><rect x="0" y="0" width="1080" height="%d"/></clipPath>
<clipPath id="globe"><circle cx="%d" cy="%d" r="%d"/></clipPath>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.35"/><stop offset="0.12" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.31" stop-color="#0a0a0a" stop-opacity="0.05"/><stop offset="0.38" stop-color="#0a0a0a" stop-opacity="0.75"/>
 <stop offset="0.45" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.65"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%%" height="100%%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5"/>
 <feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
<filter id="glow"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<rect width="100%%" height="100%%" fill="url(#sky)"/>
<rect width="100%%" height="100%%" fill="url(#halo)"/>''' % (HZ, cx, cy, R))
# estrelas
for _ in range(110):
    x, y = random.uniform(0, W), random.uniform(0, HZ - 60)
    if math.hypot(x - cx, y - cy) < R + 8: continue
    s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.uniform(.5,1.5):.2f}" fill="#efe6d6" opacity="{random.uniform(.15,.6):.2f}"/>')
# globo
g = ['<g clip-path="url(#sky_clip)">', f'<circle cx="{cx}" cy="{cy}" r="{R+14}" fill="none" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="10" filter="url(#glow)"/>',
     f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#ball)"/>', '<g clip-path="url(#globe)">']
tilt = math.radians(18)
def proj(lat, lon, rot=0.0):
    la, lo = math.radians(lat), math.radians(lon + rot)
    x = math.cos(la) * math.sin(lo); y = math.sin(la); z = math.cos(la) * math.cos(lo)
    y2 = y * math.cos(tilt) - z * math.sin(tilt); z2 = y * math.sin(tilt) + z * math.cos(tilt)
    return cx + R * x, cy - R * y2, z2
# paralelos e meridianos (só a face visível)
for lat in range(-75, 90, 15):
    pts = [proj(lat, lo) for lo in range(-180, 181, 3)]
    segs, cur = [], []
    for x, y, z in pts:
        if z > 0: cur.append(f'{x:.1f},{y:.1f}')
        elif cur: segs.append(cur); cur = []
    if cur: segs.append(cur)
    for sg in segs:
        g.append(f'<polyline points="{" ".join(sg)}" fill="none" stroke="#c9a45c" stroke-opacity="{0.22 if lat else 0.45}" stroke-width="{1.1 if lat else 1.6}"/>')
for lon in range(-180, 180, 15):
    pts = [proj(la, lon) for la in range(-90, 91, 3)]
    segs, cur = [], []
    for x, y, z in pts:
        if z > 0: cur.append(f'{x:.1f},{y:.1f}')
        elif cur: segs.append(cur); cur = []
    if cur: segs.append(cur)
    for sg in segs:
        g.append(f'<polyline points="{" ".join(sg)}" fill="none" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="1"/>')
# 20 nós e arcos de conexão
nodes = []
while len(nodes) < 20:
    la, lo = random.uniform(-45, 62), random.uniform(-80, 80)
    x, y, z = proj(la, lo)
    if z > 0.25 and y < HZ - 20: nodes.append((la, lo, x, y))
hub = nodes[0]
for i, (la, lo, x, y) in enumerate(nodes):
    j = (i * 7 + 3) % len(nodes)
    la2, lo2, x2, y2 = nodes[j]
    mx, my = (x + x2) / 2, (y + y2) / 2
    dx, dy = mx - cx, my - cy; d = math.hypot(dx, dy) or 1
    lift = 0.35 * math.hypot(x2 - x, y2 - y)
    qx, qy = mx + dx / d * lift, my + dy / d * lift
    op = 0.55 if i % 3 else 0.85
    g.append(f'<path d="M{x:.1f},{y:.1f} Q{qx:.1f},{qy:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="#e3c27e" stroke-opacity="{op*0.6:.2f}" stroke-width="1.4" stroke-dasharray="{"6 5" if i % 4 == 0 else "none"}"/>')
g.append('</g>')
for la, lo, x, y in nodes:
    g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#c9a45c" opacity="0.18"/>')
    g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="#e9cf96"/>')
g.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.6"/>')
g.append('</g>')
s += g
# horizonte: terreno / orla
s.append(f'<rect x="0" y="{HZ}" width="{W}" height="{H-HZ}" fill="#0b0b0c"/>')
s.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="1.5"/>')
# pavilhão baixo com colunata (centro de convenções genérico)
px0, px1, ptop = 300, 780, HZ - 46
s.append(f'<rect x="{px0-20}" y="{ptop-10}" width="{px1-px0+40}" height="10" fill="#141414" stroke="#c9a45c" stroke-opacity="0.35"/>')
s.append(f'<rect x="{px0}" y="{ptop}" width="{px1-px0}" height="{HZ-ptop}" fill="#0f0f10"/>')
for i in range(17):
    x = px0 + 12 + i * (px1 - px0 - 24) / 16
    s.append(f'<rect x="{x-3:.1f}" y="{ptop+4}" width="6" height="{HZ-ptop-4}" fill="#1d1c1a"/>')
    if i < 16:
        s.append(f'<rect x="{x+6:.1f}" y="{ptop+12}" width="{(px1-px0-24)/16-12:.1f}" height="{HZ-ptop-16}" fill="#c9a45c" opacity="{random.uniform(.10,.28):.2f}"/>')
# palmeiras
def palm(x, base, h, lean, sc=1.0):
    tx, ty = x + lean, base - h
    out = [f'<path d="M{x},{base} Q{x+lean*0.3:.1f},{base-h*0.55:.1f} {tx},{ty}" stroke="#121212" stroke-width="{7*sc:.1f}" fill="none" stroke-linecap="round"/>']
    for ang in [-160, -130, -100, -70, -40, -15, 15, 200]:
        a = math.radians(ang); L = 70 * sc
        ex, ey = tx + L * math.cos(a), ty + L * math.sin(a) * 0.6 + 26 * sc
        mx, my = tx + L * 0.55 * math.cos(a), ty + L * 0.55 * math.sin(a) * 0.6 - 10 * sc
        out.append(f'<path d="M{tx},{ty} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" stroke="#121212" stroke-width="{6*sc:.1f}" fill="none" stroke-linecap="round"/>')
    out.append(f'<path d="M{x},{base} Q{x+lean*0.3:.1f},{base-h*0.55:.1f} {tx},{ty}" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="1" fill="none"/>')
    return out
for x, h, lean, sc in [(110, 210, 18, 1.1), (180, 160, -14, 0.9), (250, 120, 10, 0.75), (870, 190, -20, 1.05), (950, 230, 16, 1.15), (830, 120, 8, 0.7), (40, 140, 12, 0.8)]:
    s += palm(x, HZ + 2, h, lean, sc)
s.append('<rect width="100%" height="100%" fill="url(#fade)"/>')
s.append('<rect width="100%" height="100%" fill="url(#vign)"/>')
s.append('<rect width="100%" height="100%" filter="url(#grain)"/>')
s.append('</svg>')
open('bg.svg', 'w').write('\n'.join(s))
print('bg.svg ok')
