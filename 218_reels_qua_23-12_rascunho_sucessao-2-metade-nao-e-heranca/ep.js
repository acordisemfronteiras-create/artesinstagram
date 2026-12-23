export default {
  n: 2, fonte: 'Fonte: Código Civil e STJ (REsp 1.368.123).',
  cam: { l01: 'A', l02: 'B', l03: 'C', l04: 'C', l05: 'D', l06: 'D', l07: 'F', l08: 'F' },
  beats: h => [['moedas', h.at('l02', 'comprou') + .6, -15], ['papel', h.at('l03', 'metade'), -13], ['cadeado', h.at('l04', 'dele') + .45, -15]],
  draw({ S, at, D, K, O, B, reg }) {
    const A = reg('A'), Bq = reg('B'), C = reg('C'), Dq = reg('D'), F = reg('F');
    D(K, A.txt('nem tudo que está', 540, 450, 72, { w: 9 }), .05, at('l01', 'esta') + .3);
    D(K, A.txt('no seu nome', 540, 555, 72, { w: 9 }), at('l01', 'no'), at('l01', 'nome') + .2);
    D(O, A.txt('VIRA HERANÇA', 540, 710, 112, { w: 14 }), at('l01', 'vira') - .1, at('l01', 'heranca') + .4);
    D(B, [...A.ic.pessoa(410, 930, 1.6), ...A.ic.pessoa(670, 930, 1.6)], at('l01', 'antes') - .1, at('l01', 'lei') + .3);
    D(B, A.txt('antes: a parte do casal', 540, 1150, 64, { w: 8 }), at('l01', 'separa'), at('l01', 'casal') + .3);

    D(K, Bq.txt('COMUNHÃO PARCIAL', 540, 420, 90, { w: 11 }), at('l02', 'comunhao') - .2, at('l02', 'parcial') + .5);
    D(O, Bq.txt('o regime padrão', 540, 525, 58, { w: 8 }), at('l02', 'regime') - .1, at('l02', 'padrao') + .3);
    D(K, Bq.ic.casa(330, 740, 1.6), at('l02', 'padrao') + .3, at('l02', 'comprou'));
    D(O, Bq.ic.moeda(750, 750, 1.4), at('l02', 'comprou'), at('l02', 'comprou') + .6);
    D(K, Bq.txt('comprado no casamento', 540, 980, 62, { w: 8 }), at('l02', 'durante') - .2, at('l02', 'casamento') + .3);
    D(B, Bq.txt('é dos dois', 540, 1140, 110, { w: 14 }), at('l02', 'casamento') + .35, at('l02', 'dois') + .4);

    D(O, C.txt('MEAÇÃO', 540, 420, 104, { w: 13 }), S.l03 + .05, at('l03', 'outro') + .1);
    const cx = 540, cy = 650, r = 150;
    D(K, [C.Ci(cx, cy, r, { w: 12 }), C.L(cx, cy - r - 12, cx, cy + r + 12)], at('l03', 'outro') + .1, at('l03', 'metade'));
    const meia = [[cx, cy - r + 14]]; for (let i = 0; i <= 16; i++) { const a = -Math.PI / 2 + Math.PI * i / 16; meia.push([cx + (r - 14) * Math.cos(a), cy + (r - 14) * Math.sin(a)]); }
    D(B, C.Hach(meia, { w: 8, alpha: .55, gap: 28 }), at('l03', 'metade'), at('l03', 'bens') + .1);
    D(K, C.txt('metade já é do outro: não é herança', 540, 885, 50, { w: 7 }), at('l03', 'essa') - .1, at('l03', 'heranca') + .4);
    D(O, C.txt('e é só dele:', 540, 1010, 62, { w: 8 }), S.l04 + .05, at('l04', 'ja') + .2);
    D(K, C.txt('o que já tinha antes', 540, 1105, 56, { w: 7 }), at('l04', 'ja') + .2, at('l04', 'antes') + .3);
    D(B, C.txt('herança ou doação só para ele', 540, 1200, 56, { w: 7 }), at('l04', 'recebeu') - .1, at('l04', 'doacao') + .5);

    D(K, Dq.txt('HERANÇA', 540, 430, 104, { w: 13 }), S.l05 + .05, at('l05', 'outra') - .2);
    D(B, Dq.txt('metade dos bens do casal', 540, 560, 60, { w: 8 }), at('l05', 'outra') - .1, at('l05', 'casal') + .2);
    D(O, Dq.txt('+', 540, 665, 90, { w: 11 }), at('l05', 'casal') + .2, at('l05', 'casal') + .5);
    D(K, Dq.txt('os bens só de quem morreu', 540, 765, 60, { w: 8 }), at('l05', 'bens', 1) - .2, at('l05', 'morreu') + .3);
    D(O, Dq.L(180, 840, 900, 843, { w: 11 }), S.l06 - .1, S.l06 + .3);
    D(B, Dq.txt('nesses bens só dele:', 540, 940, 54, { w: 7 }), S.l06 + .3, at('l06', 'morreu') + .2);
    D(K, [...Dq.ic.pessoa(330, 1070, 1.2), ...Dq.ic.pessoa(620, 1085, .9), ...Dq.ic.pessoa(770, 1085, .9)], at('l06', 'marido') - .2, at('l06', 'esposa') + .3);
    D(B, Dq.txt('quem fica também divide com os filhos', 540, 1230, 52, { w: 7 }), at('l06', 'tambem') - .1, at('l06', 'filhos') + .4);

    const f = S.l07 + 2.4;
    D(K, F.txt('no próximo:', 540, 440, 62, { w: 8 }), f, f + .4);
    D(O, F.txt('o prazo do', 540, 590, 96, { w: 12 }), f + .4, f + .8);
    D(O, F.txt('inventário', 540, 710, 96, { w: 12 }), f + .8, f + 1.25);
    D(B, F.ic.relogio(540, 875, .95), f + 1.25, f + 1.65);
    D(K, F.txt('você sabe o seu regime?', 540, 1038, 58, { w: 7 }), S.l08 + .05, at('l08', 'bens') + .2);
    D(O, F.txt('SIM ou NÃO?', 540, 1150, 76, { w: 11 }), at('l08', 'sim') - .45, at('l08', 'nao') + .2);
  },
};
