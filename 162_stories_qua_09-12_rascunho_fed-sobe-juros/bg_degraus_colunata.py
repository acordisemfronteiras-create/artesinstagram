"""Fundo Stories notícia: colunata neoclássica genérica ao fundo (banco central, sem prédio real)
e uma escada de degraus de juros subindo da esquerda para a direita; o último degrau,
dourado, marca a nova faixa de juros nos EUA (alta de 0,25 ponto)."""
import random
random.seed(912)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#10141c"/><stop offset="0.3" stop-color="#171c25"/>
 <stop offset="0.44" stop-color="#14120e"/><stop offset="0.5" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="glow" cx="0.74" cy="0.30" r="0.36">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.22"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="col" x1="0" y1="0" x2="1" y2="0">
 <stop offset="0" stop-color="#1b1a17"/><stop offset="0.5" stop-color="#2b2924"/><stop offset="1" stop-color="#171613"/></linearGradient>
<linearGradient id="step" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#3a362e"/><stop offset="1" stop-color="#1a1815"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#e9cf8f"/><stop offset="1" stop-color="#8a6d35"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="14"/></filter>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#glow)"/>''')
for _ in range(45):
    x, y = random.uniform(0, W), random.uniform(60, 380)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.35):.2f}"/>')

# --- colunata genérica ao fundo (baixo contraste)
FX0, FX1, FTOP, FBOT = 90, 990, 470, 858
s.append('<g opacity="0.4">')
s.append(f'<polygon points="{FX0-20},{FTOP+20} {(FX0+FX1)/2},{FTOP-55} {FX1+20},{FTOP+20}" fill="#1d1c19" stroke="#3a362e" stroke-width="2"/>')
s.append(f'<rect x="{FX0-30}" y="{FTOP+20}" width="{FX1-FX0+60}" height="26" fill="#23211d" stroke="#3a362e" stroke-width="1.5"/>')
n = 8
for i in range(n):
    cx = FX0 + 30 + i * (FX1 - FX0 - 60) / (n - 1)
    s.append(f'<rect x="{cx-22:.0f}" y="{FTOP+46}" width="44" height="{FBOT-FTOP-80}" fill="url(#col)"/>')
    for k in (-11, 0, 11):
        s.append(f'<line x1="{cx+k:.0f}" y1="{FTOP+52}" x2="{cx+k:.0f}" y2="{FBOT-40}" stroke="#0e0d0b" stroke-width="2" opacity="0.6"/>')
    s.append(f'<rect x="{cx-30:.0f}" y="{FTOP+46}" width="60" height="12" fill="#26241f"/>')
    s.append(f'<rect x="{cx-30:.0f}" y="{FBOT-46}" width="60" height="12" fill="#26241f"/>')
s.append(f'<rect x="{FX0-40}" y="{FBOT-34}" width="{FX1-FX0+80}" height="34" fill="#1b1a17" stroke="#3a362e" stroke-width="1.2"/>')
s.append('</g>')

# --- escada de juros (primeiro plano)
steps = [  # (rótulo, altura)
    ("", 150), ("", 120), ("", 190), ("3,75–4,00%", 250), ("4,00–4,25%", 330)]
x0, w, base = 150, 160, 858
for i, (lab, h) in enumerate(steps):
    x = x0 + i * w
    last = i == len(steps) - 1
    top = base - h
    if last:
        s.append(f'<rect x="{x-10}" y="{top-20}" width="{w+20}" height="{h+20}" fill="#c9a45c" opacity="0.30" filter="url(#gl)"/>')
        s.append(f'<rect x="{x}" y="{top}" width="{w-14}" height="{h}" fill="url(#gold)"/>')
        s.append(f'<rect x="{x}" y="{top}" width="{w-14}" height="6" fill="#f6e6bd"/>')
    else:
        s.append(f'<rect x="{x}" y="{top}" width="{w-14}" height="{h}" fill="url(#step)" stroke="#4a4234" stroke-width="1.5"/>')
        s.append(f'<rect x="{x}" y="{top}" width="{w-14}" height="4" fill="#5a5244"/>')
    if lab:
        col = "#e2c47f" if last else "#a9a39a"
        s.append(f'<text x="{x+(w-14)/2}" y="{top-26}" text-anchor="middle" font-family="Inter, sans-serif" font-size="27" font-weight="600" letter-spacing="1" fill="{col}">{lab}</text>')
# seta subindo do penúltimo para o último
xa, ya = x0 + 3 * w + 20, base - 250 - 70
xb, yb = x0 + 4 * w - 10, base - 330 - 70
s.append(f'<path d="M {xa} {ya} Q {xa+60} {ya-60} {xb+30} {yb-25}" fill="none" stroke="#c9a45c" stroke-width="3" opacity="0.8" stroke-linecap="round"/>')
s.append(f'<path d="M {xb+4} {yb-40} L {xb+32} {yb-24} L {xb+10} {yb-2}" fill="none" stroke="#c9a45c" stroke-width="3" opacity="0.8" stroke-linecap="round" stroke-linejoin="round"/>')
s.append(f'<text x="{xa+10}" y="{ya-70}" font-family="Inter, sans-serif" font-size="30" font-weight="600" letter-spacing="2" fill="#e2c47f" text-anchor="end">+0,25</text>')
s.append(f'<line x1="70" y1="{base}" x2="1010" y2="{base}" stroke="#3a362e" stroke-width="1.5"/>')
s.append(f'<rect y="{base}" width="1080" height="{H-base}" fill="#0a0a0a"/>')
s.append('</svg>')
open("bg.svg", "w").write("\n".join(s))
print("bg.svg ok")
