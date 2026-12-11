"""Fundo Stories notícia: painel de votação genérico com 513 pontos (Câmara),
2º turno da PEC do ajuste fiscal: 362 sim (dourado), 121 não (cinza-avermelhado),
2 abstenções (contorno), 28 ausentes (apagados). Preenchimento por colunas, da esquerda
para a direita. Sem prédio real, sem símbolo de aprovação."""
import random
random.seed(1112)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#101218"/><stop offset="0.28" stop-color="#17191f"/>
 <stop offset="0.44" stop-color="#13110d"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.42" cy="0.33" r="0.42">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.18"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<radialGradient id="dot" cx="0.4" cy="0.35" r="0.7">
 <stop offset="0" stop-color="#f3dda0"/><stop offset="1" stop-color="#9c7c3e"/></radialGradient>
<filter id="gl"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(36):
    x, y = random.uniform(0, W), random.uniform(60, 340)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.28):.2f}"/>')

COLS, ROWS, SP = 27, 19, 23
assert COLS * ROWS == 513
X0 = (W - (COLS - 1) * SP) / 2
Y0 = 425
# moldura do painel
pw, ph = (COLS - 1) * SP + 70, (ROWS - 1) * SP + 70
s.append(f'<rect x="{X0-35:.0f}" y="{Y0-35}" width="{pw:.0f}" height="{ph}" rx="14" fill="#121110" stroke="#3a3428" stroke-width="2"/>')
s.append(f'<rect x="{X0-25:.0f}" y="{Y0-25}" width="{pw-20:.0f}" height="{ph-20}" rx="9" fill="none" stroke="#24211c" stroke-width="1"/>')
k = 0
for c in range(COLS):
    for r in range(ROWS):
        x, y = X0 + c * SP, Y0 + r * SP
        if k < 362:
            s.append(f'<circle cx="{x:.1f}" cy="{y}" r="11" fill="#c9a45c" opacity="0.22" filter="url(#gl)"/>')
            s.append(f'<circle cx="{x:.1f}" cy="{y}" r="7.8" fill="url(#dot)"/>')
        elif k < 483:
            s.append(f'<circle cx="{x:.1f}" cy="{y}" r="7.8" fill="#6e4a44"/>')
        elif k < 485:
            s.append(f'<circle cx="{x:.1f}" cy="{y}" r="6.8" fill="none" stroke="#8f8a82" stroke-width="2"/>')
        else:
            s.append(f'<circle cx="{x:.1f}" cy="{y}" r="6.4" fill="#1f1d1a"/>')
        k += 1
base = Y0 + (ROWS - 1) * SP + 35
s.append(f'<line x1="70" y1="{base+28}" x2="1010" y2="{base+28}" stroke="#3a362e" stroke-width="1.5"/>')
s.append(f'<rect y="{base+29}" width="1080" height="{H-base-29}" fill="#0a0a0a"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("bg.svg ok", base)
