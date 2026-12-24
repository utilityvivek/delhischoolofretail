#!/usr/bin/env python3
"""autopages.py <slug>: brings every drawn page and screen that the finished edit asks for (shots named card*: paper; lapd, lapn: laptop screen)"""
import json, subprocess, sys
from pathlib import Path
T = Path(__file__).resolve().parent; s = sys.argv[1]; J = json.loads((T.parent / f'videos/public/lessons/{s}/lesson.json').read_text()); P = {}
for q in J['scenes'][0]['shots']:
    if q['shot'].startswith(('card', 'lap')): P.setdefault(q['shot'], []); [P[q['shot']].append(i['n']) for i in q['items'] if i['k'] == 'paper' and i['n'] not in P[q['shot']]]
for n, t in P.items(): subprocess.run([sys.executable, str(T / ('addscr.py' if n.startswith('lap') else 'addpages.py')), s, n] + ([n] if n.startswith('lap') else []) + t, check=True)
