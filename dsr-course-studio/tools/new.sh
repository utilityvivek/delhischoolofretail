#!/bin/bash
# new.sh <slug> <kit name> "<Title>" "<Course>" ["<Category>"]: starts a lesson, with every file it needs. Never overwrites one that exists.
#   e.g. bash tools/new.sh the-angry-customer dcr1 "The Angry Customer" "Difficult Customers and Returns" "Operations"
ROOT=$(cd "$(dirname "$0")/.." && pwd); [ $# -lt 4 ] && { sed -n 2,3p "$0"; exit 1; }
python3 - "$ROOT" "$1" "$2" "$3" "$4" "${5:-Operations}" <<'PY'
import sys; from pathlib import Path
R, slug, kit, title, course, cat = sys.argv[1:]; R = Path(R); K = R / 'videos/scripts/three-d/kit'
def new(p, t): print('exists already:' if p.exists() else 'new:', p.relative_to(R)); p.exists() or (p.parent.mkdir(parents=True, exist_ok=True), p.write_text(t))
new(R / f'lessons/{kit}.py', f'''#!/usr/bin/env python3
# {course}: {title}
# The story in two lines: ...
from lessonkit import *
SLUG = '{slug}'
N1, N2, N3 = [V('narrator', None, 'narrator' + s) for s in ('', '2', '3')]   # one take per part of the story
R1 = V('ritu', 'Ritu', 'ritu')
lines = [
 N1('a1', 'यह लाइन, Devanagari में लिखिए।', 'Yeh line, Roman mein likhiye.', .9),
 R1('r1', 'सर, यह मेरी लाइन है।', 'Sir, yeh meri line hai.', 1.0),
]
VO = {{"narrator": "FmBhnvP58BK0vz65OOj7", "ritu": "u85ZUJcrmMUUrog2JcvZ"}}   # voices: docs/3-CHARACTERS.md
TAG = {{'a1': '[calm] ', 'r1': '[serious] '}}   # only calm, confident, warmly, serious
record(SLUG, lines, VO, TAG)
RI = lambda *m, **k: who_('ritu', *m, **k)
SHOTS = [
 shot({{'at': 'a1'}}, 'myshot', (1, 1.05), '50% 45%'),
 shot(A('r1', pad=-.5), 'ritu', (1, 1.05), '50% 42%', [RI((far('r1'), 'calm'))]),
]
scenes = [{{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}}]
spec = {{"tempo": {{k: 1.05 for k in ('narrator', 'narrator2', 'narrator3')}}, "lesson": {{"title": "{title}", "course": "{cat}", "lessonLabel": "{course}", "tail": 3.0, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{{SLUG}}/mix.mp3", "musicVolume": 1}}, "voices": {{"narrator": "Viraj", "Ritu": "Shivani", "ids": VO}}, "lines": lines, "scenes": scenes}}
save(SLUG, spec)
''')
head = (K / 'sup1.py').read_text().split('\n'); i = next(n for n, l in enumerate(head) if l.startswith('LOOK[')); h = '\n'.join(head[1:i]).replace("SLUG = 'friend-to-supervisor'", f"SLUG = '{slug}'")
new(K / f'{kit}.py', f'# {course}, "{title}": every shot.   python {kit}.py <draft|full> <threads> <shot> [parts]\n{h}\n' + '''# ---- people: one function per camera set-up
def myshot(): # Ritu at the counter
    s = S_(); back(poster=-1.75); studio((0, 0, 1.1), 1.1); a = person('ritu', (.05, 0, 0), 2); look((0, -8.8, 1.38), (.05, 0, .94), 59, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, True, ('calm', 'sad', 'worry', 'warm', 'smile')); s.run(ONLY)
{f.__name__: f for f in (myshot,)}[ID]()
''')
t = (K / 'tex-friend-to-supervisor.mjs').read_text().split('\n'); end = (K / 'tex-friend-to-supervisor.mjs').read_text(); end = end[end.index('// draw'):] if '// draw' in end else ''
new(K / f'tex-{slug}.mjs', f'// everything the camera reads in "{title}"\n' + '\n'.join(t[1:4]) + "\nconst G='#2E9B57',R='#D9452F',L='#CDF85A';\n" + '''// shot(name, html, width, height): big, simple, three facts at most
shot('my_paper',`<div style="width:900px;height:900px;background:#FBFAF6;padding:70px"><h1 style="font-size:92px;font-weight:800">Heading</h1></div>`,900,900);
let q=0; await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage(); while(q<jobs.length) await jobs[q++](p)})); await b.close(); console.log(jobs.length,'pictures');
''')
new(R / f'videos/scripts/scores/{slug}.py', f'''#!/usr/bin/env python3
"""Sound for "{title}". Music and effects: ElevenLabs."""
from mixkit import Mix
m = Mix('{slug}', 3.0, shared=('close-and-tally', 'returns-without-a-fight', 'mrp-rounding-discounts', 'cards-split-refunds', 'cash-and-suspect-notes', 'trust-your-own-screen', 'same-order-every-bill', 'open-the-counter', 'first-customer', 'shelf-ready', 'billing-counter', 'speak-up', 'pay-slip'))
S, E, W, bed, hit, tune = m.S, m.E, m.W, m.bed, m.hit, m.tune   # start of a line, end of a line, a word; room sound, effect, music
bed('store', 2.2, m.total - 3., -50); hit('whoosh', .1, -27)
# tune('worry', .15, S('r1', -.7), -24, fin=.3, fout=.9)
print('peak', m.write(), 'dB; length', round(m.total, 2), 's;', len(m.log), 'sounds')
''')
PY
