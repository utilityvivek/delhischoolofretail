# softshadow.py <shot folder> <name...>: a moving hand's shadow fades out around it, so its layer never shows an edge
import sys, numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, gaussian_filter
for n in sys.argv[2:]:
    p = f'{sys.argv[1]}/{n}.webp'; im = Image.open(p).convert('RGBA'); a = np.asarray(im).astype(float); al = a[..., 3] / 255; solid = (al > .93) | ((a[..., :3].max(-1) > 40) & (al > .5)); d = distance_transform_edt(~solid); w = im.width / 1920
    base = np.median(al[(~solid) & (d > 260 * w) & (al > .004)]) if ((~solid) & (d > 260 * w) & (al > .004)).any() else 0; f = np.exp(-(d / (105 * w)) ** 2); new = np.where(solid, al, np.clip(al - base, 0, 1) * f); a[..., 3] = new * 255; Image.fromarray(a.round().astype(np.uint8), 'RGBA').save(p, quality=93, method=4); print(n, 'baseline', round(float(base), 3))
