"""Fundo Stories: campo de petróleo ao entardecer com cavalo de pau (bomba de extração genérica)
à esquerda e candles diários à direita; o último candle, dourado, é bem mais alto que os outros (alta forte no dia)."""
import random
random.seed(31)
W, H = 1080, 1920
GROUND = 800
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0e1117"/><stop offset="0.22" stop-color="#17161a"/>
 <stop offset="0.40" stop-color="#241c12"/><stop offset="0.43" stop-color="#120f0b"/><stop offset="0.47" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.80" cy="0.415" r="0.30">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.30"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#f1d9a0"/><stop offset="1" stop-color="#b08a45"/></linearGradient>
<linearGradient id="earth" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#14110d"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="8"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#sun)"/>''')
for _ in range(55):
    x, y = random.uniform(0, W), random.uniform(60, 420)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.08,0.32):.2f}"/>')
# grade leve
for gy in range(430, GROUND, 60):
    s.append(f'<line x1="430" y1="{gy}" x2="1010" y2="{gy}" stroke="#c9a45c" stroke-opacity="0.05"/>')
# candles diários (genéricos, sem escala) à direita
x0, step, n = 450, 34, 16
prev = 690
for i in range(n):
    x = x0 + i * step
    last = i == n - 1
    if last:
        o, c = prev, 470
        hi, lo = 452, prev + 8
    else:
        drift = random.uniform(-34, 30) + (5 if i > 9 else 0)
        o = prev
        c = max(615, min(735, o - drift))
        hi = min(o, c) - random.uniform(6, 18); lo = max(o, c) + random.uniform(6, 18)
    top, bot = min(o, c), max(o, c)
    if bot - top < 4: bot = top + 4
    if last:
        s.append(f'<rect x="{x-16}" y="{top-10}" width="32" height="{bot-top+20}" fill="#c9a45c" opacity="0.35" filter="url(#gl)"/>')
        s.append(f'<line x1="{x}" y1="{hi:.0f}" x2="{x}" y2="{lo:.0f}" stroke="#e2c27e" stroke-width="2.5"/>')
        s.append(f'<rect x="{x-11}" y="{top:.0f}" width="22" height="{bot-top:.0f}" rx="2" fill="url(#gold)"/>')
        s.append(f'<text x="{x}" y="{hi-22:.0f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="26" font-weight="600" letter-spacing="2" fill="#e2c27e">+6%</text>')
    else:
        up = c < o
        col = "#c9a45c" if up else "#6f6a62"
        op = 0.55 if up else 0.5
        s.append(f'<line x1="{x}" y1="{hi:.0f}" x2="{x}" y2="{lo:.0f}" stroke="{col}" stroke-opacity="{op}" stroke-width="2"/>')
        fill = "none" if up else "#3a3631"
        s.append(f'<rect x="{x-9}" y="{top:.0f}" width="18" height="{bot-top:.0f}" rx="1.5" fill="{fill}" stroke="{col}" stroke-opacity="{op+0.15:.2f}" stroke-width="2"/>')
    prev = c
# terreno
s.append(f'<path d="M0,{GROUND} C220,{GROUND-14} 420,{GROUND+6} 640,{GROUND-6} S960,{GROUND+4} {W},{GROUND-4} L{W},{H} L0,{H} Z" fill="url(#earth)"/>')
s.append(f'<path d="M0,{GROUND} C220,{GROUND-14} 420,{GROUND+6} 640,{GROUND-6} S960,{GROUND+4} {W},{GROUND-4}" fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="1.6"/>')
# cavalo de pau genérico (silhueta), à esquerda
st = 'fill="#0b0b0c" stroke="#c9a45c" stroke-opacity="0.6" stroke-width="2.2" stroke-linejoin="round"'
bx, by = 120, GROUND - 4
s.append(f'<rect x="{bx}" y="{by-18}" width="300" height="18" {st}/>')                 # base
s.append(f'<path d="M{bx+150},{by-18} L{bx+190},{by-210} L{bx+230},{by-18}" fill="none" stroke="#c9a45c" stroke-opacity="0.6" stroke-width="3"/>')   # tripé
s.append(f'<path d="M{bx+168},{by-18} L{bx+190},{by-210} L{bx+212},{by-18}" fill="none" stroke="#c9a45c" stroke-opacity="0.35" stroke-width="2"/>')
s.append(f'<path d="M{bx+20},{by-240} L{bx+330},{by-200} L{bx+330},{by-184} L{bx+20},{by-222} Z" {st}/>')   # balancim
s.append(f'<path d="M{bx-8},{by-262} Q{bx-26},{by-220} {bx-6},{by-176} L{bx+24},{by-182} L{bx+28},{by-246} Z" {st}/>')  # cabeça de cavalo
s.append(f'<line x1="{bx+6}" y1="{by-178}" x2="{bx+6}" y2="{by-18}" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="2"/>')  # haste
s.append(f'<rect x="{bx-10}" y="{by-40}" width="32" height="22" {st}/>')   # cabeça do poço
s.append(f'<line x1="{bx+300}" y1="{by-188}" x2="{bx+290}" y2="{by-96}" stroke="#c9a45c" stroke-opacity="0.55" stroke-width="3"/>')  # biela
s.append(f'<circle cx="{bx+280}" cy="{by-76}" r="34" {st}/>')            # manivela
s.append(f'<circle cx="{bx+280}" cy="{by-76}" r="6" fill="#e2c27e" opacity="0.8"/>')
s.append(f'<rect x="{bx+240}" y="{by-50}" width="80" height="32" {st}/>')     # caixa de engrenagens
s.append(f'<circle cx="{bx+190}" cy="{by-212}" r="7" fill="#e2c27e" opacity="0.85"/>')  # pivô
# fundo escuro abaixo
s.append(f'<rect x="0" y="880" width="{W}" height="{H-880}" fill="#0a0a0a"/>')
s.append(f'<rect x="0" y="{GROUND+20}" width="{W}" height="60" fill="#0a0a0a" opacity="0.6"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
