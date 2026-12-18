"""Post 200 (18/12/2026). Fundo: porto à noite. Navio porta-contêineres atracado, guindastes de cais e pilhas de
contêineres na margem; no céu, uma linha dourada que desce da esquerda para a direita
(o dólar em queda na semana, sem valores). Água com reflexos que somem no preto."""
import random
random.seed(200)
W, H = 1080, 1350
HZ = 428                                   # linha do cais / água
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070a12"/><stop offset=".14" stop-color="#101827"/><stop offset=".26" stop-color="#1f2333"/><stop offset=".31" stop-color="#3a2d27"/><stop offset=".317" stop-color="#0e0f13"/><stop offset=".40" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#d9a45a" stop-opacity=".45"/><stop offset=".5" stop-color="#b07a3c" stop-opacity=".14"/><stop offset="1" stop-color="#b07a3c" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a6a2e"/><stop offset=".55" stop-color="#e6c27a"/><stop offset="1" stop-color="#c9a45c"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a45c" stop-opacity=".16"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></linearGradient>
<linearGradient id="hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1f29"/><stop offset="1" stop-color="#0d0f14"/></linearGradient>
<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f121a"/><stop offset=".5" stop-color="#0b0c10"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<linearGradient id="fadeW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="b1"><feGaussianBlur stdDeviation="1.2"/></filter><filter id="b3"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="11"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 .07"/></feComponentTransfer></filter>
</defs>''']
a = s.append
def R(x,y,w,h,f,o=1,e=''): a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" fill-opacity="{o}" {e}/>')
def L(x1,y1,x2,y2,c,w=1,o=1,e=''): a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}" {e}/>')

R(0,0,W,H,'url(#sky)')
for _ in range(70):
    x, y = random.randint(0,W), random.randint(150,300)
    a(f'<circle cx="{x}" cy="{y}" r="{random.choice([.8,1,1.3])}" fill="#e6ecf4" fill-opacity="{random.uniform(.08,.35):.2f}"/>')
# brilho da cidade/porto no horizonte
a(f'<ellipse cx="560" cy="{HZ-10}" rx="560" ry="90" fill="url(#glow)"/>')

# linha dourada descendo (dólar em queda), da esquerda alta para a direita baixa
pts = [(110,178),(230,196),(330,188),(440,226),(560,218),(680,262),(790,254),(900,300),(980,312)]
d = 'M' + ' L'.join(f'{x} {y}' for x,y in pts)
a(f'<path d="{d} L980 {HZ-60} L110 {HZ-60} Z" fill="url(#area)"/>')
for x in range(110, 1000, 87):
    L(x,170,x,HZ-60,'#c9a45c',1,.06)
a(f'<path d="{d}" fill="none" stroke="#e6c27a" stroke-width="9" stroke-opacity=".18" filter="url(#b3)"/>')
a(f'<path d="{d}" fill="none" stroke="url(#gold)" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"/>')
for x,y in pts[::2]:
    a(f'<circle cx="{x}" cy="{y}" r="4" fill="#0a0a0a" stroke="#c9a45c" stroke-width="2"/>')
ex, ey = pts[-1]
a(f'<circle cx="{ex}" cy="{ey}" r="16" fill="#e6c27a" fill-opacity=".18"/><circle cx="{ex}" cy="{ey}" r="6.5" fill="#e6c27a"/>')
a(f'<path d="M{ex-2} {ey+18} l-10 -4 l6 14 z" fill="#c9a45c" fill-opacity=".0"/>')

# guindastes de cais (portainers) à direita
def crane(x, s=1.0):
    top = HZ - 250*s; boom = HZ - 205*s
    c = '#232733'
    for dx in (0, 46*s):
        L(x+dx, HZ, x+dx, top+30*s, c, 7*s)
    L(x-4*s, top+30*s, x+50*s, top+30*s, c, 7*s)
    R(x-130*s, boom-8*s, 260*s, 12*s, c)                     # lança
    L(x+23*s, top, x-120*s, boom-8*s, c, 2.4*s)              # tirantes
    L(x+23*s, top, x+120*s, boom-8*s, c, 2.4*s)
    L(x+23*s, top, x+23*s, top+30*s, c, 6*s)
    R(x-10*s, boom+4*s, 66*s, 26*s, '#1b1e27')               # cabine/trolley
    a(f'<circle cx="{x+23*s:.1f}" cy="{top-4*s:.1f}" r="{4*s:.1f}" fill="#e06b4a" fill-opacity=".85"/>')
    L(x+40*s, boom+30*s, x+40*s, boom+120*s, '#2c303c', 1.5*s)
    R(x+28*s, boom+120*s, 26*s, 14*s, '#6e4f2c', .9)
crane(700, 1.0); crane(905, .9)

# navio porta-contêineres atracado
SX0, SX1 = 210, 860
a(f'<path d="M{SX0} {HZ-58} L{SX1} {HZ-58} L{SX1+40} {HZ-40} L{SX1+20} {HZ} L{SX0+30} {HZ} L{SX0-18} {HZ-44} Z" fill="url(#hull)"/>')
L(SX0,HZ-30,SX1+30,HZ-30,'#3a2a22',3,.9)
# superestrutura (popa à esquerda)
R(235, HZ-150, 70, 92, '#1a1d26'); R(225, HZ-162, 90, 14, '#20242e')
for r in range(4):
    for c in range(4):
        if random.random() < .7:
            R(244+c*15, HZ-140+r*19, 9, 6, '#e8c27a', random.uniform(.45,.9))
L(270, HZ-162, 270, HZ-196, '#2a2e39', 3)
# contêineres empilhados no convés
cols = ['#5b3a2a','#2f4150','#6b5530','#3a3f4a','#4a2f2f','#2e3a33','#7a6440','#334055']
x = 330
while x < SX1 - 10:
    h = random.choice([3,4,4,5])
    for k in range(h):
        col = random.choice(cols)
        R(x, HZ-58-(k+1)*21, 38, 19, col, .95)
        for v in range(1,4): L(x+v*9.5, HZ-58-(k+1)*21+2, x+v*9.5, HZ-58-k*21-4, '#000', 1, .25)
    x += 40
# luzes do convés
for x in range(340, SX1, 60):
    a(f'<circle cx="{x}" cy="{HZ-62}" r="2" fill="#f0d39a" fill-opacity=".8"/>')

# cais à esquerda com pilhas de contêineres
for i in range(4):
    for k in range(random.choice([2,3])):
        R(10+i*44, HZ-(k+1)*20, 40, 18, random.choice(cols), .8)
R(0, HZ-2, W, 6, '#16181f')

# água
R(0, HZ+4, W, H-HZ-4, 'url(#water)')
for i in range(60):
    y = HZ + 10 + random.expovariate(1/45)
    if y > HZ+190: continue
    x = random.randint(200, 900); w = random.randint(20, 90)
    col = random.choice(['#e8c27a','#e8c27a','#9fb3c8'])
    R(x, y, w, 2, col, max(.03, .3 - (y-HZ)/700), 'rx="1"')
# reflexo do brilho
a(f'<ellipse cx="560" cy="{HZ+40}" rx="380" ry="40" fill="#c9a45c" fill-opacity=".05" filter="url(#b3)"/>')
R(0, HZ+60, W, 220, 'url(#fadeW)')
R(0, HZ+280, W, H, '#0a0a0a')
R(0,0,W,H,'#000','1','filter="url(#grain)"')
a('</svg>')
open('bg.svg','w').write('\n'.join(s))
print('ok')
