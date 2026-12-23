# cctv.py <shot folder>: the picture of the queue again, as a security recording (cam), and with the man marked (mark)
import json, sys, numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
d = Path(sys.argv[1]); im = Image.open(d / 'bg.webp').convert('RGB'); W, H = im.size; g = np.asarray(im.convert('L')).astype(float); g = np.clip((g - 118) * 1.12 + 112, 0, 255); y, x = np.mgrid[0:H, 0:W]; r = np.hypot((x - W / 2) / W, (y - H / 2) / H); g *= 1.08 - .75 * r ** 2 * 1.6
g += np.random.RandomState(3).normal(0, 7, g.shape); g[::3] *= .90; a = np.stack([g * .93, g * 1.0, g * .97], 2); cam = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)); D = ImageDraw.Draw(cam); k = W / 1920
fp = Path(__file__).resolve().parents[3] / 'public/fonts/BricolageGrotesque.ttf'
F = ImageFont.truetype(str(fp), int(50 * k)); F.set_variation_by_axes([v['default'] if v['name'] != b'Weight' else 700 for v in F.get_variation_axes()]); D.text((1500 * k, 40 * k), 'CAM 2', font=F, fill='#EDF2EC'); D.text((1500 * k, 100 * k), '11:14 AM', font=F, fill='#EDF2EC'); D.ellipse((1440 * k, 56 * k, 1472 * k, 88 * k), fill='#D9452F'); cam.save(d / 'cam.webp', quality=90)
p = json.load(open(d / 'shot.json'))['pts']['man']; m = cam.copy(); D = ImageDraw.Draw(m); cx, cy, R = p[0] * W, p[1] * W + 6 * k, 128 * k; [D.ellipse((cx - R - i, cy - R - i, cx + R + i, cy + R + i), outline='#D9452F') for i in range(int(13 * k))]; m.save(d / 'mark.webp', quality=90); print('recording ready', [round(v) for v in (cx, cy)])
