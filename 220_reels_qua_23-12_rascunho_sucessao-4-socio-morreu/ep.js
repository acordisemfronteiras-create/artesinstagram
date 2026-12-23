export default {
  n: 4, fonte: 'Fonte: Código Civil, art. 1.028.',
  cam: { l01: 'A', l02: 'B', l03: 'C', l04: 'C', l05: 'C', l06: 'D', l07: 'F', l08: 'F' },
  beats: h => [['moedas', h.at('l02', 'pago'), -13], ['papel', h.S.l03 + .2, -13], ['cadeado', h.at('l06', 'dificil') + .5, -15]],
  draw({ S, at, D, K, O, B, RED, reg }) {
    const A = reg('A'), Bq = reg('B'), C = reg('C'), Dq = reg('D'), F = reg('F');
    D(K, A.ic.pessoa(350, 500, 1.8), .05, at('l01', 'morreu') - .3);
    D(O, A.ic.pessoa(730, 500, 1.8), at('l01', 'morreu') - .3, at('l01', 'morreu') + .35, { color: '#b3b7bd' });
    D(K, A.txt('seu sócio morreu.', 540, 760, 76, { w: 9 }), at('l01', 'morreu') + .35, at('l01', 'filho'));
    D(K, A.txt('o filho dele vira', 540, 890, 72, { w: 9 }), at('l01', 'filho'), at('l01', 'vira') + .3);
    D(O, A.txt('seu sócio?', 540, 1040, 112, { w: 14 }), at('l01', 'vira') + .3, at('l01', 'nem') - .05);
    D(B, A.txt('nem sempre', 540, 1210, 92, { w: 12 }), at('l01', 'nem') - .05, at('l01', 'sempre') + .4);

    D(K, Bq.txt('A REGRA', 540, 420, 104, { w: 13 }), S.l02 + .05, at('l02', 'codigo') - .1);
    D(O, Bq.txt('a quota é liquidada', 540, 570, 80, { w: 10 }), at('l02', 'cota') - .3, at('l02', 'liquidada') + .4);
    D(K, [...Bq.ic.predio(270, 780, 1.4), ...Bq.Seta(400, 780, 650, 780)], at('l02', 'valor') - .2, at('l02', 'parte'));
    D(O, Bq.ic.moeda(800, 780, 1.4), at('l02', 'parte'), at('l02', 'parte') + .6);
    D(K, Bq.txt('calcula o valor da parte', 540, 990, 60, { w: 8 }), at('l02', 'dele') - .1, at('l02', 'calculado') + .4);
    D(B, Bq.txt('e paga aos herdeiros', 540, 1100, 60, { w: 8 }), at('l02', 'pago') - .1, at('l02', 'herdeiros') + .4);

    D(K, C.txt('3 EXCEÇÕES', 540, 420, 100, { w: 12 }), S.l03 + .05, at('l03', 'excecoes') + .4);
    const num = (n, y) => [C.Ci(150, y - 22, 52, { w: 10 }), ...C.txt(String(n), 150, y, 56, { w: 9 })];
    D(O, num(1, 610), at('l03', 'primeir') - .1, at('l03', 'primeir') + .25);
    D(K, C.txt('o contrato diz diferente', 250, 610, 60, { w: 8, align: 'left', mw: 760 }), at('l03', 'primeir') + .25, at('l03', 'diferente') + .3);
    D(O, num(2, 800), at('l04', 'segunda') - .1, at('l04', 'segunda') + .3);
    D(B, C.txt('os sócios encerram', 250, 800, 60, { w: 8, align: 'left', mw: 760 }), at('l04', 'segunda') + .3, at('l04', 'decidirem') + .2);
    D(B, C.txt('a sociedade', 250, 885, 60, { w: 8, align: 'left' }), at('l04', 'encerrar') - .1, at('l04', 'sociedade') + .4);
    D(O, num(3, 1070), at('l05', 'terceira') - .1, at('l05', 'terceira') + .3);
    D(K, C.txt('acordo com os herdeiros:', 250, 1070, 60, { w: 8, align: 'left', mw: 760 }), at('l05', 'terceira') + .3, at('l05', 'herdeiros') + .2);
    D(K, C.txt('alguém entra no lugar', 250, 1155, 60, { w: 8, align: 'left', mw: 760 }), at('l05', 'alguem') - .1, at('l05', 'lugar') + .4);

    D(K, Dq.txt('sem nada combinado,', 540, 470, 76, { w: 10 }), S.l06 + .05, at('l06', 'combinado') + .3);
    D(B, Dq.txt('a empresa pode ter que', 540, 620, 64, { w: 8 }), at('l06', 'empresa') - .2, at('l06', 'ter') + .3);
    D(B, Dq.txt('pagar essa parte', 540, 720, 64, { w: 8 }), at('l06', 'pagar') - .1, at('l06', 'parte') + .3);
    D(O, [...Dq.ic.moeda(540, 880, 1.3), ...Dq.Seta(540, 970, 540, 1090, { w: 11 })], at('l06', 'parte') + .3, at('l06', 'momento'));
    D(O, Dq.txt('num momento difícil', 540, 1220, 80, { w: 10 }), at('l06', 'momento'), at('l06', 'dificil') + .4, { color: RED });

    const f = S.l07 + 2.4;
    D(K, F.txt('releia o contrato social', 540, 430, 62, { w: 8 }), f, f + .65);
    D(B, [...F.ic.folha(540, 590, 1.4), ...F.ic.linhas(540, 590, 1.4)], f + .65, f + 1.15);
    D(K, F.txt('no próximo:', 540, 780, 60, { w: 8 }), f + 1.15, f + 1.5);
    D(O, F.txt('testamento ou doação', 540, 910, 84, { w: 11 }), f + 1.5, f + 2.4);
    D(K, F.txt('o contrato trata disso?', 540, 1038, 56, { w: 7 }), S.l08 + .1, at('l08', 'disso') + .3);
    D(O, F.txt('SIM ou NÃO?', 540, 1150, 76, { w: 11 }), at('l08', 'sim') - .45, at('l08', 'nao') + .2);
  },
};
