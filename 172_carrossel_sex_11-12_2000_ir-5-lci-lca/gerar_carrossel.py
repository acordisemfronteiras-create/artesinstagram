"""Carrossel 8 slides 1080x1350 (@tiagoassessorxp): IR de 5% sobre LCI e LCA.
Uso: python3 gerar_carrossel.py  -> slide_1.png ... slide_8.png (e avisa se algo estourar o layout)"""
import asyncio, shutil, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE.parent / "_kit_noticias"
N = 8
KICK, DATE = "IR em LCI e LCA · Renda fixa", "11.12.2026"

CSS = """
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-500-normal.woff2);font-weight:500}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:#0a0a0a}
.art{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:"Inter",sans-serif;color:#efe6d6;
 background:radial-gradient(ellipse 70% 40% at 50% 18%, rgba(201,164,92,.14), rgba(201,164,92,0) 70%),
 linear-gradient(#10151c 0%, #0d1015 30%, #0a0a0a 52%, #0a0a0a 100%)}
.grid-bg{position:absolute;left:0;right:0;top:0;height:640px;opacity:.5;
 background-image:linear-gradient(rgba(201,164,92,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(201,164,92,.07) 1px,transparent 1px);
 background-size:54px 54px;-webkit-mask-image:linear-gradient(#000,transparent)}
.bgimg{position:absolute;inset:0;width:1080px;height:1350px}
.top{position:absolute;left:100px;right:100px;top:80px;display:flex;justify-content:space-between;font-size:22px;letter-spacing:.32em;text-transform:uppercase}
.top .k{color:#c9a45c}.top .d{color:#a9a39a}
.pg{position:absolute;right:100px;top:128px;font-size:18px;letter-spacing:.2em;color:#8f8a82}
.content{position:absolute;left:100px;right:100px}
.tag{display:inline-block;border:1.5px solid #c9a45c;color:#c9a45c;background:rgba(10,10,10,.55);font-size:19px;font-weight:600;letter-spacing:.3em;padding:9px 16px 8px 20px;text-transform:uppercase;margin-bottom:22px}
h1{font-family:"Fraunces",serif;font-weight:500;font-size:84px;line-height:1.04;letter-spacing:-.01em;color:#f1e8d8}
h2{font-family:"Fraunces",serif;font-weight:500;font-size:64px;line-height:1.08;letter-spacing:-.01em;color:#f1e8d8}
h1 em,h2 em{font-style:normal;color:#c9a45c}
.sub{font-size:28px;line-height:1.45;color:#d4cdc2;margin-top:22px;max-width:860px}
.eyebrow{font-size:19px;letter-spacing:.3em;color:#c9a45c;text-transform:uppercase;margin-bottom:20px}
.list{margin-top:30px;border-top:1px solid #2a2824}
.it{display:flex;gap:26px;padding:27px 0;border-bottom:1px solid #2a2824;align-items:flex-start}
.it .n{font-family:"Fraunces",serif;font-size:32px;color:#c9a45c;min-width:50px;line-height:1.2}
.it .t{font-size:30px;line-height:1.42;color:#e4dccf}
.it .t b{color:#f1e8d8;font-weight:600}
.note{font-size:25px;color:#a9a39a;margin-top:30px;line-height:1.45}
.cta{margin-top:30px;border:1.5px solid #c9a45c;padding:36px 36px;font-size:33px;line-height:1.45;color:#efe6d6;background:rgba(201,164,92,.06)}
.cta b{color:#c9a45c;font-weight:600}
.foot{position:absolute;left:100px;right:100px;bottom:62px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid #2a2824;padding-top:24px}
.name{font-family:"Fraunces",serif;font-size:36px;color:#f1e8d8}
.role{font-size:15px;letter-spacing:.24em;color:#8f8a82;text-transform:uppercase;margin-top:6px}
.right{text-align:right}.handle{font-family:"Fraunces",serif;font-size:31px;color:#c9a45c}
.src{font-size:16px;color:#8f8a82;margin-top:8px;letter-spacing:.04em}
.swipe{color:#c9a45c}
/* slide 2 */
.big{display:flex;align-items:flex-end;gap:34px;margin-top:6px}
.big .num{font-family:"Fraunces",serif;font-weight:500;font-size:300px;line-height:.86;color:#c9a45c;letter-spacing:-.03em}
.big .cap{font-size:27px;line-height:1.4;color:#d4cdc2;padding-bottom:14px;max-width:360px}
.big .cap b{color:#f1e8d8;font-weight:600}
/* slide 3 timeline */
.tl{position:relative;margin-top:34px;padding-left:74px}
.tl:before{content:"";position:absolute;left:21px;top:14px;bottom:30px;width:2px;background:linear-gradient(#c9a45c,rgba(201,164,92,.25))}
.st{position:relative;padding:0 0 48px}
.st .dot{position:absolute;left:-74px;top:2px;width:44px;height:44px;border-radius:50%;background:#0a0a0a;border:2px solid #c9a45c;display:flex;align-items:center;justify-content:center}
.st .dot i{width:16px;height:16px;border-radius:50%;background:#c9a45c;display:block}
.st .dt{font-family:"Fraunces",serif;font-size:46px;color:#c9a45c;line-height:1.1}
.st .h{font-size:32px;font-weight:600;color:#f1e8d8;margin-top:6px}
.st .p{font-size:27px;line-height:1.42;color:#cfc8bc;margin-top:8px}
/* slide 4 split */
.split{display:grid;grid-template-columns:1fr 1fr;gap:0;margin-top:34px;border:1px solid #2a2824}
.pn{padding:46px 36px 44px}
.pn+.pn{border-left:1px solid #2a2824;background:rgba(201,164,92,.07)}
.pn .l{font-size:17px;letter-spacing:.3em;color:#8f8a82;text-transform:uppercase}
.pn .d{font-family:"Fraunces",serif;font-size:62px;line-height:1.05;color:#f1e8d8;margin-top:14px}
.pn+.pn .d{color:#c9a45c}
.pn .w{font-size:28px;line-height:1.4;color:#cfc8bc;margin-top:18px;min-height:118px}
.pn .r{font-family:"Fraunces",serif;font-size:44px;color:#f1e8d8;margin-top:22px;padding-top:18px;border-top:1px solid #2a2824}
.pn+.pn .r{color:#c9a45c}
/* slide 5 dots */
.row5{display:flex;gap:46px;align-items:flex-start;margin-top:30px}
.dots{display:grid;grid-template-columns:repeat(10,38px);gap:8px}
.dots i{display:block;width:38px;height:38px;background:#1a1d22;border:1px solid #2a2e35}
.dots i.g{background:#c9a45c;border-color:#c9a45c;box-shadow:0 0 18px rgba(201,164,92,.45)}
.r5 .v{font-family:"Fraunces",serif;font-weight:500;font-size:120px;line-height:.95;color:#c9a45c}
.r5 .c{font-size:27px;line-height:1.4;color:#d4cdc2;margin-top:12px;max-width:300px}
.cells{display:grid;grid-template-columns:1fr 1fr;margin-top:32px;border-top:1px solid #2a2824}
.cell{padding:18px 0 16px;border-bottom:1px solid #2a2824}
.cell:nth-child(odd){padding-right:28px;border-right:1px solid #2a2824}.cell:nth-child(even){padding-left:36px}
.cell .lab{font-size:17px;letter-spacing:.28em;color:#8f8a82;text-transform:uppercase}
.cell .val{font-family:"Fraunces",serif;font-size:40px;margin-top:8px;color:#f1e8d8}
.cell .nt{font-size:20px;color:#8f8a82;margin-top:4px}
/* slide 6 */
.two{display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:30px}
.col{border:1px solid #2a2824;padding:32px 30px}
.col.in{border-color:#c9a45c;background:rgba(201,164,92,.06)}
.col .h{font-size:18px;letter-spacing:.28em;text-transform:uppercase;color:#8f8a82}
.col.in .h{color:#c9a45c}
.col ul{list-style:none;margin-top:16px}
.col li{font-family:"Fraunces",serif;font-size:42px;line-height:1.3;color:#f1e8d8}
.col li small{display:block;font-family:"Inter",sans-serif;font-size:19px;color:#8f8a82;line-height:1.3;margin-bottom:8px}
.box{margin-top:34px;border-left:3px solid #c9a45c;padding:6px 0 6px 26px}
.box .h{font-size:18px;letter-spacing:.28em;text-transform:uppercase;color:#c9a45c}
.box p{font-size:27px;line-height:1.45;color:#d4cdc2;margin-top:10px}
.box p b{color:#f1e8d8;font-weight:600}
/* slide 7 checklist */
.ck{display:flex;gap:28px;padding:38px 0;border-bottom:1px solid #2a2824;align-items:flex-start}
.ck .o{flex:0 0 46px;height:46px;border:2px solid #c9a45c;border-radius:50%;margin-top:4px}
.ck .t{font-size:31px;line-height:1.42;color:#e4dccf}
.ck .t b{display:block;font-family:"Fraunces",serif;font-weight:500;font-size:44px;color:#f1e8d8;margin-bottom:8px}
.disc{font-size:20px;line-height:1.5;color:#8f8a82;margin-top:26px}
"""

