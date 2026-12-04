"""Fundo: fachada neoclassica de uma bolsa a noite, com um grande painel de LED
na cornija mostrando a semana (SEG a SEX): candles do indice (um dia de alta e quatro
de queda, o ultimo dourado) e, numa faixa menor a direita, a linha do cambio subindo.
Sem marcas reais. Horizonte (degraus) em y~450.
Uso: python3 bg_fachada_painel_semana.py bg.svg
"""
import random, sys
random.seed(412)
W, H = 1080, 1350
HOR = 452
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#080c14"/><stop offset="0.18" stop-color="#111a28"/>
 <stop offset="0.31" stop-color="#1a1d24"/><stop offset="0.36" stop-color="#0e0d0b"/>
 <stop offset="1" stop-color="#0a0a0a"/>
</linearGradient>
<linearGradient id="stone" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#3a352c"/><stop offset="1" stop-color="#1b1915"/>
</linearGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1a1814"/><stop offset="0.35" stop-color="#4a4437"/>
 <stop offset="0.6" stop-color="#2c2821"/><stop offset="1" stop-color="#141310"/>
</linearGradient>
<linearGradient id="panel" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0b1119"/><stop offset="1" stop-color="#070a0f"/>
</linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.17" r="0.45">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.18"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/>
</radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.25"/><stop offset="0.08" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.33" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.45" stop-color="#0a0a0a" stop-opacity="1"/>
 <stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/>
</linearGradient>
<radialGradient id="vign" cx="0.5" cy="0.25" r="0.8">
 <stop offset="0.55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/>
</radialGradient>
<filter id="soft"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="bl"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/>
 <feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0 0.5  0 0 0 0.05 0"/></filter>
