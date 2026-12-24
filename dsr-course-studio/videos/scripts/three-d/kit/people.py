# The 3D kit, part 1: everyone in the cast, sculpted from their original drawings (1 unit = the width of a head; floor at z = -2.45)
import bpy, os, sys, math, time, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from skimage import measure
S = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, S)
def cone(P, a, b, ra, rb):
    a, b = np.array(a, float), np.array(b, float); ab = b - a; t = np.clip(((P - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(P - (a + t[..., None] * ab), axis=-1) - (ra + (rb - ra) * t)
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
lin = lambda h: tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]) + (1,)
smax = lambda a, b, k: -smin(-a, -b, k); ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def ell(P, c, r): r = np.array(r, float); q = P - np.array(c, float); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / r ** 2, axis=-1) + 1e-9; return k0 * (k0 - 1) / k1
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection
def link(o, parent=None): col.objects.link(o); o.parent = parent; return o
def empty(n, parent=None, loc=(0, 0, 0)): e = link(bpy.data.objects.new(n, None), parent); e.location = loc; return e
def mat(name, color, rough=.5, coat=0., sss=0., metal=0., sheen=0., bumps=(), blend=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; I = b.inputs; I['Base Color'].default_value = lin(color); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .15; I['Sheen Weight'].default_value = sheen; I['Sheen Roughness'].default_value = .5
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (1., .38, .22); I['Subsurface Scale'].default_value = .035
    if blend: a = N.new('ShaderNodeVertexColor'); a.layer_name = 'tint'; L.new(a.outputs[0], b.inputs['Base Color'])
    last = None
    for sx, sy, sz, st, dist in bumps:
        c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, sy, sz); t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1; t.inputs['Detail'].default_value = 3; q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = st; q.inputs['Distance'].default_value = dist; L.new(c.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], t.inputs['Vector']); L.new(t.outputs[0], q.inputs['Height'])
        if last: L.new(last.outputs[0], q.inputs['Normal'])
        last = q
    if last: L.new(last.outputs[0], b.inputs['Normal'])
    return m
def mesh(name, v, f, mats, parent=None, smooth=True, tint=None, idx=None):
    d = bpy.data.meshes.new(name); d.from_pydata(np.asarray(v, float).tolist(), [], [tuple(int(i) for i in q) for q in f]); d.update(); [d.materials.append(m) for m in (mats if isinstance(mats, (list, tuple)) else [mats])]
    if smooth: d.polygons.foreach_set('use_smooth', [True] * len(d.polygons))
    if idx is not None: d.polygons.foreach_set('material_index', idx.astype(int).tolist())
    if tint is not None: a = d.color_attributes.new('tint', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.asarray(tint, np.float32).ravel())
    return link(bpy.data.objects.new(name, d), parent)
def iso(fn, lo, hi, step):
    ax = [np.arange(l, h, step, dtype=np.float32) for l, h in zip(lo, hi)]; P = np.stack(np.meshgrid(*ax, indexing='ij'), -1); v, f, _, _ = measure.marching_cubes(fn(P), 0, spacing=(step,) * 3); return v + np.array(lo), f
def soft(o, it=3, fac=.5): s = o.modifiers.new('s', 'SMOOTH'); s.factor = fac; s.iterations = it; return o
class Skin: # finds the front of a surface, so everything sits exactly on it
    def __init__(s, v, f): s.t = BVHTree.FromPolygons([tuple(p) for p in v], [tuple(int(i) for i in q) for q in f])
    def at(s, x, z, off=0., d=(0, 1, 0)):
        h = s.t.ray_cast(Vector((x, -3, z)), Vector(d)); return (h[0] + h[1] * off, h[1]) if h[0] else (Vector((x, 0, z)), Vector((0, -1, 0)))
def tube(pts, r, m, parent, closed=False, flat=None, res=6):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; sp = c.splines.new('NURBS'); sp.points.add(len(pts) - 1); rs = r if isinstance(r, (list, tuple)) else [r] * len(pts); mx = max(rs)
    for q, p, k in zip(sp.points, pts, rs): q.co = (*p, 1); q.radius = k / mx
    sp.use_cyclic_u = closed; sp.use_endpoint_u = not closed; sp.order_u = 4; sp.resolution_u = 8; c.bevel_depth = mx; c.bevel_resolution = res; c.use_fill_caps = True; c.materials.append(m); return link(bpy.data.objects.new('t', c), parent)
def blob(c, r, m, parent, rot=None, seg=40, rings=24):
    V = [(r[0] * math.sin(p) * math.cos(a), r[1] * math.sin(p) * math.sin(a), r[2] * math.cos(p)) for p in [math.pi * i / rings for i in range(rings + 1)] for a in [2 * math.pi * j / seg for j in range(seg)]]; o = mesh('blob', V, [(i * seg + j, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg, i * seg + (j + 1) % seg) for i in range(rings) for j in range(seg)], m, parent); o.location = c
    if rot is not None: o.rotation_euler = rot
    return o
def ribbon(pts, w, m, parent, th=.012, side=(1, 0, 0)):
    P = [Vector(p) for p in pts]; V = []
    for i, p in enumerate(P): t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); s = Vector((t.z, 0, -t.x)).normalized(); V += [p - s * w / 2, p + s * w / 2]
    o = mesh('rib', V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], m, parent); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = th; q.offset = 0; b = o.modifiers.new('b', 'BEVEL'); b.width = .004; b.segments = 2; return o

def chain(P, pts, rs, k=.05):
    d = None
    for i in range(len(pts) - 1): e = cone(P, pts[i], pts[i + 1], rs[i], rs[i + 1]); d = e if d is None else smin(d, e, k)
    return d
unit = lambda v: np.array(v, float) / np.linalg.norm(v)
FLOOR = -2.45
SKINS = {0: '#BE8763', 1: '#99684D', 2: '#D3A17E', 3: '#E6DCCB', 4: '#6C432E'}; HAIRC = '#1D1411'
LOOK = {
    'rohit': dict(f=0, skin=1, hair='short', glasses=1, fit='polo', top='#1C1E24', trim='#30333C', leg='#4A4D57', shoe='#15171C', badge='Rohit', watch=1),
    'neha': dict(f=1, skin=1, hair='ponytail', fit='polo', top='#364256', trim='#4A586F', leg='#3A3D45', shoe='#6E4A3A', badge='Neha', ears=1, bangles=['#D9A441']),
    'priya': dict(f=1, skin=2, hair='curly', fit='polo', top='#4B5D7C', trim='#5F7396', leg='#1C1E24', shoe='#6E4A3A', badge='Priya', ears=1, bangles=['#D9A441', '#C9785B']),
    'harpreet': dict(f=0, skin=2, hair='turban', beard=1, fit='jacket', top='#2C3850', trim='#36445F', inner='#F2F0EA', leg='#2C3850', shoe='#15171C', badge='Harpreet', kada=1),
    'vikram': dict(f=0, skin=0, hair='side', stache=1, fit='polo', top='#3A3D45', trim='#4C505A', leg='#1C1E24', shoe='#15171C', badge='Vikram', watch=1),
    'ritu': dict(f=1, skin=0, hair='bun', fit='polo', top='#1C1E24', trim='#30333C', leg='#4A4D57', shoe='#6E4A3A', badge='Ritu', ears=1, watch=1),
    'nikhil': dict(f=0, skin=2, hair='side', glasses=1, fit='shirt', top='#D6D6D0', trim='#E2E1DB', leg='#2B3445', shoe='#15171C', tie='#33507A', watch=1),
    'nikhilstaff': dict(f=0, skin=2, hair='side', glasses=1, fit='polo', top='#1C1E24', trim='#30333C', leg='#2B3445', shoe='#15171C', badge='Nikhil', watch=1),
    'meera': dict(f=1, skin=2, hair='long', fit='kurti', top='#C06B4D', trim='#E0B565', print_='#F0D2A6', leg='#E6DCCB', shoe='#6E4A3A', ears=1, bindi=1, bangles=['#D9A441', '#B52B25', '#D9A441']),
    'anjali': dict(f=1, skin=0, hair='ponytail', fit='tee', top='#87A294', trim='#7A9587', leg='#4B5D7C', shoe='#6E4A3A', ears=0, watch=1),
    'sneha': dict(f=1, skin=1, hair='bob', fit='tee', top='#D49D3A', trim='#C08C30', leg='#1C1E24', shoe='#6E4A3A', ears=1, bangles=['#23406E']),
    'kavita': dict(f=1, skin=1, hair='braid', fit='kurti', top='#AB5F72', trim='#E0B565', print_='#E9C9A0', dupatta='#EAD6B5', leg='#E6DCCB', shoe='#6E4A3A', ears=1, bindi=1, bangles=['#D9A441', '#7E2D3A', '#D9A441']),
    'arjun': dict(f=0, skin=0, hair='short', fit='jacket', top='#5F8070', trim='#6E9080', inner='#F2F0EA', leg='#46587A', shoe='#EDEBE4', zip=1),
    'sharmaji': dict(f=0, skin=0, hair='grey', haircolor='#A9ABB0', stache=1, glasses=1, fit='kurta', top='#DDD0BA', trim='#D0C2A9', leg='#EDE7DB', shoe='#6E4A3A', watch=1),
    'maa': dict(f=1, skin=1, hair='bun', haircolor='#8D8780', fit='kurti', top='#7F9C8D', trim='#E0B565', print_='#E9DDBE', dupatta='#F1E3C8', leg='#E6DCCB', shoe='#6E4A3A', ears=1, bindi=1, bangles=['#D9A441', '#7E2D3A', '#D9A441'])}
