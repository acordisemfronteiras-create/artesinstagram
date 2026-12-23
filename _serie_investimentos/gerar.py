"""Roteiros e desenhos das séries de investimentos. Rode na raiz do repositório:
python3 _serie_investimentos/gerar.py [chave ...]   -> cria/atualiza as pastas (lines.json, ep.js, legenda.txt e links)"""
import json, os, re, sys
from pathlib import Path

# como a voz (Kokoro) precisa receber cada sigla para pronunciar certo
FALA = [('PGBL', 'pê gê bê éle'), ('ITCMD', 'i tê cê eme dê'), ('LIG', 'lig'), ('VGBL', 'vê gê bê éle'), ('IPCA', 'ipeceá'), ('INSS', 'i ene esse esse'), ('P/VP', 'pê sobre vê pê'),
        ('CDB', 'cê dê bê'), ('CVM', 'cê vê eme'), ('XP', 'xis pê'), ('fee', 'fi'), ('CDI', 'cedeí'), ('LCI', 'éli cê i'), ('LCA', 'éli cê a'), ('CRI', 'cri'), ('CRA', 'cra'), ('FGC', 'efegecê'), ('IOF', 'i ó éfe')]
def falado(s):
    for a, b in FALA: s = re.sub(r'(?<![\w/])' + re.escape(a) + r'(?![\w/])', b, s)
    return s

def t(s, y, h=60, c='K', **o):
    if o.get('align') == 'left': o.setdefault('mw', 1010 - o['x'])
    return ['t', s, y, h, c, o]
def i(n, x, y, s=1.0, c='K'): return ['i', n, x, y, s, c]
def a(x0, y0, x1, y1, c='K'): return ['a', x0, y0, x1, y1, c]
def ln(x0, y0, x1, y1, c='K'): return ['l', x0, y0, x1, y1, c]
def r(x, y, w, h, c='K'): return ['r', x, y, w, h, c]
def hh(x, y, w, h, c='B'): return ['h', x, y, w, h, c]
def L(reg, leg, items, tts=None): return dict(reg=reg, leg=leg, items=items, tts=tts)

CTA = 'Se quiser entender como isso afeta o seu patrimônio ou o caixa da sua empresa, fale comigo pelo link da bio.'
AVISO = 'Conteúdo informativo. Não é recomendação de investimento.'
EPS = {}
def ep(key, num, slug, serie, n, total, titulo, paragrafos, pergunta, fontes, fonte_card, tags, linhas, beats=()):
    EPS[key] = dict(key=key, num=num, slug=slug, serie=serie, n=n, total=total, titulo=titulo, par=paragrafos, perg=pergunta,
                    fontes=fontes, fonte=fonte_card, tags=tags, linhas=linhas, beats=list(beats))

# ═════════════════════════ RENDA FIXA ═════════════════════════
RF = 'RENDA FIXA'; TAG_RF = '#rendafixa #investimentos #educacaofinanceira #patrimonio #empresarios #chapeco'

