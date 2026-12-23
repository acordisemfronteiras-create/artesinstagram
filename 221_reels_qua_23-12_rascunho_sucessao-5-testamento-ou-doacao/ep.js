export default {
  n: 5, fonte: 'Fonte: Código Civil, arts. 544, 1.846, 1.858 e 1.862.',
  cam: { l01: 'A', l02: 'B', l03: 'B', l04: 'C', l05: 'C', l06: 'D', l07: 'F', l08: 'F' },
  beats: h => [['papel', h.S.l02 + .1, -12], ['toque', h.at('l04', 'dono'), -14], ['cadeado', h.at('l06', 'necessarios') + .6, -15]],
  draw({ S, at, D, K, O, B, reg }) {
    const A = reg('A'), Bq = reg('B'), C = reg('C'), Dq = reg('D'), F = reg('F');
    D(K, A.txt('TESTAMENTO', 540, 480, 110, { w: 14 }), .05, at('l01', 'ou') - .05);
    D(K, A.txt('ou', 540, 620, 72, { w: 9 }), at('l01', 'ou') - .05, at('l01', 'ou') + .2);
    D(O, A.txt('DOAÇÃO EM VIDA?', 540, 770, 96, { w: 12 }), at('l01', 'doacao') - .1, at('l01', 'vida') + .4);
    D(B, A.ic.balanca(540, 970, 1.5), at('l01', 'dois') - .2, at('l01', 'sucessao') + .2);
    D(K, A.txt('funcionam diferente', 540, 1230, 64, { w: 8 }), at('l01', 'funcionam') - .1, at('l01', 'diferente') + .4);

    D(K, Bq.txt('TESTAMENTO', 540, 420, 100, { w: 12 }), S.l02 + .05, at('l02', 'vale') - .05);
    D(B, Bq.txt('vale para depois da morte', 540, 535, 56, { w: 7 }), at('l02', 'vale') - .05, at('l02', 'morte') + .3);
    D(O, Bq.txt('pode mudar a qualquer tempo', 540, 630, 56, { w: 7 }), at('l02', 'pode') - .1, at('l02', 'tempo') + .4);
    [['publico', 'público: no cartório', 800], ['cerrado', 'cerrado: lacrado', 970], ['particular', 'particular: com testemunhas', 1140]].forEach(([w, s, y], i) => {
      const t = at('l03', w);
      D(O, Bq.ic.folha(170, y - 25, .85), t - .35, t);
      D(i === 1 ? B : K, Bq.txt(s, 260, y, 56, { w: 8, align: 'left', mw: 760 }), t, t + (i === 2 ? 1.4 : 1.0));
    });

    D(O, C.txt('DOAÇÃO', 540, 420, 110, { w: 14 }), S.l04 + .05, at('l04', 'acontece') - .05);
    D(K, [...C.ic.casa(260, 650, 1.5), ...C.Seta(390, 650, 670, 650)], at('l04', 'acontece') - .05, at('l04', 'vida') + .2);
    D(B, C.ic.pessoa(810, 650, 1.6), at('l04', 'vida') + .2, at('l04', 'bem') + .2);
    D(K, C.txt('em vida, o bem muda de dono', 540, 870, 56, { w: 7 }), at('l04', 'bem'), at('l04', 'dono') + .4);
    D(B, C.txt('de pai para filho:', 540, 1030, 64, { w: 8 }), S.l05 + .05, at('l05', 'filho') + .3);
    D(O, C.txt('em regra, adianta a herança', 540, 1150, 66, { w: 9 }), at('l05', 'regra') - .2, at('l05', 'heranca') + .4);

    const cx = 540, cy = 640, r = 220;
    D(K, [Dq.Ci(cx, cy, r, { w: 13 }), Dq.L(cx, cy - r - 14, cx, cy + r + 14)], S.l06 + .05, at('l06', 'passa'));
    const meia = [[cx, cy - r + 16]]; for (let i = 0; i <= 16; i++) { const a = -Math.PI / 2 + Math.PI * i / 16; meia.push([cx + (r - 16) * Math.cos(a), cy + (r - 16) * Math.sin(a)]); }
    D(B, Dq.Hach(meia, { w: 8, alpha: .55, gap: 30 }), at('l06', 'passa'), at('l06', 'metade') + .4);
    D(K, Dq.txt('metade é dos', 540, 990, 68, { w: 9 }), at('l06', 'metade') - .1, at('l06', 'herdeiros') - .1);
    D(B, Dq.txt('herdeiros necessários', 540, 1100, 76, { w: 10 }), at('l06', 'herdeiros') - .1, at('l06', 'necessarios') + .4);
    D(O, Dq.txt('nos dois caminhos', 540, 1220, 56, { w: 7 }), at('l06', 'necessarios') + .4, at('l06', 'necessarios') + .9);

    const f = S.l07 + 2.4;
    D(K, F.txt('FIM DA SÉRIE', 540, 420, 100, { w: 12 }), f, f + .55);
    ['1. a fila da herança', '2. a parte do casal', '3. o prazo do inventário', '4. a empresa', '5. testamento ou doação'].forEach((s, i) => {
      const t = f + .55 + i * .5;
      D(i % 2 ? B : O, F.txt(s, 190, 545 + i * 90, 52, { w: 7, align: 'left', mw: 760 }), t, t + .48);
    });
    D(O, F.txt('qual dúvida ficou?', 540, 1055, 80, { w: 10 }), at('l08', 'qual') - .1, at('l08', 'ficou') + .2);
    D(K, F.txt('escreve nos comentários', 540, 1150, 58, { w: 7 }), at('l08', 'escreve') - .1, at('l08', 'comentarios') + .4);
  },
};