MATS = {}
def M(name, *a, **k):
    if name not in MATS: MATS[name] = mat(name, *a, **k)
    return MATS[name]
CLOTH = ((150, 150, 150, .16, .01), (3.2, 3.2, 1.6, .30, .10))
cloth = lambda c, r=.82: M('cloth' + c, c, r, sheen=.35, bumps=CLOTH)
LIME = mat('lime', '#B4E82A', .55, sheen=.2); EYE = mat('eye', '#120C0A', .08, 1.); GLINT = mat('glint', '#FFFFFF', .3); FRAME = mat('frame', '#0F1013', .2, .6); LASH = mat('lash', '#17100E', .6); LINE = mat('line', '#4A2119', .55); CAV = mat('cav', '#4B1512', .6); TEETH = mat('teeth', '#F4EFE6', .3, .3); TONGUE = mat('tongue', '#B4574F', .45); GREY = mat('grey', '#8C9098', .35, metal=.4); WHITE = mat('white', '#F7F5EF', .5); GOLD = mat('gold', '#D2A24A', .25, metal=1); STEEL = mat('steel', '#C9CCD2', .22, metal=1); RED = mat('red', '#B52B25', .45); STRAP = mat('strap', '#2A2320', .55); DIAL = mat('dial', '#F7F5EE', .3, .5)
def glow(m, k): b = m.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value = b['Base Color'].default_value; b['Emission Strength'].default_value = k
[glow(*q) for q in ((TEETH, .42), (TONGUE, .30), (CAV, .25), (GLINT, 1.))]
def picture(name, file, rough=.5, coat=0.): # a flat picture as a material
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = coat; i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(S + f'tex/{file}.png', check_existing=True); L.new(i.outputs[0], p.inputs['Base Color']); MATS[name] = m; return m
def printed(color, ink): # a kurti with a small repeating motif
    n = 'pr' + color
    if n in MATS: return MATS[n]
    m = mat(n, color, .82, sheen=.35, bumps=CLOTH); N, L = m.node_tree.nodes, m.node_tree.links; c = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Object'], sx.inputs[0]); cb = N.new('ShaderNodeCombineXYZ'); L.new(sx.outputs[0], cb.inputs[0]); L.new(sx.outputs[2], cb.inputs[1]); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3.1, 2.6, 1); L.new(cb.outputs[0], mp.inputs[0]); i = N.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(S + 'tex/buti.png', check_existing=True); L.new(mp.outputs[0], i.inputs[0]); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = lin(color); mx.inputs[7].default_value = lin(ink); L.new(i.outputs[1], mx.inputs[0]); L.new(mx.outputs[2], N['Principled BSDF'].inputs['Base Color']); MATS[n] = m; return m
# ---------------------------------------------------------------- the head
def head_sdf(P, f):
    o = smin(ell(P, (0, 0, 1.645), (.50, .47, .555)), ell(P, (0, -.045, 1.37), (.37 if f else .40, .37, .322)), .20); return smin(o, cone(P, (0, -.455, 1.60), (0, -.487, 1.495), .018, .040), .055)
def ears(P):
    A = P.copy(); A[..., 0] = np.abs(A[..., 0]); e = ell(A, (.525, .02, 1.555), (.052, .088, .118)); return smax(e, -ell(A, (.572, -.012, 1.56), (.032, .050, .075)), .02)
def head_front(x, z): return .46 * np.sqrt(np.clip(1 - (x / .50) ** 2 - ((z - 1.645) / .60) ** 2, .05, 1))
def mouth2d(x, z, op, wide, happy):
    w = .118 + .022 * wide - .018 * max(0, op - .5); h = .018 + .105 * op; u = np.clip(x / w, -1.4, 1.4); top = 1.338 + (.018 * happy) * u ** 2 + .012 * op; bot = top - h * np.sqrt(np.clip(1 - np.abs(u) ** 2.6, 0, 1)) - .002; return np.maximum(np.maximum(z - top, bot - z), (np.abs(u) - 1) * w)
def face(who, op, wide, happy):
    L = LOOK[who]; f = L['f']
    def fn(P):
        d = smin(head_sdf(P, f), ears(P), .035)
        if op > .06: d = smax(d, -np.maximum(mouth2d(P[..., 0], P[..., 2], op, wide, happy), P[..., 1] + .27), .012)
        return d
    v, t = iso(fn, (-.64, -.60, .98), (.64, .56, 2.28), .0125); rgb = lambda h: np.array(lin(h)[:3]); base = rgb(SKINS[L['skin']]); pink = rgb({0: '#C2624A', 1: '#B4583F', 2: '#D9775C', 3: '#E6DCCB', 4: '#8E4231'}[L['skin']]); dark = base * .62; c = np.tile(base, (len(v), 1)); L.get('makeup') and L['makeup'](v, c, rgb)   # makeup: a function that paints on the face (foundation, stripes on the jawline, a rash)
    for s in (-1, 1): w = np.exp(-(((v[:, 0] - s * .30) / .105) ** 2 + ((v[:, 2] - 1.43) / .062) ** 2)) * (v[:, 1] < 0) * .42; c += (pink - c) * w[:, None]
    w = np.exp(-(((np.abs(v[:, 0]) - .565) / .03) ** 2 + ((v[:, 1] + .012) / .045) ** 2 + ((v[:, 2] - 1.56) / .07) ** 2)) * .55; c += (dark - c) * w[:, None]; w = np.exp(-((v[:, 0] / .07) ** 2 + ((v[:, 2] - 1.488) / .05) ** 2)) * (v[:, 1] < 0) * .10; c += (pink - c) * w[:, None]
    idx = np.zeros(len(t))
    if op > .06: ce = v[t].mean(1); idx = ((mouth2d(ce[:, 0], ce[:, 2], op, wide, happy) < .002) & (ce[:, 1] > -head_front(ce[:, 0], ce[:, 2]) + .014) & (ce[:, 1] < 0)).astype(int)
    return v, t, np.c_[c, np.ones(len(c))], idx
LINES = { # how far down the hair comes, going round the head from the left (-180) over the face (0) to the right
    'sleek': ((-180, -118, -100, -88, -76, -62, -40, -14, 0, 14, 40, 62, 76, 88, 100, 118, 180), (1.24, 1.34, 1.64, 1.70, 1.52, 1.66, 1.86, 1.975, 1.99, 1.97, 1.86, 1.66, 1.52, 1.70, 1.64, 1.34, 1.24)),
    'short': ((-180, -118, -100, -88, -74, -64, -46, -20, 4, 24, 44, 62, 74, 88, 100, 118, 180), (1.24, 1.36, 1.66, 1.70, 1.44, 1.70, 1.90, 1.995, 1.945, 1.985, 1.93, 1.72, 1.44, 1.70, 1.66, 1.36, 1.24)),
    'side': ((-180, -118, -100, -88, -74, -64, -46, -30, -18, 10, 34, 52, 62, 74, 88, 100, 118, 180), (1.24, 1.36, 1.66, 1.70, 1.46, 1.70, 1.93, 2.03, 2.06, 1.985, 1.90, 1.82, 1.70, 1.46, 1.70, 1.66, 1.36, 1.24)),
    'grey': ((-180, -118, -100, -88, -76, -66, -52, -34, 0, 34, 52, 66, 76, 88, 100, 118, 180), (1.24, 1.36, 1.66, 1.70, 1.46, 1.62, 1.92, 2.09, 2.13, 2.09, 1.92, 1.62, 1.46, 1.70, 1.66, 1.36, 1.24)),
    'long': ((-180, -110, -90, -78, -66, -50, -26, 0, 26, 50, 66, 78, 90, 110, 180), (1.0, 1.0, 1.0, 1.05, 1.30, 1.66, 1.93, 2.05, 1.93, 1.66, 1.30, 1.05, 1.0, 1.0, 1.0)),
    'bob': ((-180, -100, -84, -72, -62, -54, -40, 0, 40, 54, 62, 72, 84, 100, 180), (1.0, 1.0, 1.0, 1.05, 1.30, 1.66, 1.90, 1.915, 1.90, 1.66, 1.30, 1.05, 1.0, 1.0, 1.0))}
