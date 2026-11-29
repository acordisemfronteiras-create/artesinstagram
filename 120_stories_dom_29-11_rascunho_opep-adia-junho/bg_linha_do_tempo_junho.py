"""Fundo Stories notícia: gota de petróleo estilizada sobre uma linha do tempo de nov/26 a jun/27,
com um arco que salta de 29.11 (reunião) para 06.06 (próxima reunião ministerial) e marca tracejada no fim de março
(prazo da revisão de capacidade). Sem símbolo de aprovação: só datas."""
import random
random.seed(1129)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e0f12"/><stop offset="0.25" stop-color="#17150f"/>
 <stop offset="0.40" stop-color="#1d1810"/><stop offset="0.46" stop-color="#0d0c0a"/><stop offset="0.48" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="halo" cx="0.5" cy="0.31" r="0.32">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.14"/><stop offset="0.6" stop-color="#c9a45c" stop-opacity="0.03"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="drop" x1="0" y1="0" x2="1" y2="1">
 <stop offset="0" stop-color="#2a2318"/><stop offset="0.55" stop-color="#141210"/><stop offset="1" stop-color="#0c0b0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.55"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<marker id="ah" viewBox="0 0 12 12" refX="9" refY="6" markerWidth="11" markerHeight="11" orient="auto">
 <path d="M1,1 L11,6 L1,11 Z" fill="#c9a45c"/></marker>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#halo)"/>''')
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(60, 400)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.08,0.28):.2f}"/>')
# linha do tempo
Y = 780
x0, x1 = 150, 930
s.append(f'<line x1="{x0-40}" y1="{Y}" x2="{x1+40}" y2="{Y}" stroke="#5c5444" stroke-width="2"/>')
# meses: 29/11 em x0, 06/06 em x1; dias corridos
from datetime import date
d0, d1 = date(2026, 11, 29), date(2027, 6, 6)
span = (d1 - d0).days
X = lambda d: x0 + (d - d0).days / span * (x1 - x0)
months = [(date(2026,12,1),'DEZ'),(date(2027,1,1),'JAN'),(date(2027,2,1),'FEV'),(date(2027,3,1),'MAR'),
          (date(2027,4,1),'ABR'),(date(2027,5,1),'MAI'),(date(2027,6,1),'JUN')]
for d, lab in months:
    x = X(d)
    s.append(f'<line x1="{x:.1f}" y1="{Y-10}" x2="{x:.1f}" y2="{Y+10}" stroke="#5c5444" stroke-width="2"/>')
    if lab == 'JUN':
        continue
    s.append(f'<text x="{x+ (X(date(d.year + (d.month==12), d.month%12+1, 1)) - x)/2:.1f}" y="{Y-24}" '
             f'font-family="Inter" font-size="19" letter-spacing="4" fill="#7d776c" text-anchor="middle">{lab}</text>')
# fim de março: anel tracejado
xm = X(date(2027,3,31))
s.append(f'<circle cx="{xm:.1f}" cy="{Y}" r="15" fill="#0a0a0a" stroke="#c9a45c" stroke-width="2" stroke-dasharray="5 5" opacity="0.85"/>')
# início: ponto pequeno
s.append(f'<circle cx="{x0}" cy="{Y}" r="11" fill="#c9a45c" opacity="0.9"/>')
s.append(f'<text x="{x0+4}" y="{Y+56}" font-family="Inter" font-size="22" letter-spacing="3" fill="#a9a39a" text-anchor="middle">29.11</text>')
# destino: anel com brilho
s.append(f'<circle cx="{x1}" cy="{Y}" r="46" fill="url(#glow)"/>')
s.append(f'<circle cx="{x1}" cy="{Y}" r="18" fill="#0a0a0a" stroke="#c9a45c" stroke-width="3"/>')
s.append(f'<circle cx="{x1}" cy="{Y}" r="7" fill="#c9a45c"/>')
# arco saltando (atrás da gota)
s.append(f'<path d="M{x0+8},{Y-16} C{x0+170},{Y-300} {x1-170},{Y-300} {x1-4},{Y-28}" fill="none" stroke="#c9a45c" '
         f'stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round" opacity="0.9" marker-end="url(#ah)"/>')
# gota grande ao fundo
cx, top, bot = 540, 395, 700
s.append(f'<path d="M{cx},{top} C{cx+40},{top+90} {cx+150},{top+170} {cx+150},{bot-110} '
         f'A150,150 0 0 1 {cx-150},{bot-110} C{cx-150},{top+170} {cx-40},{top+90} {cx},{top} Z" '
         f'fill="url(#drop)" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.35"/>')
s.append(f'<ellipse cx="{cx-70}" cy="{bot-120}" rx="16" ry="34" transform="rotate(20 {cx-70} {bot-120})" fill="#c9a45c" opacity="0.10"/>')
s.append(f'<text x="{x1}" y="{Y+56}" font-family="Inter" font-size="22" letter-spacing="3" fill="#c9a45c" text-anchor="middle">06.06</text>')
s.append('</svg>')
open(__file__.rsplit('/',1)[0] + '/bg.svg', 'w').write('\n'.join(s))