</defs>''')
s.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
# estrelas discretas
for _ in range(70):
    x, y = random.uniform(0, W), random.uniform(0, 160)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(.5,1.3):.1f}" fill="#cfd6e0" opacity="{random.uniform(.15,.5):.2f}"/>')
# predios laterais desfocados ao fundo
for side in (0, 1):
    x0 = 0 if side == 0 else 900
    for i in range(3):
        bx = x0 + i * 60 + random.uniform(-8, 8); bw = random.uniform(50, 70); bt = random.uniform(150, 240)
        s.append(f'<rect x="{bx:.0f}" y="{bt:.0f}" width="{bw:.0f}" height="{HOR-bt:.0f}" fill="#10141b" opacity=".9"/>')
        for wy in range(int(bt) + 14, HOR - 20, 18):
            for wx in range(int(bx) + 8, int(bx + bw) - 8, 14):
                if random.random() < .22:
                    s.append(f'<rect x="{wx}" y="{wy}" width="6" height="8" fill="#c9a45c" opacity="{random.uniform(.15,.45):.2f}"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')

# Edificio central: frontao, cornija com painel, colunata, degraus
L, R = 150, 930
s.append(f'<polygon points="{L-10},166 {W/2},128 {R+10},166" fill="url(#stone)" stroke="#5a5141" stroke-width="2"/>')
s.append(f'<polygon points="{L+40},161 {W/2},138 {R-40},161" fill="none" stroke="#6b604c" stroke-width="1.2" opacity=".6"/>')
s.append(f'<rect x="{L-20}" y="166" width="{R-L+40}" height="12" fill="#4a4336"/>')
# painel de LED (cornija)
PX, PY, PW, PH = L - 4, 184, R - L + 8, 140
s.append(f'<rect x="{PX-8}" y="{PY-6}" width="{PW+16}" height="{PH+12}" fill="#1c1a16" stroke="#6b604c" stroke-width="1.5"/>')
s.append(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" fill="url(#panel)"/>')
# brilho do painel
s.append(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" fill="#c9a45c" opacity=".05" filter="url(#soft)"/>')
# grade de pontos (LED)
for gy in range(PY + 6, PY + PH, 8):
    s.append(f'<line x1="{PX}" y1="{gy}" x2="{PX+PW}" y2="{gy}" stroke="#1a2230" stroke-width=".6" opacity=".7"/>')
# area dos candles (esquerda, 5 dias)
cx0, cx1 = PX + 30, PX + 520
top, bot = PY + 22, PY + PH - 34
closes = [176565, 178348, 174631, 172625, 170703, 170284]
lo, hi = 169500, 179200
def yv(v): return bot - (v - lo) / (hi - lo) * (bot - top)
days = ["SEG", "TER", "QUA", "QUI", "SEX"]
step = (cx1 - cx0) / 5
for i in range(5):
    o, c = closes[i], closes[i + 1]
    x = cx0 + step * i + step / 2
    up = c > o
    hiw = max(o, c) + random.uniform(400, 900); low = min(o, c) - random.uniform(300, 700)
    color = "#6fae86" if up else ("#c9a45c" if i == 4 else "#b8544a")
    s.append(f'<line x1="{x:.0f}" y1="{yv(hiw):.0f}" x2="{x:.0f}" y2="{yv(low):.0f}" stroke="{color}" stroke-width="2.4"/>')
    y1, y2 = yv(max(o, c)), yv(min(o, c))
    s.append(f'<rect x="{x-20:.0f}" y="{y1:.0f}" width="40" height="{max(y2-y1,4):.0f}" fill="{color}"/>')
    s.append(f'<rect x="{x-20:.0f}" y="{y1:.0f}" width="40" height="{max(y2-y1,4):.0f}" fill="{color}" opacity=".5" filter="url(#soft)"/>')
    s.append(f'<text x="{x:.0f}" y="{PY+PH-12}" text-anchor="middle" font-family="monospace" font-size="15" letter-spacing="2" fill="#8f8a82">{days[i]}</text>')
# linha tracejada do fechamento anterior
s.append(f'<line x1="{cx0}" y1="{yv(closes[0]):.0f}" x2="{cx1}" y2="{yv(closes[0]):.0f}" stroke="#8f8a82" stroke-width="1" stroke-dasharray="4 6" opacity=".6"/>')
# divisor
s.append(f'<line x1="{PX+550}" y1="{PY+16}" x2="{PX+550}" y2="{PY+PH-16}" stroke="#2a3443" stroke-width="1.5"/>')
# faixa do cambio (direita): linha subindo
fx0, fx1 = PX + 580, PX + PW - 30
fs = [5.516, 5.568, 5.58, 5.587, 5.686, 5.708]
flo, fhi = 5.48, 5.74
pts = []
for i, v in enumerate(fs):
    x = fx0 + (fx1 - fx0) * i / 5
    y = bot - (v - flo) / (fhi - flo) * (bot - top)
    pts.append((x, y))
d = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
area = d + f" {fx1:.0f},{bot} {fx0:.0f},{bot}"
s.append(f'<polygon points="{area}" fill="#c9a45c" opacity=".10"/>')
s.append(f'<polyline points="{d}" fill="none" stroke="#c9a45c" stroke-width="7" opacity=".35" filter="url(#soft)"/>')
s.append(f'<polyline points="{d}" fill="none" stroke="#e0c07a" stroke-width="3"/>')
ex, ey = pts[-1]
s.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="6" fill="#f1e8d8"/>')
s.append(f'<text x="{(fx0+fx1)/2:.0f}" y="{PY+PH-12}" text-anchor="middle" font-family="monospace" font-size="15" letter-spacing="3" fill="#8f8a82">US$ / R$</text>')
# arquitrave
AY = PY + PH + 10
s.append(f'<rect x="{L-20}" y="{AY}" width="{R-L+40}" height="16" fill="#3f392e"/>')
# colunata
CT, CB = AY + 16, HOR - 34
ncol = 8
for i in range(ncol):
    x = L + 20 + i * (R - L - 40) / (ncol - 1)
    s.append(f'<rect x="{x-17:.0f}" y="{CT}" width="34" height="{CB-CT}" fill="url(#col)"/>')
    for k in (-9, 0, 9):
        s.append(f'<line x1="{x+k:.0f}" y1="{CT+8}" x2="{x+k:.0f}" y2="{CB-6}" stroke="#0e0d0b" stroke-width="1.2" opacity=".55"/>')
    s.append(f'<rect x="{x-23:.0f}" y="{CT}" width="46" height="8" fill="#4a4336"/>')
    s.append(f'<rect x="{x-23:.0f}" y="{CB-8}" width="46" height="8" fill="#3a342a"/>')
# interior iluminado entre colunas
s.append(f'<rect x="{L+40}" y="{CT+20}" width="{R-L-80}" height="{CB-CT-30}" fill="#c9a45c" opacity=".05"/>')
# degraus
for k in range(4):
    y = CB + k * 8.5
    s.append(f'<rect x="{L-30-k*18}" y="{y:.0f}" width="{R-L+60+k*36}" height="8.5" fill="{["#3a342a","#2e2a22","#25221c","#1c1a16"][k]}"/>')
# chao / praca
s.append(f'<rect x="0" y="{HOR}" width="{W}" height="{H-HOR}" fill="#0b0b0a"/>')
s.append(f'<ellipse cx="{W/2}" cy="{HOR+6}" rx="440" ry="20" fill="#c9a45c" opacity=".07" filter="url(#soft)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')
s.append(f'<rect width="{W}" height="{H}" fill="url(#vign)"/>')
s.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".6"/>')
s.append('</svg>')
open(sys.argv[1] if len(sys.argv) > 1 else "bg.svg", "w").write("\n".join(s))
