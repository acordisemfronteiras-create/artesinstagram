"""Fundo Stories de domingo: veleiro no mar ao amanhecer, rumo a um farol no horizonte (frase de Sêneca sobre o porto)."""
import random, math
random.seed(7)
W, H = 1080, 1920
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
s.append('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0f1116"/><stop offset="0.2" stop-color="#1a1a1c"/>
 <stop offset="0.34" stop-color="#2b2218"/><stop offset="0.395" stop-color="#1a1610"/><stop offset="0.435" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
<radialGradient id="sun" cx="0.72" cy="0.37" r="0.34">
 <stop offset="0" stop-color="#c9a45c" stop-opacity="0.34"/><stop offset="0.45" stop-color="#c9a45c" stop-opacity="0.08"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.41" stop-color="#0a0a0a" stop-opacity="0"/>
 <stop offset="0.43" stop-color="#0a0a0a" stop-opacity="0.92"/><stop offset="0.445" stop-color="#0a0a0a" stop-opacity="1"/><stop offset="1" stop-color="#0a0a0a" stop-opacity="1"/></linearGradient>
<linearGradient id="beam" x1="1" y1="0" x2="0" y2="0">
 <stop offset="0" stop-color="#e2c27e" stop-opacity="0.35"/><stop offset="1" stop-color="#e2c27e" stop-opacity="0"/></linearGradient>
</defs>
<rect width="100%" height="100%" fill="url(#sky)"/><rect width="100%" height="100%" fill="url(#sun)"/>''')
for _ in range(60):
    x, y = random.uniform(0, W), random.uniform(60, 360)
    s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#d8d2c4" opacity="{random.uniform(0.1,0.32):.2f}"/>')
HY = 675  # horizonte
s.append(f'<circle cx="780" cy="{HY}" r="64" fill="#c9a45c" opacity="0.20"/>')
s.append(f'<rect x="0" y="{HY}" width="{W}" height="200" fill="#0d0c0b"/>')
s.append(f'<line x1="0" y1="{HY}" x2="{W}" y2="{HY}" stroke="#c9a45c" stroke-width="1.4" opacity="0.5"/>')
# reflexo do sol na água
for i in range(11):
    y = HY + 10 + i * 11
    w = 120 - i * 6 + random.uniform(-10, 10)
    s.append(f'<rect x="{780-w/2:.0f}" y="{y}" width="{w:.0f}" height="2.5" fill="#c9a45c" opacity="{0.45 - i*0.028:.2f}"/>')
# ondas
for i in range(7):
    y = HY + 22 + i * 18
    d = "M0," + str(y) + "".join(f" Q{x+30},{y-5} {x+60},{y}" for x in range(0, W, 60))
    s.append(f'<path d="{d}" fill="none" stroke="#8f8a82" stroke-width="1" opacity="{0.10 + i*0.015:.2f}"/>')
# costa e farol à direita
s.append(f'<path d="M820,{HY} Q900,{HY-26} 1000,{HY-34} L1080,{HY-38} L1080,{HY} Z" fill="#0c0b09"/>')
fx, fy = 960, HY - 34
s.append(f'<path d="M{fx-22},{fy} L{fx-14},{fy-170} L{fx+14},{fy-170} L{fx+22},{fy} Z" fill="#14120e" stroke="#3a3122" stroke-width="1.5"/>')
for k in (0.3, 0.6):
    s.append(f'<rect x="{fx-20+k*6:.0f}" y="{fy-170*k-60:.0f}" width="{40-k*12:.0f}" height="14" fill="#c9a45c" opacity="0.35"/>')
s.append(f'<rect x="{fx-20}" y="{fy-200}" width="40" height="30" fill="#1b1812" stroke="#c9a45c" stroke-width="1.5"/>')
s.append(f'<circle cx="{fx}" cy="{fy-185}" r="9" fill="#f1e1b8"/><circle cx="{fx}" cy="{fy-185}" r="34" fill="#e2c27e" opacity="0.18"/>')
s.append(f'<path d="M{fx-20},{fy-200} L{fx},{fy-222} L{fx+20},{fy-200} Z" fill="#14120e" stroke="#3a3122"/>')
s.append(f'<path d="M{fx},{fy-190} L120,{fy-300} L140,{fy-230} Z" fill="url(#beam)" opacity="0.55"/>')
# veleiro em silhueta, rumo ao farol
bx, by = 360, HY + 40
s.append(f'<path d="M{bx-120},{by} L{bx+130},{by} L{bx+100},{by+30} L{bx-95},{by+30} Z" fill="#0a0908" stroke="#c9a45c" stroke-width="1.5" stroke-opacity="0.5"/>')
s.append(f'<line x1="{bx}" y1="{by}" x2="{bx}" y2="{by-300}" stroke="#0a0908" stroke-width="7"/>')
s.append(f'<path d="M{bx+6},{by-292} Q{bx+120},{by-160} {bx+150},{by-14} L{bx+6},{by-14} Z" fill="#14120e" stroke="#c9a45c" stroke-width="2" stroke-opacity="0.6"/>')
s.append(f'<path d="M{bx-6},{by-260} Q{bx-80},{by-150} {bx-110},{by-14} L{bx-6},{by-14} Z" fill="#100f0c" stroke="#3a3122" stroke-width="1.5"/>')
s.append(f'<path d="M{bx},{by-300} L{bx+34},{by-290} L{bx},{by-280} Z" fill="#c9a45c"/>')
s.append(f'<path d="M{bx-140},{by+40} Q{bx},{by+48} {bx+150},{by+40}" fill="none" stroke="#c9a45c" stroke-width="1.5" opacity="0.35"/>')
s.append('<rect width="100%" height="100%" fill="url(#fade)"/></svg>')
open("bg.svg", "w").write("\n".join(s)); print("ok")
