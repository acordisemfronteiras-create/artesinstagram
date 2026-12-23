"""Som do Reels: narração (Kokoro pm_santa), um efeito do earshot por batida e
trilha baixa do kit. Gera mix.wav; depois o ffmpeg normaliza e junta ao vídeo (ver fim do arquivo).
Sem ruído de pincel: o Tiago achou chato (23/12/2026).
Uso: ~/lemo-opuscar/.venv/bin/python mix.py"""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf, soxr
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.home() / 'lemo-opuscar'))
sys.path.insert(0, str(HERE.parent / '_kit_reels'))
from core.audio.sfx import SR, bp, add, compress, limit
import som

ev = json.load(open(HERE / 'events.json')); E = ev['ev']; DUR = ev['dur']
C = next(e for e in E if e['type'] == 'cues'); S = C['S']
NS = int((DUR + 1) * SR); rng = np.random.default_rng(11)
db = lambda x: 10 ** (x / 20)
vo, fx, mus = (np.zeros((NS, 2), np.float32) for _ in range(3))

def put(buf, x, t, g=1.):
    if 0 <= t < DUR: add(buf, np.asarray(x, np.float32), t, g, 0.)

for l in json.load(open(HERE / 'lines.json')):
    y, sr = sf.read(HERE / 'voz' / (l['id'] + '.wav'))
    y = soxr.resample(y.astype(np.float32), sr, SR); i = int(S[l['id']] * SR); vo[i:i + len(y), 0] += y
m = vo[:, 0]; m = compress(m / (np.abs(m).max() + 1e-9) * .8, thr=.2, ratio=3.0, att=.004, rel=.1)
vo[:, 0] = m; vo[:, 1] = m

# um efeito por batida: (arquivo, instante, ganho em dB em relação à voz)
BEATS = [('cadeado', C['trava'] + .42, -11), ('passagem', S['l02'] - .75, -12), ('papel', S['l02'] - .05, -10),
         ('passagem', S['l05'] - .75, -12), ('moedas', S['l06'] + .45, -15), ('passagem', S['l07'] - .75, -12),
         ('toque', S['l08'] + .65, -13), ('passagem', S['l10'] - .7, -12), ('sucesso', C['briga'] - .1, -13),
         ('toque', S['l11'] + 2.55, -12)]
for name, t, g in BEATS:
    y, sr = sf.read(HERE / 'sfx' / (name + '.wav'), always_2d=True)
    y = soxr.resample(y.astype(np.float32).mean(1), sr, SR); y = y / (np.abs(y).max() + 1e-9)
    put(fx, y, max(0, t), .8 * db(g + 6))
t = som.trilha(DUR, bpm=80); t = soxr.resample(t.astype(np.float32), som.SR, SR) if som.SR != SR else t
mus[:len(t), 0] = t[:NS]; mus[:len(t), 1] = t[:NS]

rms = lambda x: float(np.sqrt(np.mean(x[np.abs(x).max(1) > 1e-4] ** 2)))
r = rms(vo)
mix = vo + mus * (r / rms(mus)) * db(-17) + fx
mix = np.stack([limit(mix[:, c], .95) for c in range(2)], 1)
sf.write(HERE / 'mix.wav', mix[:int(DUR * SR)].astype(np.float32), SR)
print('mix ok', round(DUR, 2))
