"""Fundo: dois cilindros de vidro com líquido dourado, na mesma escala, sobre um parapeito
de pedra, com a silhueta do Congresso ao anoitecer. Esquerda: R$ 108,5 bi (regra da meta);
direita: R$ 43,8 bi (com as despesas fora da meta). Tracejado: meta de R$ 73,2 bi."""
import random, sys
from pathlib import Path
random.seed(196)
W, H = 1080, 1350
BASE, K = 414, 2.15                       # y do zero e px por bilhão
Y = lambda v: BASE - v*K
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset=".2" stop-color="#1b2a40"/><stop offset=".285" stop-color="#4a4038"/><stop offset=".31" stop-color="#6b5231"/><stop offset=".33" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="liq" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6e4f1c"/><stop offset=".16" stop-color="#d9b264"/><stop offset=".3" stop-color="#f3d697"/><stop offset=".55" stop-color="#c9a45c"/><stop offset="1" stop-color="#553c14"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#cfe0f0" stop-opacity=".34"/><stop offset=".12" stop-color="#cfe0f0" stop-opacity=".08"/><stop offset=".8" stop-color="#0a1018" stop-opacity=".16"/><stop offset="1" stop-color="#cfe0f0" stop-opacity=".26"/></linearGradient>
<linearGradient id="brass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4b3714"/><stop offset=".25" stop-color="#e0bd74"/><stop offset=".6" stop-color="#9c7a3a"/><stop offset="1" stop-color="#33250d"/></linearGradient>
<linearGradient id="brassV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0bd74"/><stop offset="1" stop-color="#4b3714"/></linearGradient>
<linearGradient id="stone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3f46"/><stop offset=".3" stop-color="#20242a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="refl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3b96a" stop-opacity=".38"/><stop offset="1" stop-color="#e3b96a" stop-opacity="0"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#e3b96a" stop-opacity=".30"/><stop offset="1" stop-color="#e3b96a" stop-opacity="0"/></radialGradient>
<linearGradient id="top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity=".55"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="0"/></linearGradient>
<filter id="b2"><feGaussianBlur stdDeviation="1.1"/></filter><filter id="b6"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .07"/></feComponentTransfer></filter>
</defs>''']
a = s.append
def R(x,y,w,h,f,o=1,e=''): a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" fill-opacity="{o}" {e}/>')
def L(x1,y1,x2,y2,c,w=1,o=1,e=''): a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}" {e}/>')
def E(cx,cy,rx,ry,f,o=1,e=''): a(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx}" ry="{ry}" fill="{f}" fill-opacity="{o}" {e}/>')
def T(x,y,t,sz,f,w=600,anc='start',ls=0,o=1): a(f'<text x="{x}" y="{y}" font-family="Inter,sans-serif" font-size="{sz}" font-weight="{w}" fill="{f}" fill-opacity="{o}" text-anchor="{anc}" letter-spacing="{ls}">{t}</text>')

R(0,0,W,H,'url(#sky)')
for _ in range(70):
    sx, sy = random.randint(0,W), random.randint(6,230)
    if 110 < sx < 225 and 140 < sy < 225: continue            # não encostar nos rótulos
    a(f'<circle cx="{sx}" cy="{sy}" r="{random.choice([.8,1,1.3])}" fill="#dfe6ee" fill-opacity="{random.uniform(.1,.45):.2f}"/>')
# silhueta do Congresso ao fundo, entre os cilindros
a('<g filter="url(#b2)" opacity=".95">')
hz = 400
R(0,hz,W,20,'#0c1016')
R(440,hz-14,200,14,'#11161e')                                   # plataforma
for x in (527,545): 
    R(x,hz-112,14,100,'#141b25')
    for k in range(15):
        if random.random()<.6: R(x+random.choice([2,6,9]),hz-106+k*6,3,2.4,'#f0cd86',random.uniform(.4,.85))
R(541,hz-66,4,8,'#141b25')
a(f'<path d="M466 {hz-14} A26 17 0 0 1 518 {hz-14} Z" fill="#1a222d"/>')
a(f'<path d="M572 {hz-28} L634 {hz-28} A31 16 0 0 1 572 {hz-28} Z" fill="#1a222d"/>')
L(440,hz-14,640,hz-14,'#c9a45c',1,.5)
a('</g>')

# parapeito
R(0,BASE+6,W,70,'url(#stone)'); L(0,BASE+6,W,BASE+6,'#8b7a58',1.4,.6)

def cyl(cx, v, ghost=None):
    r, ry = 92, 13; x = cx-r; top = 152
    E(cx, (Y(v)+BASE)/2, 230, 170, 'url(#glow)')
    a(f'<rect x="{x}" y="{BASE+8}" width="{2*r}" height="44" fill="url(#refl)" filter="url(#b6)"/>')
    # fundo do vidro
    E(cx, top, r, ry, '#0b1119', .55, 'stroke="#b9cbdc" stroke-opacity=".55" stroke-width="1.4"')
    # líquido
    yl = Y(v)
    a(f'<path d="M{x+5} {yl} L{x+5} {BASE-4} A{r-5} {ry} 0 0 0 {cx+r-5} {BASE-4} L{cx+r-5} {yl} Z" fill="url(#liq)"/>')
    for i in range(1,5):
        yy = yl+(BASE-yl)*i/5; a(f'<path d="M{x+5} {yy:.1f} A{r-5} {ry} 0 0 0 {cx+r-5} {yy:.1f}" fill="none" stroke="#fff0c8" stroke-opacity=".10"/>')
    E(cx, yl, r-5, ry-1, '#f7dfa8', .96); E(cx-12, yl-1, r-34, ry-6, '#fff3d2', .55)
    for _ in range(int(v/6)):
        bx, by = random.uniform(x+22,cx+r-24), random.uniform(yl+18,BASE-10)
        a(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{random.uniform(1.2,3):.1f}" fill="#fff3d2" fill-opacity=".35"/>')
    if ghost:                                                    # parte que sai
        yg = Y(ghost)
        a(f'<path d="M{x+5} {yg} A{r-5} {ry-1} 0 0 1 {cx+r-5} {yg} A{r-5} {ry-1} 0 0 1 {x+5} {yg} M{x+5} {yg} V{yl} M{cx+r-5} {yg} V{yl}" fill="none" stroke="#e3b96a" stroke-width="1.8" stroke-dasharray="6 6" stroke-opacity=".75"/>')
        R(x+5, yg, 2*r-10, yl-yg, '#c9a45c', .07)
    # vidro da frente
    a(f'<path d="M{x} {top} L{x} {BASE} A{r} {ry} 0 0 0 {cx+r} {BASE} L{cx+r} {top} A{r} {ry} 0 0 1 {x} {top} Z" fill="url(#glass)" stroke="#b9cbdc" stroke-opacity=".4" stroke-width="1.2"/>')
    a(f'<path d="M{x} {top} A{r} {ry} 0 0 0 {cx+r} {top}" fill="none" stroke="#e8f1fa" stroke-opacity=".75" stroke-width="2"/>')
    R(x+15, top+22, 7, BASE-top-40, '#ffffff', .16, 'rx="3.5"'); R(x+27, top+22, 2.5, BASE-top-60, '#ffffff', .10, 'rx="1"')
    for g in range(0, 120, 10):                                  # graduação
        yy = Y(g)+9; L(cx+r-(26 if g%50==0 else 15), yy, cx+r-3, yy-2, '#f1e8d8', 1.2, .45)
    # base de latão
    a(f'<path d="M{x-8} {BASE-5} A{r+8} {ry+2} 0 0 0 {cx+r+8} {BASE-5} L{cx+r+8} {BASE+7} A{r+8} {ry+2} 0 0 1 {x-8} {BASE+7} Z" fill="url(#brass)"/>')

A, B = 330, 750
cyl(A, 108.5); cyl(B, 43.8, 108.5)
# linha da meta
ym = Y(73.2)
L(A-92-18, ym, B+92+18, ym, '#f1e8d8', 2, .85, 'stroke-dasharray="10 7"')
R(472, ym-41, 136, 32, '#0a0d13', .78, 'rx="4" stroke="#f1e8d8" stroke-opacity=".35"')
T(540, ym-19, 'META 73,2', 17, '#f1e8d8', 600, 'middle', 1.2)
# rótulos
T(212, Y(108.5)+4, '108,5', 31, '#e6c27a', 700, 'end'); T(212, Y(108.5)+28, 'R$ bilhões', 16, '#b9b2a6', 500, 'end')
T(868, Y(43.8)+2, '43,8', 31, '#e6c27a', 700); T(868, Y(43.8)+26, 'R$ bilhões', 16, '#b9b2a6', 500)
T(B, Y(92)+2, '64,7 fora', 18, '#f1e8d8', 600, 'middle', .3)
T(B, Y(92)+24, 'da conta da meta', 15, '#cfc7ba', 500, 'middle', .2)

R(0,0,W,150,'url(#top)')
a('<rect width="100%" height="100%" filter="url(#grain)"/></svg>')
Path(sys.argv[1] if len(sys.argv)>1 else 'bg.svg').write_text("\n".join(s))