ep('rf1', 222, 'rendafixa-1-o-que-e', RF, 1, 6, 'Renda fixa 1 de 6: o que está por trás do nome',
 ['Renda fixa é, na prática, um empréstimo: você empresta dinheiro a um banco, a uma empresa ou ao governo, com a promessa de receber de volta com juros.',
  'A regra da remuneração é combinada na entrada e costuma ser de três tipos: prefixada, pós-fixada (atrelada a um indicador, como o CDI) ou atrelada à inflação (IPCA mais uma taxa).',
  'Renda fixa não quer dizer valor fixo. Em muitos títulos, quem vende antes do vencimento pode receber um preço maior ou menor. E existe o risco de o devedor não pagar.'],
 'Qual desses nomes você já viu no seu extrato: CDB, LCI, LCA, CRI ou CRA?', 'Portal do Investidor (gov.br/investidor).', 'Fonte: Portal do Investidor, gov.br/investidor.', TAG_RF,
 [L('A', 'Renda fixa: você sabe o que está por trás desse nome?', [t('RENDA FIXA', 480, 130), t('o que está por trás do nome?', 620, 62, 'O'), i('folha', 540, 900, 2.2, 'B'), t('R$', 935, 80, 'O')]),
  L('A', 'Na prática, é um empréstimo. Você empresta a um banco, a uma empresa ou ao governo, e a promessa é receber de volta com juros.',
    [t('= EMPRÉSTIMO', 1150, 90, 'K'), t('a banco, empresa ou governo', 1260, 54, 'B')], ),
  L('B', 'A regra da remuneração é combinada na entrada. E costuma ser de três tipos.', [t('a regra é combinada', 420, 72), t('na entrada', 520, 72), t('3 TIPOS', 660, 100, 'O')]),
  L('B', 'Prefixada, com a taxa já definida. Pós-fixada, que acompanha um indicador, como o CDI. Ou atrelada à inflação: IPCA mais uma taxa.',
    [t('1. prefixada: taxa definida', 830, 56, 'K', x=90, align='left'), t('2. pós-fixada: segue o CDI', 970, 56, 'B', x=90, align='left'), t('3. inflação: IPCA + taxa', 1110, 56, 'O', x=90, align='left')]),
  L('C', 'Mas atenção: renda fixa não quer dizer valor fixo. Em muitos títulos, se você vender antes do vencimento, o preço pode estar maior ou menor.',
    [t('fixa não é', 440, 100), t('VALOR FIXO', 570, 100, 'O'), i('barras', 540, 830, 1.9, 'B'), t('vender antes do vencimento:', 1090, 52), t('o preço pode subir ou cair', 1200, 56, 'O')]),
  L('D', 'E existe o risco de quem pegou o dinheiro não pagar. Por isso, importa saber quem é o devedor e se há garantia.',
    [i('alerta', 540, 520, 2.0, 'O'), t('o devedor pode não pagar', 790, 64), t('quem é o devedor?', 960, 68, 'B'), t('tem garantia?', 1080, 68, 'B')]),
  L('F', 'Nos próximos vídeos: CDB, LCI, LCA, CRI, CRA, a garantia e o imposto.',
    [t('NOS PRÓXIMOS VÍDEOS', 420, 76), t('2. CDB', 560, 60, 'B', x=200, align='left'), t('3. LCI e LCA', 660, 60, 'K', x=200, align='left'), t('4. CRI e CRA', 760, 60, 'B', x=200, align='left'), t('5. FGC   6. imposto', 860, 60, 'K', x=200, align='left')]),
  L('F', 'Qual desses nomes você já viu no seu extrato? Escreve nos comentários.', [t('qual você já viu?', 1020, 80, 'O'), t('escreve nos comentários', 1120, 56)])],
 [['papel', 'l02', .1, -12]])

