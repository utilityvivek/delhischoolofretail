# texsheet.py <name...>: the drawn screens, papers and labels on one sheet: work/tex.jpg
import os, sys; from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); h, w = 300, 2000; x = y = 0; S = Image.new('RGB', (w, h * 8), (120, 120, 120)); os.makedirs(R + '/work', exist_ok=True)
for f in sys.argv[1:]:
    i = Image.open(f'{R}/videos/scripts/three-d/kit/tex/{f}.png').convert('RGB'); i = i.resize((round(i.width * h / i.height), h))
    if x + i.width > w: x = 0; y += h + 6
    S.paste(i, (x, y)); x += i.width + 6
S.crop((0, 0, w, y + h)).save(R + '/work/tex.jpg', quality=88); print('look at work/tex.jpg')
