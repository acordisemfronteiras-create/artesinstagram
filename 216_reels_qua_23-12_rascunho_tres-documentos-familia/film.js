// "Os 3 documentos que a família precisa encontrar": quadro branco, vertical 1080x1920.
// Teste do estilo Whiteboard Explainer (Lemo-Opuscar). Um quadro só; a câmera viaja entre as regiões.
import * as W from './wb.js';
import { clamp, mulberry } from '/core/lib.js';

const INKB = '#23262c', GOLD = '#a8772a', BLUE = '#2a5cb3', RED = '#b4433a';

export async function build() {
  await W.loadFont('tech', new URL('EMSTech-ptbr.json', import.meta.url).href);
  const lines = await (await fetch('lines.json')).json();
  const dur = await (await fetch('voz/dur.json')).json();
  const words = await (await fetch('voz/words.json')).json();

  // ───────── linha do tempo: cada fala começa depois da anterior (mais folga quando a câmera anda)
  const GAP = { l02: .8, l03: .3, l04: .35, l05: .8, l06: .3, l07: .8, l08: .3, l09: .3, l10: .8, l11: .55 };
  const S = {}; let acc = .4;
  for (const l of lines) { acc += GAP[l.id] ?? 0; S[l.id] = acc; acc += dur[l.id]; }
  const DUR = +(acc + 3.6).toFixed(2);
  const norm = s => s.normalize('NFD').replace(/[^a-zA-Z0-9]/g, '').toLowerCase();
  const at = (id, w, k = 0) => { let n = 0; for (const x of words[id]) if (norm(x[0]).startsWith(norm(w)) && n++ === k) return S[id] + x[1]; throw new Error(`palavra ${w} não está em ${id}`); };

  const tl = new W.Timeline();
  const K = new W.Pen('black', INKB, { park: [1500, 1900] });
  const O = new W.Pen('orange', GOLD, { park: [1550, 1500] });
  const B = new W.Pen('blue', BLUE, { park: [-420, 1900] });
  const D = (pen, shapes, a, b, o = {}) => tl.draw(pen, shapes, a, { by: b, ...o });

  // origem de cada região (cada uma é um quadro 1080x1920)
  const A = [200, 200], T = [1650, 200], C = [200, 2350], P = [1650, 2350], F = [925, 4600];
  const txt = (R, s, x, y, h, o = {}) => {                 // texto centrado em x, que nunca passa da largura pedida
    const mw = o.mw ?? 940; let g = W.text(s, 0, 0, { h, ...o });
    const box = l => l.reduce((b, s) => [Math.min(b[0], s.box[0]), Math.max(b[1], s.box[2])], [1e9, -1e9]);
    let [x0, x1] = box(g); if (x1 - x0 > mw) h *= mw / (x1 - x0);
    g = W.text(s, 0, 0, { h, ...o }); [x0, x1] = box(g);
    const dx = o.align === 'left' ? R[0] + x - x0 : R[0] + x - (x0 + x1) / 2;
    return W.text(s, dx, R[1] + y, { h, ...o });
  };
  const L = (R, x0, y0, x1, y1, o) => W.line(R[0] + x0, R[1] + y0, R[0] + x1, R[1] + y1, o);
  const Ci = (R, x, y, r, o) => W.circle(R[0] + x, R[1] + y, r, o);
  const Re = (R, x, y, w, h, o) => W.rect(R[0] + x, R[1] + y, w, h, o);
  const Po = (R, pts, o) => W.poly(pts.map(([x, y]) => [R[0] + x, R[1] + y]), o);
  const doc = (R, x, y, w, h, o) => [                       // folha com o canto dobrado
    Po(R, [[x, y], [x + w - 44, y], [x + w, y + 44], [x + w, y + h], [x, y + h], [x, y]], o),
    Po(R, [[x + w - 44, y], [x + w - 44, y + 44], [x + w, y + 44]], { ...o, w: 6 })];

  // ═════════ A · gancho
  const w9 = { w: 9 }, w12 = { w: 13 };
  D(O, txt(A, '3', 540, 590, 320, { w: 20 }), 0.05, 0.75);
  D(K, txt(A, 'DOCUMENTOS', 540, 730, 100, { w: 11 }), at('l01', 'docum') - .1, at('l01', 'se') - .05);
  const fx = [150, 440, 730];
  D(K, fx.flatMap(x => doc(A, x, 830, 200, 250, w9)), at('l01', 'se'), at('l01', 'souber') + .2);
  D(B, fx.flatMap(x => txt(A, '?', x + 100, 1010, 110, { w: 11 })), at('l01', 'onde'), at('l01', 'estao') + .25);
  D(O, [W.roundRect(A[0] + 440, A[1] + 1150, 200, 140, 24, w12), W.arc(A[0] + 540, A[1] + 1150, 62, Math.PI, Math.PI * 2, w12), Ci(A, 540, 1215, 18, w9), L(A, 540, 1232, 540, 1262, w9)], at('l01', 'tudo') - .25, at('l01', 'trava') + .45);

  // ═════════ B · testamento
  D(K, txt(T, '1. TESTAMENTO', 540, 400, 96, { w: 11 }), at('l02', 'primeiro') - .1, at('l02', 'test') + .65);
  D(O, L(T, 170, 440, 910, 444, w12), at('l02', 'test') + .65, at('l02', 'test') + 1.0);
  D(K, txt(T, 'com filhos, pais, marido ou esposa:', 540, 530, 44, { w: 6 }), S.l03, at('l03', 'ele') - .05);
  const cx = 540, cy = 815, r = 230;
  D(K, Ci(T, cx, cy, r, w12), at('l03', 'ele') - .05, at('l03', 'sobre'));
  D(K, L(T, cx, cy - r - 14, cx, cy + r + 14, w9), at('l03', 'sobre'), at('l03', 'metade') + .15);
  const half = sgn => { const p = [[cx, cy - r + 16]]; for (let i = 0; i <= 16; i++) { const a = -Math.PI / 2 + sgn * Math.PI * i / 16; p.push([cx + (r - 16) * Math.cos(a), cy + (r - 16) * Math.sin(a)]); } return p.map(([x, y]) => [T[0] + x, T[1] + y]); };
  D(O, W.hatch(half(-1), { w: 8, alpha: .55, gap: 30 }), at('l03', 'metade') + .15, at('l03', 'outra') - .1);
  D(B, W.hatch(half(1), { w: 8, alpha: .55, gap: 30 }), at('l03', 'outra'), at('l03', 'deles') + .1);
  D(O, txt(T, 'você escolhe', 270, 1120, 48, { w: 7, mw: 420 }), at('l03', 'outra') - .1, at('l03', 'outra') + .75);
  D(B, txt(T, 'é da família', 810, 1120, 48, { w: 7, mw: 420 }), at('l03', 'deles') + .1, at('l03', 'lei') + .5);
  D(K, txt(T, 'sem testamento: a ordem da lei', 540, 1240, 50, { w: 7 }), S.l04 + .1, at('l04', 'lei') + .45);

  // ═════════ C · bens e contas
  D(K, txt(C, '2. BENS E CONTAS', 540, 400, 92, { w: 11 }), at('l05', 'segundo') - .1, at('l05', 'contas') + .35);
  D(O, L(C, 160, 440, 920, 444, w12), at('l05', 'contas') + .35, at('l05', 'contas') + .65);
  const row = (i) => 570 + i * 160;
  // ícones: moeda, casa, empresa, dívida
  const money = [Ci(C, 250, row(0), 56, w9), ...txt(C, 'R$', 250, row(0) + 20, 40, { w: 7 })];
  const house = [Po(C, [[190, row(1) - 5], [250, row(1) - 62], [310, row(1) - 5]], w9), Po(C, [[205, row(1) - 14], [205, row(1) + 55], [295, row(1) + 55], [295, row(1) - 14]], w9), Re(C, 233, row(1) + 8, 34, 47, { w: 6 })];
  const firm = [Re(C, 200, row(2) - 55, 100, 110, w9), ...[0, 1, 2].flatMap(j => [L(C, 218, row(2) - 30 + j * 30, 238, row(2) - 30 + j * 30, { w: 7 }), L(C, 262, row(2) - 30 + j * 30, 282, row(2) - 30 + j * 30, { w: 7 })])];
  const debt = [...doc(C, 205, row(3) - 60, 92, 118, w9), L(C, 224, row(3) + 8, 278, row(3) + 8, { w: 12, color: RED })];
  [['dinheiro', money, 'dinheiro'], ['imovei', house, 'imóveis'], ['empresa', firm, 'empresa'], ['divid', debt, 'dívidas']].forEach(([w, icon, label], i) => {
    const t0 = at('l06', w);
    D(K, icon, t0 - .3, t0 + .22, { minGap: .01, maxGap: .06 });
    D(i % 2 ? B : O, txt(C, label, 390, row(i) + 26, 66, { w: 8, align: 'left' }), t0 + .02, t0 + .55);
  });
  D(K, [Ci(C, 190, 1215, 40, w9), L(C, 220, 1244, 262, 1286, w12)], at('l06', 'sem'), at('l06', 'lista') + .2);
  D(K, txt(C, 'sem a lista, a família procura', 300, 1250, 48, { w: 7, align: 'left', mw: 680 }), at('l06', 'familia'), at('l06', 'dividir') + .3);

  // ═════════ D · seguro e previdência
  D(K, txt(P, '3. SEGURO DE VIDA', 540, 390, 88, { w: 11 }), at('l07', 'terceiro') - .1, at('l07', 'vida') + .15);
  D(K, txt(P, 'E PREVIDÊNCIA', 540, 500, 76, { w: 10 }), at('l07', 'vida') + .2, at('l07', 'previd') + .6);
  const um = [W.arc(P[0] + 540, P[1] + 700, 135, Math.PI, Math.PI * 2, w12), Po(P, [[405, 700], [450, 676], [495, 700], [540, 676], [585, 700], [630, 676], [675, 700]], w9), L(P, 540, 690, 540, 800, w9), W.arc(P[0] + 515, P[1] + 800, 25, 0, Math.PI, w9)];
  D(O, um, at('l07', 'previd') + .6, at('l07', 'previd') + 1.35);
  D(K, Re(P, 130, 880, 820, 160, w9), S.l08 - .05, at('l08', 'nome') - .1);
  D(K, txt(P, 'quem recebe:', 165, 978, 52, { w: 7, align: 'left' }), at('l08', 'nome') - .1, at('l08', 'quem') + .1);
  D(B, L(P, 560, 1000, 910, 1000, w9), at('l08', 'quem') + .1, at('l08', 'recebe') + .5);
  D(O, txt(P, 'seguro de vida não é herança', 540, 1140, 56, { w: 8 }), at('l08', 'seguro'), at('l08', 'heranca') + .55);
  D(B, Ci(P, 735, 960, 40, w9), at('l09', 'confira') - .2, at('l09', 'confira') + .35);
  D(B, txt(P, '?', 735, 988, 56, { w: 9 }), at('l09', 'confira') + .35, at('l09', 'confira') + .65);
  D(K, txt(P, 'o nome ainda é o certo?', 540, 1245, 58, { w: 8 }), at('l09', 'nome') - .1, at('l09', 'certo') + .4);

  // ═════════ F · fecho
  D(K, txt(F, 'não é pensar no pior.', 540, 390, 58, { w: 7 }), at('l10', 'deixar') - .15, at('l10', 'menos') - .55);
  D(O, txt(F, 'MENOS BRIGA', 540, 540, 104, { w: 13 }), at('l10', 'menos') - .5, at('l10', 'briga') + .2);
  D(B, txt(F, 'MENOS ESPERA', 540, 700, 104, { w: 13 }), at('l10', 'menos', 1) - .2, at('l10', 'espera') + .3);
  ['testamento', 'bens e contas', 'seguro e previdência'].forEach((s, i) => {
    const y = 835 + i * 92, t0 = S.l11 + i * .42;
    D(K, [Re(F, 200, y - 52, 56, 56, { w: 7 }), ...txt(F, s, 300, y, 50, { w: 7, align: 'left' })], t0 - .1, t0 + .4, { minGap: .01, maxGap: .05 });
  });
  D(O, txt(F, 'SIM ou NÃO?', 540, 1140, 80, { w: 11 }), at('l11', 'sim') - .5, at('l11', 'nao') + .2);
  tl.end();

  // ───────── fantasmas de aulas antigas
  const ghosts = [], g = mulberry(31);
  for (let i = 0; i < 34; i++) {
    const x = 120 + g() * 2500, y = 120 + g() * 6200, o = { w: 11, alpha: .05 + g() * .04, color: g() < .3 ? '#8aa0c8' : '#9aa0a8' }, k = g();
    if (k < .4) ghosts.push(W.circle(x, y, 30 + g() * 80, o)); else if (k < .7) ghosts.push(...W.arrow(x, y, x + (g() - .5) * 320, y + (g() - .5) * 200, o)); else ghosts.push(W.line(x, y, x + 120 + g() * 300, y + (g() - .5) * 60, o));
  }

  const board = new W.Board(tl, { W: 2900, H: 6720, ghosts });
  const mid = R => [R[0] + 540, R[1] + 960];
  const K0 = (t, R, z, e) => [t, ...mid(R), z, 0, e];
  const full = (t, e) => [t, 1465, 2510, .34, 0, e];
  const cam = new W.Camera([
    K0(0, A, 1.08), K0(1.3, A, 1.0, 'o'), K0(S.l02 - .75, A, 1.03, 'l'),
    K0(S.l02 + .1, T, 1.0, 'io'), K0(S.l05 - .75, T, 1.035, 'l'),
    K0(S.l05 + .1, C, 1.0, 'io'), K0(S.l07 - .75, C, 1.035, 'l'),
    K0(S.l07 + .1, P, 1.0, 'io'), K0(S.l10 - .7, P, 1.035, 'l'),
    full(S.l10 + .3, 'io'), full(S.l10 + 1.65, 'l'),
    K0(at('l10', 'deixar') - .1, F, 1.0, 'io'), K0(DUR, F, 1.03, 'l'),
  ]);
  for (const pen of [K, O, B]) board.objs.push({ draw: (ctx, t, c) => W.drawMarker(ctx, pen, W.penPose(pen, t, cam), c, t) });

  // ───────── legendas, cabeçalho e rodapé legal (tela)
  const subs = [];
  for (const l of lines) {
    const parts = l.leg.match(/[^.,:?]+[.,:?]?/g).map(s => s.trim()), chunks = [];
    for (const p of parts) { const last = chunks[chunks.length - 1]; if (last && (last + ' ' + p).length <= 62) chunks[chunks.length - 1] = last + ' ' + p; else chunks.push(p); }
    const total = chunks.join('').length; let t = S[l.id];
    for (const s of chunks) { const d = dur[l.id] * s.length / total; subs.push({ t0: t, t1: t + d, text: s }); t += d; }
  }
  subs.forEach((s, i) => { s.t1 = i + 1 < subs.length ? Math.min(subs[i + 1].t0, s.t1 + .7) : s.t1 + .8; });
  const wrap = (ctx, s, mw) => { const out = ['']; for (const w of s.split(' ')) { const tryl = (out[out.length - 1] + ' ' + w).trim(); if (ctx.measureText(tryl).width > mw && out[out.length - 1]) out.push(w); else out[out.length - 1] = tryl; } return out; };
  board.overlays.push({
    draw(ctx, t) {
      // faixa do cabeçalho
      const hg = ctx.createLinearGradient(0, 0, 0, 260); hg.addColorStop(0, 'rgba(20,19,17,.97)'); hg.addColorStop(.78, 'rgba(20,19,17,.94)'); hg.addColorStop(1, 'rgba(20,19,17,0)');
      ctx.fillStyle = hg; ctx.fillRect(0, 0, 1080, 260);
      ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.fillStyle = '#c9a45c'; ctx.font = '600 25px Inter, sans-serif';
      ctx.letterSpacing = '6px'; ctx.fillText('PARA A SUA FAMÍLIA', 80, 165); ctx.letterSpacing = '0px';
      ctx.textAlign = 'right'; ctx.fillStyle = '#cfc6b6'; ctx.font = '28px Georgia, serif'; ctx.fillText('@tiagoassessorxp', 1000, 165);
      ctx.fillStyle = '#2b2720'; ctx.fillRect(80, 205, 920, 3); ctx.fillStyle = '#c9a45c'; ctx.fillRect(80, 205, 920 * clamp(t / DUR), 3);
      // legenda da fala
      const s = subs.find(s => t >= s.t0 - .05 && t < s.t1);
      if (s) {
        ctx.font = '50px AD'; const ls = wrap(ctx, s.text, 860), w = Math.max(...ls.map(l => ctx.measureText(l).width)) + 80, h = ls.length * 62 + 38, y = 1360;
        ctx.shadowColor = 'rgba(30,25,15,.22)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 8;
        ctx.fillStyle = 'rgba(28,27,24,.94)'; ctx.beginPath(); ctx.roundRect(540 - w / 2, y, w, h, 24); ctx.fill(); ctx.shadowColor = 'transparent';
        ctx.fillStyle = '#c9a45c'; ctx.fillRect(540 - 34, y - 3, 68, 6);
        ctx.fillStyle = '#f6eedf'; ctx.textAlign = 'center'; ls.forEach((l, i) => ctx.fillText(l, 540, y + 50 + i * 62));
      }
      // cartão final
      const k = clamp((t - (S.l11 + .9)) / .5);
      if (k > 0) {
        ctx.globalAlpha = k; ctx.textAlign = 'center';
        ctx.fillStyle = '#23262c'; ctx.font = '500 44px Georgia, serif'; ctx.fillText('Tiago Acordi', 540, 1222);
        ctx.font = '600 21px Inter, sans-serif'; ctx.fillStyle = '#6d5a32'; ctx.fillText('Assessor Alta Renda da XP Investimentos · link na bio', 540, 1268);
        ctx.font = '22px Inter, sans-serif'; ctx.fillStyle = '#3b3d42';
        ctx.fillText('Conteúdo informativo. Não é recomendação de investimento.', 540, 1304);
        ctx.fillText('Fonte: Código Civil e Lei 15.040/2024.', 540, 1334);
        ctx.globalAlpha = 1;
      }
    },
  });

  const vo = lines.map(l => ({ t: +S[l.id].toFixed(3), type: 'vo', id: l.id }));
  const starts = Object.fromEntries(Object.entries(S).map(([k, v]) => [k, +v.toFixed(3)]));
  return {
    dur: DUR, ev: [...tl.ev, ...vo], cues: { S: starts, briga: at('l10', 'briga'), deixar: at('l10', 'deixar'), trava: at('l01', 'trava') }, subs,
    render: (ctx, t) => board.render(ctx, t, cam),
  };
}