ep('rf2', 223, 'rendafixa-2-cdb', RF, 2, 6, 'Renda fixa 2 de 6: CDB',
 ['CDB é o Certificado de Depósito Bancário. Na prática, você empresta dinheiro ao banco, e ele devolve com juros.',
  'A remuneração pode ser prefixada, um percentual do CDI ou o IPCA mais uma taxa. Alguns permitem resgate em qualquer dia útil; outros, só no vencimento.',
  'O imposto de renda sobre o rendimento vai de 22,5% a 15%, conforme o prazo, e há IOF nos primeiros 30 dias. A cobertura do FGC vai até R$ 250 mil por CPF ou CNPJ, por conglomerado financeiro.'],
 'Você sabe quando vence o seu CDB?', 'Portal do Investidor (gov.br/investidor), Fundo Garantidor de Créditos (fgc.org.br) e Lei 11.033/2004.', 'Fontes: FGC (fgc.org.br) e Lei 11.033/2004.', TAG_RF + ' #cdb',
 [L('A', 'CDB: o título de banco mais conhecido. Mas o que ele é, de verdade?', [t('CDB', 590, 220, 'K', w=23), t('o que é, de verdade?', 760, 70, 'O'), i('banco', 540, 1000, 1.9, 'B')]),
  L('B', 'É o Certificado de Depósito Bancário. Você empresta dinheiro ao banco, e ele devolve com juros.',
    [t('Certificado de', 420, 74), t('Depósito Bancário', 520, 74), i('pessoa', 230, 780, 1.7, 'B'), a(340, 740, 720, 740, 'O'), i('banco', 850, 770, 1.3, 'K'), a(720, 840, 340, 840, 'K'), t('empresta', 700, 44, 'O', x=530), t('devolve com juros', 910, 44, x=530)]),
  L('B', 'A remuneração pode ser prefixada, um percentual do CDI, ou o IPCA mais uma taxa.', [t('prefixado  •  % do CDI  •  IPCA +', 1120, 54, 'B')]),
  L('C', 'Alguns permitem resgate em qualquer dia útil. Outros, só no vencimento. Isso faz diferença no planejamento do caixa.',
    [t('LIQUIDEZ', 440, 110), i('calendario', 280, 700, 1.6, 'B'), t('qualquer dia útil', 720, 56, 'B', x=700, mw=520), i('calendario', 280, 960, 1.6, 'O'), t('só no vencimento', 980, 56, 'O', x=700, mw=520), t('olho no caixa', 1200, 60)]),
  L('D', 'Há imposto de renda sobre o rendimento: de 22,5% a 15%. Quanto mais tempo, menor a alíquota.',
    [t('IMPOSTO DE RENDA', 420, 76), t('22,5%', 600, 130, 'O'), a(540, 650, 540, 800), t('15%', 940, 130, 'B'), t('mais tempo, menos imposto', 1100, 56)],
    'Há imposto de renda sobre o rendimento: de vinte e dois e meio a quinze por cento. Quanto mais tempo, menor a alíquota.'),
  L('D', 'E nos primeiros 30 dias, o resgate também paga IOF.', [t('antes de 30 dias: tem IOF', 1230, 54, 'O')], 'E nos primeiros trinta dias, o resgate também paga IOF.'),
  L('A', 'O CDB tem a cobertura do FGC, até 250 mil reais por CPF ou CNPJ, em cada conglomerado financeiro.',
    [t('FGC: até R$ 250 mil', 1230, 70, 'B'), t('por CPF/CNPJ, por conglomerado', 1310, 44)],
    'O CDB tem a cobertura do FGC, até duzentos e cinquenta mil reais por CPF ou CNPJ, em cada conglomerado financeiro.'),
  L('F', 'Além da taxa, contam o prazo, a liquidez e quem é o banco emissor.', [t('ALÉM DA TAXA', 430, 96), t('- o prazo', 600, 68, 'B', x=240, align='left'), t('- a liquidez', 700, 68, 'K', x=240, align='left'), t('- o banco emissor', 800, 68, 'B', x=240, align='left')]),
  L('F', 'Você sabe quando vence o seu? Escreve nos comentários: sabe ou não sabe.', [t('quando vence o seu?', 970, 80, 'O'), t('sabe ou não sabe?', 1100, 62)])],
 [['moedas', 'l02', .6, -14]])

