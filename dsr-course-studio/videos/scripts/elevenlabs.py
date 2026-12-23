#!/usr/bin/env python3
"""Orders a lesson's voices, effects and music straight from the ElevenLabs API (no Flows).

  python3 scripts/elevenlabs.py <slug> [name ...]      # only these names; default: everything not there yet

Reads public/lessons/<slug>/order.json: {"takes": {name: {"voice": id, "text": "..."}}, "sfx": {name: {"text", "seconds", "loop"?}},
"music": {name: {"text", "seconds"}}}. A file that exists is never ordered again and a failed order is never repeated by itself:
every order costs credits. Speech also writes <name>.words.json with exact word times. The key is added by the network proxy."""
import base64, json, re, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
API = 'https://api.elevenlabs.io/v1'
d = Path(__file__).resolve().parent.parent / 'public/lessons' / sys.argv[1]; order = json.loads((d / 'order.json').read_text()); only = set(sys.argv[2:])

def post(path, body):
    q = urllib.request.Request(API + path, json.dumps(body).encode(), {'Content-Type': 'application/json'})
    with urllib.request.urlopen(q, timeout=400) as r: return r.read(), dict(r.headers)
def words(al):
    out, cur = [], None
    for c, a, b in zip(al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']):
        if c.isspace(): cur = None; continue
        if cur is None: cur = dict(text='', type='word', start=round(a, 3), end=b); out.append(cur)
        cur['text'] += c; cur['end'] = round(b, 3)
    return out
def make(job):
    kind, name, o = job; f = d / kind / f'{name}.mp3'; f.parent.mkdir(exist_ok=True); t = time.time()
    if f.exists(): return f'{kind}/{name}: already there'
    try:
        if kind == 'takes':
            r, h = post(f"/text-to-speech/{o['voice']}/with-timestamps?output_format=mp3_44100_128", dict(text=o['text'], model_id='eleven_v4')); r = json.loads(r)
            (d / kind / f'{name}.words.json').write_text(json.dumps(words(r['alignment']), ensure_ascii=False)); f.write_bytes(base64.b64decode(r['audio_base64']))
        elif kind == 'sfx':
            r, h = post('/sound-generation', dict(text=o['text'], duration_seconds=o['seconds'], loop=o.get('loop', False), model_id='eleven_text_to_sound_v3')); f.write_bytes(r)
        else:
            r, h = post('/music', dict(prompt=o['text'], music_length_ms=int(o['seconds'] * 1000), force_instrumental=True, model_id='music_v2_5')); f.write_bytes(r)
        cost = next((v for k, v in h.items() if k.lower() in ('character-cost', 'x-character-count', 'song-cost')), '?')
        return f'{kind}/{name}: {f.stat().st_size // 1024} KB in {time.time() - t:.0f} s, credits {cost}'
    except urllib.error.HTTPError as e: return f'{kind}/{name}: FAILED HTTP {e.code} {e.read()[:300].decode(errors="replace")}'
    except Exception as e: return f'{kind}/{name}: FAILED {type(e).__name__} {e} (it may still have been charged)'
jobs = [(k, n, o) for k in ('takes', 'sfx', 'music') for n, o in order.get(k, {}).items() if not only or n in only]
with ThreadPoolExecutor(3) as ex:
    for line in ex.map(make, jobs): print(line, flush=True)
