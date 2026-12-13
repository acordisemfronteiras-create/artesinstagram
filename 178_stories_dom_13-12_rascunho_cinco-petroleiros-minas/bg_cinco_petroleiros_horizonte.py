"""Fundo Stories notícia: vista lateral de um horizonte marítimo ao entardecer com cinco
petroleiros genéricos em silhueta, em distâncias diferentes, e uma mina naval estilizada
(contorno dourado) meio submersa em primeiro plano. Sem fogo nem explosão desenhados
(o incidente é uma afirmação do Irã, sem confirmação independente). Sem marcas nem bandeiras."""
import math, random
random.seed(1312)
W, H = 1080, 1920
HZ = 600  # linha do horizonte
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0d1117"/><stop offset="0.22" stop-color="#151b23"/>
 <stop offset="0.31" stop-color="#2a241a"/><stop offset="0.3125" stop-color="#14161a"/>
 <stop offset="0.44" stop-color="#0e0f11"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.70" cy="0.312" r="0.26">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.34"/><stop offset="0.5" stop-color="#c9a45c" stop-opacity="0.08"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.405" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.445" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.46" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#sun)"/>''')
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(80, 420)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')
# horizonte
s.append(f'<line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.5"/>')
# reflexos na água
for i in range(40):
    y = HZ + 8 + i * 6.5 + random.uniform(-2, 2)
    w = random.uniform(40, 220) * (1 + i / 25)
    x = 756 + random.uniform(-120, 120) * (1 + i / 30) - w / 2
    s.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x+w:.0f}" y2="{y:.0f}" stroke="#c9a45c" stroke-opacity="{max(0.04, 0.22 - i*0.005):.2f}" stroke-width="1.4"/>')
for i in range(26):
    y = HZ + 14 + i * 10
    x = random.uniform(0, W - 200)
    s.append(f'<line x1="{x:.0f}" y1="{y}" x2="{x+random.uniform(60,200):.0f}" y2="{y}" stroke="#3a3f47" stroke-opacity="0.35" stroke-width="1"/>')

def tanker(x, base, L, col, op):
    """silhueta lateral genérica de petroleiro: casco longo, superestrutura na popa."""
    h = L * 0.075
    hull = (f'M{x:.1f},{base-h:.1f} L{x+L*0.97:.1f},{base-h:.1f} L{x+L:.1f},{base-h*1.25:.1f} '
            f'L{x+L*0.95:.1f},{base:.1f} L{x+L*0.04:.1f},{base:.1f} L{x:.1f},{base-h*0.6:.1f} Z')
    p = [f'<path d="{hull}" fill="{col}" opacity="{op}"/>']
    # convés com tubulações
    p.append(f'<rect x="{x+L*0.2:.1f}" y="{base-h*1.35:.1f}" width="{L*0.62:.1f}" height="{h*0.35:.1f}" fill="{col}" opacity="{op}"/>')
    # superestrutura na popa (lado esquerdo)
    p.append(f'<rect x="{x+L*0.04:.1f}" y="{base-h*3.2:.1f}" width="{L*0.11:.1f}" height="{h*2.3:.1f}" fill="{col}" opacity="{op}"/>')
    p.append(f'<rect x="{x+L*0.065:.1f}" y="{base-h*3.9:.1f}" width="{L*0.035:.1f}" height="{h*0.8:.1f}" fill="{col}" opacity="{op}"/>')
    return "".join(p)

# cinco petroleiros em distâncias diferentes (base logo acima/na linha d'água)
ships = [(70, HZ + 2, 150, "#44474d", 0.95), (300, HZ + 1, 110, "#3e4046", 0.9),
         (480, HZ + 3, 190, "#4a4d53", 0.95), (735, HZ + 1, 120, "#4f4838", 0.95),
         (905, HZ + 2, 140, "#44474d", 0.95)]
for x, b, L, c, o in ships:
    s.append(tanker(x, b, L, c, o))
    # marcador discreto acima de cada navio
    cx = x + L / 2
    s.append(f'<circle cx="{cx:.0f}" cy="{b - L*0.42:.0f}" r="5" fill="#c9a45c" opacity="0.85"/>')
    s.append(f'<circle cx="{cx:.0f}" cy="{b - L*0.42:.0f}" r="15" fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.5"/>')
# mina naval estilizada em primeiro plano, meio submersa
mx, my, r = 260, 770, 46
s.append(f'<circle cx="{mx}" cy="{my}" r="{r+22}" fill="#c9a45c" opacity="0.06" filter="url(#gl)"/>')
for k in range(9):
    a = math.pi + k * math.pi / 8
    x1, y1 = mx + r * math.cos(a), my + r * math.sin(a)
    x2, y2 = mx + (r + 20) * math.cos(a), my + (r + 20) * math.sin(a)
    s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#c9a45c" stroke-width="3" stroke-linecap="round"/>')
    s.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="4.5" fill="#c9a45c"/>')
s.append(f'<path d="M{mx-r},{my} A{r},{r} 0 0 1 {mx+r},{my}" fill="#16150f" stroke="#c9a45c" stroke-width="3"/>')
s.append(f'<path d="M{mx-r*0.6},{my-r*0.55} A{r*0.8},{r*0.8} 0 0 1 {mx+r*0.2},{my-r*0.85}" fill="none" stroke="#e2c27e" stroke-opacity="0.5" stroke-width="2"/>')
# linha d'água sobre a mina (parte submersa sugerida)
s.append(f'<path d="M{mx-r},{my} A{r},{r} 0 0 0 {mx+r},{my}" fill="none" stroke="#c9a45c" stroke-opacity="0.18" stroke-width="2" stroke-dasharray="6 8"/>')
for dx in (-110, -70, 70, 110):
    s.append(f'<line x1="{mx+dx-30}" y1="{my+2}" x2="{mx+dx+30}" y2="{my+2}" stroke="#c9a45c" stroke-opacity="0.25" stroke-width="1.5"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
