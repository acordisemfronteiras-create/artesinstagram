"""Relógio de fábrica sobre a agroindústria ao anoitecer.
O anel em volta tem 7 arcos (a semana): 5 dourados (trabalho) e 2 azulados (descanso)."""
import math, random, sys
from pathlib import Path
random.seed(42)
W, H = 1080, 1350
HZ = 428
CX, CY, R = 540, 226, 128
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', '''
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#101826"/><stop offset="0.18" stop-color="#1b2738"/>
  <stop offset="0.27" stop-color="#3a342f"/><stop offset="0.32" stop-color="#5a4327"/>
  <stop offset="0.36" stop-color="#0a0a0a"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
 <radialGradient id="halo" gradientUnits="userSpaceOnUse" cx="540" cy="226" r="430">
  <stop offset="0.25" stop-color="#e0b869" stop-opacity="0.34"/><stop offset="1" stop-color="#c9a45c" stop-opacity="0"/></radialGradient>
 <radialGradient id="face" cx="0.42" cy="0.36" r="0.75">
  <stop offset="0" stop-color="#f3e6c8"/><stop offset="0.65" stop-color="#d8c193"/><stop offset="1" stop-color="#9a7c45"/></radialGradient>
 <linearGradient id="rim" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#4a5361"/><stop offset="0.5" stop-color="#141a22"/><stop offset="1" stop-color="#3a3226"/></linearGradient>
 <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#18202b"/><stop offset="1" stop-color="#0c1015"/></linearGradient>
 <linearGradient id="silo" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#10161e"/><stop offset="0.35" stop-color="#3a4655"/><stop offset="1" stop-color="#0d1218"/></linearGradient>
 <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0a0a0a" stop-opacity="0.3"/><stop offset="0.1" stop-color="#0a0a0a" stop-opacity="0"/>
  <stop offset="0.275" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="0.325" stop-color="#0a0a0a" stop-opacity="1"/>
  <stop offset="1" stop-color="#0a0a0a"/></linearGradient>
 <radialGradient id="vign" cx="0.5" cy="0.2" r="0.8"><stop offset="0.5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.6"/></radialGradient>
 <filter id="b6"><feGaussianBlur stdDeviation="6"/></filter><filter id="b14" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
 <filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/>
  <feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer></filter>