def foot(src):
    return f'''<div class="foot"><div><div class="name">Tiago Acordi</div><div class="role">Assessor Alta Renda da XP Investimentos</div></div>
<div class="right"><div class="handle">@tiagoassessorxp</div><div class="src">{src}</div></div></div>'''

def page(body, n, cover=False):
    pg = "" if cover else f'<div class="pg">{n}/{N}</div>'
    bg = '<img class="bgimg" src="bg.svg">' if cover else '<div class="grid-bg"></div>'
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="art">{bg}<div class="top"><span class="k">{KICK}</span><span class="d">{DATE}</span></div>{pg}
{body}</div></body></html>'''

SRC = "Fonte: InfoMoney, Seu Dinheiro (11.12.2026)"
S = []
# 1 capa
S.append(page(f'''<div class="content" style="bottom:196px">
 <span class="tag">Urgente</span>
 <h1>O Congresso aprovou <em>5% de IR</em> sobre<br>LCI e LCA.</h1>
 <p class="sub">A cobrança vale para títulos emitidos a partir de 2027 e ainda depende da sanção presidencial. Veja o que muda e o que não muda.</p>
</div>{foot('Arraste para o lado <span class="swipe">→</span>')}''', 1, cover=True))
# 2 o que foi aprovado
S.append(page(f'''<div class="content" style="top:184px">
 <div class="eyebrow">O que foi aprovado</div>
 <h2 style="max-width:760px">O fim da isenção, <em>em lei</em>.</h2>
 <div class="big"><div class="num">5%</div><div class="cap"><b>de Imposto de Renda</b> retido na fonte sobre o rendimento.</div></div>
 <div class="list" style="margin-top:34px">
  <div class="it"><div class="n">01</div><div class="t">Vale para <b>pessoa física</b>, em LCI, LCA, CRI, CRA e LIG.</div></div>
  <div class="it"><div class="n">02</div><div class="t"><b>Alíquota fixa</b>, que não muda com o prazo da aplicação.</div></div>
  <div class="it"><div class="n">03</div><div class="t">Faz parte do <b>PL 6.155/2026</b>, a segunda etapa do ajuste fiscal.</div></div>
  <div class="it"><div class="n">04</div><div class="t">O Congresso concluiu a votação <b>na madrugada desta sexta (11)</b>.</div></div>
 </div></div>{foot(SRC)}''', 2))
# 3 o plano mudou
S.append(page(f'''<div class="content" style="top:184px">
 <div class="eyebrow">O caminho até aqui</div>
 <h2 style="max-width:800px">O plano <em>mudou</em> no caminho.</h2>
 <div class="tl">
  <div class="st"><div class="dot"><i></i></div><div class="dt">07.12</div><div class="h">Governo detalha o pacote</div><div class="p">A ideia era cobrar IOF sobre LCI e LCA por decreto, com efeito equivalente a 5% de IR.</div></div>
  <div class="st"><div class="dot"><i></i></div><div class="dt">09.12</div><div class="h">Câmara aprova o texto-base, por 361 a 122</div><div class="p">A cobrança virou Imposto de Renda, definido em lei, e as debêntures incentivadas saíram do texto.</div></div>
  <div class="st"><div class="dot"><i></i></div><div class="dt">11.12</div><div class="h">Congresso conclui a votação</div><div class="p">O texto segue para a sanção do presidente da República.</div></div>
 </div>
 <p class="note" style="margin-top:6px">Com a cobrança em lei, a regra ganhou data de início e regra de transição definidas.</p>