ep('rf3', 224, 'rendafixa-3-lci-lca', RF, 3, 6, 'Renda fixa 3 de 6: LCI e LCA',
 ['LCI e LCA são letras de crédito emitidas por bancos. A LCI é ligada a crédito imobiliário; a LCA, a crédito do agronegócio.',
  'Há um prazo mínimo em que o dinheiro fica parado (nas prefixadas e nas atreladas ao CDI, seis meses). As duas têm a cobertura do FGC, dentro do limite de R$ 250 mil por CPF ou CNPJ, por conglomerado.',
  'Mudança importante: a Lei 15.588, de dezembro de 2026, criou IR de 5% na fonte, para pessoa física, nas letras emitidas a partir de 2027. As emitidas e integralizadas até 31 de dezembro de 2026 seguem com a regra anterior, isentas.'],
 'Você tem LCI ou LCA hoje?', 'Lei 15.588/2026 (arts. 36, 38 e 40), FGC (fgc.org.br) e Conselho Monetário Nacional.', 'Fontes: Lei 15.588/2026, FGC e CMN.', TAG_RF + ' #lci #lca',
 [L('A', 'LCI e LCA: qual é a diferença entre as duas?', [t('LCI  e  LCA', 560, 170, 'K', w=18), t('qual é a diferença?', 740, 74, 'O'), i('casa', 320, 990, 1.7, 'B'), i('planta', 760, 990, 1.7, 'O')]),
  L('B', 'As duas são letras de crédito emitidas por bancos. Você empresta ao banco, como no CDB.', [t('letras de crédito', 420, 80), t('emitidas por bancos', 520, 64, 'B'), i('banco', 540, 700, 1.5), t('como no CDB: você empresta', 910, 52, 'O')]),
  L('B', 'A LCI é ligada a crédito imobiliário. A LCA, a crédito do agronegócio.', [i('casa', 180, 1050, 1.2, 'B'), t('LCI: imobiliário', 1070, 58, 'B', x=620, mw=650), i('planta', 180, 1240, 1.1, 'O'), t('LCA: agronegócio', 1260, 58, 'O', x=620, mw=650)]),
  L('C', 'Elas têm um prazo mínimo em que o dinheiro fica parado. Nas prefixadas e nas ligadas ao CDI, são seis meses.',
    [t('PRAZO MÍNIMO', 440, 96), i('calendario', 540, 700, 2.0, 'B'), t('6 meses', 990, 130, 'O'), t('nas prefixadas e nas do CDI', 1120, 50)]),
  L('C', 'E as duas têm a cobertura do FGC, dentro do mesmo limite do CDB.', [t('com FGC, no mesmo limite', 1250, 52, 'B')]),
  L('D', 'Agora, a mudança. Uma lei de dezembro de 2026 criou imposto de renda de 5% para pessoa física, nas emitidas a partir de 2027.',
    [t('MUDOU O IMPOSTO', 430, 84, 'O'), t('Lei 15.588/2026', 540, 56), t('emitidas a partir de 2027:', 720, 58), t('IR de 5%', 880, 130, 'O')],
    'Agora, a mudança. Uma lei de dezembro de dois mil e vinte e seis criou imposto de renda de cinco por cento para pessoa física, nas emitidas a partir de dois mil e vinte e sete.'),
  L('D', 'As emitidas e integralizadas até 31 de dezembro de 2026 continuam isentas.', [t('emitidas e integralizadas', 1050, 52, 'B'), t('até 31/12/2026: isentas', 1150, 62, 'B')],
    'As emitidas e integralizadas até trinta e um de dezembro de dois mil e vinte e seis continuam isentas.'),
  L('F', 'Por isso, ao comparar com um CDB, a conta precisa ser feita depois do imposto.', [t('NA COMPARAÇÃO', 430, 86), t('o que sobra', 620, 90, 'B'), t('depois do imposto', 740, 90, 'B'), i('balanca', 540, 890, .9)]),
  L('F', 'Você tem LCI ou LCA? Escreve nos comentários: sim ou não.', [t('você tem LCI ou LCA?', 1050, 70, 'O'), t('SIM ou NÃO?', 1150, 64)])],
 [['relogio', 'l04', .3, -18], ['toque', 'l06', 1.0, -14]])

