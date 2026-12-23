// Base das séries de investimentos (renda fixa, FIIs, previdência): mesmo quadro da série Sucessão.
// ep.js é só dado: { serie, n, total, fonte, cam, items: { l01: [...] }, beats: [[som, fala, atraso, ganho]] }
import * as W from './wb.js';
import { clamp, mulberry } from '/core/lib.js';
import EP from './ep.js';

export const INKB = '#23262c', GOLD = '#a8772a', BLUE = '#2a5cb3', RED = '#b4433a';
const ORIGEM = { A: [200, 200], B: [1650, 200], C: [200, 2350], D: [1650, 2350], F: [925, 4600] };

// Distribui os itens de cada fala ao longo da duração dela, na ordem em que aparecem.
function desenhar({ S, dur, D, K, O, B, reg }, lines) {
  const pens = { K, O, B };
  const fs = lines.filter(l => EP.cam[l.id] === 'F');
  let livre = 0;
  for (const l of lines) {
    const items = EP.items[l.id]; if (!items || !items.length) continue;
    const R = reg(EP.cam[l.id]);
    let a = S[l.id] + .06, b = S[l.id] + dur[l.id] - .08;
    if (EP.cam[l.id] === 'F' && l.id === fs[0].id) { a = S[l.id] + 2.4; b = Math.max(b, a + 1.6); }
    a = Math.max(a, livre + .02); b = Math.max(b, a + .9);
    const feitos = items.map(([k, ...p]) => {
      let c, sh, w, o;
      if (k === 't') { const [s, y, hh, cor, op = {}] = p; c = cor; o = op; sh = R.txt(s, o.x ?? 540, y, hh, { w: o.w ?? Math.max(6, hh / 8), ...o }); w = s.length + 4; }
      else if (k === 'i') { const [nome, x, y, sc, cor] = p; c = cor; sh = R.ic[nome](x, y, sc); w = 11; }
      else if (k === 'l') { const [x0, y0, x1, y1, cor] = p; c = cor; sh = [R.L(x0, y0, x1, y1)]; w = 4; }
      else if (k === 'a') { const [x0, y0, x1, y1, cor] = p; c = cor; sh = R.Seta(x0, y0, x1, y1); w = 5; }
      else if (k === 'r') { const [x, y, ww, hh, cor] = p; c = cor; sh = R.Re(x, y, ww, hh); w = 7; }
      else if (k === 'h') { const [x, y, ww, hh, cor] = p; c = cor; sh = R.Hach([[x, y], [x + ww, y], [x + ww, y + hh], [x, y + hh]], { w: 8, alpha: .5, gap: 24 }); w = 6; }
      else throw new Error('item desconhecido ' + k);
      return { c, sh: [sh].flat(), w };
    });
    const total = feitos.reduce((s, f) => s + f.w, 0); let t = a;
    for (const f of feitos) { const d = (b - a) * f.w / total; D(pens[f.c], f.sh, t, t + d); t += d; }
    livre = b;
  }
}