</div>{foot('Fonte: InfoMoney, Seu Dinheiro, Mixvale')}''', 3))
# 4 data
S.append(page(f'''<div class="content" style="top:184px">
 <div class="eyebrow">A data que separa os títulos</div>
 <h2 style="max-width:820px">Quem já tem, <em>segue isento</em>.</h2>
 <div class="split">
  <div class="pn"><div class="l">Até</div><div class="d">31.12.2026</div><div class="w">Títulos emitidos e integralizados até o fim deste ano.</div><div class="r">Isentos</div></div>
  <div class="pn"><div class="l">A partir de</div><div class="d">01.01.2027</div><div class="w">Novas emissões de LCI, LCA, CRI, CRA e LIG.</div><div class="r">5% de IR na fonte</div></div>
 </div>
 <p class="note" style="margin-top:36px">A isenção acompanha o título: o papel emitido até 31 de dezembro mantém o benefício <b style="color:#f1e8d8;font-weight:600">mesmo se for vendido</b> a outro investidor no mercado secundário.</p>
 <div class="box" style="margin-top:34px"><div class="h">Vale a data do título</div><p>O que conta é a <b>emissão e a integralização</b> até 31.12.2026, e não o dia em que o papel trocou de mãos.</p></div>
</div>{foot(SRC)}''', 4))
# 5 quanto pesa
dots = "".join('<i class="g"></i>' if i < 5 else '<i></i>' for i in range(100))
S.append(page(f'''<div class="content" style="top:184px">
 <div class="eyebrow">Quanto pesa no rendimento</div>
 <h2 style="max-width:820px">De cada 100, <em>5 ficam</em> na fonte.</h2>
 <div class="row5"><div class="dots">{dots}</div>
  <div class="r5"><div class="v">R$ 5</div><div class="c">de cada R$ 100 de rendimento vão para o imposto, retidos na fonte.</div></div></div>
 <div class="cells">
  <div class="cell"><div class="lab">LCI e LCA novas</div><div class="val">5%</div><div class="nt">alíquota fixa</div></div>
  <div class="cell"><div class="lab">CDB</div><div class="val">22,5% a 15%</div><div class="nt">tabela regressiva, conforme o prazo</div></div>
 </div>
 <p class="note" style="margin-top:20px">A vantagem sobre o CDB diminui, e taxa, prazo e emissor passam a pesar mais na comparação.</p>
