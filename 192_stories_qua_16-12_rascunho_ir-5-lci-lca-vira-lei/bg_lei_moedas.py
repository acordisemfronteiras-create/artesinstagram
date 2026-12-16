"""Fundo Stories: folha da lei (art. 36 em destaque) e pilha de 20 moedas com 1 separada (1 em 20 = 5%)."""
import random
random.seed(15588)
W,H=1080,1920
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f141d"/><stop offset=".26" stop-color="#171e29"/><stop offset=".42" stop-color="#14120e"/><stop offset=".47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx=".76" cy=".29" r=".36"><stop offset="0" stop-color="#c9a45c" stop-opacity=".24"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9cfbb"/><stop offset=".6" stop-color="#a99e88"/><stop offset="1" stop-color="#6b6354"/></linearGradient>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a4521"/><stop offset=".3" stop-color="#d8b569"/><stop offset=".55" stop-color="#a98542"/><stop offset="1" stop-color="#3a2c14"/></linearGradient>
<linearGradient id="face" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f1dca6"/><stop offset=".5" stop-color="#c9a45c"/><stop offset="1" stop-color="#85672f"/></linearGradient>
<linearGradient id="edge2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3325"/><stop offset=".3" stop-color="#8d7a52"/><stop offset=".55" stop-color="#6a5a3a"/><stop offset="1" stop-color="#272115"/></linearGradient>
<linearGradient id="face2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a8946a"/><stop offset="1" stop-color="#5a4c30"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".385" stop-color="#0a0a0a" stop-opacity="0"/><stop offset=".45" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="b"><feGaussianBlur stdDeviation="16"/></filter><filter id="b2" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="10"/></filter>
</defs><rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(45):
    s.append(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(60,390):.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(.1,.35):.2f}"/>')
# folha
s.append('<g transform="rotate(-4 330 640)">')
s.append('<rect x="128" y="428" width="430" height="520" fill="#000" opacity=".6" filter="url(#b)"/>')
s.append('<rect x="132" y="414" width="430" height="520" fill="#7d7361" transform="rotate(2.4 340 660)"/>')
s.append('<rect x="120" y="412" width="430" height="520" fill="url(#paper)"/>')
s.append('<text x="335" y="478" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="35" font-weight="600" fill="#231d12">LEI Nº 15.588</text>')
s.append('<text x="335" y="508" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" letter-spacing="2.5" fill="#4b4230">15 DE DEZEMBRO DE 2026</text>')
s.append('<line x1="156" y1="530" x2="514" y2="530" stroke="#4b4230" stroke-width="1.5"/>')
def lines(y,n,last=.6):
    for i in range(n):
        w=358*(last if i==n-1 else random.uniform(.95,1))
        s.append(f'<rect x="156" y="{y+i*19}" width="{w:.0f}" height="6" rx="3" fill="#4b4230" opacity=".42"/>')
lines(552,4)
s.append('<rect x="144" y="636" width="382" height="92" fill="#c9a45c" opacity=".55"/><rect x="144" y="636" width="6" height="92" fill="#6f4f14"/>')
s.append('<text x="166" y="697" font-family="Fraunces, Georgia, serif" font-size="30" font-weight="600" fill="#231d12">Art. 36</text>')
s.append('<text x="506" y="704" text-anchor="end" font-family="Fraunces, Georgia, serif" font-size="56" font-weight="600" fill="#231d12">5%</text>')
lines(752,6)
s.append('</g>')
# moedas: 19 na pilha + 1 separada
cx,rx,ry,t=800,138,31,15.5
base=838
s.append(f'<ellipse cx="{cx}" cy="{base+16}" rx="190" ry="34" fill="#000" opacity=".65" filter="url(#b)"/>')
def coin(x,y,e,f):
    s.append(f'<path d="M{x-rx:.1f},{y:.1f} v{t-2.5} a{rx},{ry} 0 0 0 {2*rx},0 v-{t-2.5} z" fill="url(#{e})"/>')
    s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="url(#{f})"/>')
    s.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx-15}" ry="{ry-5}" fill="none" stroke="#2c2210" stroke-opacity=".45" stroke-width="2"/>')
for i in range(19):
    coin(cx+random.uniform(-4,4), base-t*(i+1), "edge2","face2")
top=base-t*19
yl=top-92
s.append(f'<ellipse cx="{cx}" cy="{yl+6}" rx="{rx+14}" ry="{ry+14}" fill="#e2c27e" opacity=".35" filter="url(#b2)"/>')
coin(cx,yl,"edge","face")
for dx in (-rx,rx):
    s.append(f'<line x1="{cx+dx}" y1="{yl+t+8}" x2="{cx+dx}" y2="{top-6}" stroke="#c9a45c" stroke-width="2" stroke-dasharray="5 8" opacity=".65"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg","w").write("\n".join(s))
