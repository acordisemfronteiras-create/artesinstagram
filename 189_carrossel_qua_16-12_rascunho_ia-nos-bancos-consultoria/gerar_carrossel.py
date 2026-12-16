"""Carrossel 9 slides 1080x1350 (@tiagoassessorxp): IA nos bancos x consultoria.
Motivo visual: o anel do patrimônio, partido no slide 5 e inteiro no slide 8.
Uso: python3 gerar_carrossel.py -> slide-01.png ... slide-09.png (avisa se algo estourar)"""
import asyncio, math, random, shutil, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
KIT = HERE.parent / "_kit_noticias"
N, KICK, DATE = 9, "IA e patrimônio", "16.12.2026"
G = "#c9a45c"

CSS = """
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-500-normal.woff2);font-weight:500}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#0a0a0a}
.art{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:"Inter",sans-serif;color:#efe6d6;
 background:radial-gradient(ellipse 70% 40% at 50% 18%,rgba(201,164,92,.14),rgba(201,164,92,0) 70%),linear-gradient(#10151c 0%,#0d1015 30%,#0a0a0a 52%)}
.grid-bg{position:absolute;left:0;right:0;top:0;height:640px;opacity:.5;background-image:linear-gradient(rgba(201,164,92,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(201,164,92,.07) 1px,transparent 1px);background-size:54px 54px;-webkit-mask-image:linear-gradient(#000,transparent)}
svg.ab{position:absolute;left:0;top:0}
.top{position:absolute;left:100px;right:100px;top:80px;display:flex;justify-content:space-between;font-size:22px;letter-spacing:.32em;text-transform:uppercase}
.top .k{color:#c9a45c}.top .d{color:#a9a39a}
.pg{position:absolute;right:100px;top:128px;font-size:18px;letter-spacing:.2em;color:#8f8a82}
.content{position:absolute;left:100px;right:100px;top:184px}
h1{font-family:"Fraunces",serif;font-weight:500;font-size:104px;line-height:1.02;letter-spacing:-.015em;color:#f1e8d8}
h2{font-family:"Fraunces",serif;font-weight:500;font-size:68px;line-height:1.07;letter-spacing:-.01em;color:#f1e8d8}
em{font-style:normal;color:#c9a45c}
.sub{font-size:31px;line-height:1.45;color:#d4cdc2;margin-top:26px;max-width:860px}
.eyebrow{font-size:19px;letter-spacing:.3em;color:#c9a45c;text-transform:uppercase;margin-bottom:20px}
b{color:#f1e8d8;font-weight:600}
.note{font-size:25px;color:#a9a39a;line-height:1.45}
.foot{position:absolute;left:100px;right:100px;bottom:62px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid #2a2824;padding-top:24px}
.name{font-family:"Fraunces",serif;font-size:36px;color:#f1e8d8}
.role{font-size:15px;letter-spacing:.24em;color:#8f8a82;text-transform:uppercase;margin-top:6px}
.right{text-align:right}.handle{font-family:"Fraunces",serif;font-size:31px;color:#c9a45c}
.src{font-size:16px;color:#8f8a82;margin-top:8px;letter-spacing:.04em}
.bk{padding:36px 0 38px;border-top:1px solid #2a2824}
.bk .h{display:flex;justify-content:space-between;align-items:center}
.bk .nm{font-family:"Fraunces",serif;font-size:52px;color:#f1e8d8;line-height:1.1}
.bk .tg{border:1.5px solid #c9a45c;color:#c9a45c;font-size:19px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;padding:10px 16px}
.bk p{text-wrap:pretty;font-size:30px;line-height:1.42;color:#d4cdc2;margin-top:14px;max-width:800px}
.split{display:grid;grid-template-columns:1fr 1fr;border:1px solid #2a2824}
.pn{padding:34px 34px 38px}.pn+.pn{border-left:1px solid #2a2824;background:rgba(201,164,92,.07)}
.pn .l{font-size:18px;letter-spacing:.28em;color:#8f8a82;text-transform:uppercase}.pn+.pn .l{color:#c9a45c}
.pn .w{font-size:29px;line-height:1.42;color:#d4cdc2;margin-top:16px}
.q{display:flex;gap:34px;padding:50px 0;border-top:1px solid #2a2824;align-items:flex-start}
.q .n{font-family:"Fraunces",serif;font-size:40px;color:#c9a45c;min-width:60px;line-height:1.3}
.q .t{text-wrap:balance;font-family:"Fraunces",serif;font-size:52px;line-height:1.2;color:#f1e8d8}
.it{display:flex;gap:26px;padding:25px 0;border-top:1px solid #2a2824}
.it .n{font-family:"Fraunces",serif;font-size:32px;color:#c9a45c;min-width:50px;line-height:1.3}
.it .t{font-size:30px;line-height:1.42;color:#e4dccf}
.leg{display:grid;grid-template-columns:1fr 1fr}
.leg div{font-family:"Fraunces",serif;font-size:37px;color:#f1e8d8;padding:22px 0;border-top:1px solid #2a2824;display:flex;align-items:center;gap:18px}
.leg i{width:20px;height:20px;display:block;flex:none}
.cbar{display:flex;align-items:center;gap:26px;border:1.5px solid #c9a45c;border-radius:60px;padding:24px 40px 24px 26px;background:rgba(201,164,92,.07);margin-top:56px}
.cbar .av{width:78px;height:78px;border-radius:50%;background:#1a1f27;border:1.5px solid #c9a45c;flex:none;display:flex;align-items:center;justify-content:center}
.cbar .tx{font-size:44px;font-weight:600;letter-spacing:.08em;color:#f1e8d8;flex:1;white-space:nowrap}
.cbar .tx u{display:inline-block;width:3px;height:46px;background:#c9a45c;vertical-align:-8px;margin-left:8px}
.cbar .sd{font-size:29px;font-weight:600;color:#c9a45c}
.disc{font-size:21px;line-height:1.5;color:#8f8a82}
"""
DEFS = f'''<defs><filter id="b8" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="b26" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ecd08f"/><stop offset=".5" stop-color="{G}"/><stop offset="1" stop-color="#8a6c36"/></linearGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a4452"/><stop offset="1" stop-color="#12171e"/></linearGradient>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ecd08f" stop-opacity=".55"/><stop offset="1" stop-color="{G}" stop-opacity=".06"/></linearGradient></defs>'''
def svg(body, w=1080, h=1350, cls="ab", style=""):
    return f'<svg class="{cls}" style="{style}" xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}</svg>'