</div>{foot(SRC)}''', 5))
# 6 quem entra
S.append(page(f'''<div class="content" style="top:184px">
 <div class="eyebrow">Não é só LCI e LCA</div>
 <h2 style="max-width:820px">Quem entra na regra e quem <em>fica de fora</em>.</h2>
 <div class="two">
  <div class="col in"><div class="h">Entram na regra</div><ul><li>LCI</li><li>LCA</li><li>CRI</li><li>CRA</li><li>LIG</li></ul></div>
  <div class="col"><div class="h">Ficam de fora</div><ul><li>Debêntures incentivadas</li><li>LCD</li><li>CPR</li></ul></div>
 </div>
 <div class="box"><div class="h">FII e Fiagro</div><p>O fundo passa a pagar <b>5% na fonte</b> sobre o que ganha com títulos novos. Para o cotista pessoa física, a tributação não muda em fundos negociados em bolsa com ao menos 100 cotistas, mas o repasse pode ser afetado.</p></div>
</div>{foot(SRC)}''', 6))
# 7 o que falta
S.append(page(f'''<div class="content" style="top:184px">
 <div class="eyebrow">O que ainda falta</div>
 <h2 style="max-width:820px">Aprovado não é <em>em vigor</em>.</h2>
 <div style="margin-top:28px;border-top:1px solid #2a2824">
  <div class="ck"><div class="o"></div><div class="t"><b>Sanção ou veto</b>O presidente tem até 15 dias úteis e pode vetar trechos.</div></div>
  <div class="ck"><div class="o"></div><div class="t"><b>Regulamentação</b>Quem retém o imposto e em que momento ainda não está definido.</div></div>
  <div class="ck"><div class="o"></div><div class="t"><b>Calendário</b>Para valer em 2027, a lei tende a precisar ser publicada ainda em 2026.</div></div>
 </div>
 <p class="note" style="margin-top:22px">Enquanto a lei não for sancionada e publicada, as regras atuais seguem valendo.</p>