def hair(who):
    L = LOOK[who]; f, k = L['f'], L['hair']; ln = LINES[{'ponytail': 'sleek', 'bun': 'sleek', 'braid': 'sleek', 'curly': 'sleek'}.get(k, k)]; rnd = np.random.RandomState(7)
    if k == 'curly':
        B = [];
        for i in range(260):
            q = rnd.normal(size=3); q /= np.linalg.norm(q); c = np.array((0, .04, 1.66)) + q * (.60, .54, .57)
            if c[2] < 1.10 or (c[2] < 1.36 and abs(c[0]) < .43) or (c[1] < -.20 and c[2] < 2.02 and abs(c[0]) < .47): continue
            if all(np.linalg.norm(c - b[0]) > .185 for b in B): B.append((c, rnd.uniform(.155, .205)))
    def fn(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; a = np.degrees(np.arctan2(x, -y)); d = head_sdf(P, f); line = np.interp(a, *ln); up = ss(-.03, .16 if f else .10, z - line)
        if k in ('ponytail', 'bun', 'braid', 'curly'): th = -.03 + .085 * up + .02 * ss(1.95, 2.2, z) + .006 * np.sin(np.arctan2(x, z - 1.55) * 20) * ss(.02, .2, z - line) - (.018 * np.exp(-(x / .012) ** 2) * (y < .1) * (z > 1.9) if k == 'braid' else 0)
        elif k == 'short': th = -.03 + .080 * up + .045 * ss(1.95, 2.18, z) + .055 * np.exp(-(((a - 12) / 42) ** 2 + ((z - 2.10) / .12) ** 2)) + .009 * np.sin((y + .30 * x) * 26) * ss(.03, .2, z - line)
        elif k == 'side': th = -.03 + .080 * up + .040 * ss(1.95, 2.18, z) + .070 * np.exp(-(((a - 20) / 40) ** 2 + ((z - 2.12) / .13) ** 2)) + .009 * np.sin((y * .8 - .5 * x) * 28) * ss(.03, .2, z - line) - .045 * np.exp(-(((x + .17 + .10 * y) / .016) ** 2)) * (z > 2.0)
        elif k == 'grey': th = -.03 + .062 * up + .02 * np.exp(-((np.abs(a) - 82) / 30) ** 2) + .006 * np.sin((y - .2 * np.abs(x)) * 34) * ss(.03, .2, z - line)
        else: th = -.03 + .100 * up + .02 * ss(1.95, 2.2, z) + .007 * np.sin(np.arctan2(x, z - 1.2) * 24) * ss(.02, .2, z - line) - (.018 * np.exp(-(x / .012) ** 2) * (y < .1) * (z > 1.95) if k == 'long' else 0)
        d = np.maximum(d - th, -ell(P, (0, -.42, 1.33), (.27, .34, .19)))
        if k == 'curly':
            for c, r in B: d = smin(d, np.linalg.norm(P - c, axis=-1) - r - .010 * np.sin(z * 42 + c[0] * 9) * np.sin(x * 38 + c[1] * 7), .035)
        if k == 'bun': q = P - np.array((0, .12, 2.36)); d = smin(d, ell(P, (0, .12, 2.36), (.225, .215, .195)) - .012 * np.sin(np.arctan2(q[..., 1], q[..., 0]) * 3 + q[..., 2] * 22), .03)
        if k == 'long':
            A = P.copy(); A[..., 0] = np.abs(A[..., 0]); d = smin(d, chain(A, [(.46, -.02, 1.72), (.535, -.06, 1.30), (.53, -.13, .92), (.46, -.24, .52)], [.10, .105, .105, .012], .06) + .008 * np.sin(np.arctan2(y, A[..., 0] - .5) * 7 + z * 4), .05); q = np.abs(P - np.array((0, .30, 1.12))) - (np.array((.50, .15, .58)) - .14); d = smin(d, np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - .14 + .007 * np.sin(x * 40), .10)
        if k == 'bob':
            sh = ell(P, (0, .05, 1.52), (.625, .56, .60)); keep = smax(sh, -(z - 1.095), .05); face_ = smin(ell(P, (0, -.62, 1.50), (.475, .52, .50)), ell(P, (0, -.62, 1.10), (.44, .50, .34)), .05); keep = smax(keep, -face_, .05); d = smin(d, smax(keep, -(sh + .16), .02) + .006 * np.sin(a * .55), .04)
        return d
    if k == 'turban': return None
    lo, hi = {'curly': ((-.90, -.78, .95), (.90, .86, 2.52)), 'long': ((-.74, -.66, .44), (.74, .66, 2.42)), 'bob': ((-.74, -.70, 1.0), (.74, .72, 2.42)), 'bun': ((-.66, -.64, 1.12), (.66, .66, 2.62))}.get(k, ((-.66, -.64, 1.12), (.66, .66, 2.42))); return iso(fn, lo, hi, .0125 if k not in ('curly', 'long') else .015)
def turban():
    def fn(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; X = np.abs(x); d = smin(ell(P, (0, .03, 2.02), (.615, .60, .44)), ell(P, (0, .0, 2.30), (.36, .36, .26)), .20); a = np.degrees(np.arctan2(x, -y)); line = np.interp(np.abs(a), (0, 26, 60, 100, 140, 180), (1.965, 1.885, 1.70, 1.56, 1.42, 1.40)); side = np.where(x > 0, 1., -1.)
        u = z * .84 - X * .54 + (side * .036); w = np.abs(((u * 7.4) % 1) - .5) * 2; d = d - .020 * np.sqrt(np.clip(1 - (1 - w) ** 3, 0, 1)) + .012; return smax(smax(d, line - z, .03), -(ell(P, (0, 0, 1.70), (.47, .44, .50))), .02)
    return iso(fn, (-.72, -.68, 1.30), (.72, .72, 2.66), .0135)
def beard():
    def fn(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; a = np.abs(np.degrees(np.arctan2(x, -y))); top = np.interp(a, (0, 14, 30, 52, 72, 90, 110), (1.435, 1.43, 1.36, 1.42, 1.62, 1.66, 1.30)); th = -.03 + .095 * ss(-.03, .13, top - z) + .035 * ss(1.35, 1.10, z); d = smin(head_sdf(P, 0) - th, ell(P, (0, -.17, 1.06), (.345, .27, .27)), .10) - .009 * np.sin(np.arctan2(x, 1.75 - z) * 34 + 2 * np.sin(z * 14)); d = smax(d, y - .16, .06); d = smax(d, z - top - .06, .03); return smax(d, -ell(P, (0, -.46, 1.312), (.150, .30, .072)), .018)
    return iso(fn, (-.62, -.62, .72), (.62, .30, 1.80), .0125)
def tail(P):
    path = [(.02, .50, 1.98), (.10, .72, 1.93), (.22, .80, 1.66), (.29, .74, 1.34), (.30, .62, 1.05), (.27, .52, .84)]; return chain(P, path, (.085, .135, .165, .150, .100, .018), .06) + .010 * np.sin(np.arctan2(P[..., 1] - .70, P[..., 0] - .22) * 9 + P[..., 2] * 5)
def braid(P):
    path = np.array([(.44, .10, 1.42), (.60, -.02, 1.16), (.60, -.22, .88), (.54, -.38, .56), (.50, -.44, .22), (.48, -.45, -.08)]); d = None; n = 13
    for i in range(n):
        u = i / (n - 1) * (len(path) - 1); j = min(int(u), len(path) - 2); c = path[j] * (1 - (u - j)) + path[j + 1] * (u - j); r = .118 - .046 * i / n; s = 1 if i % 2 else -1; e = ell(P, c + np.array((s * r * .34, 0, 0)), (r * .86, r * .84, r * .98)); d = e if d is None else smin(d, e, .016)
    return smin(d, cone(P, path[-1] - (0, 0, .03), path[-1] - (0, .01, .22), .046, .010), .03)
# ---------------------------------------------------------------- hands: wrist at 0, fingers along +x, palm down (-z), thumb at +y (a right hand)
FB = [(.195, .080, .225, .0345), (.212, .028, .250, .0355), (.206, -.026, .235, .0345), (.180, -.076, .185, .0305)]
HP = {
    'relax': (((14, 20, 10), (18, 24, 12), (22, 28, 14), (26, 32, 16)), (3, 1, -1, -4), ((.120, .130, -.035), (.200, .165, -.065))),
    'flat': (((3, 4, 2), (3, 4, 2), (3, 4, 2), (4, 5, 2)), (3, 1, -1, -4), ((.120, .135, -.020), (.205, .175, -.030))),
    'open': (((-2, 3, 2), (-2, 3, 2), (-2, 3, 2), (0, 5, 2)), (11, 3, -5, -15), ((.120, .150, -.010), (.185, .240, -.010))),
    'point': (((2, 5, 3), (82, 96, 55), (84, 98, 56), (84, 98, 56)), (2, 0, 0, 0), ((.125, .092, -.070), (.205, .020, -.108))),
    'fist': (((80, 95, 55), (82, 96, 55), (84, 98, 56), (84, 98, 56)), (0, 0, 0, 0), ((.125, .085, -.080), (.205, .000, -.118))),
    'thumb': (((80, 95, 55), (82, 96, 55), (84, 98, 56), (84, 98, 56)), (0, 0, 0, 0), ((.105, .140, -.020), (.120, .265, -.010))),
    'count2': (((0, 4, 2), (0, 4, 2), (84, 98, 56), (84, 98, 56)), (8, -6, 0, 0), ((.125, .080, -.085), (.205, -.015, -.112))),
    'count3': (((0, 4, 2), (0, 4, 2), (0, 5, 2), (84, 98, 56)), (10, 0, -9, 0), ((.120, .060, -.085), (.185, -.045, -.105))),
    'pinch': (((40, 46, 22), (52, 52, 26), (64, 66, 34), (70, 72, 38)), (1, 0, 0, 0), ((.150, .105, -.095), (.262, .062, -.158))),
    'pen': (((42, 40, 14), (54, 50, 22), (66, 70, 36), (72, 78, 40)), (-4, 0, 0, 0), ((.150, .100, -.100), (.268, .050, -.150))),
    'grip': (((6, 60, 14), (8, 62, 14), (12, 62, 16), (18, 60, 18)), (4, 1, -2, -6), ((.050, .160, -.055), (.075, .235, -.115))),
    'hold': (((28, 40, 24), (30, 42, 24), (34, 44, 26), (38, 46, 26)), (4, 1, -2, -6), ((.135, .130, -.085), (.225, .130, -.150)))}
HANDS = {}
def lerpH(a, b, k):
    A, B = (HP[q] if isinstance(q, str) else q for q in (a, b)); m = lambda x, y: tuple(p + (q - p) * k for p, q in zip(x, y)); return (tuple(m(x, y) for x, y in zip(A[0], B[0])), m(A[1], B[1]), tuple(m(x, y) for x, y in zip(A[2], B[2])))
def hand(p, step=.0095, stub=(-.16, 0, 0)): # stub: where the wrist goes on, so hand and arm join smoothly
    p = HP[p] if isinstance(p, str) else p; key = (tuple(round(float(q)) for c in p[0] for q in c), tuple(round(float(q)) for q in p[1]), tuple(round(float(q), 2) for t in p[2] for q in t), step, tuple(round(float(q), 2) for q in stub))
    if key in HANDS: return HANDS[key]
    first, rest, nails = [], [], []
    for (x, y, l, r), cu, sp in zip(FB, p[0], p[1]):
        q = np.array((x, y, .004)); a = 0; yaw = math.radians(sp); pts = [np.array((x - .035, y, .004)), q]
        for c, w in zip(cu, (.44, .31, .25)): a += c; t = math.radians(a); d = np.array((math.cos(t) * math.cos(yaw), math.cos(t) * math.sin(yaw), -math.sin(t))); q = q + d * l * w; pts.append(q)
        n = np.array((math.sin(t) * math.cos(yaw), math.sin(t) * math.sin(yaw), math.cos(t))); nails.append((q - d * .014 + n * r * .74, n, d, r / .034)); first.append((pts[0], pts[1], r * 1.08, r * 1.04)); first.append((pts[1], pts[2], r * 1.04, r)); rest += [[(pts[2], pts[3], r, r * .96), (pts[3], pts[4], r * .96, r * .86)]]
    t0, t1, t2 = np.array((.045, .060, -.012)), *[np.array(q, float) for q in p[2]]; d = unit(t2 - t1); out = unit(np.cross(np.cross(d, (0, -.35, 1.)), d)); nails.append((t2 - d * .012 + out * .028, out, d, 1.12)); palm = [((.0, 0, 0), (.05, 0, 0), .070, .078), ((.05, .035, 0), (.19, .050, .004), .070, .058), ((.05, -.035, 0), (.17, -.048, .004), .068, .052)]
    allp = np.array([q for s in first for q in s[:2]] + [q for g in rest for s in g for q in s[:2]] + [t0, t1, t2, stub])
    def fn(P):
        d = None
        for q in palm: e = cone(P, *q); d = e if d is None else smin(d, e, .05)
        for q in first: d = smin(d, cone(P, *q), .016)
        for g in rest: d = smin(d, np.minimum(cone(P, *g[0]), cone(P, *g[1])), .007)
        d = smin(d, cone(P, t0, t1, .054, .044), .045); d = smin(d, cone(P, t1, t2, .044, .035), .010); return smin(d, cone(P, stub, (0, 0, 0), .080, .070), .05)
    HANDS[key] = (*iso(fn, tuple(allp.min(0) - .10), tuple(allp.max(0) + .10), step), nails); return HANDS[key]
def put_hand(p, at, x, n, side, skin, nailm, parent, step=.0095, along=None): # x: where the fingers go, n: where the back of the hand looks; side +1 left hand, -1 right hand
    x = unit(x); n = np.array(n, float); n = unit(n - x * (n @ x)); y = np.cross(n, x) * (-side); m = np.stack([x, y, n], 1); v, f, nails = hand(p, step, (-.16, 0, 0) if along is None else tuple(.16 * unit(along) @ m)); o = soft(mesh('hand', v @ m.T + np.array(at), f if np.linalg.det(m) > 0 else f[:, ::-1], skin, parent), 2, .4); out = [o]
    for c, nn, d, k in nails: b = blob(tuple(np.array(c) @ m.T + np.array(at)), (.027 * k, .0205 * k, .0085), nailm, parent, seg=24, rings=12); zz, xx = Vector(nn @ m.T), Vector(d @ m.T); yy = zz.cross(xx); from_ = __import__('mathutils').Matrix((xx, yy, zz)).transposed(); b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = from_.to_quaternion(); out.append(b)
    return out
# ---------------------------------------------------------------- arms: wrist, fingers, back of the hand, shape (written for the arm on the viewer's right; the other side is mirrored)
def POSE(w): return {
    'down': ((w + .075, -.12, -.66), (-.06, -.14, -1), (1, -.25, 0), 'relax'), 'chest': ((.265, -.475, .300), (-.94, .02, .30), (.04, -1, .02), 'flat'), 'explain': ((w - .02, -.66, .02), (.30, -.62, .42), (.10, .40, -.92), 'open'), 'offer': ((w + .16, -.62, .10), (.78, -.55, .22), (.05, .35, -.93), 'open'),
    'wave': ((w + .24, -.36, 1.02), (.12, -.10, 1), (0, 1, .1), 'open'), 'count1': ((w + .02, -.52, .74), (-.05, -.12, 1), (0, 1, .1), 'point'), 'count2': ((w + .02, -.52, .74), (-.05, -.12, 1), (0, 1, .1), 'count2'), 'count3': ((w + .02, -.52, .74), (-.05, -.12, 1), (0, 1, .1), 'count3'),
    'thumb': ((w - .08, -.68, .26), (-.95, -.25, .08), (-.2, -1, 0), 'thumb'), 'point': ((w + .06, -.60, .24), (.74, -.60, .16), (.1, -.1, 1), 'point'), 'pointin': ((w - .10, -.62, .10), (-.90, -.42, .10), (-.1, -.2, 1), 'point'), 'clasp': ((.150, -.530, -.300), (-.90, -.16, -.30), (.05, -1, .15), 'relax'), 'namaste': ((.052, -.560, .240), (-.02, -.10, 1), (1, -.05, 0), 'flat'),
    'counter': ((w - .16, -.66, -.385), (-.30, -.95, -.02), (0, -.05, 1), 'relax'), 'think': ((.300, -.560, .600), (-.62, .02, .78), (.30, -.95, 0), 'point'), 'hips': ((w + .06, -.18, -.36), (-.75, -.45, -.45), (.35, -.8, .3), 'relax'), 'phone': ((.330, -.560, .060), (-.62, -.30, .52), (.35, .80, -.40), 'grip'), 'write': ((.250, -.700, -.330), (-.45, -.80, -.28), (.10, -.25, .95), 'pen'), 'paper': ((.420, -.600, .020), (-.62, -.62, .35), (.55, -.25, -.75), 'hold'), 'cheek': ((.36, -.50, .98), (-.25, .08, 1), (.6, -.75, 0), 'relax')}
def elbow(sh, wr, a=.74, b=.70, hint=(.80, .45, -.70)):
    d = wr - sh; L = np.linalg.norm(d); u = d / L; L = min(L, a + b - .004); p = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(0, a * a - p * p)); q = np.array(hint, float); q = unit(q - u * (q @ u)); return sh + u * p + q * h, sh + u * L
def arm(R, s, L, p0, p1=None, k=0.):
    f = L['f']; w = .55 if f else .645; PS = POSE(w); a = PS[p0] if isinstance(p0, str) else p0; b = a if p1 is None else PS[p1] if isinstance(p1, str) else p1; m = lambda i: np.array(a[i], float) + (np.array(b[i], float) - np.array(a[i], float)) * k; bow = math.sin(math.pi * k) if p1 else 0
    sh = np.array((w - .07, .03, .66)); wr = m(0) + np.array((.10, -.14, .0)) * bow; e, wr = elbow(sh, wr); x, n = m(1), m(2); hp = a[3] if p1 is None or k <= 0 else b[3] if k >= 1 else lerpH(a[3], b[3], k); u = unit(e - sh); fu = unit(wr - e); X = lambda p: Vector((s * p[0], p[1], p[2])); SKP = skin2(L); CL = fabric(L); flip = lambda t: t if s > 0 else t[:, ::-1]; long_ = L['fit'] in ('jacket', 'shirt', 'kurti', 'kurta')
    if long_:
        jk = .047 if L['fit'] == 'jacket' else 0; cut = wr - fu * (.10 if L['fit'] != 'kurti' else .17); fn = lambda P: smax(smin(cone(P, sh, e, .195 + jk, .152 + jk * .15), cone(P, e, cut + fu * .1, .152, .108), .07), (P - cut) @ fu, .012); q = np.array((sh, e, cut)); v, t = iso(fn, tuple(q.min(0) - .24 - jk), tuple(q.max(0) + .24 + jk), .019); soft(mesh('sleeve', v * (s, 1, 1), flip(t), CL, R), 3); tube([X(cut - fu * .10), X(cut), X(wr - fu * .03), X(wr)], [.082, .082, .076, .072], SKP, R)
        if L['fit'] in ('kurti', 'kurta', 'shirt'): c = cloth(L['trim']); cuff(R, X(cut - fu * .045), Vector((s * fu[0], fu[1], fu[2])), .124, .070 if L['fit'] != 'shirt' else .11, c)
    else:
        c = sh + u * .60; fn = lambda P: smax(cone(P, sh, c, .195, .180), (P - c) @ u, .015); q = np.array((sh, c)); v, t = iso(fn, tuple(q.min(0) - .24), tuple(q.max(0) + .24), .018); soft(mesh('sleeve', v * (s, 1, 1), flip(t), CL, R), 3); tube([X(sh + u * .40), X(sh + u * .62), X(sh + u * .71), X(e), X(e + fu * .10), X(e + fu * .42), X(wr)], [.135, .130, .118, .114, .110, .092, .074], SKP, R)
        if L['fit'] == 'polo': cuff(R, X(c - u * .035), Vector((s * u[0], u[1], u[2])), .186, .022, LIME if L['trim'] == '#30333C' else cloth(L['trim']), .008)
    put_hand(hp, wr * (s, 1, 1), x * (s, 1, 1), n * (s, 1, 1), s, SKP, nail_(L), R, along=-fu * (s, 1, 1)); ax = Vector((s * fu[0], fu[1], fu[2])); base = X(wr - fu * (.055 if not long_ else .03))
    if L.get('watch') and s < 0:
        cuff(R, base, ax, .084, .050, STRAP, .010); o = unit(np.array((0, -1., .55)) - fu * (np.array((0, -1., .55)) @ fu)); o = Vector((s * o[0], o[1], o[2])); disc(R, base + o * .086, o, .062, .022, GOLD); disc(R, base + o * .1075, o, .052, .003, DIAL)
    if L.get('kada') and s < 0: cuff(R, base, ax, .088, .026, STEEL, .012)
    if L.get('bangles') and s > 0: [cuff(R, base - ax * (.034 * i), ax, .088, .018, M('bg' + c, c, .25, metal=.7 if c == '#D9A441' else 0, coat=.4), .012) for i, c in enumerate(L['bangles'])]
def cuff(R, c, ax, r, h, m, th=.014, n=48):
    ax = Vector(ax).normalized(); q = ax.to_track_quat('Z', 'Y'); V = [q @ Vector(((r + e) * math.cos(a), (r + e) * math.sin(a), z)) + Vector(c) for z, e in ((-h / 2, -th * .4), (-h / 2, th), (h / 2, th), (h / 2, -th * .4)) for a in [2 * math.pi * i / n for i in range(n)]]; o = mesh('cuff', V, [(i * n + j, i * n + (j + 1) % n, ((i + 1) % 4) * n + (j + 1) % n, ((i + 1) % 4) * n + j) for i in range(4) for j in range(n)], m, R); b = o.modifiers.new('b', 'BEVEL'); b.width = min(.006, h * .3); b.segments = 2; b.limit_method = 'ANGLE'; return o
def disc(R, c, d, r, h, m, n=48):
    q = Vector(d).normalized().to_track_quat('Z', 'Y'); V = [q @ Vector((r * k * math.cos(a), r * k * math.sin(a), z)) + Vector(c) for k, z in ((.0, 0), (1, 0), (1, h * .75), (.93, h), (0, h)) for a in [2 * math.pi * i / n for i in range(n)]]; return mesh('disc', V, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(4) for j in range(n)], m, R)
# ---------------------------------------------------------------- clothes and the whole person
def fabric(L): return printed(L['top'], L['print_']) if L.get('print_') else cloth(L['top'])
def skin2(L): return M('skp%d' % L['skin'], SKINS[L['skin']], .47, .06, sss=.25)
def nail_(L): return M('nail%d' % L['skin'], {0: '#DDB39A', 1: '#BE907A', 2: '#EBC6B0', 3: '#DDD2C0', 4: '#A27462'}[L['skin']], .35, .3)
def torso(L, off=0.):
    f, fit = L['f'], L['fit']; w = .55 if f else .645
    def fn(P):
        A = P.copy(); A[..., 0] = np.abs(A[..., 0]); q = np.abs(P - np.array((0, .02, .0))) - (np.array((w * (.80 if not f else .77), .27, .74)) - .22); d = np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - .22; d = smin(d, cone(A, (.10, .05, .93), (w - .07, .03, .66), .13, .195), .12); d = d if L.get('child') else smin(d, ell(P, (0, -.045, .47), (.45, .235, .42)), .14) if L.get('loose') else smin(d, ell(A, (.20, -.12, .46), (.27, .22, .24)), .12) if f else smin(d, ell(P, (0, -.055, .50), (.54, .222, .40)), .14) # men: one broad, flat chest, never two shapes (owner); loose=1: a loose uniform, one soft front
        if fit in ('kurti', 'kurta'):
            z = P[..., 2]; t = np.clip((-.10 - z) / 1.5, 0, 1); fl = .19 if fit == 'kurti' else .10; th = np.arctan2(P[..., 1], P[..., 0]); rx = w * .77 + fl * t + .014 * np.sin(th * 9) * t; ry = .27 + fl * .7 * t + .014 * np.sin(th * 9) * t; e = (np.sqrt((P[..., 0] / rx) ** 2 + ((P[..., 1] - .02) / ry) ** 2) - 1) * ry; e = np.maximum(np.maximum(e, z + .02), -1.60 - z); d = smin(d, e, .10)
        d = d - off
        if fit == 'kurti': d = smax(d, -ell(P, (0, -.30, .92), (.135, .30, .27)), .02)
        if fit in ('tee', 'kurta'): d = smax(smin(d, cone(P, (0, .03, .78), (0, -.015, 1.0), .25, .212), .06), P[..., 2] + .22 * P[..., 1] - .965, .012); return smax(d, -cone(P, (0, .01, .80), (0, -.03, 1.4), .178, .178), .012)
        return smax(d, -cone(P, (0, .0, .80), (0, -.03, 1.4), .195 - off * .3, .195), .03)
    return fn
def collar(R, m, th=.026):
    inner = [(0, .205, 1.055), (.12, .175, 1.055), (.205, .06, 1.04), (.200, -.10, .995), (.12, -.225, .935), (.018, -.285, .87)]; outer = [(0, .285, .955), (.17, .245, .950), (.300, .07, .925), (.310, -.13, .865), (.255, -.30, .775), (.150, -.385, .690)]
    def sp(P, u): i = min(int(u * 5), 4); k = u * 5 - i; g = lambda j: np.array(P[max(0, min(5, j))]); return .5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * k + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * k * k + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * k ** 3)
    for s in (-1, 1):
        n, c = 26, 7; V = []
        for i in range(n + 1):
            for j in range(c + 1): p = sp(inner, i / n) * (1 - j / c) + sp(outer, i / n) * j / c; p[2] += .045 * math.sin(math.pi * min(1, j / c * 1.15)) * (1 - .4 * i / n); p[1] -= .018 * math.sin(math.pi * j / c) * i / n; V.append(p * (s, 1, 1))
        F = [(i * (c + 1) + j, i * (c + 1) + j + 1, (i + 1) * (c + 1) + j + 1, (i + 1) * (c + 1) + j) for i in range(n) for j in range(c)]; o = mesh('collar', V, F if s < 0 else [q[::-1] for q in F], m, R); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = th; q.offset = 1; q = o.modifiers.new('b', 'BEVEL'); q.width = .008; q.segments = 3
