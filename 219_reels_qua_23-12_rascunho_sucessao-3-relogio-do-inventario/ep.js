export default {
  n: 3, fonte: 'Fonte: CPC, arts. 610 e 611; CNJ 571/2024; lei de SC.',
  cam: { l01: 'A', l02: 'B', l03: 'C', l04: 'C', l05: 'C', l06: 'D', l07: 'F', l08: 'F' },
  beats: h => [['relogio', h.at('l01', 'relogio'), -10], ['relogio', h.at('l01', 'dois') - .1, -10], ['moedas', h.S.l06 + .5, -15]],
  draw({ S, at, D, K, O, B, RED, reg }) {
    const A = reg('A'), Bq = reg('B'), C = reg('C'), Dq = reg('D'), F = reg('F');
    D(K, A.ic.relogio(540, 540, 1.9), .05, at('l01', 'relogio') + .3);
    D(B, A.txt('o relógio começa a correr', 540, 830, 62, { w: 8 }), at('l01', 'relogio') + .3, at('l01', 'correr') + .2);
    D(O, A.txt('2 MESES', 540, 1060, 170, { w: 18 }), at('l01', 'dois') - .2, at('l01', 'meses') + .4);
    D(K, A.txt('para abrir o inventário', 540, 1200, 66, { w: 8 }), at('l01', 'para') - .05, at('l01', 'inventario') + .4);

    D(K, Bq.txt('perdeu o prazo?', 540, 450, 90, { w: 11 }), S.l02 + .05, at('l02', 'prazo') + .4);
    D(O, Bq.txt('pode ter multa', 540, 650, 104, { w: 13 }), at('l02', 'pode') - .1, at('l02', 'multa') + .3, { color: RED });
    D(K, Bq.txt('no imposto', 540, 780, 80, { w: 10 }), at('l02', 'no') - .05, at('l02', 'imposto') + .3);
    D(B, Bq.txt('cada estado tem a sua regra', 540, 980, 58, { w: 8 }), at('l02', 'cada') - .1, at('l02', 'regra') + .4);

    D(K, C.txt('CARTÓRIO', 540, 410, 100, { w: 12 }), S.l03 + .05, at('l03', 'concordam'));
    D(B, C.txt('todos capazes e de acordo', 540, 530, 58, { w: 8 }), at('l03', 'concordam'), at('l03', 'cartorio') + .3);
    D(O, C.txt('com advogado', 540, 630, 58, { w: 8 }), at('l03', 'advogado') - .4, at('l03', 'advogado') + .4);
    D(K, C.txt('com menor ou testamento:', 540, 800, 58, { w: 8 }), S.l04 + .2, at('l04', 'testamento') + .4);
    D(B, C.txt('dá, mas com condições', 540, 895, 58, { w: 8 }), at('l04', 'possivel') - .2, at('l04', 'condicoes') + .5);
    D(O, C.txt('sem acordo: Justiça', 540, 1060, 76, { w: 10 }), S.l05 + .1, at('l05', 'justica') + .2);
    D(K, C.ic.balanca(540, 1220, .85), at('l05', 'justica') + .2, at('l05', 'justica') + .8);

    D(K, Dq.txt('A CONTA', 540, 420, 104, { w: 13 }), S.l06 + .05, at('l06', 'conta') + .2);
    D(O, Dq.ic.moeda(270, 580, 1.1), at('l06', 'imposto') - .3, at('l06', 'imposto') + .1);
    D(K, Dq.txt('imposto', 400, 605, 72, { w: 9, align: 'left' }), at('l06', 'imposto') + .1, at('l06', 'custas') - .1);
    D(O, Dq.ic.folha(270, 750, 1.0), at('l06', 'custas') - .1, at('l06', 'custas') + .25);
    D(K, Dq.txt('custas', 400, 775, 72, { w: 9, align: 'left' }), at('l06', 'custas') + .25, at('l06', 'advogado') - .1);
    D(O, Dq.ic.pessoa(270, 915, 1.15), at('l06', 'advogado') - .1, at('l06', 'advogado') + .25);
    D(K, Dq.txt('advogado', 400, 945, 72, { w: 9, align: 'left' }), at('l06', 'advogado') + .25, at('l06', 'advogado') + .9);
    D(B, Dq.txt('em Santa Catarina, o imposto:', 540, 1095, 54, { w: 7 }), at('l06', 'santa') - .2, at('l06', 'imposto', 1) + .3);
    D(O, Dq.txt('de 1% a 7%', 540, 1230, 104, { w: 13 }), at('l06', 'vai') - .05, at('l06', 'vai') + 1.4);

    const f = S.l07 + 2.45;
    D(K, F.txt('no próximo:', 540, 460, 64, { w: 8 }), f, f + .45);
    D(O, F.txt('a empresa', 540, 640, 130, { w: 15 }), f + .45, f + 1.2);
    D(B, F.ic.predio(540, 850, 1.6), f + 1.2, f + 2.2);
    D(K, F.txt('a sua família sabe do prazo?', 540, 1038, 56, { w: 7 }), S.l08 + .05, at('l08', 'prazo') + .2);
    D(O, F.txt('SIM ou NÃO?', 540, 1150, 76, { w: 11 }), at('l08', 'sim') - .45, at('l08', 'nao') + .2);
  },
};
