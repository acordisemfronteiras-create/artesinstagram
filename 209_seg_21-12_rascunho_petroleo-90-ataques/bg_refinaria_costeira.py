"""Post 209 (21/12/2026). Fundo: refinaria costeira à noite. Colunas de destilação com passarelas iluminadas,
esferas de gás, tanques, tubovia e chama de segurança no flare; água escura com reflexos que somem no preto."""
import random, sys, math
random.seed(209)
W, H = 1080, 1350
HZ = 430
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b13"/><stop offset=".14" stop-color="#0f1928"/><stop offset=".25" stop-color="#1d2432"/><stop offset=".318" stop-color="#4a3522"/><stop offset=".32" stop-color="#0d0e12"/><stop offset=".40" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#e0a656" stop-opacity=".5"/><stop offset=".5" stop-color="#b07a3c" stop-opacity=".15"/><stop offset="1" stop-color="#b07a3c" stop-opacity="0"/></radialGradient>
<radialGradient id="fg"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".7"/><stop offset=".35" stop-color="#e08a3a" stop-opacity=".22"/><stop offset="1" stop-color="#e08a3a" stop-opacity="0"/></radialGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#151a23"/><stop offset=".62" stop-color="#3a4250"/><stop offset=".86" stop-color="#6a5a40"/><stop offset="1" stop-color="#1a1d25"/></linearGradient>
<linearGradient id="tank" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#12161e"/><stop offset=".55" stop-color="#2b323e"/><stop offset=".85" stop-color="#4c4334"/><stop offset="1" stop-color="#14171e"/></linearGradient>
<radialGradient id="sph" cx=".64" cy=".34" r=".72"><stop offset="0" stop-color="#7c6c4e"/><stop offset=".35" stop-color="#3c4350"/><stop offset="1" stop-color="#10141b"/></radialGradient>
<linearGradient id="flame" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff0c4"/><stop offset=".4" stop-color="#f0b657"/><stop offset="1" stop-color="#c9702c" stop-opacity=".1"/></linearGradient>
<linearGradient id="fadeW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="topf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070a10" stop-opacity=".75"/><stop offset="1" stop-color="#070a10" stop-opacity="0"/></linearGradient>
<filter id="b1"><feGaussianBlur stdDeviation="1.2"/></filter><filter id="b4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="9"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .07"/></feComponentTransfer></filter>
</defs>''']
a = s.append
def R(x,y,w,h,f,o=1,e=''): a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" fill-opacity="{o}" {e}/>')
def L(x1,y1,x2,y2,c,w=1,o=1): a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}"/>')
def lamp(x,y,r=1.8,o=.95,c='#ffd998'):
    a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*3.6:.1f}" fill="#e6b45e" fill-opacity="{.16*o:.2f}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" fill-opacity="{o}"/>')

R(0,0,W,H,'url(#sky)')
for _ in range(80):
    a(f'<circle cx="{random.randint(0,W)}" cy="{random.randint(130,300)}" r="{random.choice([.7,1,1.3])}" fill="#e6ecf4" fill-opacity="{random.uniform(.06,.32):.2f}"/>')
a(f'<ellipse cx="600" cy="{HZ-6}" rx="620" ry="150" fill="url(#glow)"/>')

# silhueta distante
x = 0
while x < W:
    w = random.randint(14,46); h = random.choice([12,18,26,38,54,30])
    R(x, HZ-h, w, h, '#141823', .9)
    if random.random()<.45: lamp(x+w/2, HZ-h-2, 1, .5)
    x += w+random.randint(2,16)

def column(x, w, h, n):
    t = HZ-h
    a(f'<path d="M{x} {HZ} V{t+w*.45:.1f} Q{x} {t} {x+w/2} {t} Q{x+w} {t} {x+w} {t+w*.45:.1f} V{HZ} Z" fill="url(#col)"/>')
    L(x+w/2, t, x+w/2, t-16, '#3a4250', 2.4)
    for i in range(n):
        y = t+w*.6 + i*(h-w*.6-26)/max(1,n-1)
        R(x-9, y, w+18, 3.4, '#4a4f5a')
        for k in range(4): L(x-8+k*(w+16)/3, y-9, x-8+k*(w+16)/3, y, '#4a4f5a', 1)
        L(x-9, y-9, x+w+9, y-9, '#4a4f5a', 1.1)
        lamp(x-8 if i%2 else x+w+8, y-4, 1.9)
        if i%2==0: lamp(x+w*.3, y+8, 1.3, .7)
    # escada lateral + tubo descendente
    L(x+w+14, t+w*.7, x+w+14, HZ, '#59616e', 4); L(x+w*.8, t+w*.7, x+w+14, t+w*.7, '#59616e', 4)

def sphere(cx, r):
    cy = HZ-r-22
    for k in (-.8,-.4,0,.4,.8): L(cx+k*r, cy+r*.3, cx+k*r, HZ, '#2c323d', 4)
    L(cx-r*.8, HZ-6, cx+r*.8, HZ-6, '#2c323d', 2.5)
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sph)"/>')
    a(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*.2:.1f}" fill="none" stroke="#c9a45c" stroke-opacity=".35" stroke-width="1.6"/>')
    a(f'<path d="M{cx-r*.95:.1f} {cy+r*.3:.1f} Q{cx} {cy-r*1.0:.1f} {cx+r*.12:.1f} {cy-r}" fill="none" stroke="#6b7280" stroke-opacity=".6" stroke-width="2"/>')
    R(cx-9, cy-r-6, 18, 6, '#4a4f5a'); lamp(cx, cy-r-9, 2)

def tank(x, w, h):
    t = HZ-h
    R(x, t, w, h, 'url(#tank)')
    a(f'<ellipse cx="{x+w/2}" cy="{t}" rx="{w/2}" ry="7" fill="#343b47"/>')
    for k in (.33,.66): L(x, t+h*k, x+w, t+h*k, '#0e1218', 1.2, .8)
    n = 11
    for i in range(n):
        L(x+8+i*(w-16)/n, HZ-4-i*(h-8)/n, x+8+(i+1)*(w-16)/n, HZ-4-(i+1)*(h-8)/n, '#8b7850', 1.7, .7)
    lamp(x+w-6, t-5, 1.8); lamp(x+6, t-5, 1.3, .6)

# flare (torre treliçada com chama) à esquerda
fx, ft = 150, 196
L(fx-22, HZ, fx-4, ft, '#39404c', 3); L(fx+22, HZ, fx+4, ft, '#39404c', 3); L(fx, HZ, fx, ft-8, '#4a505c', 4)
y0 = HZ
while y0 > ft+12:
    k = (y0-ft)/(HZ-ft); k2 = (y0-20-ft)/(HZ-ft)
    L(fx-4-18*k, y0, fx+4+18*k2, y0-20, '#39404c', 1.3); L(fx+4+18*k, y0, fx-4-18*k2, y0-20, '#39404c', 1.3)
    y0 -= 20
a(f'<circle cx="{fx+10}" cy="{ft-30}" r="120" fill="url(#fg)"/>')
f = f'M{fx-6} {ft-6} C{fx-16} {ft-28} {fx+4} {ft-38} {fx+10} {ft-60} C{fx+20} {ft-46} {fx+36} {ft-50} {fx+44} {ft-62} C{fx+42} {ft-34} {fx+24} {ft-14} {fx+6} {ft-6} Z'
a(f'<path d="{f}" fill="#f0a94e" fill-opacity=".5" filter="url(#b4)"/><path d="{f}" fill="url(#flame)"/>')

tank(222, 120, 74); tank(356, 92, 98)
column(478, 34, 196, 5); column(538, 46, 262, 7); column(612, 28, 168, 4); column(664, 38, 222, 6)
# forno com chaminé
a(f'<path d="M726 {HZ} V{HZ-86} L742 {HZ-116} H792 L808 {HZ-86} V{HZ} Z" fill="#232935"/>')
R(758, HZ-206, 18, 92, 'url(#col)'); 
for y in (HZ-196, HZ-160): R(756, y, 22, 5, '#8d4a32', .8)
lamp(767, HZ-212, 2.2, .95, '#ff9a72')
for i in range(4): R(738+i*16, HZ-60, 9, 24, '#f0b657', .55)
sphere(872, 50); sphere(988, 44)

# tubovia em primeiro plano
for i,(y,c,w) in enumerate([(HZ-30,'#4b4636',5),(HZ-22,'#363c48',5),(HZ-14,'#5a4c32',4)]):
    L(0, y, 836, y, c, w); L(0, y-1.6, 836, y-1.6, '#c9a45c', .8, .35)
for x in range(20, 836, 68):
    L(x, HZ-34, x, HZ, '#262c37', 5)
    lamp(x, HZ-38, 1.5, .8)
R(0, HZ-3, W, 7, '#11141b')
L(0, HZ-3, W, HZ-3, '#c9a45c', 1, .3)

# água + reflexos
R(0, HZ+4, W, 130, '#0c0e13')
refl = [(150,'#f0a94e',26,.55),(495,'#e6b45e',10,.3),(561,'#e6b45e',15,.4),(626,'#e6b45e',8,.25),(683,'#e6b45e',12,.35),(767,'#e08a5a',12,.35),(872,'#c9a45c',18,.25),(988,'#c9a45c',16,.25),(282,'#c9a45c',12,.2),(402,'#c9a45c',10,.2)]
for x,c,w,o in refl:
    for k in range(9):
        y = HZ+10+k*8
        ww = w*(1+random.uniform(-.4,.9)); R(x-ww/2+random.uniform(-6,6), y, ww, 2, c, o*(1-k/9), 'rx="1"')
for _ in range(46):
    x = random.randint(0,W); y = random.randint(HZ+8, HZ+80); L(x, y, x+random.randint(20,90), y, '#3c4454', 1, random.uniform(.1,.35))
R(0, HZ+4, W, 90, 'url(#fadeW)'); R(0, HZ+93, W, H-HZ-93, '#0a0a0a')
R(0,0,W,150,'url(#topf)')
R(0,0,W,H,'#000',1,'filter="url(#grain)"')
a('</svg>')
open(sys.argv[1] if len(sys.argv)>1 else 'bg.svg','w').write('\n'.join(s))
