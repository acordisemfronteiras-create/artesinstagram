"""Fundos SVG (ilustração original do Congresso Nacional, paleta escura + dourado).
Uso: python3 bg_congresso.py  -> bg_feed.svg (1080x1350) e bg_story.svg (1080x1920)"""
import random
from pathlib import Path
random.seed(11)
GOLD = "#c9a45c"

def congresso(oy):
    """Desenho em coordenadas 1080 de largura; oy = deslocamento vertical. Linha do chão em y=oy+600."""
    s = []
    g = oy
    # torres gêmeas (vista frontal) com grade de janelas
    for x0 in (452, 548):
        s.append(f'<rect x="{x0}" y="{g+70}" width="80" height="480" fill="url(#glass)"/>')
        for i in range(1, 12):
            s.append(f'<line x1="{x0}" y1="{g+70+i*40}" x2="{x0+80}" y2="{g+70+i*40}" stroke="#2c3849" stroke-width="1.2" opacity=".55"/>')
        for i in range(1, 4):
            s.append(f'<line x1="{x0+i*20}" y1="{g+70}" x2="{x0+i*20}" y2="{g+550}" stroke="#2c3849" stroke-width="1.2" opacity=".5"/>')
        for r in range(12):
            for c in range(4):
                if random.random() < .13:
                    s.append(f'<rect x="{x0+c*20+4}" y="{g+70+r*40+7}" width="12" height="26" fill="{GOLD}" opacity="{random.uniform(.35,.8):.2f}"/>')
        s.append(f'<rect x="{x0-3}" y="{g+66}" width="86" height="8" fill="#1a2230"/>')
    # travessa que une as torres
    s.append(f'<rect x="532" y="{g+250}" width="16" height="70" fill="#1d2634"/>')
    s.append(f'<rect x="532" y="{g+250}" width="16" height="3" fill="{GOLD}" opacity=".5"/>')
    # antenas
    for x in (480, 500, 580, 600):
        s.append(f'<line x1="{x}" y1="{g+70}" x2="{x}" y2="{g+40}" stroke="#3a4656" stroke-width="2"/>')
    # corpo baixo (espelho de colunas)
    s.append(f'<rect x="90" y="{g+520}" width="900" height="80" fill="#10151c"/>')
    s.append(f'<rect x="90" y="{g+520}" width="900" height="4" fill="#232d3b"/>')
    x = 100
    while x < 990:
        s.append(f'<rect x="{x}" y="{g+534}" width="6" height="66" fill="#222c3a"/>')
        x += 22
    for x in range(110, 980, 44):
        if random.random() < .22:
            s.append(f'<rect x="{x}" y="{g+548}" width="14" height="20" fill="{GOLD}" opacity=".45"/>')
    # cúpula (Senado) à esquerda
    s.append(f'<path d="M150,{g+520} A150,92 0 0 1 450,{g+520} Z" fill="url(#dome)"/>')
    s.append(f'<path d="M150,{g+520} A150,92 0 0 1 450,{g+520}" fill="none" stroke="{GOLD}" stroke-opacity=".35" stroke-width="2"/>')
    s.append(f'<path d="M205,{g+520} A95,60 0 0 1 395,{g+520}" fill="none" stroke="#0b0f15" stroke-opacity=".35" stroke-width="2"/>')
    # tigela (Câmara) à direita
    s.append(f'<path d="M640,{g+500} Q790,{g+610} 940,{g+500} Z" fill="url(#bowl)"/>')
    s.append(f'<ellipse cx="790" cy="{g+500}" rx="150" ry="13" fill="#1a212c" stroke="{GOLD}" stroke-opacity=".35" stroke-width="2"/>')
    s.append(f'<ellipse cx="790" cy="{g+501}" rx="130" ry="8" fill="#0d1218"/>')
    # esplanada com reflexo
    s.append(f'<rect x="0" y="{g+600}" width="1080" height="110" fill="#08090b"/>')
    s.append(f'<line x1="0" y1="{g+600}" x2="1080" y2="{g+600}" stroke="{GOLD}" stroke-opacity=".2"/>')
    return "\n".join(s)

def svg(H, oy, sky_stops):
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in sky_stops)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{H}" viewBox="0 0 1080 {H}">
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>
 <linearGradient id="glass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0d1219"/><stop offset=".5" stop-color="#1b2431"/><stop offset="1" stop-color="#0b0f15"/></linearGradient>
 <linearGradient id="dome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3544"/><stop offset="1" stop-color="#121820"/></linearGradient>
 <linearGradient id="bowl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2531"/><stop offset="1" stop-color="#0e1319"/></linearGradient>
 <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GOLD}" stop-opacity=".30"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
 <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
 <radialGradient id="vign" cx=".5" cy=".4" r=".8"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
</defs>
<rect width="1080" height="{H}" fill="url(#sky)"/>
<ellipse cx="540" cy="{oy+520}" rx="520" ry="200" fill="url(#glow)"/>
{congresso(oy)}
<g opacity=".16" transform="translate(0,{2*(oy+600)}) scale(1,-1)"><rect x="452" y="{oy+70}" width="80" height="480" fill="#1c2430"/><rect x="548" y="{oy+70}" width="80" height="480" fill="#1c2430"/></g>
<rect x="0" y="{oy+560}" width="1080" height="{H-oy-560}" fill="url(#fade)"/>
<rect width="1080" height="{H}" fill="url(#vign)"/>
</svg>'''

feed = svg(1350, 20, [(0,"#101722"),(.38,"#1a2331"),(.46,"#2a2a2c"),(.50,"#3a2f22"),(.58,"#0c0c0c"),(1,"#0a0a0a")])
story = svg(1920, 235, [(0,"#0c0f14"),(.2,"#121a26"),(.4,"#1b2533"),(.47,"#2a2a2c"),(.50,"#3a2f22"),(.56,"#0c0c0c"),(1,"#0a0a0a")])
Path("bg_feed.svg").write_text(feed); Path("bg_story.svg").write_text(story)
print("ok")
