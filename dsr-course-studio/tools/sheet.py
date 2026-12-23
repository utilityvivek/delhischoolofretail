# sheet.py <out> <columns> <folder> <name...>  |  sheet.py <out> <columns> '<files*.png>': pictures side by side on one sheet
import glob, os, sys; from PIL import Image
o, c, *n = sys.argv[1:]; c = int(c); F = sorted(glob.glob(n[0])) if len(n) == 1 and '*' in n[0] else [f'{n[0]}/{x}.png' for x in n[1:]]; F = [f for f in F if os.path.exists(f)]; W, H = (640, 360) if c < 4 else (480, 270); S = Image.new('RGB', (c * W, ((len(F) - 1) // c + 1) * H))
for i, f in enumerate(F): S.paste(Image.open(f).convert('RGB').resize((W, H)), (i % c * W, i // c * H))
S.save(o, quality=86); print(len(F), 'pictures on', o)