def plate(R, w2, h2, cz, yy, m, r=.03, th=.014, uv=False, x0=0):
    pts = [(cx + r * math.cos(math.radians(a0 + 15 * i)), zz + r * math.sin(math.radians(a0 + 15 * i))) for cx, zz, a0 in ((w2 - r, h2 - r, 0), (-w2 + r, h2 - r, 90), (-w2 + r, -h2 + r, 180), (w2 - r, -h2 + r, 270)) for i in range(7)]; k = len(pts); o = mesh('plate', [(x0 + x, yy, cz + z) for x, z in pts] + [(x0 + x, yy + th, cz + z) for x, z in pts], [tuple(range(k)), tuple(range(k, 2 * k))[::-1]] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m, R, False)
    if uv: l = o.data.uv_layers.new(name='UVMap'); U = [(x / w2 / 2 + .5, z / h2 / 2 + .5) for x, z in pts] * 2; [setattr(l.data[i], 'uv', U[o.data.loops[i].vertex_index]) for i in range(len(o.data.loops))]
    return o
def ring(B, z, h, m, R, off=.008, n=72): # a band of trim round a body at one height
    V = []
    for zz in (z - h / 2, z + h / 2):
        for i in range(n): a = 2 * math.pi * i / n; d = Vector((math.cos(a), math.sin(a), 0)); q = B.t.ray_cast(Vector((d.x * 2.2, d.y * 2.2 + .02, zz)), -d); V.append((q[0] if q[0] else Vector((d.x * .5, d.y * .3, zz))) + d * off)
    o = mesh('ring', V, [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], m, R); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = .012; q.offset = 1; return o
