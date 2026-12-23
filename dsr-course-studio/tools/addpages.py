#!/usr/bin/env python3
"""addpages.py <slug> <shot name> <tex names...>: a sheet for a lesson without any rendering: the blank paper (with Neha's pen hand) and its drawn pages (1000 x 1040, from kit/tex).
In the edit: dict(k='paper', n='page name', on=cue, off=cue) in a shot with this name; thing('pen', ...) works as always."""
import shutil, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; slug, name, *tex = sys.argv[1:]; d = R / 'videos/shots' / slug / name; d.mkdir(parents=True, exist_ok=True); [shutil.copy(f, d / f.name) for f in (R / 'videos/shots/common/sheet').iterdir()]
for n in tex: Image.open(R / f'videos/scripts/three-d/kit/tex/{n}.png').convert('RGB').save(d / f'{n}.webp', quality=93)
(d / 'done').touch(); (d / 'soft').touch(); print(name, len(tex), 'pages')
