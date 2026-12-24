#!/usr/bin/env python3
"""addscr.py <slug> <shot name> <lapd|lapn> <tex names...>: the laptop close-up for a lesson without any rendering: the photographed blank screen and the drawn screens (1200 x 750, from kit/tex).
In the edit: dict(k='paper', n='screen name', on=cue, off=cue, size=[1200, 750])"""
import shutil, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; slug, name, base, *tex = sys.argv[1:]; d = R / 'videos/shots' / slug / name; d.mkdir(parents=True, exist_ok=True); [shutil.copy(f, d / f.name) for f in (R / 'videos/shots/common' / base).iterdir()]
for n in tex: Image.open(R / f'videos/scripts/three-d/kit/tex/{n}.png').convert('RGB').save(d / f'{n}.webp', quality=93)
(d / 'done').touch(); (d / 'soft').touch(); print(name, len(tex), 'screens')