ep('rf4', 225, 'rendafixa-4-cri-cra', RF, 4, 6, 'Renda fixa 4 de 6: CRI e CRA',
 ['CRI e CRA são certificados de recebíveis: imobiliários (CRI) e do agronegócio (CRA). Quem emite é uma securitizadora, que transforma valores a receber em títulos.',
  'Eles não têm a cobertura do FGC. Se quem deve não pagar, o investidor pode perder, e o que protege são as garantias de cada operação. Os prazos costumam ser longos, e vender antes depende de haver comprador, pelo preço do dia.',
  'Pela Lei 15.588/2026, os emitidos e integralizados até 31 de dezembro de 2026 seguem isentos de IR para pessoa física. Nos emitidos a partir de 2027, há IR de 5%.'],
 'Você sabia que CRI e CRA não têm a garantia do FGC?', 'Lei 15.588/2026 (arts. 36, 38 e 40) e Fundo Garantidor de Créditos (fgc.org.br).', 'Fontes: Lei 15.588/2026 e FGC.', TAG_RF + ' #cri #cra',
 [L('A', 'CRI e CRA parecem com LCI e LCA. Mas têm uma diferença importante.', [t('CRI  e  CRA', 540, 170, 'K', w=18), t('não são LCI e LCA', 720, 70, 'O'), i('alerta', 540, 970, 1.8, 'O')]),
  L('B', 'São certificados de recebíveis: imobiliários, no CRI, e do agronegócio, no CRA.', [t('certificados de recebíveis', 420, 68), i('casa', 220, 620, 1.4, 'B'), t('CRI: imobiliário', 640, 56, 'B', x=660, mw=620), i('planta', 220, 820, 1.3, 'O'), t('CRA: agro', 840, 56, 'O', x=660, mw=620)]),
  L('B', 'Quem emite não é um banco, é uma securitizadora. Ela transforma valores a receber em títulos.',
    [t('quem emite: securitizadora', 1020, 58), i('folha', 180, 1180, .9, 'B'), a(270, 1180, 440, 1180, 'O'), t('título', 1200, 60, 'B', x=620, mw=300), t('não é o banco', 1300, 46, 'O')]),
  L('C', 'A diferença principal: CRI e CRA não têm a cobertura do FGC.', [i('escudo_vazio', 540, 600, 2.4, 'B'), i('xis', 540, 600, 2.6, 'O'), t('SEM FGC', 940, 150, 'O', w=18)]),
  L('C', 'Se quem deve não pagar, o investidor pode perder. O que protege são as garantias de cada operação.', [t('o devedor não pagou?', 1100, 62), t('valem as garantias da operação', 1220, 54, 'B')]),
  L('D', 'Os prazos costumam ser longos, e vender antes depende de achar comprador, pelo preço do dia.', [i('relogio', 540, 540, 1.6, 'B'), t('prazo longo', 820, 96), t('vender antes: precisa de comprador', 940, 50, 'O'), t('pelo preço do dia', 1030, 56)]),
  L('D', 'No imposto, seguem a regra das letras: isentos os emitidos até o fim de 2026; nos novos, 5% para pessoa física.',
    [t('até 2026: isentos', 1160, 58, 'B'), t('de 2027 em diante: IR 5%', 1260, 58, 'O')],
    'No imposto, seguem a regra das letras: isentos os emitidos até o fim de dois mil e vinte e seis. Nos novos, cinco por cento para pessoa física.'),
  L('F', 'Por isso, contam o devedor, as garantias e o prazo, e não só a taxa.', [t('NÃO É SÓ A TAXA', 430, 90), t('- quem é o devedor', 600, 66, 'B', x=200, align='left'), t('- quais são as garantias', 710, 66, 'K', x=200, align='left'), t('- qual é o prazo', 820, 66, 'B', x=200, align='left')]),
  L('F', 'Você sabia que eles não têm FGC? Escreve: sabia ou não sabia.', [t('você sabia?', 990, 90, 'O'), t('escreve nos comentários', 1100, 56)])],
 [['papel', 'l02', .1, -12], ['cadeado', 'l04', 1.5, -15]])

