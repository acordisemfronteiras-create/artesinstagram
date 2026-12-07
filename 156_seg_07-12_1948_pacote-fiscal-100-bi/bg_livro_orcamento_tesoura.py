"""Fundo: livro-razão do Orçamento 2027 aberto sobre a mesa, com uma tesoura dourada
cortando uma coluna de despesas; ao fundo, um telão de pregão com a linha em queda.
Tema: 2ª etapa do ajuste fiscal (R$ 100,4 bi em 2027) e reação do mercado."""
import math, random
random.seed(712)
W, H = 1080, 1350
HZ = 430

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e131b"/><stop offset="0.22" stop-color="#141a23"/>
 <stop offset="0.31" stop-color="#1c1a17"/><stop offset="0.34" stop-color="#2a2118"/>
 <stop offset="0.38" stop-color="#100f0d"/><stop offset="0.5" stop-color="#0b0b0b"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="lamp" cx="0.38" cy="0.27" r="0.45">
 <stop offset="0" stop-color="#d9ad62" stop-opacity="0.22"/><stop offset="0.55" stop-color="#d9ad62" stop-opacity="0.05"/>
 <stop offset="1" stop-color="#d9ad62" stop-opacity="0"/></radialGradient>
<linearGradient id="page" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#2b2822"/><stop offset="1" stop-color="#1a1815"/></linearGradient>
<linearGradient id="pageR" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#302c25"/><stop offset="1" stop-color="#1c1a16"/></linearGradient>
<linearGradient id="screen" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#111821"/><stop offset="1" stop-color="#0c1117"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#f0d494"/><stop offset="0.5" stop-color="#c9a45c"/><stop offset="1" stop-color="#8a6c34"/></linearGradient>
<linearGradient id="desk" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#3a2c1c" stop-opacity="0.75"/><stop offset="0.35" stop-color="#16120d" stop-opacity="0.9"/>
 <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.335" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.43" stop-color="#0a0a0a" stop-opacity="0.85"/><stop offset="0.5" stop-color="#0a0a0a" stop-opacity="1"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.3" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/></radialGradient>
<filter id="glow"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="soft"><feGaussianBlur stdDeviation="10"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7"/>
 <feColorMatrix values="0 0 0 0 0.5 0 0 0 0 0.5 0 0 0 0 0.5 0 0 0 0.05 0"/></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#lamp)"/>')

# ---------- telão de pregão ao fundo (direita) ----------
sx0, sy0, sx1, sy1 = 690, 160, 1010, 360
s.append(f'<rect x="{sx0-8}" y="{sy0-8}" width="{sx1-sx0+16}" height="{sy1-sy0+16}" rx="6" fill="#07090c" stroke="#2a2824"/>')
s.append(f'<rect x="{sx0}" y="{sy0}" width="{sx1-sx0}" height="{sy1-sy0}" fill="url(#screen)"/>')
for i in range(1, 6):
    y = sy0 + i*(sy1-sy0)/6
    s.append(f'<line x1="{sx0}" y1="{y:.0f}" x2="{sx1}" y2="{y:.0f}" stroke="#1f2a36" stroke-width="1"/>')
for i in range(1, 10):
    x = sx0 + i*(sx1-sx0)/10
    s.append(f'<line x1="{x:.0f}" y1="{sy0}" x2="{x:.0f}" y2="{sy1}" stroke="#18212b" stroke-width="1"/>')
# cinco pregões em queda (candles)
pts = []
y = sy0 + 50
cw = (sx1-sx0-40)/5
for i in range(5):
    cx = sx0 + 30 + i*cw + cw/2 - 10
    o = y; c = y + random.uniform(18, 30) if i < 4 else y + 16
    hi = min(o, c) - random.uniform(6, 14); lo = max(o, c) + random.uniform(6, 14)
    s.append(f'<line x1="{cx:.0f}" y1="{hi:.0f}" x2="{cx:.0f}" y2="{lo:.0f}" stroke="#8f7a55" stroke-width="2"/>')
    s.append(f'<rect x="{cx-11:.0f}" y="{o:.0f}" width="22" height="{c-o:.0f}" fill="#6b5a3e" stroke="#c9a45c" stroke-width="1.5"/>')
    pts.append((cx, c)); y = c