def foot(src):
    return f'''<div class="foot"><div><div class="name">Tiago Acordi</div><div class="role">Assessor Alta Renda da XP Investimentos</div></div>
<div class="right"><div class="handle">@tiagoassessorxp</div><div class="src">{src}</div></div></div>'''
def page(body, n):
    pg = f'<div class="pg">{n}/{N}</div>' if n > 1 else ""
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="art"><div class="grid-bg"></div>
{body}<div class="top"><span class="k">{KICK}</span><span class="d">{DATE}</span></div>{pg}</div></body></html>'''

def capa():
    """Rede de nós (IA) que converge por fios dourados para o celular com a conta."""
    random.seed(11); o = []
    o.append(f'<ellipse cx="540" cy="440" rx="330" ry="300" fill="{G}" opacity=".16" filter="url(#b26)"/>')
    for side in (-1, 1):
        cols = []
        for c, (dx, ys) in enumerate(((215, (290, 400, 510, 620)), (330, (220, 345, 455, 565, 675)), (450, (300, 420, 530, 640)))):
            cols.append([(540 + side * (dx + random.randint(-14, 14)), y + random.randint(-14, 14)) for y in ys])
        for a, b in ((0, 1), (1, 2)):
            for p in cols[a]:
                for q in cols[b]:
                    if abs(p[1] - q[1]) < 130:
                        o.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="#8fa3bb" stroke-opacity=".28" stroke-width="1.5"/>')
        for i, p in enumerate(cols[0]):
            e = (540 + side * 138, 350 + i * 60); m = (p[0] + e[0]) / 2
            d = f'M{p[0]} {p[1]} C{m} {p[1]} {m} {e[1]} {e[0]} {e[1]}'
            o.append(f'<path d="{d}" fill="none" stroke="{G}" stroke-width="8" opacity=".35" filter="url(#b8)"/><path d="{d}" fill="none" stroke="#e0bd74" stroke-width="3"/><circle cx="{e[0]}" cy="{e[1]}" r="6" fill="#ecd08f"/>')
        for c, col in enumerate(cols):
            for p in col:
                r = (11, 9, 7)[c]
                o.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="{r+8}" fill="{G}" opacity=".{(3,2,1)[c]}" filter="url(#b8)"/><circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="#0d1218" stroke="{(G,"#a68a55","#5f6d7f")[c]}" stroke-width="3"/>')
    # celular
    o.append('<rect x="402" y="170" width="276" height="548" rx="44" fill="url(#steel)"/><rect x="402" y="170" width="276" height="548" rx="44" fill="none" stroke="#c9a45c" stroke-opacity=".7" stroke-width="2"/><rect x="414" y="182" width="252" height="524" rx="34" fill="#0b0f14"/><rect x="500" y="198" width="80" height="14" rx="7" fill="#242c37"/>')
    o.append('<rect x="434" y="236" width="212" height="122" rx="16" fill="url(#gold)"/><rect x="452" y="256" width="62" height="9" rx="4" fill="#1a1509" opacity=".6"/>')
    for i in range(6): o.append(f'<circle cx="{461+i*22}" cy="298" r="7" fill="#1a1509"/>')
    o.append('<rect x="452" y="326" width="104" height="8" rx="4" fill="#1a1509" opacity=".45"/>')
    for i, (w, v) in enumerate(((92, 46), (116, 34), (76, 54))):
        y = 386 + i * 38
        o.append(f'<circle cx="447" cy="{y}" r="10" fill="#222b36"/><rect x="468" y="{y-5}" width="{w}" height="9" rx="4" fill="#3a4452"/><rect x="{646-v}" y="{y-5}" width="{v}" height="9" rx="4" fill="#7b6a45"/>')
    o.append('<path d="M434 506 h150 a16 16 0 0 1 16 16 v34 a16 16 0 0 1 -16 16 h-134 a16 16 0 0 1 -16 -16 Z" fill="#1b232d"/><rect x="452" y="526" width="118" height="8" rx="4" fill="#5d6b7c"/><rect x="452" y="545" width="82" height="8" rx="4" fill="#5d6b7c"/>')
    o.append('<rect x="480" y="586" width="166" height="62" rx="16" fill="none" stroke="#c9a45c" stroke-width="2"/><rect x="498" y="606" width="128" height="8" rx="4" fill="#c9a45c"/><rect x="498" y="625" width="92" height="8" rx="4" fill="#c9a45c" opacity=".6"/><rect x="500" y="684" width="80" height="5" rx="2" fill="#3a4452"/>')
    o.append('<defs><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient></defs><rect x="0" y="600" width="1080" height="170" fill="url(#fd)"/><rect x="0" y="769" width="1080" height="581" fill="#0a0a0a"/>')
    return svg("".join(o))

def arc(cx, cy, R, r, a0, a1):
    P = lambda q, t: f'{cx+q*math.sin(math.radians(t)):.1f} {cy-q*math.cos(math.radians(t)):.1f}'
    return f'M{P(R,a0)} A{R} {R} 0 0 1 {P(R,a1)} L{P(r,a1)} A{r} {r} 0 0 0 {P(r,a0)} Z'
TONS = ("#e0bd74", "#8fa3bb", "#a6844a", "#56677c")
def anel(inteiro):
    o = []; cx, cy = 440, 205
    if inteiro: o.append(f'<circle cx="{cx}" cy="{cy}" r="165" fill="none" stroke="{G}" stroke-width="26" opacity=".5" filter="url(#b26)"/>')
    for i, c in enumerate(TONS):
        m = math.radians(i * 90 + 45); d = 0 if inteiro else 40
        o.append(f'<path transform="translate({d*math.sin(m)*1.9:.1f},{-d*math.cos(m)*.75:.1f})" d="{arc(cx, cy, 168, 108, i*90+(.6 if inteiro else 3), (i+1)*90-(.6 if inteiro else 3))}" fill="{c}"/>')
    if inteiro:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="182" fill="none" stroke="#ecd08f" stroke-width="2.5"/>')
        o.append(f'<text x="{cx}" y="{cy+42}" text-anchor="middle" font-family="Fraunces" font-size="124" fill="#f1e8d8">1</text>')
    else:
        o.append(f'<text x="{cx}" y="{cy+26}" text-anchor="middle" font-family="Fraunces" font-size="84" fill="#f1e8d8">?</text>')
    return svg("".join(o), 880, 410, "", "display:block;overflow:visible;margin:0 auto;height:"+("330px" if inteiro else "360px")+";width:880px")

def fluxo():
    o = [f'<path d="M190 120 H690" stroke="{G}" stroke-width="10" opacity=".4" filter="url(#b8)"/><path d="M190 120 H690" stroke="#e0bd74" stroke-width="3.5"/>']
    for x in (262, 300, 580, 618): o.append(f'<path d="M{x} 108 l12 12 l-12 12" fill="none" stroke="#ecd08f" stroke-width="4"/>')
    for x in (110, 770): o.append(f'<circle cx="{x}" cy="120" r="86" fill="#0e1319" stroke="{G}" stroke-width="2.5"/>')
    o.append('<path d="M66 106 L110 78 L154 106 Z" fill="url(#gold)"/>' + "".join(f'<rect x="{74+i*21}" y="112" width="11" height="36" fill="{G}"/>' for i in range(4)) + f'<rect x="66" y="153" width="88" height="9" fill="{G}"/>')
    pts = [(770, 80), (732, 104), (808, 104), (740, 148), (800, 148), (770, 122)]
    for i, p in enumerate(pts):
        for q in pts[i+1:]: o.append(f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="#8fa3bb" stroke-opacity=".55" stroke-width="1.6"/>')
    for p in pts: o.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="8" fill="#ecd08f"/>')
    o.append(f'<rect x="352" y="72" width="176" height="96" rx="12" fill="#14181d" stroke="{G}" stroke-width="2.5"/><text x="440" y="137" text-anchor="middle" font-family="Fraunces" font-size="48" fill="#ecd08f">MCP</text>')
    for x, t in ((110, "Sua conta"), (440, "Padrão aberto"), (770, "Assistente de IA")):
        o.append(f'<text x="{x}" y="250" text-anchor="middle" font-family="Inter" font-size="25" fill="#d4cdc2">{t}</text>')
    return svg("".join(o), 880, 270, "", "display:block;overflow:visible")

def cones():
    """Cada foco ilumina só a própria caixa; o resto do patrimônio fica no escuro."""
    o = []; W, g = 190, 40
    for i in range(4):
        x = i * (W + g); lit = i < 3
        if lit:
            o.append(f'<path d="M{x+W/2-14} 56 L{x+W/2+14} 56 L{x+W} 262 L{x} 262 Z" fill="url(#cone)"/>')
            o.append(f'<circle cx="{x+W/2}" cy="40" r="28" fill="{G}" opacity=".5" filter="url(#b8)"/><circle cx="{x+W/2}" cy="40" r="22" fill="#0e1319" stroke="#ecd08f" stroke-width="3"/><text x="{x+W/2}" y="48" text-anchor="middle" font-family="Inter" font-weight="600" font-size="20" fill="#ecd08f">IA</text>')
        o.append(f'<rect x="{x}" y="262" width="{W}" height="150" fill="{"#2b2619" if lit else "#0d0f12"}" stroke="{G if lit else "#2c3036"}" stroke-width="2" {"" if lit else "stroke-dasharray=\'7 7\'"}/>')
        if lit:
            for k, h in enumerate(((40, 66, 52, 84), (70, 48, 88, 60), (54, 80, 44, 72))[i]):
                o.append(f'<rect x="{x+31+k*34}" y="{396-h}" width="24" height="{h}" fill="{G}" opacity="{.55+.12*k}"/>')
        else:
            o.append(f'<text x="{x+W/2}" y="358" text-anchor="middle" font-family="Fraunces" font-size="62" fill="#59606a">?</text>')
        o.append(f'<text x="{x+W/2}" y="450" text-anchor="middle" font-family="Inter" font-size="24" fill="{"#d4cdc2" if lit else "#8f8a82"}">{("Banco 1","Banco 2","Banco 3","Sem conexão")[i]}</text>')
    return svg("".join(o), 880, 470, "", "display:block;overflow:visible")

def bussola():
    cx, cy = 540, 430; o = [f'<circle cx="{cx}" cy="{cy}" r="250" fill="{G}" opacity=".13" filter="url(#b26)"/>']
    o.append(f'<circle cx="{cx}" cy="{cy}" r="238" fill="url(#steel)"/><circle cx="{cx}" cy="{cy}" r="238" fill="none" stroke="url(#gold)" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="212" fill="#0c1116" stroke="{G}" stroke-opacity=".5" stroke-width="1.5"/>')
    for k in range(72):
        t = math.radians(k * 5); b = k % 18 == 0; m = k % 6 == 0
        a, z = 204, 204 - (30 if b else 20 if m else 10)
        o.append(f'<line x1="{cx+a*math.sin(t):.1f}" y1="{cy-a*math.cos(t):.1f}" x2="{cx+z*math.sin(t):.1f}" y2="{cy-z*math.cos(t):.1f}" stroke="{"#ecd08f" if b else "#8fa3bb"}" stroke-opacity="{1 if b else .5}" stroke-width="{4 if b else 2}"/>')
    for k in range(8):
        L = 112 if k % 2 else 150
        o.append(f'<g transform="rotate({k*45} {cx} {cy})" opacity=".55"><path d="M{cx} {cy-L} L{cx+16} {cy-18} L{cx} {cy} Z" fill="#1d252f"/><path d="M{cx} {cy-L} L{cx-16} {cy-18} L{cx} {cy} Z" fill="#33404f"/></g>')
    o.append(f'<g transform="rotate(32 {cx} {cy})"><path d="M{cx} {cy-182} L{cx+24} {cy} H{cx-24} Z" fill="url(#gold)"/><path d="M{cx} {cy-182} L{cx+24} {cy} H{cx} Z" fill="#8a6c36" opacity=".55"/><path d="M{cx} {cy+182} L{cx+24} {cy} H{cx-24} Z" fill="#56677c"/><path d="M{cx} {cy+182} L{cx+24} {cy} H{cx} Z" fill="#2c3744"/></g><circle cx="{cx}" cy="{cy}" r="17" fill="#0c1116" stroke="#ecd08f" stroke-width="4"/>')
    return svg("".join(o))

S = []
S.append(capa() + f'''<div class="content" style="top:auto;bottom:212px"><h1>A IA chegou<br>à <em>sua conta</em>.</h1>
 <p class="sub">Nubank, BTG e XP anunciaram IA ligada à conta do cliente em menos de uma semana.</p></div>{foot('Arraste para o lado <em>→</em>')}''')
S.append(f'''<div class="content"><div class="eyebrow">Dezembro de 2026</div><h2>O que <em>cada um</em> anunciou.</h2><div style="height:44px"></div>
 <div class="bk"><div class="h"><div class="nm">BTG</div><div class="tg">Só leitura</div></div><p>Conecta a conta ao ChatGPT, Claude e Grok. A IA consulta, mas não movimenta.</p></div>
 <div class="bk"><div class="h"><div class="nm">Nubank</div><div class="tg">Lê e prepara Pix</div></div><p>A IA lê saldo e extrato e prepara o Pix de compras. Quem aprova é o cliente, no app.</p></div>
 <div class="bk" style="border-bottom:1px solid #2a2824"><div class="h"><div class="nm">XP</div><div class="tg">Dentro do app</div></div><p>Lançou o Expert AI, assistente próprio para clientes do banco digital.</p></div>
 <p class="note" style="margin-top:30px">A liberação é gradual nas três instituições.</p></div>{foot('Fonte: Mobile Time, Tecnoblog, InfoMoney')}''')
S.append(f'''<div class="content"><div class="eyebrow">O que muda</div><h2>Dado real, <em>não memória</em>.</h2><div style="height:64px"></div>{fluxo()}
 <div class="split" style="margin-top:58px"><div class="pn"><div class="l">Antes</div><div class="w">Você digitava os números, e a IA respondia com o que você lembrava.</div></div>
 <div class="pn"><div class="l">Agora</div><div class="w">Com a sua autorização, a IA consulta os dados <b>direto na fonte</b>.</div></div></div>
 <p class="note" style="margin-top:36px">Nubank e BTG usam o MCP, padrão aberto que liga assistentes de IA a outros sistemas. O Expert AI funciona dentro do app da XP.</p></div>{foot('Fonte: Mobile Time, Tecnoblog, InfoMoney')}''')
S.append(f'''<div class="content"><div class="eyebrow">O limite</div><h2>Nenhuma delas vê a <em>carteira inteira</em>.</h2><div style="height:64px"></div>{cones()}
 <p class="sub" style="margin-top:50px;max-width:880px">Cada conexão mostra o que está <b>dentro do próprio banco</b>. O que fica fora dele continua no escuro.</p></div>{foot('Fonte: Mobile Time, Tecnoblog, InfoMoney')}''')
L = ("Conta digital", "Fundos e corretora", "Previdência e CDB", "Imóvel")
leg = '<div class="leg">' + "".join(f'<div><i style="background:{TONS[i]}"></i>{L[i]}</div>' for i in range(4)) + '</div>'
S.append(f'''<div class="content"><div class="eyebrow">Na vida real</div><h2>Onde está o<br><em>seu patrimônio</em>?</h2><div style="height:40px"></div>{anel(False)}<div style="height:36px"></div>{leg}
 <p class="sub" style="border-top:1px solid #2a2824;margin-top:0;padding-top:28px;max-width:none">Espalhado em <b>três ou quatro instituições</b>.</p></div>{foot('Imagem ilustrativa')}''')
S.append(f'''<div class="content"><div class="eyebrow">Com o patrimônio espalhado</div><h2>As perguntas <em>sem resposta</em>.</h2><div style="height:52px"></div>
 <div class="q"><div class="n">01</div><div class="t">Qual é a minha concentração real?</div></div>
 <div class="q"><div class="n">02</div><div class="t">Minha carteira rende acima do CDI?</div></div>
 <div class="q" style="border-bottom:1px solid #2a2824"><div class="n">03</div><div class="t">Quanto eu pago em taxas, somando tudo?</div></div>
 <p class="sub" style="margin-top:40px">Nenhum extrato isolado responde a essas três.</p></div>{foot('Salve para revisar a sua carteira')}''')
S.append(bussola() + f'''<div class="content" style="top:auto;bottom:212px"><h2 style="font-size:84px">A tecnologia consolida.<br><em>A estratégia decide.</em></h2>
 <p class="sub">A IA é uma ferramenta. A decisão continua sendo de quem olha o patrimônio inteiro.</p></div>{foot('Arraste para o lado <em>→</em>')}''')
S.append(f'''<div class="content"><div class="eyebrow">Assessoria ou consultoria</div><h2>Um patrimônio, <em>uma visão</em>.</h2><div style="height:36px"></div>{anel(True)}
 <div style="height:30px"></div><div class="it"><div class="n">01</div><div class="t">Na XP, o atendimento <b>não se resume a um modelo único</b> de assessoria.</div></div>
 <div class="it"><div class="n">02</div><div class="t">O modelo é escolhido conforme o que <b>faz mais sentido para cada cliente</b>.</div></div>
 <div class="it" style="border-bottom:1px solid #2a2824"><div class="n">03</div><div class="t">O patrimônio é analisado <b>como um todo</b>, com a estratégia antes do produto.</div></div></div>{foot('Condições conforme contrato')}''')
S.append(f'''<div class="content" style="top:300px"><div class="eyebrow">O próximo passo</div><h1 style="font-size:96px">Comenta <em>CONSULTORIA</em>.</h1>
 <div class="cbar"><div class="av"><svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="13" r="8" fill="{G}"/><path d="M4 38 a16 14 0 0 1 32 0 Z" fill="{G}"/></svg></div><div class="tx">CONSULTORIA<u></u></div><div class="sd">Publicar</div></div>
 <p class="sub" style="font-size:36px;margin-top:60px">Te explico como funciona na prática e qual modelo faz mais sentido para o seu patrimônio.</p>
 <p class="disc" style="margin-top:110px">Conteúdo informativo. Não é recomendação de investimento.</p></div>{foot('Ou fale comigo pelo link da bio')}''')

async def shoot():
    from playwright.async_api import async_playwright
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); shutil.copytree(KIT / "fonts", d / "fonts")
        async with async_playwright() as p:
            kw = {"executable_path": "/usr/bin/google-chrome"} if Path("/usr/bin/google-chrome").exists() else {}
            b = await p.chromium.launch(**kw); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
            for i, body in enumerate(S, 1):
                f = d / f"s{i}.html"; f.write_text(page(body, i)); await pg.goto(f.as_uri())
                await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
                m = await pg.evaluate("()=>{const c=document.querySelector('.content'),r=c.getBoundingClientRect(),f=document.querySelector('.foot').getBoundingClientRect();return [r.top,r.bottom,f.top,c.scrollWidth-c.clientWidth]}")
                print(i, [round(x) for x in m], "ESTOURA" if m[1] > m[2] - 24 or m[3] > 0 else "")
                await pg.screenshot(path=str(HERE / f"slide-{i:02d}.png"))
            await b.close()
asyncio.run(shoot())