ep('rf5', 226, 'rendafixa-5-fgc', RF, 5, 6, 'Renda fixa 5 de 6: a garantia do FGC',
 ['O FGC (Fundo Garantidor de Créditos) entra em cena quando um banco ou uma financeira associada sofre intervenção ou liquidação.',
  'Entre os produtos cobertos estão conta corrente, poupança, CDB, LCI e LCA. Ficam de fora CRI, CRA, fundos de investimento, PGBL e VGBL.',
  'O limite é de R$ 250 mil por CPF ou CNPJ, por instituição ou conglomerado, somando o que foi aplicado e o rendimento. Há ainda um teto de R$ 1 milhão a cada período de quatro anos.'],
 'Você sabe quanto tem em cada conglomerado?', 'Fundo Garantidor de Créditos (fgc.org.br).', 'Fonte: Fundo Garantidor de Créditos, fgc.org.br.', TAG_RF + ' #fgc',
 [L('A', 'O FGC garante o seu dinheiro? Depende do produto e do valor.', [i('escudo', 540, 540, 2.4, 'B'), t('FGC', 920, 200, 'K', w=22), t('garante o quê? até quanto?', 1060, 62, 'O')]),
  L('B', 'É o Fundo Garantidor de Créditos. Ele entra quando um banco ou financeira sofre intervenção ou liquidação.', [t('Fundo Garantidor', 420, 76), t('de Créditos', 520, 76), i('banco', 540, 780, 1.8), i('alerta', 790, 690, .9, 'O'), t('intervenção ou liquidação', 1030, 58, 'O')]),
  L('C', 'Estão cobertos, entre outros, conta corrente, poupança, CDB, LCI e LCA.', [t('COBERTOS', 430, 100, 'B'), *[x for k, s in enumerate(['conta corrente', 'poupança', 'CDB', 'LCI e LCA']) for x in (i('ok', 210, 590 + k * 150, 1.0, 'B'), t(s, 610 + k * 150, 68, 'K', x=320, align='left'))]]),
  L('D', 'Ficam de fora CRI, CRA, fundos de investimento, PGBL e VGBL.', [t('DE FORA', 430, 100, 'O'), *[x for k, s in enumerate(['CRI e CRA', 'fundos de investimento', 'PGBL e VGBL']) for x in (i('xis', 160, 620 + k * 170, 1.0, 'O'), t(s, 640 + k * 170, 64, 'K', x=260, align='left', mw=760))]]),
  L('A', 'O limite é de 250 mil reais por CPF ou CNPJ, em cada conglomerado, somando o aplicado e o rendimento.',
    [t('R$ 250 mil', 1200, 96, 'B'), t('por CPF/CNPJ, com o rendimento', 1295, 42)],
    'O limite é de duzentos e cinquenta mil reais por CPF ou CNPJ, em cada conglomerado, somando o que foi aplicado e o que rendeu.'),
  L('C', 'Bancos do mesmo conglomerado contam como um só.', [t('mesmo grupo = um limite só', 1240, 54, 'O')]),
  L('B', 'E existe um teto geral: um milhão de reais a cada período de quatro anos.', [t('teto: R$ 1 milhão', 1180, 70, 'O'), t('a cada 4 anos', 1280, 56)]),
  L('F', 'A garantia tem limite. Por isso, conhecer o emissor continua importante.', [t('a garantia', 480, 100), t('TEM LIMITE', 620, 110, 'O'), t('conhecer o emissor', 790, 70, 'B'), t('continua importante', 890, 70, 'B')]),
  L('F', 'Você sabe quanto tem em cada banco? Escreve: sim ou não.', [t('você sabe quanto tem em cada um?', 1040, 56, 'O'), t('SIM ou NÃO?', 1150, 66)])],
 [['cadeado', 'l01', 1.2, -15], ['moedas', 'l05', .6, -14]])

ep('rf6', 227, 'rendafixa-6-imposto', RF, 6, 6, 'Renda fixa 6 de 6: o imposto',
 ['O mesmo rendimento pode deixar valores diferentes no bolso, por causa do imposto.',
  'No CDB e no Tesouro Direto, o IR incide sobre o rendimento e segue o prazo: 22,5% até 180 dias; 20% de 181 a 360; 17,5% de 361 a 720; e 15% acima de 720 dias. Nos primeiros 30 dias há também IOF, que cai a cada dia até zerar.',
  'LCI, LCA, CRI e CRA emitidos e integralizados até 31 de dezembro de 2026 seguem isentos para pessoa física. Nos emitidos a partir de 2027, há IR de 5% (Lei 15.588/2026).'],
 'Qual dúvida sobre renda fixa ficou?', 'Lei 11.033/2004 e Lei 15.588/2026.', 'Fontes: Lei 11.033/2004 e Lei 15.588/2026.', TAG_RF + ' #impostoderenda',
 [L('A', 'O mesmo rendimento pode deixar valores diferentes no seu bolso. O motivo é o imposto.', [t('MESMO', 440, 120), t('RENDIMENTO', 580, 120), i('moeda', 330, 840, 1.7, 'B'), i('moeda', 760, 860, 1.1, 'O'), t('sobra diferente', 1120, 76, 'O')]),
  L('B', 'No CDB e no Tesouro Direto, o imposto de renda incide sobre o rendimento e segue o prazo.', [t('CDB e Tesouro Direto', 420, 74), t('o IR segue o prazo', 520, 62, 'B')]),
  L('B', 'Até seis meses, 22,5%. De seis meses a um ano, 20%.', [t('até 180 dias', 690, 52, 'K', x=70, align='left', mw=420), t('22,5%', 690, 74, 'O', x=890), hh(530, 645, 220, 56, 'O'), t('181 a 360 dias', 850, 52, 'K', x=70, align='left', mw=420), t('20%', 850, 74, 'B', x=890), hh(530, 805, 195, 56)],
    'Até seis meses, vinte e dois e meio por cento. De seis meses a um ano, vinte por cento.'),
  L('B', 'De um a dois anos, 17,5%. Acima de dois anos, 15%.', [t('361 a 720 dias', 1010, 52, 'K', x=70, align='left', mw=420), t('17,5%', 1010, 74, 'B', x=890), hh(530, 965, 170, 56), t('acima de 720', 1170, 52, 'K', x=70, align='left', mw=420), t('15%', 1170, 74, 'B', x=890), hh(530, 1125, 146, 56)],
    'De um a dois anos, dezessete e meio. Acima de dois anos, quinze por cento.'),
  L('C', 'Nos primeiros 30 dias, há também o IOF, que diminui a cada dia até zerar.', [i('calendario', 540, 560, 2.2, 'B'), t('menos de 30 dias', 880, 80), t('tem IOF', 1020, 110, 'O'), t('cai a cada dia até zerar', 1150, 56)],
    'Nos primeiros trinta dias, há também o IOF, que diminui a cada dia até zerar.'),
  L('D', 'Na LCI, LCA, CRI e CRA, continuam isentos para pessoa física os emitidos até o fim de 2026.', [t('LCI  LCA  CRI  CRA', 440, 82), t('emitidos até 31/12/2026', 620, 60, 'B'), t('ISENTOS', 760, 120, 'B')],
    'Na LCI, LCA, CRI e CRA, continuam isentos para pessoa física os emitidos até o fim de dois mil e vinte e seis.'),
  L('D', 'Nos emitidos a partir de 2027, o imposto é de 5%.', [t('emitidos de 2027 em diante', 960, 56, 'O'), t('IR de 5%', 1100, 120, 'O')], 'Nos emitidos a partir de dois mil e vinte e sete, o imposto é de cinco por cento.'),
  L('F', 'Fim da série. Para comparar dois títulos, vale o que sobra depois do imposto, no mesmo prazo e olhando o risco de cada um.',
    [t('PARA COMPARAR', 430, 92), t('- o que sobra líquido', 600, 64, 'B', x=180, align='left'), t('- no mesmo prazo', 710, 64, 'K', x=180, align='left'), t('- com o risco de cada um', 820, 64, 'B', x=180, align='left')]),
  L('F', 'Qual dúvida sobre renda fixa ficou? Escreve nos comentários.', [t('qual dúvida ficou?', 1000, 84, 'O'), t('escreve nos comentários', 1110, 56)])],
 [['moedas', 'l01', 1.6, -14]])

