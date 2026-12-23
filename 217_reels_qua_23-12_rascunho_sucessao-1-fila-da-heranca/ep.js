export default {
  n: 1, fonte: 'Fonte: Código Civil, arts. 1.829 a 1.844.',
  cam: { l01: 'A', l02: 'B', l03: 'B', l04: 'C', l05: 'C', l06: 'D', l07: 'F', l08: 'F' },
  beats: h => [['papel', h.S.l02 + .1, -12], ['toque', h.S.l04 + .2, -14], ['cadeado', h.S.l06 + 1.95, -14]],
  draw({ S, at, D, K, O, B, reg }) {
    const A = reg('A'), Bq = reg('B'), C = reg('C'), Dq = reg('D'), F = reg('F');
    D(K, A.txt('SEM TESTAMENTO,', 540, 470, 92, { w: 11 }), .05, at('l01', 'quem') - .1);
    D(K, A.txt('quem fica com o que é seu?', 540, 610, 62, { w: 8 }), at('l01', 'quem') - .05, at('l01', 'seu') + .2);
    D(O, [200, 427, 653, 880].flatMap(x => A.ic.pessoa(x, 880, 1.5)), at('l01', 'lei') - .2, at('l01', 'fila') + .2);
    D(B, A.Seta(160, 1050, 920, 1050, { w: 9 }), at('l01', 'fila') + .2, at('l01', 'fila') + .6);
    D(K, A.txt('a lei tem uma fila', 540, 1190, 76, { w: 9 }), at('l01', 'fila') - .5, at('l01', 'fila') + .5);

    D(K, Bq.txt('A FILA', 540, 420, 110, { w: 13 }), at('l02', 'primeiro') - .2, at('l02', 'primeiro') + .5);
    D(O, [Bq.Ci(160, 590, 58, { w: 10 }), ...Bq.txt('1', 160, 612, 62, { w: 9 })], at('l02', 'primeiro') + .5, at('l02', 'filhos'));
    D(K, Bq.txt('filhos e netos', 260, 615, 76, { w: 9, align: 'left', mw: 740 }), at('l02', 'filhos'), at('l02', 'netos') + .3);
    D(B, Bq.txt('marido ou esposa pode dividir,', 540, 725, 48, { w: 7 }), at('l02', 'marido') - .1, at('l02', 'dividir') + .3);
    D(B, Bq.txt('conforme o regime de bens', 540, 800, 48, { w: 7 }), at('l02', 'conforme') - .1, at('l02', 'bens') + .3);
    D(O, [Bq.Ci(160, 980, 58, { w: 10 }), ...Bq.txt('2', 160, 1002, 62, { w: 9 })], S.l03 + .1, at('l03', 'netos') + .2);
    D(K, Bq.txt('pais e avós', 260, 1005, 76, { w: 9, align: 'left', mw: 740 }), at('l03', 'pais') - .2, at('l03', 'avos') + .3);
    D(B, Bq.txt('junto com marido ou esposa', 540, 1125, 52, { w: 7 }), at('l03', 'junto') - .1, at('l03', 'esposa') + .3);

    D(O, [C.Ci(160, 500, 58, { w: 10 }), ...C.txt('3', 160, 522, 62, { w: 9 })], S.l04 + .1, at('l04', 'filhos') + .5);
    D(K, C.txt('marido ou esposa', 260, 525, 70, { w: 9, align: 'left', mw: 740 }), at('l04', 'filhos') + .5, at('l04', 'tudo') - .1);
    D(B, C.txt('fica com tudo', 260, 625, 62, { w: 8, align: 'left' }), at('l04', 'tudo') - .1, at('l04', 'marido') + .5);
    D(O, [C.Ci(160, 860, 58, { w: 10 }), ...C.txt('4', 160, 882, 62, { w: 9 })], S.l05 + .1, at('l05', 'irmaos') - .05);
    D(K, C.txt('irmãos, sobrinhos,', 260, 850, 66, { w: 8, align: 'left', mw: 740 }), at('l05', 'irmaos') - .05, at('l05', 'sobrinhos') + .4);
    D(K, C.txt('tios e primos', 260, 950, 66, { w: 8, align: 'left', mw: 740 }), at('l05', 'tios') - .1, at('l05', 'primos') + .3);
    D(B, C.txt('até o quarto grau', 540, 1120, 64, { w: 8 }), at('l05', 'ate') - .1, at('l05', 'grau') + .3);

    D(K, Dq.txt('não sobrou ninguém?', 540, 450, 72, { w: 9 }), S.l06 + .05, at('l06', 'ninguem') + .3);
    D(O, Dq.ic.predio(540, 690, 1.9), at('l06', 'vai') - .1, at('l06', 'publico') - .1);
    D(K, Dq.txt('poder público', 540, 900, 76, { w: 9 }), at('l06', 'publico') - .1, at('l06', 'publico') + .6);
    D(B, Dq.txt('com testamento, dá para', 540, 1100, 60, { w: 8 }), at('l06', 'com') - .1, at('l06', 'para', 1) + .2);
    D(B, Dq.txt('mudar parte do caminho', 540, 1200, 60, { w: 8 }), at('l06', 'mudar') - .1, at('l06', 'caminho') + .4);

    const f = S.l07 + 2.4;
    D(K, F.txt('no próximo:', 540, 430, 62, { w: 8 }), f, f + .45);
    D(O, F.txt('uma parte pode', 540, 560, 86, { w: 11 }), f + .45, f + 1.0);
    D(O, F.txt('nem entrar na fila', 540, 675, 86, { w: 11 }), f + 1.0, f + 1.65);
    D(B, [F.Ci(540, 850, 100, { w: 10 }), F.L(540, 735, 540, 965)], f + 1.65, f + 2.15);
    D(K, F.txt('você conhecia essa ordem?', 540, 1035, 56, { w: 7 }), at('l08', 'voce') - .1, at('l08', 'ordem') + .2);
    D(O, F.txt('SIM ou NÃO?', 540, 1150, 80, { w: 11 }), at('l08', 'sim') - .5, at('l08', 'nao') + .2);
  },
};