def legs(R, L, step=0., lift=0.):
    f = L['f']; slim = L['fit'] in ('kurti',); m = cloth(L['leg']); hx = .185 if f else .215; SH = M('shoe' + L['shoe'], L['shoe'], .38, .25); SO = M('sole' + ('w' if L['shoe'] == '#EDEBE4' else 'd'), '#F4F2EC' if L['shoe'] == '#EDEBE4' else '#0F1013', .6)
    for s in (-1, 1):
        dy = step * s * .42; up = max(0, lift * s) * .16; hip = np.array((s * hx * .9, .03, -.62)); an = np.array((s * hx, .05 + dy, FLOOR + .16 + up)); kn = (hip + an) / 2 + np.array((0, -.03 - .20 * abs(step) * (1 if s * step < 0 or up else .5), 0)); r = (.150, .112, .078) if slim else (.205, .158, .130) if not f else (.185, .140, .112)
        def fn(P): d = chain(P, (hip, kn, an), r, .08); return smax(d + (.008 * np.sin(P[..., 2] * 46) * ss(FLOOR + .75, FLOOR + .3, P[..., 2]) if slim else 0), an[2] - P[..., 2] - .02, .015)
        q = np.array((hip, kn, an)); v, t = iso(fn, tuple(q.min(0) - .26), tuple(q.max(0) + .26), .022); soft(mesh('leg', v, t, m, R), 3); fx, fy, fz = an[0] + s * .015, an[1], FLOOR + up
        if slim: tube([(an[0], an[1], an[2] + .02), (an[0], an[1], fz + .06)], .066, skin2(L), R)
        def sh(P): d = smin(ell(P, (fx, fy - .02, fz + .10), (.125, .17, .125)), ell(P, (fx, fy - .19, fz + .075), (.128, .20, .085)), .08); return smax(d, fz + .035 - P[..., 2], .01)
        v, t = iso(sh, (fx - .2, fy - .45, fz - .02), (fx + .2, fy + .22, fz + .28), .012); soft(mesh('shoe', v, t, SH, R), 2)
        def so(P): d = np.minimum(((P[..., 0] - fx) / .135) ** 2 + ((P[..., 1] - fy + .20) / .205) ** 2, ((P[..., 0] - fx) / .120) ** 2 + ((P[..., 1] - fy + .01) / .165) ** 2); return np.maximum((np.sqrt(d) - 1) * .13, np.abs(P[..., 2] - fz - .022) - .022)
        v, t = iso(so, (fx - .2, fy - .45, fz - .02), (fx + .2, fy + .22, fz + .08), .011); mesh('sole', v, t, SO, R)
