"""Carrossel 5 slides 1080x1350: IA (Muse, da Meta) e planejamento financeiro.
Mascote original (robozinho de grafite e dourado, o "Tino"), sem relação com personagens de marcas.
Uso: python3 gerar_carrossel.py  -> slide_1.png ... slide_5.png
"""
import asyncio, shutil, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE.parent / "_kit_noticias"
GOLD = "#c9a45c"

def mascote(prop="caderno", s=1.0):
    """SVG do mascote. prop: caderno | celular | lista | escudo | alvo"""
    props = {
     "caderno": f'''<g transform="translate(150,250) rotate(-6)">
        <rect x="-62" y="-50" width="124" height="96" rx="8" fill="#efe6d6"/>
        <rect x="-62" y="-50" width="124" height="16" rx="6" fill="{GOLD}"/>
        <rect x="-44" y="10" width="14" height="24" fill="#1c2129"/><rect x="-22" y="-4" width="14" height="38" fill="#1c2129"/>
        <rect x="0" y="-16" width="14" height="50" fill="{GOLD}"/><rect x="22" y="2" width="14" height="32" fill="#1c2129"/>
        </g>''',
     "celular": f'''<g transform="translate(150,250) rotate(8)">
        <rect x="-38" y="-66" width="76" height="132" rx="12" fill="#0b0d10" stroke="{GOLD}" stroke-width="3"/>
        <rect x="-28" y="-46" width="44" height="16" rx="6" fill="#3a404a"/><rect x="-16" y="-22" width="44" height="16" rx="6" fill="{GOLD}"/>
        <rect x="-28" y="2" width="38" height="16" rx="6" fill="#3a404a"/><rect x="-8" y="26" width="36" height="16" rx="6" fill="{GOLD}"/>
        </g>''',
     "lista": f'''<g transform="translate(150,252) rotate(-5)">
        <rect x="-56" y="-66" width="112" height="132" rx="8" fill="#efe6d6"/>
        <rect x="-20" y="-76" width="40" height="16" rx="5" fill="{GOLD}"/>
        ''' + "".join(f'<path d="M-40,{-36+i*28} l7,7 l12,-14" stroke="{GOLD}" stroke-width="4" fill="none" stroke-linecap="round"/><rect x="-12" y="{-38+i*28}" width="52" height="7" rx="3" fill="#1c2129"/>' for i in range(4)) + '</g>',
     "escudo": f'''<g transform="translate(150,250)">
        <path d="M0,-70 L58,-48 L58,4 C58,44 30,64 0,78 C-30,64 -58,44 -58,4 L-58,-48 z" fill="#1c2129" stroke="{GOLD}" stroke-width="4"/>
        <rect x="-20" y="-8" width="40" height="34" rx="5" fill="{GOLD}"/>
        <path d="M-12,-8 v-12 a12,12 0 0 1 24,0 v12" fill="none" stroke="{GOLD}" stroke-width="5"/>
        <circle cx="0" cy="6" r="4" fill="#1c2129"/><rect x="-2" y="6" width="4" height="10" fill="#1c2129"/>
        </g>''',
     "alvo": f'''<g transform="translate(150,250)">
        <circle r="62" fill="#efe6d6"/><circle r="46" fill="#1c2129"/><circle r="30" fill="#efe6d6"/><circle r="14" fill="{GOLD}"/>
        <path d="M70,-70 L4,-4" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>
        <path d="M70,-70 l-2,18 m2,-18 l-18,2" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>
        </g>''',
    }
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 400" width="{300*s:.0f}" height="{400*s:.0f}">
  <defs>
   <linearGradient id="hd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a313b"/><stop offset="1" stop-color="#151a21"/></linearGradient>
   <radialGradient id="eye" cx=".5" cy=".4" r=".6"><stop offset="0" stop-color="#f3d48f"/><stop offset="1" stop-color="{GOLD}"/></radialGradient>
   <radialGradient id="bulb" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#f3d48f" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
  </defs>
  <ellipse cx="150" cy="384" rx="92" ry="10" fill="#000" opacity=".45"/>
  <!-- antena -->
  <line x1="150" y1="58" x2="150" y2="26" stroke="#3a404a" stroke-width="5"/>
  <circle cx="150" cy="20" r="22" fill="url(#bulb)"/><circle cx="150" cy="20" r="8" fill="{GOLD}"/>
  <!-- pernas -->
  <rect x="112" y="320" width="26" height="54" rx="10" fill="#20262e"/><rect x="162" y="320" width="26" height="54" rx="10" fill="#20262e"/>
  <rect x="104" y="360" width="40" height="18" rx="9" fill="{GOLD}"/><rect x="156" y="360" width="40" height="18" rx="9" fill="{GOLD}"/>
  <!-- corpo -->
  <rect x="92" y="196" width="116" height="136" rx="30" fill="url(#hd)" stroke="#3a404a" stroke-width="2"/>
  <circle cx="150" cy="236" r="16" fill="none" stroke="{GOLD}" stroke-width="3"/><path d="M150,226 L156,236 L150,246 L144,236 z" fill="{GOLD}"/>
  <!-- braço esquerdo -->
  <path d="M96,222 C66,240 62,276 76,300" stroke="#2a313b" stroke-width="20" fill="none" stroke-linecap="round"/>
  <circle cx="78" cy="302" r="13" fill="{GOLD}"/>
  <!-- cabeça -->
  <rect x="62" y="56" width="176" height="140" rx="44" fill="url(#hd)" stroke="{GOLD}" stroke-width="3"/>
  <rect x="84" y="80" width="132" height="92" rx="30" fill="#07090c"/>
  <ellipse cx="124" cy="120" rx="11" ry="15" fill="url(#eye)"/><ellipse cx="176" cy="120" rx="11" ry="15" fill="url(#eye)"/>
  <circle cx="128" cy="114" r="3.5" fill="#fff" opacity=".8"/><circle cx="180" cy="114" r="3.5" fill="#fff" opacity=".8"/>
  <path d="M132,146 Q150,160 168,146" stroke="{GOLD}" stroke-width="4" fill="none" stroke-linecap="round"/>
  <rect x="50" y="104" width="14" height="40" rx="6" fill="{GOLD}"/><rect x="236" y="104" width="14" height="40" rx="6" fill="{GOLD}"/>
  {props[prop]}
  <!-- braço direito por cima do objeto -->
  <path d="M204,222 C228,232 222,250 196,262" stroke="#2a313b" stroke-width="20" fill="none" stroke-linecap="round"/>
  <circle cx="190" cy="264" r="13" fill="{GOLD}"/>
