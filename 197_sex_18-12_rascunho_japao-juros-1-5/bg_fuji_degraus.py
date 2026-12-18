"""Fundo: amanhecer sobre o Monte Fuji, sol dourado nascendo atrás da montanha, lago com reflexo
e um portal torii na margem. No céu, uma escada dourada de quatro degraus traça o juro do Japão
em 2026: 0,75% no início do ano e três altas até 1,50%."""
import random
random.seed(197)
W, H = 1080, 1350
HZ = 402                                  # linha d'água
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0f1c"/><stop offset=".12" stop-color="#16213a"/><stop offset=".22" stop-color="#3b3446"/><stop offset=".27" stop-color="#8a5f3c"/><stop offset=".297" stop-color="#d49a55"/><stop offset=".298" stop-color="#121216"/><stop offset=".33" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffe6a8"/><stop offset=".55" stop-color="#e8bb6a"/><stop offset="1" stop-color="#b9843c"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#e8b866" stop-opacity=".55"/><stop offset=".45" stop-color="#c9894a" stop-opacity=".18"/><stop offset="1" stop-color="#c9894a" stop-opacity="0"/></radialGradient>
<linearGradient id="fuji" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2d3a"/><stop offset="1" stop-color="#121419"/></linearGradient>
<linearGradient id="snow" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9aa3b3"/><stop offset=".45" stop-color="#e9e4da"/><stop offset=".6" stop-color="#f6e2b8"/><stop offset="1" stop-color="#7f8797"/></linearGradient>
<linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151820"/><stop offset="1" stop-color="#0c0d10"/></linearGradient>
<linearGradient id="refl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8b866" stop-opacity=".55"/><stop offset="1" stop-color="#e8b866" stop-opacity="0"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a6a2e"/><stop offset=".5" stop-color="#e6c27a"/><stop offset="1" stop-color="#c9a45c"/></linearGradient>
<linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#11131a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="b1"><feGaussianBlur stdDeviation="1"/></filter><filter id="b4"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .07"/></feComponentTransfer></filter>
</defs>''']
a = s.append
def R(x,y,w,h,f,o=1,e=''): a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" fill-opacity="{o}" {e}/>')
def L(x1,y1,x2,y2,c,w=1,o=1,e=''): a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}" {e}/>')
def T(x,y,t,sz,f,w=600,anc='middle',ls=0,o=1,fam='Inter,sans-serif'): a(f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{sz}" font-weight="{w}" fill="{f}" fill-opacity="{o}" text-anchor="{anc}" letter-spacing="{ls}">{t}</text>')

R(0,0,W,H,'url(#sky)')
# estrelas no alto
for _ in range(60):
    x, y = random.randint(0,W), random.randint(130,250)
    a(f'<circle cx="{x}" cy="{y}" r="{random.choice([.8,1,1.2])}" fill="#e6ecf4" fill-opacity="{random.uniform(.1,.4):.2f}"/>')
# sol nascendo atrás do Fuji
SX, SY = 556, 236
a(f'<circle cx="{SX}" cy="{SY}" r="230" fill="url(#halo)"/>')
a(f'<circle cx="{SX}" cy="{SY}" r="74" fill="url(#sun)"/>')
for k in range(5):                       # faixas finas de nuvem cruzando o sol
    y = SY-40+k*17
    a(f'<rect x="{SX-140+k*9}" y="{y}" width="{260-k*20}" height="3" rx="1.5" fill="#3b2c22" fill-opacity="{.35-k*.04:.2f}"/>')
# nuvens longas
for (x,y,w,o) in [(40,300,380,.35),(760,318,280,.26),(150,336,260,.25),(820,330,240,.28)]:
    a(f'<rect x="{x}" y="{y}" width="{w}" height="5" rx="2.5" fill="#d8a565" fill-opacity="{o}" filter="url(#b1)"/>')
# Monte Fuji
a(f'<path d="M150 {HZ} C 300 {HZ-40}, 420 {HZ-120}, 500 {HZ-176} L 528 {HZ-196} L 556 {HZ-188} L 584 {HZ-198} L 612 {HZ-180} C 700 {HZ-120}, 820 {HZ-40}, 960 {HZ} Z" fill="url(#fuji)"/>')
a(f'<path d="M500 {HZ-176} L 528 {HZ-196} L 556 {HZ-188} L 584 {HZ-198} L 612 {HZ-180} C 630 {HZ-166}, 645 {HZ-156}, 660 {HZ-148} L 640 {HZ-140} L 626 {HZ-150} L 610 {HZ-128} L 596 {HZ-146} L 578 {HZ-122} L 562 {HZ-146} L 546 {HZ-118} L 532 {HZ-144} L 516 {HZ-126} L 504 {HZ-150} L 486 {HZ-138} L 470 {HZ-150} C 480 {HZ-160}, 490 {HZ-168}, 500 {HZ-176} Z" fill="url(#snow)" fill-opacity=".92"/>')
# morros em camadas
a(f'<path d="M0 {HZ-30} C 120 {HZ-60}, 220 {HZ-44}, 330 {HZ-14} L 330 {HZ} L 0 {HZ} Z" fill="url(#hill)"/>')
a(f'<path d="M760 {HZ-6} C 860 {HZ-50}, 980 {HZ-64}, 1080 {HZ-40} L 1080 {HZ} L 760 {HZ} Z" fill="url(#hill)"/>')
# pinheiros na margem direita
for i in range(16):
    x = 800 + i*18 + random.randint(-4,4); h = random.randint(26,48); b = HZ - random.randint(0,10)
    a(f'<path d="M{x} {b-h} L{x+9} {b} L{x-9} {b} Z" fill="#0b0d11"/>')
# lago
a(f'<rect x="0" y="{HZ}" width="{W}" height="44" fill="url(#lake)"/>')
a(f'<rect x="{SX-40}" y="{HZ}" width="80" height="40" fill="url(#refl)" filter="url(#b4)"/>')
for k in range(6):
    y = HZ+5+k*6; w = 150-k*20
    a(f'<rect x="{SX-w/2+random.randint(-8,8)}" y="{y}" width="{w}" height="2" rx="1" fill="#e8b866" fill-opacity="{.45-k*.07:.2f}"/>')
a(f'<path d="M300 {HZ} L 555 {HZ+36} L 810 {HZ} Z" fill="#1a1d26" fill-opacity=".35"/>')   # reflexo do Fuji
L(0,HZ,W,HZ,'#c9a45c',1,.35)
# torii na margem esquerda (portal genérico)
TX, TY = 196, HZ+6
c = '#1b0f0c'
R(TX-62,TY-138,12,138,c); R(TX+50,TY-138,12,138,c)
a(f'<path d="M{TX-92} {TY-150} Q {TX} {TY-160} {TX+92} {TY-150} L {TX+86} {TY-140} Q {TX} {TY-148} {TX-86} {TY-140} Z" fill="{c}"/>')
R(TX-74,TY-118,148,9,c); R(TX-5,TY-140,10,22,c)
L(TX-92,TY-151,TX+92,TY-151,'#c9a45c',1.2,.55)
a(f'<rect x="{TX-62}" y="{TY}" width="124" height="30" fill="#1b0f0c" fill-opacity=".25" filter="url(#b1)"/>')
# escada dourada do juro em 2026 (no céu, à direita)
x0, xs, base, k = 720, 72, 268, 58          # 0,75% -> 1,50%
vals = [0.75, 1.00, 1.25, 1.50]; labs = ['INÍCIO', '1ª ALTA', '2ª ALTA', '3ª ALTA']
Y = lambda v: base - (v-0.75)*k*4/1.0*0.5
pts = []
for i,v in enumerate(vals):
    x = x0 + i*xs; y = Y(v)
    if i: pts.append(f'L{x} {Y(vals[i-1])} L{x} {y}')
    else: pts.append(f'M{x-30} {y}')
    pts.append(f'L{x+xs-14} {y}')
a(f'<path d="{" ".join(pts)}" fill="none" stroke="url(#gold)" stroke-width="3.2" stroke-linejoin="round"/>')
for i,v in enumerate(vals):
    x = x0 + i*xs; y = Y(v)
    a(f'<circle cx="{x}" cy="{y}" r="{6 if i==3 else 4}" fill="#e6c27a"/>')
    T(x+20, y-12, f'{v:.2f}'.replace('.', ',')+'%', 17 if i==3 else 15, '#f1d99c' if i==3 else '#c9b48a', 600 if i==3 else 500, o=1 if i==3 else .8)
    T(x+20, base+28, labs[i], 13, '#8f8a82', 500, ls=2, o=.85)
if True:
    a(f'<circle cx="{x0+3*xs}" cy="{Y(1.5)}" r="16" fill="#e6c27a" fill-opacity=".18"/>')
# véu de escurecimento para a área do texto

R(0,0,W,H,'#000',1,'filter="url(#grain)"')
a('</svg>')
open('bg.svg','w').write('\n'.join(s))
print('ok')
