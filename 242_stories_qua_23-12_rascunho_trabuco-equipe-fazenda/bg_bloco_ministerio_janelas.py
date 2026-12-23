"""Fundo Stories: bloco de ministério modernista ao entardecer, com algumas janelas acesas em dourado
(novos nomes chegando à equipe). Prédio genérico, sem marcas nem pessoas."""
import random
random.seed(23)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e131b"/><stop offset="0.25" stop-color="#1a1f28"/>
 <stop offset="0.40" stop-color="#2a2218"/><stop offset="0.47" stop-color="#15120d"/><stop offset="0.56" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.43" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.20"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="face" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1b1d22"/><stop offset="1" stop-color="#121317"/></linearGradient>
<linearGradient id="side" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#0d0e11"/><stop offset="1" stop-color="#16171b"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.43" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.47" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.49" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="7"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.12,0.4):.2f}"/>')
GROUND = 860
# blocos laterais ao fundo (perspectiva, mais baixos)
def block(x, top, w, depth, cols, rows, lit, alpha):
    # fachada
    s.append(f'<rect x="{x}" y="{top}" width="{w}" height="{GROUND-top}" fill="url(#face)" opacity="{alpha}"/>')
    s.append(f'<polygon points="{x+w},{top} {x+w+depth},{top+depth*0.35} {x+w+depth},{GROUND} {x+w},{GROUND}" fill="url(#side)" opacity="{alpha}"/>')
    s.append(f'<line x1="{x}" y1="{top}" x2="{x+w}" y2="{top}" stroke="#c9a45c" stroke-opacity="{0.35*alpha:.2f}" stroke-width="2"/>')
    cw, rh = w / cols, (GROUND - top - 40) / rows
    for r in range(rows):
        for c in range(cols):
            wx, wy = x + c * cw + 4, top + 20 + r * rh + 4
            key = (r, c)
            if key in lit:
                s.append(f'<rect x="{wx-6:.1f}" y="{wy-6:.1f}" width="{cw-8+12:.1f}" height="{rh-8+12:.1f}" fill="#c9a45c" opacity="0.35" filter="url(#gl)"/>')
                s.append(f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{cw-8:.1f}" height="{rh-8:.1f}" fill="#e2c27e"/>')
            else:
                op = random.choice([0.05, 0.07, 0.09, 0.12])
                s.append(f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{cw-8:.1f}" height="{rh-8:.1f}" fill="#c9a45c" opacity="{op}"/>')
block(70, 640, 190, 34, 6, 7, set(), 0.55)
block(820, 660, 170, 30, 5, 6, set(), 0.5)
# bloco principal (lâmina alta)
lit = {(2, 3), (4, 8), (6, 1), (8, 5)}
block(330, 430, 400, 70, 10, 12, lit, 1.0)
# espelho d'água / chão
s.append(f'<line x1="40" y1="{GROUND}" x2="1040" y2="{GROUND}" stroke="#c9a45c" stroke-opacity="0.45" stroke-width="2"/>')
for i in range(5):
    y = GROUND + 8 + i * 7
    s.append(f'<line x1="{330+i*12}" y1="{y}" x2="{730-i*12}" y2="{y}" stroke="#c9a45c" stroke-opacity="{0.10-i*0.018:.3f}" stroke-width="2"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