</svg>'''

CSS = """
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-500-normal.woff2);font-weight:500}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#0a0a0a}
.art{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:"Inter",sans-serif;color:#efe6d6;
 background:radial-gradient(ellipse 70% 40% at 50% 22%, rgba(201,164,92,.16), rgba(201,164,92,0) 70%),
 linear-gradient(#10151c 0%, #0d1015 30%, #0a0a0a 52%, #0a0a0a 100%)}
.grid-bg{position:absolute;left:0;right:0;top:0;height:640px;opacity:.5;
 background-image:linear-gradient(rgba(201,164,92,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(201,164,92,.07) 1px,transparent 1px);
 background-size:54px 54px;-webkit-mask-image:linear-gradient(#000,transparent)}
.top{position:absolute;left:100px;right:100px;top:80px;display:flex;justify-content:space-between;font-size:22px;letter-spacing:.32em;text-transform:uppercase}
.top .k{color:#c9a45c}.top .d{color:#a9a39a}
.mascot{position:absolute}
.content{position:absolute;left:100px;right:100px}
h1{font-family:"Fraunces",serif;font-weight:500;font-size:80px;line-height:1.05;letter-spacing:-.01em;color:#f1e8d8}
h2{font-family:"Fraunces",serif;font-weight:500;font-size:66px;line-height:1.08;letter-spacing:-.01em;color:#f1e8d8}
h1 em,h2 em{font-style:normal;color:#c9a45c}
.sub{font-size:28px;line-height:1.45;color:#d4cdc2;margin-top:24px;max-width:860px}
.eyebrow{font-size:19px;letter-spacing:.3em;color:#c9a45c;text-transform:uppercase;margin-bottom:22px}
.list{margin-top:34px;border-top:1px solid #2a2824}
.it{display:flex;gap:28px;padding:28px 0;border-bottom:1px solid #2a2824;align-items:flex-start}
.it .n{font-family:"Fraunces",serif;font-size:34px;color:#c9a45c;min-width:52px;line-height:1.2}
.it .t{font-size:30px;line-height:1.42;color:#e4dccf}
.it .t b{color:#f1e8d8;font-weight:600}
.q{font-family:"Fraunces",serif;font-size:32px;line-height:1.35;color:#f1e8d8}
.note{font-size:23px;color:#a9a39a;margin-top:30px;line-height:1.45}
.cta{margin-top:30px;border:1.5px solid #c9a45c;padding:24px 28px;font-size:26px;line-height:1.45;color:#efe6d6;background:rgba(201,164,92,.06)}
.cta b{color:#c9a45c;font-weight:600}
.foot{position:absolute;left:100px;right:100px;bottom:62px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid #2a2824;padding-top:24px}
.name{font-family:"Fraunces",serif;font-size:36px;color:#f1e8d8}
.role{font-size:15px;letter-spacing:.24em;color:#8f8a82;text-transform:uppercase;margin-top:6px}
.right{text-align:right}.handle{font-family:"Fraunces",serif;font-size:31px;color:#c9a45c}
.src{font-size:16px;color:#8f8a82;margin-top:8px;letter-spacing:.04em}
.pg{position:absolute;right:100px;top:128px;font-size:18px;letter-spacing:.2em;color:#8f8a82}
.swipe{color:#c9a45c}
.tight .it{padding:20px 0}.tight .t{font-size:28px}.tight .cta{margin-top:26px;padding:20px 26px}
"""

def foot(src):
    return f'''<div class="foot"><div><div class="name">Tiago Acordi</div><div class="role">Assessor Alta Renda da XP Investimentos</div></div>