path = " ".join(f"{'M' if i==0 else 'L'}{x:.0f},{y:.0f}" for i, (x, y) in enumerate(pts))
s.append(f'<path d="{path}" fill="none" stroke="#c9a45c" stroke-width="5" opacity=".35" filter="url(#glow)"/>')
s.append(f'<path d="{path}" fill="none" stroke="#e2c27f" stroke-width="2" stroke-dasharray="6 6"/>')
lx, ly = pts[-1]
s.append(f'<circle cx="{lx:.0f}" cy="{ly:.0f}" r="7" fill="#e2c27f"/><circle cx="{lx:.0f}" cy="{ly:.0f}" r="16" fill="#e2c27f" opacity=".18"/>')
# faixa de cotações (ticker) sob o telão
s.append(f'<rect x="{sx0}" y="{sy1+16}" width="{sx1-sx0}" height="22" fill="#0b0e12" stroke="#23211d"/>')
x = sx0 + 10
while x < sx1 - 40:
    w = random.choice([34, 46, 58])
    s.append(f'<rect x="{x}" y="{sy1+24}" width="{w}" height="6" rx="2" fill="#8f8a82" opacity=".45"/>')
    s.append(f'<path d="M{x+w+8},{sy1+23} l5,8 l5,-8 z" fill="#c9a45c" opacity=".7"/>')
    x += w + 34

# ---------- mesa ----------
s.append(f'<rect x="0" y="{HZ-30}" width="{W}" height="{H-HZ+30}" fill="url(#desk)"/>')
s.append(f'<line x1="0" y1="{HZ-30}" x2="{W}" y2="{HZ-30}" stroke="#c9a45c" stroke-opacity=".35" stroke-width="1.5"/>')
s.append(f'<ellipse cx="380" cy="{HZ-24}" rx="420" ry="22" fill="#d9ad62" opacity=".10" filter="url(#soft)"/>')

# ---------- livro-razão aberto ----------
# páginas em leve perspectiva: base larga embaixo, topo mais estreito
L = [(110, 405), (360, 412), (366, 168), (170, 150)]
R = [(366, 412), (620, 405), (560, 150), (366, 168)]
s.append(f'<polygon points="100,412 366,422 630,412 625,418 366,430 95,418" fill="#0d0c0a"/>')  # capa
for poly, fill in ((L, "url(#page)"), (R, "url(#pageR)")):
    s.append('<polygon points="' + " ".join(f"{x},{y}" for x, y in poly) + f'" fill="{fill}" stroke="#4a4136" stroke-width="1.2"/>')
s.append('<line x1="366" y1="168" x2="366" y2="412" stroke="#0e0d0b" stroke-width="3"/>')
s.append('<line x1="369" y1="168" x2="369" y2="412" stroke="#6b5a3e" stroke-opacity=".5" stroke-width="1"/>')

def lerp(a, b, t): return a + (b - a) * t
def on_page(poly, u, v):
    # u: 0 (esq) -> 1 (dir); v: 0 (topo) -> 1 (base)
    (bl, br, tr, tl) = poly
    x_top = lerp(tl[0], tr[0], u); y_top = lerp(tl[1], tr[1], u)
    x_bot = lerp(bl[0], br[0], u); y_bot = lerp(bl[1], br[1], u)
    return lerp(x_top, x_bot, v), lerp(y_top, y_bot, v)

