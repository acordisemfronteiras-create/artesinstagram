"""Renderiza o Stories de domingo (frase de começo de semana), 1080x1920, padrão @tiagoassessorxp.

Uso:
    python3 render_frase.py spec.json bg.svg saida.png

spec.json:
{
  "kicker": "Começo de semana",
  "date": "29.11.2026",
  "quote_html": "Nenhum vento ajuda quem não sabe a que <em>porto</em> vai.",   # <em> = dourado; até 4 linhas
  "author": "Sêneca",                         # autor verificado; "" para frase autoral do Tiago
  "work": "Cartas a Lucílio, 71",            # obra/origem (opcional)
  "sub": "",                                  # opcional (padrão aprovado em 28/11/2026: vazio)
  "items": [],                                # opcional (padrão aprovado: vazio)
  "question": "Pergunta da semana ao seguidor (até 3 linhas)",   # opcional, caixa com borda dourada
  "note": ""                                  # opcional, rodapé direito
}

bg.svg: ilustração 1080x1920 entre y≈380 e y≈720; de ~y=760 para baixo, fundo #0a0a0a.
Zonas seguras: nada importante acima de y=230 nem abaixo de y=1745.
"""
import asyncio, html, json, shutil, sys, tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent
FONTS = KIT.parent / "_kit_noticias" / "fonts"

CSS = """
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:"Fraunces";src:url(fonts/fraunces-latin-400-italic.woff2);font-weight:400;font-style:italic}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;background:#0a0a0a}
.a{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Inter",sans-serif;color:#efe6d6}
.bg{position:absolute;inset:0;width:1080px;height:1920px}
.top{position:absolute;left:96px;right:96px;top:250px;display:flex;justify-content:space-between;font-size:24px;letter-spacing:.32em;text-transform:uppercase}
.top .k{color:#c9a45c}.top .d{color:#a9a39a}
.c{position:absolute;left:96px;right:96px;bottom:325px}
.qm{font-family:"Fraunces";font-size:120px;line-height:.6;color:#c9a45c;height:50px}
h1{font-family:"Fraunces";font-weight:400;font-style:italic;font-size:74px;line-height:1.1;color:#f1e8d8}
h1 em{font-style:italic;color:#c9a45c}
.au{margin-top:26px;font-size:20px;letter-spacing:.28em;text-transform:uppercase;color:#c9a45c}
.au span{color:#8f8a82;letter-spacing:.12em;text-transform:none;font-size:22px}
.sub{font-size:30px;line-height:1.45;color:#d4cdc2;margin-top:30px;padding-top:26px;border-top:1px solid #2a2824}
.it{margin-top:30px}
.it .t{font-size:18px;letter-spacing:.28em;color:#8f8a82;text-transform:uppercase;margin-bottom:10px}
.it .r{display:flex;align-items:baseline;gap:22px;padding:10px 0;border-bottom:1px solid #2a2824;font-size:28px;color:#e6dccb}
.it .n{font-family:"Fraunces";font-size:30px;color:#c9a45c;min-width:28px}
.q{margin-top:30px;border:1.5px solid #c9a45c;padding:22px 26px 24px;background:rgba(201,164,92,.06)}
.q .t{font-size:18px;letter-spacing:.28em;color:#c9a45c;text-transform:uppercase}
.q .p{font-family:"Fraunces";font-size:34px;line-height:1.22;color:#f1e8d8;margin-top:10px}
.solo h1{font-size:92px;line-height:1.08}.solo .qm{font-size:150px;height:62px}.solo .q{margin-top:56px;padding:26px 30px 30px}.solo .q .p{font-size:42px}
.foot{position:absolute;left:96px;right:96px;bottom:175px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid #2a2824;padding-top:24px}
.name{font-family:"Fraunces";font-size:36px}.role{white-space:nowrap;font-size:15px;letter-spacing:.2em;color:#8f8a82;text-transform:uppercase;margin-top:6px}
.h{font-family:"Fraunces";font-size:32px;color:#c9a45c;text-align:right}.src{font-size:16px;color:#8f8a82;margin-top:8px;text-align:right}
"""

def build_html(spec):
    e = html.escape
    au = ""
    if spec.get("author"):
        work = f' <span>· {e(spec["work"])}</span>' if spec.get("work") else ""
        au = f'<div class="au">{e(spec["author"])}{work}</div>'
    items = ""
    if spec.get("items"):
        rows = "".join(f'<div class="r"><span class="n">{i}</span><span>{e(x)}</span></div>'
                       for i, x in enumerate(spec["items"], 1))
        items = f'<div class="it"><div class="t">{e(spec.get("items_title","Para a semana"))}</div>{rows}</div>'
    q = ""
    if spec.get("question"):
        q = f'<div class="q"><div class="t">{e(spec.get("question_title","Pergunta da semana"))}</div><div class="p">{e(spec["question"])}</div></div>'
    sub = f'<p class="sub">{e(spec["sub"])}</p>' if spec.get("sub") else ""
    solo = "" if (spec.get("sub") or spec.get("items")) else " solo"
    note = f'<div class="src">{e(spec["note"])}</div>' if spec.get("note") else ""
    return f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="a"><img class="bg" src="bg.svg">
<div class="top"><span class="k">{e(spec['kicker'])}</span><span class="d">{e(spec['date'])}</span></div>
<div class="c{solo}"><div class="qm">“</div><h1>{spec['quote_html']}</h1>{au}{sub}{items}{q}</div>
<div class="foot"><div><div class="name">Tiago Acordi</div><div class="role">Assessor Alta Renda da XP Investimentos</div></div>
<div><div class="h">@tiagoassessorxp</div>{note}</div></div>
</div></body></html>"""

async def shoot(page, out):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        kw = {"executable_path": "/usr/bin/google-chrome"} if Path("/usr/bin/google-chrome").exists() else {}
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto(page.as_uri())
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(500)
        await pg.screenshot(path=str(out))
        await b.close()

def main():
    spec_p, bg_p, out_p = map(Path, sys.argv[1:4])
    spec = json.loads(spec_p.read_text())
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        shutil.copytree(FONTS, td / "fonts")
        shutil.copy(bg_p, td / "bg.svg")
        (td / "frase.html").write_text(build_html(spec))
        asyncio.run(shoot(td / "frase.html", out_p.resolve()))
    print(out_p.resolve())

if __name__ == "__main__":
    main()