def closed_back(R, who): # for somebody seen from behind: one smooth piece of cloth up to the neck, never a hole and never a round ball there (owner)
    L = LOOK[who]; f, fit = L['f'], L['fit']; w = .55 if f else .645; up = .045 if fit == 'jacket' else 0.
    if fit in ('tee', 'kurta'): return None
    def fn(P): # the same body as in torso(), without the opening for the neck; its edge goes under the shirt so slowly that no line is seen
        A = P.copy(); A[..., 0] = np.abs(A[..., 0]); q = np.abs(P - np.array((0, .02, .0))) - (np.array((w * (.80 if not f else .77), .27, .74)) - .22); d = np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - .22; d = smin(d, cone(A, (.10, .05, .93), (w - .07, .03, .66), .13, .195), .12)
        d = d if L.get('child') else smin(d, ell(P, (0, -.045, .47), (.45, .235, .42)), .14) if L.get('loose') else smin(d, ell(A, (.20, -.12, .46), (.27, .22, .24)), .12) if f else smin(d, ell(P, (0, -.055, .50), (.54, .222, .40)), .14)
        d = smin(d - up, cone(P, (0, .0, 1.12), (0, .03, .66), .173 + up, .228 + up), .07) - .004 + .009 * ss(.35, 1.05, np.sqrt((P[..., 0] / .40) ** 2 + ((P[..., 2] - .76) / .42) ** 2)); return np.maximum(np.maximum(d, .07 - P[..., 1]), P[..., 2] + .22 * P[..., 1] - (1.07 if up else 1.0))
    v, t = iso(fn, (-.46, .0, .30), (.46, .50, 1.12), .018); return soft(mesh('back', v, t, fabric(L), R), 4)