# título dourado no topo da página esquerda
x0, y0 = on_page(L, .12, .07); x1, y1 = on_page(L, .62, .07)
s.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#c9a45c" stroke-width="5" stroke-linecap="round" opacity=".85"/>')
x0, y0 = on_page(L, .12, .12); x1, y1 = on_page(L, .42, .12)
s.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#8f8a82" stroke-width="3" stroke-linecap="round" opacity=".6"/>')
# linhas do razão (esquerda) com valores
for i in range(11):
    v = .2 + i*.068
    a = on_page(L, .06, v); b = on_page(L, .96, v)
    s.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="#4a4136" stroke-width="1"/>')
    t0 = on_page(L, .1, v - .025); t1 = on_page(L, .1 + random.uniform(.25, .45), v - .025)
    s.append(f'<line x1="{t0[0]:.0f}" y1="{t0[1]:.0f}" x2="{t1[0]:.0f}" y2="{t1[1]:.0f}" stroke="#a9a39a" stroke-width="2.4" stroke-linecap="round" opacity=".45"/>')
    n0 = on_page(L, .7, v - .025); n1 = on_page(L, .9, v - .025)
    s.append(f'<line x1="{n0[0]:.0f}" y1="{n0[1]:.0f}" x2="{n1[0]:.0f}" y2="{n1[1]:.0f}" stroke="#d4cdc2" stroke-width="2.4" stroke-linecap="round" opacity=".5"/>')
# página direita: colunas de despesa (barras) com uma coluna sendo cortada
bars = [.78, .62, .70, .55, .66, .48]
for i, hgt in enumerate(bars):
    u0 = .1 + i*.14; u1 = u0 + .085
    vb = .9; vt = vb - hgt*.72
    p = [on_page(R, u0, vb), on_page(R, u1, vb), on_page(R, u1, vt), on_page(R, u0, vt)]
    cut = i == 3
    fill = "#c9a45c" if cut else "#5a4d3a"
    op = ".9" if cut else ".75"
    s.append('<polygon points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in p) + f'" fill="{fill}" opacity="{op}"/>')
# linha-limite (teto do gasto) tracejada sobre as colunas
a = on_page(R, .05, .9 - .58*.72); b = on_page(R, .95, .9 - .58*.72)
s.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="#e2c27f" stroke-width="2" stroke-dasharray="8 6"/>')
# base da página direita
a = on_page(R, .06, .92); b = on_page(R, .94, .92)
s.append(f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="#6b5a3e" stroke-width="1.4"/>')
# pedaço cortado caindo, acima da coluna 4
u0 = .1 + 3*.14; u1 = u0 + .085
vt = .9 - .55*.72
c0 = on_page(R, u0, vt); c1 = on_page(R, u1, vt)
s.append(f'<g transform="rotate(-14 {c1[0]+30:.0f} {c1[1]-40:.0f})"><rect x="{c0[0]+22:.0f}" y="{c0[1]-58:.0f}" width="{c1[0]-c0[0]:.0f}" height="26" fill="#c9a45c" opacity=".55"/></g>')

# ---------- tesoura dourada ----------
px, py = 600, 205   # pivô
ang = 148
def blade(sign):
    return (f'<path d="M0,0 C40,{-10*sign} 120,{-9*sign} 190,{-2*sign} L190,{1*sign} C120,{4*sign} 40,{6*sign} 0,{8*sign} Z" '
            'fill="url(#gold)" stroke="#f0d494" stroke-opacity=".5" stroke-width="1"/>')
s.append(f'<g transform="translate({px} {py}) rotate({ang}) scale(.72)">')
s.append(f'<ellipse cx="60" cy="0" rx="150" ry="40" fill="#d9ad62" opacity=".10" filter="url(#soft)"/>')
s.append(f'<g transform="rotate(13)">{blade(1)}</g>')
s.append(f'<g transform="rotate(-13)">{blade(-1)}</g>')
for rot in (13, -13):
    s.append(f'<g transform="rotate({180+rot})"><line x1="0" y1="0" x2="62" y2="0" stroke="url(#gold)" stroke-width="10" stroke-linecap="round"/>'
             f'<ellipse cx="100" cy="0" rx="40" ry="26" fill="none" stroke="url(#gold)" stroke-width="10"/></g>')
s.append('<circle cx="0" cy="0" r="9" fill="#1a1815" stroke="#f0d494" stroke-width="3"/>')
s.append('</g>')

# brilhos/partículas douradas
for _ in range(40):
    x, y = random.uniform(80, 1000), random.uniform(120, 400)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.6,1.6):.1f}" fill="#e2c27f" fill-opacity="{random.uniform(.08,.3):.2f}"/>')

s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".6"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("bg.svg ok")