</div>{foot(SRC)}''', 7))
# 8 CTA
S.append(page(f'''<div class="content" style="top:184px">
 <div class="eyebrow">Para o seu planejamento</div>
 <h2 style="max-width:860px">Vai renovar um título ou fazer uma <em>aplicação nova</em>?</h2>
 <div class="cta" style="margin-top:44px">Fale comigo no direct ou pelo <b>link da bio</b> e comparamos as suas opções, antes e depois da regra nova, olhando o retorno líquido.</div>
 <div class="list" style="margin-top:50px">
  <div class="it"><div class="n">01</div><div class="t">Prazo, taxa e emissor de cada título.</div></div>
  <div class="it"><div class="n">02</div><div class="t">Retorno líquido, já descontado o imposto.</div></div>
 </div>
 <p class="disc">Conteúdo educativo, sem recomendação de investimento. O projeto ainda depende de sanção presidencial e pode mudar. Rentabilidade passada não é garantia de rentabilidade futura.</p>
</div>{foot('Fonte: InfoMoney, Seu Dinheiro, Exame')}''', 8))

async def shoot():
    from playwright.async_api import async_playwright
    with tempfile.TemporaryDirectory() as d:
        d = Path(d); shutil.copytree(KIT / "fonts", d / "fonts"); shutil.copy(HERE / "bg_feed.svg", d / "bg.svg")
        async with async_playwright() as p:
            kw = {"executable_path": "/usr/bin/google-chrome"} if Path("/usr/bin/google-chrome").exists() else {}
            b = await p.chromium.launch(**kw)
            pg = await b.new_page(viewport={"width": 1080, "height": 1350})
            for i, h in enumerate(S, 1):
                f = d / f"s{i}.html"; f.write_text(h)
                await pg.goto(f.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
                m = await pg.evaluate("""()=>{const c=document.querySelector('.content').getBoundingClientRect();
                  const f=document.querySelector('.foot').getBoundingClientRect(); return [c.top,c.bottom,f.top]}""")
                flag = "  <-- ESTOURA" if m[1] > m[2] - 24 else ""
                print(f"slide {i}: content {m[0]:.0f}-{m[1]:.0f}, foot {m[2]:.0f}{flag}")
                await pg.screenshot(path=str(HERE / f"slide_{i}.png"))
            await b.close()
asyncio.run(shoot())