def person(who, loc=(0, 0, 0), yaw=0, scale=1., arms=('down', 'down'), head=(0, 0, 0), happy=.55, full=False, step=0., lift=0., badge=True):
    L = LOOK[who]; f, fit = L['f'], L['fit']; w = .55 if f else .645; R = empty(who, None, loc); R.scale = (scale,) * 3; R.rotation_euler = (0, 0, math.radians(yaw)); SK = M('skin%d' % L['skin'], SKINS[L['skin']], .47, .06, sss=.25, blend=1); SKP = skin2(L); PO = fabric(L); CO = cloth(L['trim']); lo = -1.66 if fit in ('kurti', 'kurta') else -.80
    base = torso({**L, 'fit': 'tee'} if fit == 'jacket' else L); v, t = iso(base, (-1.05, -.60, lo), (1.05, .64, 1.12), .024); soft(mesh('body', v, t, cloth(L['inner']) if fit == 'jacket' else PO, R), 5); B = Skin(v, t); tube([(0, .03, .72), (0, .02, .92), (0, -.01, 1.12), (0, -.02, 1.3)], [.175, .165, .165, .18], SKP, R)
    if fit == 'jacket':
        g = lambda P: smax(torso(L, .045)(P), -np.maximum(np.maximum(np.abs(P[..., 0]) - np.interp(P[..., 2], (-.8, -.2, .5, .9), (.05, .055, .13, .19) if not L.get('zip') else (.15, .15, .17, .20)), P[..., 1] + .02), -(P[..., 2] + 2)), .02); v2, t2 = iso(g, (-1.08, -.66, -.80), (1.08, .70, 1.10), .021); soft(mesh('jacket', v2, t2, PO, R), 3); B2 = Skin(v2, t2)
        for s in (-1, 1): # lapels
            P = [(.115, .97), (.235, .66), (.215, .56), (.255, .50), (.075, -.02)]; Q = [(.165, .99), (.135, .68), (.125, .58), (.115, .50), (.058, -.04)]; V = []
            for i in range(21):
                u = i / 20 * 4; j = min(int(u), 3); k = u - j; a, b = [np.array(q[j]) * (1 - k) + np.array(q[j + 1]) * k for q in (Q, P)]
                for c in range(5): x, z = a + (b - a) * c / 4; h = B2.at(s * max(x, np.interp(z, (-.8, -.2, .5, .9), (.05, .055, .13, .19) if not L.get('zip') else (.15, .15, .17, .20)) + .02), z, .016 + .012 * math.sin(math.pi * c / 4))[0]; V.append((s * x, h[1], z))
            F = [(i * 5 + c, i * 5 + c + 1, (i + 1) * 5 + c + 1, (i + 1) * 5 + c) for i in range(20) for c in range(4)]; o = mesh('lapel', V, F if s > 0 else [q[::-1] for q in F], CO, R); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = .02
        if L.get('zip'): cuff(R, (0, -.012, .955), (0, .22, 1), .200, .045, cloth(L['inner']), .020)
        else: collar(R, cloth('#F6F4EE')); [blob(B.at(0, z, .012)[0], (.017, .008, .017), GREY, R, seg=20, rings=10) for z in (.62, .44, .26, .08)]
        ring(B2, -.735, .05, CO, R, .004) if L.get('zip') else None; B = B2 if False else B
    if fit in ('polo', 'shirt'): collar(R, CO); z1 = .40 if fit == 'polo' else -.70; ribbon([B.at(0, z, .008)[0] for z in np.linspace(.86, z1, 14 if fit == 'polo' else 40)], .095, PO, R, .014); [blob(B.at(0, z, .020)[0], (.021, .010, .021), GREY if fit == 'polo' else WHITE, R, seg=20, rings=10) for z in ((.70, .53) if fit == 'polo' else (.45, .20, -.05, -.30, -.52))]
    if fit == 'tee': cuff(R, (0, -.012, .955), (0, .22, 1), .200, .045, CO, .020)
    if L.get('tie'):
        T = M('tie' + L['tie'], L['tie'], .5, sheen=.3); p = B.at(0, .80, .05)[0]; blob((0, p[1] - .005, .80), (.058, .040, .062), T, R); V = [B.at(x, z, .034 + .010 * (1 - abs(x) / (ww + 1e-6)))[0] for z, ww in ((.76, .042), (.40, .066), (.05, .088), (-.18, .098), (-.30, .002)) for x in (-ww, 0, ww)]; o = mesh('tie', V, [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3) for i in range(4) for j in range(2)], T, R); o.modifiers.new('so', 'SOLIDIFY').thickness = .012; ring(B, -.665, .085, M('belt', '#3A2A22', .45, .2), R, .01); ring(B, -.735, .055, cloth(L['leg']), R, .006); plate(R, .055, .045, -.665, B.at(0, -.66, .035)[0][1], STEEL, .015)
    if fit in ('kurti', 'kurta'): ring(B, -1.53, .11, CO, R, .006)
    if fit == 'kurti': # the neck widens smoothly down to the neckline: never a round ball of skin there (owner)
        v3, t3 = iso(lambda P: np.maximum(cone(P, (0, .0, 1.12), (0, .035, .56), .166, .236), P[..., 2] - 1.10), (-.36, -.36, .28), (.36, .36, 1.16), .02); soft(mesh('nape', v3, t3, SKP, R), 6); P = [B.at(s * x, z, .010)[0] for s, q in ((-1, 1), (1, -1)) for x, z in [(.232, .960), (.226, .86), (.200, .77), (.145, .70), (.075, .655), (0, .640)][::q]]; P = P[:6] + P[7:]; tube(P, .021, CO, R); ribbon([B.at(0, z, .008)[0] for z in np.linspace(.63, .20, 10)], .070, CO, R, .010)
    if fit == 'kurta': cuff(R, (0, -.012, .965), (0, .22, 1), .200, .080, CO, .020); ribbon([B.at(0, z, .008)[0] for z in np.linspace(.90, .12, 20)], .105, CO, R, .012); [blob(B.at(0, z, .018)[0], (.019, .010, .019), GOLD, R, seg=20, rings=10) for z in (.74, .54, .34)]
    if L.get('dupatta'):
        D = M('dup' + L['dupatta'], L['dupatta'], .78, sheen=.4, bumps=((60, 60, 60, .12, .01),)); n, c = 46, 14; V = []
        for i in range(n + 1):
            u = i / n; cx = np.interp(u, (0, .10, .16, .25, 1), (-.33, -.33, -.32, -.30, .24)); cz = np.interp(u, (0, .10, .16, .25, 1), (.30, .84, .93, .74, -1.36)); wd = np.interp(u, (0, .2, 1), (.11, .11, .175))
            for j in range(c + 1):
                v_ = j / c * 2 - 1; x, z = cx + v_ * wd * .92, cz + v_ * wd * (.35 if u > .2 else .05); fold = .012 * math.sin(v_ * 11 + u * 5) + .008 * math.sin(v_ * 23)
                if u < .16: V.append((x, np.interp(u, (0, .10, .16), (.33, .22, .02)) + fold, z + .02))
                else: q = B.at(x, min(z, .80), .030 + fold)[0]; V.append((x, q[1] if u > .22 else min(q[1], np.interp(u, (.16, .22), (.02, -.24))), z))
        o = mesh('dupatta', V, [(i * (c + 1) + j, i * (c + 1) + j + 1, (i + 1) * (c + 1) + j + 1, (i + 1) * (c + 1) + j) for i in range(n) for j in range(c)], D, R); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = .014; q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = 1; [tube([V[n * (c + 1) + j], np.array(V[n * (c + 1) + j]) + (.008, -.004, -.09)], .006, CO, R, res=2) for j in range(0, c + 1, 2)]
    if L.get('badge') and badge:
        for s in (-1, 1): ribbon([B.at(s * (.232 - .207 * k), .765 - .705 * k, (.016 if k < .12 else .022) + (.030 if fit == 'jacket' else 0))[0] for k in np.linspace(0, 1, 15)], .050, LIME, R, .010)
        y = B.at(0, -.16, .035)[0][1]; mesh('clip', [(x * .032, y - .012 + yy * .014, .075 + zz * .035) for x in (-1, 1) for yy in (-1, 1) for zz in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], GREY, R).modifiers.new('b', 'BEVEL').width = .008; plate(R, .165, .215, -.155, y - .012, picture('id' + L['badge'], 'id' + L['badge'], .45, .2), uv=True)
    if full: legs(R, L, step, lift)
    keepb = []
    def pose(a=None, b=None, ka=0., kb=0., a2=None, b2=None): # a: the arm on the viewer's left, b: on the viewer's right; a2/b2 with ka/kb: on the way to another pose
        [bpy.data.objects.remove(o, do_unlink=True) for o in keepb]; keepb.clear(); n0 = set(col.objects); arm(R, -1, L, a or arms[0], a2, ka); arm(R, 1, L, b or arms[1], b2, kb); keepb.extend(o for o in col.objects if o not in n0)
    pose()
    H = empty(who + 'h', R, (0, .02, 1.10)); H.rotation_euler = tuple(math.radians(a) for a in head); G = empty(who + 'g', H, (0, -.02, -1.10)); K = Skin(*iso(lambda P: head_sdf(P, f), (-.6, -.6, 1.0), (.6, .1, 2.25), .02)); hc = L.get('haircolor', HAIRC); HM = M(('hf' if f else 'hm') + hc, hc, .42 if f else .46, sheen=.25, bumps=((60, 10, 10, .35, .02) if f else (9, 60, 9, .35, .02),)); keep = {}
    if L['hair'] == 'turban': soft(mesh('turban', *turban(), M('turban', '#7E2D3A', .72, sheen=.4, bumps=((120, 120, 120, .10, .01),)), G), 2, .4)
    else: soft(mesh('hair', *hair(who), HM, G), 2, .4)
    if L['hair'] == 'ponytail': soft(mesh('tail', *iso(tail, (-.25, .25, .70), (.62, 1.08, 2.25), .018), HM, G), 2, .4); tube([(.04 + .115 * math.cos(a), .575 + .03 * math.sin(a), 1.965 + .115 * math.sin(a)) for a in [2 * math.pi * i / 14 for i in range(14)]], .032, LIME if L.get('badge') else cloth('#D9A441'), G, True)
    if L['hair'] == 'braid': soft(mesh('braid', *iso(braid, (.20, -.68, -.36), (.82, .34, 1.62), .014), HM, G), 2, .4); cuff(G, (.48, -.45, -.125), (0, .05, 1), .062, .045, GOLD, .014)
    if L['hair'] == 'bun': tube([(.175 * math.cos(a), .115 + .165 * math.sin(a), 2.225) for a in [2 * math.pi * i / 16 for i in range(16)]], .020, LIME if L.get('badge') else HM, G, True)
    if L.get('beard'): soft(mesh('beard', *beard(), M('hm' + HAIRC, HAIRC, .5, sheen=.25, bumps=((60, 60, 12, .5, .02),)), G), 2, .4)
    if L.get('stache') or L.get('beard'):
        for s in (-1, 1): tube([K.at(s * x, z, .006)[0] for x, z in ((.006, 1.408), (.05, 1.416), (.105, 1.404), (.155, 1.380), (.186, 1.394 if L['hair'] == 'side' else 1.366))], [.026, .034, .031, .018, .004], M('hm' + hc, hc, .5, sheen=.25, bumps=((60, 60, 12, .5, .02),)), G)
    if L.get('ears'): [blob((s * .548, .0, 1.425), (.024, .024, .024), GOLD, G, seg=20, rings=12) for s in (-1, 1)]; fit == 'kurti' and [blob((s * .550, .0, 1.375), (.030, .030, .026), GOLD, G, seg=20, rings=12) for s in (-1, 1)]
    if L.get('bindi'): blob(K.at(0, 1.850, .002)[0], (.024, .008, .024), RED, G, seg=20, rings=10)
    def talk(op=0., wide=0., happy=happy):
        [bpy.data.objects.remove(o, do_unlink=True) for o in keep.get('m', [])]; n0 = set(col.objects); v, t, tint, idx = face(who, op, wide, happy); soft(mesh('head', v, t, [SK, CAV], G, True, tint, idx), 2, .4)
        if op > .06: ym = -head_front(0, 1.33); wd = .118 + .022 * wide; blob((0, ym + .030, 1.344), (wd * .86, .034, .012 + .022 * min(1, op * 2.2)), TEETH, G); op > .3 and blob((0, ym + .055, 1.338 - .018 - .105 * op + .010), (wd * .62, .05, .032), TONGUE, G)
        else: h = happy; tube([K.at(x * (.112 + .020 * max(0, h)), 1.316 - .010 * h + (.008 + .046 * h) * (abs(x) ** 2.0) - (.012 if h < 0 else 0), .003)[0] for x in (-1, -.72, -.36, 0, .36, .72, 1)], [.007, .0125, .0145, .015, .0145, .0125, .007], LINE, G)
        keep['m'] = [o for o in col.objects if o not in n0]
    def eyes(look=0., blink=0., brow=0., worry=0., down=0.): # brow: up or down; worry: inner ends up (+) or down (-, stern)
        [bpy.data.objects.remove(o, do_unlink=True) for o in keep.get('e', [])]; n0 = set(col.objects); bm = M('hm' + hc, hc, .5, sheen=.25, bumps=((60, 60, 12, .5, .02),)); th = 1. if f else 1.35; ym = 0
        for s in (-1, 1):
            ex = s * .180 + look * .02; ez = 1.615 - down * .02; p, n = K.at(ex, ez); blob(p + n * .002, (.057, .024, .074 * max(.12, 1 - blink)), EYE, G, rot=(0, 0, math.atan2(n.x, -n.y)))
            if blink < .5: blob(K.at(ex + .018 + look * .01, ez + .027, .024)[0], (.0145, .006, .0165), GLINT, G, seg=20, rings=10); blob(K.at(ex - .020, ez - .033, .0225)[0], (.007, .003, .008), GLINT, G, seg=14, rings=8)
            bz = 1.805 + brow * .03; tube([K.at(s * x, bz + dz + worry * iw, .004)[0] for x, dz, iw in ((.075, -.012, .040), (.12, .006, .026), (.18, .018, .004), (.245, .010, -.016), (.295, -.014, -.024))], [q * th for q in (.007, .0125, .0135, .011, .004)], bm, G)
            if f: tube([K.at(s * x + look * .02, ez + dz * (1 - 1.1 * blink), .010 + (.012 if x > .24 else 0))[0] for x, dz in ((.108, .036), (.140, .072), (.185, .086), (.230, .068), (.262, .046), (.284, .050))], [.005, .011, .0135, .0135, .010, .002], LASH, G)
            if L.get('glasses'):
                gx = s * .180; pts = [Vector((gx + .160 * math.cos(a), min(K.at(gx + .160 * math.cos(a), 1.612 + .160 * math.sin(a), .045)[0][1], -.40), 1.612 + .160 * math.sin(a))) for a in [2 * math.pi * i / 24 for i in range(24)]]; ym = sum(p[1] for p in pts) / 24; pts = [Vector((p[0], ym + (p[0] - gx) * s * .26, p[2])) for p in pts]; tube(pts, .0175, FRAME, G, True); tube([(s * .333, ym + .040, 1.630), (s * .43, -.30, 1.640), (s * .515, -.12, 1.640), (s * .535, .03, 1.625)], .0125, FRAME, G)
        if L.get('glasses'): tube([(-.034, ym - .046, 1.632), (-.012, ym - .056, 1.645), (.012, ym - .056, 1.645), (.034, ym - .046, 1.632)], .014, FRAME, G)
        keep['e'] = [o for o in col.objects if o not in n0]
    talk(); eyes(); return dict(who=who, R=R, H=H, talk=talk, eyes=eyes, pose=pose, L=L)