export async function build() {
  await W.loadFont('tech', new URL('EMSTech-ptbr.json', import.meta.url).href);
  const lines = await (await fetch('lines.json')).json();
  const dur = await (await fetch('voz/dur.json')).json();
  const words = await (await fetch('voz/words.json')).json();

  // linha do tempo: folga maior quando a câmera muda de região
  const S = {}; let acc = .4, prev = null;
  for (const l of lines) { const r = EP.cam[l.id]; if (prev) acc += r === prev ? .32 : .8; prev = r; S[l.id] = acc; acc += dur[l.id]; }
  const DUR = +(acc + 3.2).toFixed(2);
  const norm = s => s.normalize('NFD').replace(/[^a-zA-Z0-9]/g, '').toLowerCase();
  const at = (id, w, k = 0) => { let n = 0; for (const x of words[id]) if (norm(x[0]).startsWith(norm(w)) && n++ === k) return S[id] + x[1]; throw new Error(`palavra ${w} não está em ${id}: ${words[id].map(x => x[0]).join(' ')}`); };

  const tl = new W.Timeline();
  const K = new W.Pen('black', INKB, { park: [1500, 1900] });
  const O = new W.Pen('orange', GOLD, { park: [1550, 1500] });
  const B = new W.Pen('blue', BLUE, { park: [-420, 1900] });
  const D = (pen, shapes, a, b, o = {}) => tl.draw(pen, shapes, a, { by: b, minGap: .01, maxGap: .12, ...o });

  // primitivas em coordenadas da região (cada região é uma tela 1080x1920)
  const reg = name => {
    const R = ORIGEM[name];
    const txt = (s, x, y, h, o = {}) => {
      const mw = o.mw ?? 940; let g = W.text(s, 0, 0, { h, ...o });
      const box = l => l.reduce((b, s) => [Math.min(b[0], s.box[0]), Math.max(b[1], s.box[2])], [1e9, -1e9]);
      let [x0, x1] = box(g); if (x1 - x0 > mw) h *= mw / (x1 - x0);
      g = W.text(s, 0, 0, { h, ...o }); [x0, x1] = box(g);
      return W.text(s, o.align === 'left' ? R[0] + x - x0 : R[0] + x - (x0 + x1) / 2, R[1] + y, { h, ...o });
    };
    const w9 = { w: 9 };
    const L = (x0, y0, x1, y1, o = w9) => W.line(R[0] + x0, R[1] + y0, R[0] + x1, R[1] + y1, o);
    const Ci = (x, y, r, o = w9) => W.circle(R[0] + x, R[1] + y, r, o);
    const Re = (x, y, w, h, o = w9) => W.rect(R[0] + x, R[1] + y, w, h, o);
    const RR = (x, y, w, h, r = 24, o = w9) => W.roundRect(R[0] + x, R[1] + y, w, h, r, o);
    const Po = (pts, o = w9) => W.poly(pts.map(([x, y]) => [R[0] + x, R[1] + y]), o);
    const Ar = (x, y, r, a0, a1, o = w9) => W.arc(R[0] + x, R[1] + y, r, a0, a1, o);
    const Seta = (x0, y0, x1, y1, o = w9) => W.arrow(R[0] + x0, R[1] + y0, R[0] + x1, R[1] + y1, o);
    const Hach = (pts, o) => W.hatch(pts.map(([x, y]) => [R[0] + x, R[1] + y]), o);
    // ícones: (x, y) é o centro; s é a escala (1 = ~110 px)
    const ic = {
      pessoa: (x, y, s = 1, o = w9) => [Ci(x, y - 34 * s, 24 * s, o), Ar(x, y + 52 * s, 46 * s, Math.PI, Math.PI * 2, o)],
      casa: (x, y, s = 1) => [Po([[x - 60 * s, y - 5 * s], [x, y - 62 * s], [x + 60 * s, y - 5 * s]]), Po([[x - 45 * s, y - 14 * s], [x - 45 * s, y + 55 * s], [x + 45 * s, y + 55 * s], [x + 45 * s, y - 14 * s]]), Re(x - 17 * s, y + 8 * s, 34 * s, 47 * s, { w: 6 })],
      moeda: (x, y, s = 1) => [Ci(x, y, 56 * s), ...txt('R$', x, y + 20 * s, 40 * s, { w: 7 })],
      predio: (x, y, s = 1) => [Re(x - 50 * s, y - 55 * s, 100 * s, 110 * s), ...[0, 1, 2].flatMap(j => [L(x - 32 * s, y + (j * 30 - 30) * s, x - 12 * s, y + (j * 30 - 30) * s, { w: 7 }), L(x + 12 * s, y + (j * 30 - 30) * s, x + 32 * s, y + (j * 30 - 30) * s, { w: 7 })])],
      folha: (x, y, s = 1) => [Po([[x - 46 * s, y - 60 * s], [x + 24 * s, y - 60 * s], [x + 46 * s, y - 38 * s], [x + 46 * s, y + 60 * s], [x - 46 * s, y + 60 * s], [x - 46 * s, y - 60 * s]]), Po([[x + 24 * s, y - 60 * s], [x + 24 * s, y - 38 * s], [x + 46 * s, y - 38 * s]], { w: 6 })],
      linhas: (x, y, s = 1) => [-20, 6, 32].map(d => L(x - 28 * s, y + d * s, x + 28 * s, y + d * s, { w: 6 })),
      relogio: (x, y, s = 1) => [Ci(x, y, 90 * s, { w: 12 }), L(x, y, x, y - 58 * s, { w: 11 }), L(x, y, x + 40 * s, y + 18 * s, { w: 11 })],
      banco: (x, y, s = 1) => [Po([[x - 70 * s, y - 30 * s], [x, y - 72 * s], [x + 70 * s, y - 30 * s], [x - 70 * s, y - 30 * s]]), ...[-45, -15, 15, 45].map(d => L(x + d * s, y - 18 * s, x + d * s, y + 40 * s)), L(x - 66 * s, y + 52 * s, x + 66 * s, y + 52 * s), L(x - 76 * s, y + 68 * s, x + 76 * s, y + 68 * s)],
      planta: (x, y, s = 1) => [L(x, y + 70 * s, x, y - 62 * s), ...[-36, -4, 28].flatMap(d => [Po([[x, y + (d + 26) * s], [x - 34 * s, y + (d + 4) * s], [x - 40 * s, y + (d - 22) * s]], { w: 8 }), Po([[x, y + (d + 26) * s], [x + 34 * s, y + (d + 4) * s], [x + 40 * s, y + (d - 22) * s]], { w: 8 })])],
      escudo: (x, y, s = 1) => [Po([[x, y - 70 * s], [x + 58 * s, y - 46 * s], [x + 50 * s, y + 20 * s], [x, y + 72 * s], [x - 50 * s, y + 20 * s], [x - 58 * s, y - 46 * s], [x, y - 70 * s]], { w: 11 }), Po([[x - 24 * s, y - 4 * s], [x - 4 * s, y + 20 * s], [x + 30 * s, y - 24 * s]], { w: 11 })],
      calendario: (x, y, s = 1) => [Re(x - 62 * s, y - 50 * s, 124 * s, 112 * s), L(x - 62 * s, y - 20 * s, x + 62 * s, y - 20 * s), L(x - 32 * s, y - 66 * s, x - 32 * s, y - 38 * s), L(x + 32 * s, y - 66 * s, x + 32 * s, y - 38 * s), ...[4, 36].flatMap(j => [-34, 0, 34].map(i => Ci(x + i * s, y + j * s, 4 * s, { w: 8 })))],
      barras: (x, y, s = 1) => [L(x - 75 * s, y + 60 * s, x + 75 * s, y + 60 * s), Re(x - 60 * s, y + 10 * s, 30 * s, 50 * s), Re(x - 15 * s, y - 20 * s, 30 * s, 80 * s), Re(x + 30 * s, y - 55 * s, 30 * s, 115 * s)],
      ok: (x, y, s = 1) => [Po([[x - 40 * s, y], [x - 10 * s, y + 32 * s], [x + 46 * s, y - 36 * s]], { w: 14 })],
      xis: (x, y, s = 1) => [L(x - 34 * s, y - 34 * s, x + 34 * s, y + 34 * s, { w: 13 }), L(x + 34 * s, y - 34 * s, x - 34 * s, y + 34 * s, { w: 13 })],
      alerta: (x, y, s = 1) => [Po([[x, y - 62 * s], [x + 68 * s, y + 52 * s], [x - 68 * s, y + 52 * s], [x, y - 62 * s]], { w: 11 }), L(x, y - 22 * s, x, y + 16 * s, { w: 12 }), Ci(x, y + 35 * s, 3 * s, { w: 11 })],
      escudo_vazio: (x, y, s = 1) => [Po([[x, y - 70 * s], [x + 58 * s, y - 46 * s], [x + 50 * s, y + 20 * s], [x, y + 72 * s], [x - 50 * s, y + 20 * s], [x - 58 * s, y - 46 * s], [x, y - 70 * s]], { w: 11 })],
      balanca: (x, y, s = 1) => [L(x, y - 80 * s, x, y + 70 * s), L(x - 45 * s, y + 70 * s, x + 45 * s, y + 70 * s), L(x - 85 * s, y - 58 * s, x + 85 * s, y - 58 * s), ...[-85, 85].flatMap(d => [Po([[x + (d - 36) * s, y + 5 * s], [x + d * s, y - 58 * s], [x + (d + 36) * s, y + 5 * s]], { w: 6 }), Ar(x + d * s, y + 5 * s, 36 * s, 0, Math.PI, { w: 7 })])],
    };
    return { txt, L, Ci, Re, RR, Po, Ar, Seta, Hach, ic };
  };

  const h = { S, at, D, K, O, B, reg, W, INKB, GOLD, BLUE, RED, dur };
  desenhar(h, lines);
  tl.end();

  // fantasmas de aulas antigas
  const ghosts = [], g = mulberry(30 + EP.n);
  for (let i = 0; i < 34; i++) {
    const x = 120 + g() * 2500, y = 120 + g() * 6200, o = { w: 11, alpha: .05 + g() * .04, color: g() < .3 ? '#8aa0c8' : '#9aa0a8' }, k = g();
    if (k < .4) ghosts.push(W.circle(x, y, 30 + g() * 80, o)); else if (k < .7) ghosts.push(...W.arrow(x, y, x + (g() - .5) * 320, y + (g() - .5) * 200, o)); else ghosts.push(W.line(x, y, x + 120 + g() * 300, y + (g() - .5) * 60, o));
  }
  const board = new W.Board(tl, { W: 2900, H: 6720, ghosts });

  // câmera: anda quando a fala muda de região; antes do fecho (F) mostra o quadro inteiro
  const K0 = (t, r, z, e) => [t, ORIGEM[r][0] + 540, ORIGEM[r][1] + 960, z, 0, e];
  const keys = [K0(0, 'A', 1.07), K0(1.3, 'A', 1.0, 'o')];
  let cur = 'A', fecho = null; const trocas = [];
  for (const l of lines) {
    const r = EP.cam[l.id]; if (r === cur) continue;
    const t = S[l.id];
    if (r === 'F') {
      fecho = t;
      keys.push(K0(t - .7, cur, 1.035, 'l'), [t + .3, 1465, 2510, .34, 0, 'io'], [t + 1.55, 1465, 2510, .34, 0, 'l'], K0(t + 2.35, 'F', 1.0, 'io'));
    } else keys.push(K0(t - .75, cur, 1.035, 'l'), K0(t + .1, r, 1.0, 'io'));
    trocas.push(t); cur = r;
  }
  keys.push(K0(DUR, cur, 1.03, 'l'));
  const cam = new W.Camera(keys);
  if (!location.search.includes('capa')) for (const pen of [K, O, B]) board.objs.push({ draw: (ctx, t, c) => W.drawMarker(ctx, pen, W.penPose(pen, t, cam), c, t) });

  // legendas, cabeçalho e rodapé legal (tela)
  const subs = [];
  for (const l of lines) {
    const parts = l.leg.split(/(?<=[.:;?!]|,(?!\d))\s+/), chunks = [];
    for (const p of parts) { const last = chunks[chunks.length - 1]; if (last && (last + ' ' + p).length <= 62) chunks[chunks.length - 1] = last + ' ' + p; else chunks.push(p); }
    const total = chunks.join('').length; let t = S[l.id];
    for (const s of chunks) { const d = dur[l.id] * s.length / total; subs.push({ t0: t, t1: t + d, text: s }); t += d; }
  }
  subs.forEach((s, i) => { s.t1 = i + 1 < subs.length ? Math.min(subs[i + 1].t0, s.t1 + .7) : s.t1 + .8; });
  const wrap = (ctx, s, mw) => { const out = ['']; for (const w of s.split(' ')) { const tryl = (out[out.length - 1] + ' ' + w).trim(); if (ctx.measureText(tryl).width > mw && out[out.length - 1]) out.push(w); else out[out.length - 1] = tryl; } return out; };
  const ult = lines[lines.length - 1].id;
  board.overlays.push({
    draw(ctx, t) {
      const hg = ctx.createLinearGradient(0, 0, 0, 260); hg.addColorStop(0, 'rgba(20,19,17,.97)'); hg.addColorStop(.78, 'rgba(20,19,17,.94)'); hg.addColorStop(1, 'rgba(20,19,17,0)');
      ctx.fillStyle = hg; ctx.fillRect(0, 0, 1080, 260);
      ctx.textBaseline = 'middle'; ctx.textAlign = 'left'; ctx.fillStyle = '#c9a45c'; ctx.font = '600 25px Inter, sans-serif';
      ctx.letterSpacing = '6px'; ctx.fillText(`${EP.serie} · ${EP.n} DE ${EP.total}`, 80, 165); ctx.letterSpacing = '0px';
      ctx.textAlign = 'right'; ctx.fillStyle = '#cfc6b6'; ctx.font = '28px Georgia, serif'; ctx.fillText('@tiagoassessorxp', 1000, 165);
      ctx.fillStyle = '#2b2720'; ctx.fillRect(80, 205, 920, 3); ctx.fillStyle = '#c9a45c'; ctx.fillRect(80, 205, 920 * clamp(t / DUR), 3);
      const s = subs.find(s => t >= s.t0 - .05 && t < s.t1);
      if (s) {
        ctx.font = '50px AD'; const ls = wrap(ctx, s.text, 860), w = Math.max(...ls.map(l => ctx.measureText(l).width)) + 80, hh = ls.length * 62 + 38, y = 1360;
        ctx.shadowColor = 'rgba(30,25,15,.22)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 8;
        ctx.fillStyle = 'rgba(28,27,24,.94)'; ctx.beginPath(); ctx.roundRect(540 - w / 2, y, w, hh, 24); ctx.fill(); ctx.shadowColor = 'transparent';
        ctx.fillStyle = '#c9a45c'; ctx.fillRect(540 - 34, y - 3, 68, 6);
        ctx.fillStyle = '#f6eedf'; ctx.textAlign = 'center'; ls.forEach((l, i) => ctx.fillText(l, 540, y + 50 + i * 62));
      }
      const k = clamp((t - (S[ult] + .9)) / .5);
      if (k > 0) {
        ctx.globalAlpha = k; ctx.textAlign = 'center';
        ctx.fillStyle = '#23262c'; ctx.font = '500 44px Georgia, serif'; ctx.fillText('Tiago Acordi', 540, 1222);
        ctx.font = '600 21px Inter, sans-serif'; ctx.fillStyle = '#6d5a32'; ctx.fillText('Assessor Alta Renda da XP Investimentos · link na bio', 540, 1268);
        ctx.font = '22px Inter, sans-serif'; ctx.fillStyle = '#3b3d42';
        ctx.fillText('Conteúdo informativo. Não é recomendação de investimento.', 540, 1304);
        ctx.fillText(EP.fonte, 540, 1334);
        ctx.globalAlpha = 1;
      }
    },
  });

  // um efeito por batida: passagem a cada troca de região, mais os do episódio
  const beats = trocas.map(t => ['passagem', t - .72, -12]).concat([['sucesso', fecho + 2.3, -14], ['toque', S[ult] + .05, -14]], (EP.beats ?? []).map(([n, id, dt, g]) => [n, S[id] + dt, g]));
  const vo = lines.map(l => ({ t: +S[l.id].toFixed(3), type: 'vo', id: l.id }));
  const starts = Object.fromEntries(Object.entries(S).map(([k, v]) => [k, +v.toFixed(3)]));
  return { dur: DUR, ev: [...tl.ev, ...vo], cues: { S: starts, beats, fecho }, subs, render: (ctx, t) => board.render(ctx, t, cam) };
}