<div class="right"><div class="handle">@tiagoassessorxp</div><div class="src">{src}</div></div></div>'''

def page(body, n, kicker="Educação financeira · IA", date="09.12.2026"):
    pg = f'<div class="pg">{n}/5</div>' if n > 1 else ""
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="art"><div class="grid-bg"></div>
<div class="top"><span class="k">{kicker}</span><span class="d">{date}</span></div>{pg}
{body}</div></body></html>'''

S = []
# 1 — capa
S.append(page(f'''
<div class="mascot" style="left:345px;top:135px">{mascote("caderno",1.3)}</div>
<div class="content" style="bottom:200px">
 <h1>A IA organiza as contas. <em>O plano</em> continua sendo seu.</h1>
 <p class="sub">A Meta lançou no Brasil o Muse, um agente de IA que executa tarefas por você. Veja onde ele ajuda e onde o planejamento ainda é humano.</p>
</div>
{foot('Arraste para o lado <span class="swipe">→</span>')}''', 1))
# 2 — o que chegou
S.append(page(f'''
<div class="mascot" style="right:90px;top:150px">{mascote("celular",0.72)}</div>
<div class="content" style="top:190px">
 <div class="eyebrow">O que chegou</div>
 <h2 style="max-width:640px">Um agente que <em>faz</em>, não só responde.</h2>
 <div class="list" style="margin-top:110px">
  <div class="it"><div class="n">01</div><div class="t">Lançado no Brasil em <b>3 de dezembro</b>, depois da estreia nos Estados Unidos em setembro.</div></div>
  <div class="it"><div class="n">02</div><div class="t">Compara preços, acompanha pedidos e faz compras, com a <b>sua aprovação</b> antes de concluir.</div></div>
  <div class="it"><div class="n">03</div><div class="t">Funciona em aplicativo, no site e pelo <b>WhatsApp</b>.</div></div>
  <div class="it"><div class="n">04</div><div class="t">Gratuito com <b>limite de uso</b>, com planos pagos.</div></div>
 </div>
 <p class="note">Os preços dos planos pagos ainda não foram divulgados no Brasil.</p>
</div>
{foot('Fonte: Forbes Brasil, InvestNews (03.12.2026)')}''', 2))
# 3 — onde ajuda
S.append(page(f'''
<div class="mascot" style="right:90px;top:150px">{mascote("lista",0.72)}</div>
<div class="content" style="top:190px">
 <div class="eyebrow">Onde a IA ajuda</div>
 <h2 style="max-width:640px">4 pedidos para <em>organizar</em> o mês.</h2>
 <div class="list" style="margin-top:110px">
  <div class="it"><div class="n">01</div><div class="q">“Separe meus gastos do mês por categoria e mostre onde mais pesa.”</div></div>
  <div class="it"><div class="n">02</div><div class="q">“Liste as assinaturas e cobranças recorrentes que posso rever.”</div></div>
  <div class="it"><div class="n">03</div><div class="q">“Separe as despesas pessoais das despesas da empresa.”</div></div>
  <div class="it"><div class="n">04</div><div class="q">“Com base na minha renda, calcule quanto sobra para a reserva e as metas.”</div></div>
 </div>
 <p class="note">Dica: trabalhe com valores e categorias, sem nome de banco, número de conta ou senha.</p>
</div>
{foot('Salve para usar depois')}''', 3))
# 4 — cuidado
S.append(page(f'''
<div class="mascot" style="right:90px;top:150px">{mascote("escudo",0.72)}</div>
<div class="content" style="top:190px">
 <div class="eyebrow">Antes de usar</div>
 <h2 style="max-width:640px">Praticidade, <em>com limite</em>.</h2>
 <div class="list" style="margin-top:110px">
  <div class="it"><div class="n">01</div><div class="t">Não compartilhe <b>senhas, tokens ou dados bancários</b> com agentes de IA.</div></div>
  <div class="it"><div class="n">02</div><div class="t">Prefira valores e categorias resumidos, <b>sem dados que identifiquem</b> você ou suas contas.</div></div>
  <div class="it"><div class="n">03</div><div class="t">Revise e aprove cada pagamento. A própria Meta diz que ações sensíveis <b>dependem de aprovação</b>.</div></div>
  <div class="it"><div class="n">04</div><div class="t">IA erra. <b>Conferir os números</b> continua sendo tarefa sua.</div></div>
 </div>
 <p class="note">Na dúvida, use a IA para organizar, não para movimentar dinheiro.</p>
</div>
{foot('Fonte: Forbes Brasil, InvestNews')}''', 4))
# 5 — planejamento
S.append(page(f'''
<div class="mascot" style="right:90px;top:150px">{mascote("alvo",0.72)}</div>
<div class="content tight" style="top:190px">
 <div class="eyebrow">O próximo passo</div>
 <h2 style="max-width:660px">Organizar é o começo. <em>Planejar</em> leva à meta.</h2>
 <div class="list" style="margin-top:44px">
  <div class="it"><div class="n">01</div><div class="t"><b>Meta com valor e prazo:</b> aposentadoria, sucessão, a próxima safra, o caixa da empresa.</div></div>
  <div class="it"><div class="n">02</div><div class="t"><b>Estratégia por objetivo:</b> cada meta tem prazo, liquidez e risco próprios.</div></div>
  <div class="it"><div class="n">03</div><div class="t"><b>Proteção do patrimônio:</b> sucessão, tributação e reserva para imprevistos.</div></div>
  <div class="it"><div class="n">04</div><div class="t"><b>Acompanhamento:</b> revisão sempre que a vida ou o mercado mudam.</div></div>
 </div>
 <div class="cta">Se quiser transformar organização em plano, <b>fale comigo pelo link da bio.</b></div>
</div>
{foot('Educação financeira')}''', 5))

async def shoot():
    from playwright.async_api import async_playwright
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); shutil.copytree(KIT / "fonts", d / "fonts")
        async with async_playwright() as p:
            kw = {"executable_path": "/usr/bin/google-chrome"} if Path("/usr/bin/google-chrome").exists() else {}
            b = await p.chromium.launch(**kw)
            pg = await b.new_page(viewport={"width": 1080, "height": 1350})
            for i, h in enumerate(S, 1):
                f = d / f"s{i}.html"; f.write_text(h)
                await pg.goto(f.as_uri()); await pg.wait_for_timeout(500)
                await pg.screenshot(path=str(HERE / f"slide_{i}.png"))
            await b.close()

asyncio.run(shoot())
print("ok")