def area(loc, tgt, size, power, color, sy=None):
    d = bpy.data.lights.new('a', 'AREA'); d.energy = power; d.size = size; d.color = lin(color)[:3]
    if sy: d.shape = 'RECTANGLE'; d.size_y = sy
    o = link(bpy.data.objects.new('a', d)); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def world(k=.32, c='#EDE4D8'): w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background'].inputs; b[0].default_value = lin(c); b[1].default_value = k
cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam
def look(loc, tgt, lens, focus=None, stop=0.):
    cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens; cam.data.dof.use_dof = stop > 0
    if stop: cam.data.dof.focus_distance = (Vector(focus or tgt) - Vector(loc)).length; cam.data.dof.aperture_fstop = stop
def setup(w, h, spp, transparent=True, threads=0):
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; c = sc.cycles; c.device = 'CPU'; c.samples = spp; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 0; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.exposure = .1; r.film_transparent = transparent; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
    if threads: r.threads_mode = 'FIXED'; r.threads = threads

def axes(x, n, side): x = unit(x); n = np.array(n, float); n = unit(n - x * (n @ x)); return np.stack([x, np.cross(n, x) * (-side), n], 1) # the hand's own axes, as put_hand lays them
def tip(shape, step=.0072): # where a finger touches: the first finger, or between finger and thumb
    nl = hand(shape, step)[2]; a = nl[0][0] + nl[0][2] * .014; b = nl[4][0] + nl[4][2] * .012; return a if shape == 'point' else (a - nl[0][1] * .020 + b - nl[4][1] * .020) / 2
def aim(h, shape, x, n, side, target): h.location = Vector(target) - Vector(tip(shape) @ axes(x, n, side).T)
def inhand(o, wrist, x, n, side, at, parent=None): # puts a thing into a hand: its up is the thumb's side, its front looks out of the palm
    m = axes(x, n, side); X, Y, Z = m.T; o.parent = parent; mt = __import__('mathutils').Matrix([list(q) for q in np.stack([-X if np.linalg.det(np.stack([-X, Z, Y], 1)) > 0 else X, Z, Y], 1)]); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = mt.to_quaternion(); o.location = Vector(np.array(wrist) + np.array(at) @ m.T)