# ═════════════════════════ FUNDOS IMOBILIÁRIOS ═════════════════════════
exec((Path(__file__).parent / 'roteiros_fii_prev.py').read_text(encoding='utf-8'))
exec((Path(__file__).parent / 'roteiros_xp.py').read_text(encoding='utf-8'))

def grava(e):
    pasta = Path(f"{e['num']}_reels_qua_23-12_rascunho_{e['slug']}"); pasta.mkdir(exist_ok=True)
    lines, cam, items = [], {}, {}
    for k, l in enumerate(e['linhas'], 1):
        lid = f'l{k:02d}'; cam[lid] = l['reg']; items[lid] = l['items']
        lines.append(dict(id=lid, text=falado(l['tts'] or l['leg']), leg=l['leg'], voice='pm_santa', speed=1.05, lang='pt-br'))
    (pasta / 'lines.json').write_text(json.dumps(lines, ensure_ascii=False, indent=1))
    dados = dict(serie=e['serie'], n=e['n'], total=e['total'], fonte=e['fonte'], cam=cam, beats=e['beats'], items=items, seed=e['num'])
    (pasta / 'ep.js').write_text('export default ' + json.dumps(dados, ensure_ascii=False) + ';\n')
    leg = [e['titulo'], *e['par'], e['perg'], CTA, AVISO, 'Fontes: ' + e['fontes'], e['tags']]
    (pasta / 'legenda.txt').write_text('\n\n'.join(leg) + '\n')
    for nome, base in [('index.html', 'sucessao'), ('serie.js', 'investimentos'), ('wb.js', 'sucessao'), ('EMSTech-ptbr.json', 'sucessao'), ('ArchitectsDaughter-Regular.ttf', 'sucessao')]:
        d = pasta / nome
        if not d.is_symlink(): d.symlink_to(f'../_serie_{base}/{nome}')
    return pasta

for key, e in EPS.items():
    if not sys.argv[1:] or key in sys.argv[1:]: print(grava(e))
