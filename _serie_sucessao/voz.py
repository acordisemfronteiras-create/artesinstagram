"""Narração (Kokoro pm_santa, ferramenta do Opuscar) + tempo de cada palavra. Rode dentro da pasta do episódio:
~/lemo-opuscar/.venv/bin/python ../_serie_sucessao/voz.py"""
import json, subprocess, sys
from pathlib import Path
from faster_whisper import WhisperModel
subprocess.run([sys.executable, str(Path.home() / 'lemo-opuscar/core/tts/tts.py'), 'lines.json', 'voz'], check=True)
m = WhisperModel('small', compute_type='int8'); W = {}
for l in json.load(open('lines.json')):
    seg, _ = m.transcribe(f"voz/{l['id']}.wav", language='pt', word_timestamps=True)
    W[l['id']] = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in seg for w in s.words]
    print(l['id'], ' '.join(w[0] for w in W[l['id']]))
json.dump(W, open('voz/words.json', 'w'), ensure_ascii=False)