</defs>
<rect width="1080" height="1350" fill="url(#sky)"/><rect width="1080" height="1350" fill="url(#halo)"/>''']
a = s.append
# nuvens
for x, y, w, o in ((170, 215, 300, .10), (900, 250, 340, .10), (260, 300, 360, .13), (840, 330, 420, .14)):
    a(f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="8" fill="#d9b878" opacity="{o}" filter="url(#b6)"/>')
# colinas do Oeste
a(f'<path d="M0 372 Q120 336 260 364 T520 360 T800 352 T1080 366 V{HZ+40} H0 Z" fill="#1a1d21"/>')
a(f'<path d="M0 396 Q180 366 380 388 T760 384 T1080 390 V{HZ+40} H0 Z" fill="#12161b"/>')
def rect(x, y, w, h, f, o=1): a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" opacity="{o}"/>')
# silos (direita)
for i, (x, w, t) in enumerate(((842, 62, 306), (910, 62, 306), (978, 62, 318))):
    a(f'<path d="M{x} {t} L{x+w/2} {t-26} L{x+w} {t} Z" fill="#2c3643"/>')
    rect(x, t, w, HZ + 20 - t, 'url(#silo)')
    for y in range(t + 10, HZ + 10, 12): a(f'<line x1="{x}" x2="{x+w}" y1="{y}" y2="{y}" stroke="#8796a8" stroke-opacity=".14"/>')
    a(f'<line x1="{x}" x2="{x+w}" y1="{t}" y2="{t}" stroke="#c9a45c" stroke-opacity=".5"/>')
a('<path d="M828 438 V262 H838 V438 Z" fill="#202936"/><path d="M826 264 L1012 284 V290 L826 272 Z" fill="#2b3542"/>')
for x in (873, 941, 1009): a(f'<line x1="{x}" x2="{x}" y1="270" y2="292" stroke="#2b3542" stroke-width="3"/>')
# chaminés e vapor (esquerda)
for x, t, w in ((92, 250, 22), (138, 276, 18)):
    a(f'<path d="M{x} {HZ+20} L{x+3} {t} H{x+w-3} L{x+w} {HZ+20} Z" fill="#1c2531"/>')
    rect(x + 2, t + 10, w - 4, 4, '#c9a45c', .55)
    for k in range(7):
        a(f'<ellipse cx="{x+w/2+k*15}" cy="{t-10-k*9}" rx="{9+k*5}" ry="{6+k*2.6}" fill="#cfc3ad" opacity="{.16-k*.018:.3f}" filter="url(#b6)"/>')
# galpão com telhado dente de serra
def shed(x0, n, w, top, h):
    for i in range(n):
        x = x0 + i * w
        a(f'<path d="M{x} {HZ+20} V{top} L{x+w} {top+h} V{HZ+20} Z" fill="url(#wall)"/>')
        a(f'<path d="M{x} {top} L{x+w} {top+h}" stroke="#c9a45c" stroke-opacity=".45" stroke-width="1.6"/>')
        a(f'<path d="M{x+5} {top+10} V{top+h} H{x+13} V{top+13} Z" fill="#e3b96a" opacity=".55"/>')
    y = top + h + 12
    for i in range(int(n * w / 24)):
        if random.random() < .72: rect(x0 + 8 + i * 24, y, 13, 11, '#e3b96a', round(random.uniform(.25, .75), 2))
shed(176, 4, 62, 348, 30)
shed(654, 3, 58, 350, 28)
# torre do relógio
a(f'<path d="M448 {HZ+20} L462 300 H618 L632 {HZ+20} Z" fill="#10161e"/>')
a(f'<path d="M462 300 L448 {HZ+20} M618 300 L632 {HZ+20}" stroke="#c9a45c" stroke-opacity=".35" stroke-width="1.5"/>')
for y in (398,):
    for i in range(5): rect(480 + i * 26, y, 14, 14, '#e3b96a', (.7, .35, .6, .75, .3)[i])
# anel da semana
def arc(r, a0, a1):
    p = lambda t: (CX + r * math.sin(math.radians(t)), CY - r * math.cos(math.radians(t)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f'M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}'
for i in range(7):
    d = arc(R + 30, i * 360 / 7 + 4, (i + 1) * 360 / 7 - 4)
    if i < 5:
        a(f'<path d="{d}" fill="none" stroke="#e0b869" stroke-width="14" opacity=".35" filter="url(#b6)"/><path d="{d}" fill="none" stroke="#d9b060" stroke-width="9"/>')
    else:
        a(f'<path d="{d}" fill="none" stroke="#7f95b0" stroke-width="9" opacity=".7"/>')
# relógio
a(f'<circle cx="{CX}" cy="{CY}" r="{R+14}" fill="#e0b869" opacity=".35" filter="url(#b14)"/>')
a(f'<circle cx="{CX}" cy="{CY}" r="{R+12}" fill="url(#rim)"/><circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#face)"/>')
a(f'<circle cx="{CX}" cy="{CY}" r="{R-9}" fill="none" stroke="#3a2f1c" stroke-opacity=".5"/>')
for m in range(60):
    t = math.radians(m * 6); big = m % 5 == 0
    r0, r1 = R - 13, R - (34 if m % 15 == 0 else 28 if big else 19)
    a(f'<line x1="{CX+r0*math.sin(t):.1f}" y1="{CY-r0*math.cos(t):.1f}" x2="{CX+r1*math.sin(t):.1f}" y2="{CY-r1*math.cos(t):.1f}" stroke="#1d1a14" stroke-width="{6 if m%15==0 else 4 if big else 1.4}"/>')
def hand(deg, L, w, tail):
    a(f'<g transform="rotate({deg} {CX} {CY})"><path d="M{CX-w/2} {CY+tail} L{CX-w/3} {CY-L} L{CX} {CY-L-8} L{CX+w/3} {CY-L} L{CX+w/2} {CY+tail} Z" fill="#14120e"/></g>')
hand(150, 58, 11, 18)   # 17h: fim do expediente
hand(0, 92, 8, 22)
a(f'<circle cx="{CX}" cy="{CY}" r="9" fill="#14120e"/><circle cx="{CX}" cy="{CY}" r="3.5" fill="#c9a45c"/>')
rect(0, HZ + 4, W, 60, '#090b0d')
a(f'<rect width="{W}" height="{H}" fill="url(#fade)"/><rect width="{W}" height="{H}" fill="url(#vign)"/><rect width="{W}" height="{H}" filter="url(#grain)"/></svg>')
Path(sys.argv[1] if len(sys.argv) > 1 else 'bg.svg').write_text('\n'.join(s))
