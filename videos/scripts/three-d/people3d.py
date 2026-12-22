# Rohit and Neha as sculpted 3D characters, measured from their original drawings (1 unit = the width of the head)
import bpy, os, sys, math, time, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from skimage import measure
S = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, S)
from hand import cone, smin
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
LOOK = {
    'rohit': dict(skin='#99684D', polo='#1C1E24', collar='#30333C', f=0, z=(1.985, 1.93, 1.99)), 'neha': dict(skin='#9E6E53', polo='#364256', collar='#4A586F', f=1)}
HAIR = mat('hair', '#1D1411', .46, .0, sheen=.25, bumps=((9, 60, 9, .35, .02),)); HAIRN = mat('hairn', '#201512', .42, .0, sheen=.25, bumps=((60, 10, 10, .35, .02),)); LIME = mat('lime', '#B4E82A', .55, sheen=.2); EYE = mat('eye', '#120C0A', .08, 1.); GLINT = mat('glint', '#FFFFFF', .3); GLINT.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1, 1, 1, 1); GLINT.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.; FRAME = mat('frame', '#0F1013', .2, .6); LASH = mat('lash', '#17100E', .6); LINE = mat('line', '#4A2119', .55); CAV = mat('cav', '#4B1512', .6); TEETH = mat('teeth', '#F4EFE6', .3, .3); TONGUE = mat('tongue', '#B4574F', .45); NAILM = mat('nail', '#BE907A', .35, .3); GREY = mat('grey', '#8C9098', .35, metal=.4); WHITE = mat('white', '#F7F5EF', .5); GOLD = mat('gold', '#D2A24A', .25, metal=1)
def glow(m, k): b = m.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value = b['Base Color'].default_value; b['Emission Strength'].default_value = k
[glow(*q) for q in ((TEETH, .42), (TONGUE, .30), (CAV, .25))]
def head_sdf(P, f):
    o = smin(ell(P, (0, 0, 1.645), (.50, .47, .555)), ell(P, (0, -.045, 1.37), (.37 if f else .40, .37, .322)), .20); o = smin(o, cone(P, (0, -.455, 1.60), (0, -.487, 1.495), .018, .040), .055); return o
def ears(P):
    A = P.copy(); A[..., 0] = np.abs(A[..., 0]); e = ell(A, (.525, .02, 1.555), (.052, .088, .118)); return smax(e, -ell(A, (.572, -.012, 1.56), (.032, .050, .075)), .02)
def mouth2d(x, z, op, wide, happy): # signed: below 0 is inside the open mouth
    w = .118 + .022 * wide - .018 * max(0, op - .5); h = .018 + .105 * op; u = np.clip(x / w, -1.4, 1.4); top = 1.338 + (.018 * happy) * u ** 2 + .012 * op; bot = top - h * np.sqrt(np.clip(1 - np.abs(u) ** 2.6, 0, 1)) - .002; return np.maximum(np.maximum(z - top, bot - z), (np.abs(u) - 1) * w)
def face(who, op, wide, happy): # head with a real mouth cut into it
    L = LOOK[who]; f = L['f']; st = .0125
    def fn(P):
        d = smin(head_sdf(P, f), ears(P), .035)
        if op > .06: m = mouth2d(P[..., 0], P[..., 2], op, wide, happy); d = smax(d, -np.maximum(m, P[..., 1] + .27), .012)
        return d
    v, t = iso(fn, (-.64, -.60, .98), (.64, .56, 2.28), st); base = np.array(lin(L['skin'])[:3]); pink = np.array(lin('#B4583F')[:3]); dark = np.array(lin('#7C4B33')[:3]); c = np.tile(base, (len(v), 1))
    for s in (-1, 1): w = np.exp(-(((v[:, 0] - s * .30) / .105) ** 2 + ((v[:, 2] - 1.43) / .062) ** 2)) * (v[:, 1] < 0) * .42; c += (pink - c) * w[:, None]
    w = np.exp(-(((np.abs(v[:, 0]) - .565) / .03) ** 2 + ((v[:, 1] + .012) / .045) ** 2 + ((v[:, 2] - 1.56) / .07) ** 2)) * .55; c += (dark - c) * w[:, None]; w = np.exp(-((v[:, 0] / .07) ** 2 + ((v[:, 2] - 1.488) / .05) ** 2)) * (v[:, 1] < 0) * .10; c += (pink - c) * w[:, None]
    idx = np.zeros(len(t))
    if op > .06: ce = v[t].mean(1); idx = ((mouth2d(ce[:, 0], ce[:, 2], op, wide, happy) < .002) & (ce[:, 1] > -head_front(ce[:, 0], ce[:, 2]) + .014) & (ce[:, 1] < 0)).astype(int)
    return v, t, np.c_[c, np.ones(len(c))], idx
def head_front(x, z): return .46 * np.sqrt(np.clip(1 - (x / .50) ** 2 - ((z - 1.645) / .60) ** 2, .05, 1))
def hair(who):
    f = LOOK[who]['f']
    def fn(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; a = np.degrees(np.arctan2(x, -y)); A = np.abs(a); d = head_sdf(P, f)
        if f:
            line = np.interp(a, (-180, -118, -100, -88, -76, -62, -40, -14, 0, 14, 40, 62, 76, 88, 100, 118, 180), (1.24, 1.34, 1.64, 1.70, 1.52, 1.66, 1.86, 1.975, 1.99, 1.97, 1.86, 1.66, 1.52, 1.70, 1.64, 1.34, 1.24)); th = -.03 + .085 * ss(-.03, .16, z - line) + .02 * ss(1.95, 2.2, z); g = np.arctan2(x, z - 1.75 + .2) * 9; th = th + .006 * np.sin(g * 2.2) * ss(.02, .2, z - line)
        else:
            line = np.interp(a, (-180, -118, -100, -88, -74, -64, -46, -20, 4, 24, 44, 62, 74, 88, 100, 118, 180), (1.24, 1.36, 1.66, 1.70, 1.44, 1.70, 1.90, 1.995, 1.945, 1.985, 1.93, 1.72, 1.44, 1.70, 1.66, 1.36, 1.24)); th = -.03 + .080 * ss(-.03, .10, z - line) + .045 * ss(1.95, 2.18, z) + .055 * np.exp(-(((a - 12) / 42) ** 2 + ((z - 2.10) / .12) ** 2)); g = (y + .30 * x) * 26; th = th + .009 * np.sin(g) * ss(.03, .2, z - line)
        return np.maximum(d - th, -ell(P, (0, -.42, 1.33), (.27, .34, .19))) # nothing of the hair behind the mouth
    return iso(fn, (-.66, -.64, 1.12), (.66, .66, 2.42), .0125)
def tail(P):
    path = [(.02, .50, 1.98), (.10, .72, 1.93), (.22, .80, 1.66), (.29, .74, 1.34), (.30, .62, 1.05), (.27, .52, .84)]; r = (.085, .135, .165, .150, .100, .018); d = None
    for i in range(5): e = cone(P, path[i], path[i + 1], r[i], r[i + 1]); d = e if d is None else smin(d, e, .06)
    return d + .010 * np.sin(np.arctan2(P[..., 1] - .70, P[..., 0] - .22) * 9 + P[..., 2] * 5)
def body(f):
    w = .55 if f else .645
    def fn(P):
        A = P.copy(); A[..., 0] = np.abs(A[..., 0]); q = np.abs(P - np.array((0, .02, .0))) - (np.array((w * .80 if not f else w * .77, .27, .74)) - .22); d = np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - .22
        d = smin(d, cone(A, (.10, .05, .93), (w - .07, .03, .66), .13, .195), .12); d = smin(d, ell(A, (.20, -.12, .46), (.27, .22, .24 if f else .22)), .12); return smax(d, -cone(P, (0, .0, .80), (0, -.03, 1.4), .195, .195), .03)
    return fn
def sleeve(f): w = .55 if f else .645; a, b = np.array((w - .07, .03, .66)), np.array((w + .065, .0, .12)); u = (b - a) / np.linalg.norm(b - a); return lambda P: smax(smax(cone(P, a, b, .195, .182), (P - b) @ u, .015), -(cone(P, a, b, .165, .155)) * 1. - 9 * ((P - b) @ u < -.12), .01)
def hand_mesh():
    tip = [(.205, .082, .19, .034), (.225, .030, .215, .035), (.218, -.024, .20, .034), (.190, -.074, .155, .030)]; palm = [((.0, 0, 0), (.05, 0, 0), .070, .078), ((.05, .035, 0), (.19, .050, .004), .070, .058), ((.05, -.035, 0), (.17, -.048, .004), .068, .052)]
    def fn(P):
        d = None
        for q in palm: e = cone(P, *q); d = e if d is None else smin(d, e, .05)
        for x, y, l, r in tip: a, b, c = (x - .03, y, .004), (x + l * .50, y * 1.22, .010), (x + l, y * 1.38, -.018); d = smin(d, np.minimum(cone(P, a, b, r * 1.04, r), cone(P, b, c, r, r * .86)), .016)
        t = np.minimum(cone(P, (.045, .062, -.01), (.120, .135, -.02), .050, .042), cone(P, (.120, .135, -.02), (.205, .175, -.03), .042, .034)); d = smin(d, t, .04); return smin(d, cone(P, (-.16, 0, 0), (0, 0, 0), .080, .070), .05)
    return iso(fn, (-.24, -.20, -.13), (.50, .26, .13), .0095)
HANDV = None
def arm(R, s, f, PO, SKP, g):
    # g: 0 hanging, 1 hand on the chest
    global HANDV; w = .55 if f else .645; sh = np.array((w - .07, .03, .66)); m = lambda a, b, k: np.array(a) + (np.array(b) - np.array(a)) * k; e = m((w + .115, -.02, -.10), (w + .15, -.16, .02), g); wr0 = np.array((w + .06, -.16, -.78)); wr1 = np.array((.265, -.475, .300)); k = g; wr = m(wr0, wr1, k) + np.array((.30, -.30, .0)) * math.sin(math.pi * k); wr = e + (wr - e) / np.linalg.norm(wr - e) * (.70 - .10 * k)
    u = (e - sh) / np.linalg.norm(e - sh); b = sh + u * .60; fn = lambda P: smax(cone(P, sh, b, .195, .180), (P - b) @ u, .015); v, t = iso(fn, tuple(np.minimum(sh, b) - .24), tuple(np.maximum(sh, b) + .24), .018); soft(mesh('sleeve', v * (s, 1, 1), t if s > 0 else t[:, ::-1], PO, R), 3)
    X = lambda p: Vector((s * p[0], p[1], p[2])); tube([X(sh + u * .40), X(sh + u * .62), X(m(sh, e, .96)), X(e), X(m(e, wr, .12)), X(m(e, wr, .6)), X(wr)], [.135, .130, .118, .116, .112, .094, .076], SKP, R)
    if HANDV is None: HANDV = hand_mesh()
    d0, d1 = np.array((-.05, -.10, -1.)), np.array((-.94, .02, .30)); x = m(d0, d1, ss(.35, 1, k)); x = x / np.linalg.norm(x); n = m((1., -.2, 0), (.04, -1., .02), k); n = n - x * (n @ x); n /= np.linalg.norm(n); y = np.cross(x, n) ; M = np.stack([x, y, n], 1); v = (HANDV[0] @ M.T + wr) * (s, 1, 1); det = np.linalg.det(M) * s; soft(mesh('hand', v, HANDV[1] if det > 0 else HANDV[1][:, ::-1], SKP, R), 2, .4)
    for tx, ty, tz in ((.372, .112, -.002), (.415, .041, -.002), (.394, -.033, -.002), (.325, -.101, -.004), (.188, .166, .004)): c = (np.array((tx, ty, tz + .022)) @ M.T + wr) * (s, 1, 1); q = Vector(n * (s, 1, 1)).to_track_quat('Z', 'Y'); o = blob(tuple(c), (.021, .021, .009), NAILM, R, seg=20, rings=10); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q
def person(who, loc, yaw, scale=1., arms=None, head=(0, 0, 0), op=0., wide=0., happy=.5, look=0., blink=0., brow=0.):
    L = LOOK[who]; f = L['f']; w = .55 if f else .645; R = empty(who, None, loc); R.scale = (scale,) * 3; R.rotation_euler = (0, 0, math.radians(yaw)); SK = mat('skin' + who, L['skin'], .47, .06, sss=.25, blend=1); SKP = mat('skp' + who, L['skin'], .47, .06, sss=.25); cloth = ((150, 150, 150, .16, .01), (3.2, 3.2, 1.6, .30, .10)); PO = mat('polo' + who, L['polo'], .82, sheen=.35, bumps=cloth); CO = mat('col' + who, L['collar'], .8, sheen=.35, bumps=cloth[:1])
    v, t = iso(body(f), (-1.05, -.55, -.76), (1.05, .6, 1.12), .024); soft(mesh('body', v, t, PO, R), 5); B = Skin(v, t)
    v, t = iso(sleeve(f), (.3, -.32, -.02), (1.05, .34, .92), .018)
    def pose(arms):
        [bpy.data.objects.remove(o, do_unlink=True) for o in keepb]; keepb.clear(); n0 = set(col.objects); [arm(R, s, f, PO, SKP, (arms or {}).get(s, 0.)) for s in (-1, 1)]; keepb.extend(o for o in col.objects if o not in n0)
    keepb = []; pose(arms)
    tube([(0, .03, .72), (0, .02, .92), (0, -.01, 1.12), (0, -.02, 1.3)], [.175, .165, .165, .18], SKP, R)
    inner = [(0, .205, 1.055), (.12, .175, 1.055), (.205, .06, 1.04), (.200, -.10, .995), (.12, -.225, .935), (.018, -.285, .87)]; outer = [(0, .285, .955), (.17, .245, .950), (.300, .07, .925), (.310, -.13, .865), (.255, -.30, .775), (.150, -.385, .690)]
    for s in (-1, 1): # collar leaf
        def sp(P, u): i = min(int(u * 5), 4); k = u * 5 - i; g = lambda j: np.array(P[max(0, min(5, j))]); return .5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * k + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * k * k + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * k ** 3)
        n, m = 26, 7; V = []
        for i in range(n + 1):
            for j in range(m + 1): p = sp(inner, i / n) * (1 - j / m) + sp(outer, i / n) * j / m; p[2] += .045 * math.sin(math.pi * min(1, j / m * 1.15)) * (1 - .4 * i / n); p[1] -= .018 * math.sin(math.pi * j / m) * i / n; V.append(p * (s, 1, 1))
        F = [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for i in range(n) for j in range(m)]; o = mesh('collar', V, F if s < 0 else [q[::-1] for q in F], CO, R); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = .026; q.offset = 1; q = o.modifiers.new('b', 'BEVEL'); q.width = .008; q.segments = 3
    ribbon([B.at(0, z, .008)[0] for z in np.linspace(.86, .40, 12)], .095, PO, R, .014); [blob(B.at(0, z, .020)[0], (.021, .010, .021), GREY, R, seg=20, rings=10) for z in (.70, .53)]
    for s in (-1, 1): P = [B.at(s * (.232 - .207 * k), .765 - .705 * k, .016 if k < .12 else .022)[0] for k in np.linspace(0, 1, 15)]; ribbon(P, .050, LIME, R, .010)
    c = B.at(0, -.16, .035)[0]; y = c[1]; mesh('clip', [(x * .032, y - .012 + yy * .014, .075 + zz * .035) for x in (-1, 1) for yy in (-1, 1) for zz in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], GREY, R).modifiers.new('b', 'BEVEL').width = .008
    def plate(w2, h2, cz, yy, m, r=.03, th=.014):
        pts = [(cx + r * math.cos(math.radians(a0 + 15 * i)), cz + zz + r * math.sin(math.radians(a0 + 15 * i))) for cx, zz, a0 in ((w2 - r, h2 - r, 0), (-w2 + r, h2 - r, 90), (-w2 + r, -h2 + r, 180), (w2 - r, -h2 + r, 270)) for i in range(7)]; k = len(pts); return mesh('plate', [(x, yy, z) for x, z in pts] + [(x, yy + th, z) for x, z in pts], [tuple(range(k)), tuple(range(k, 2 * k))[::-1]] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m, R, False)
    plate(.165, .215, -.155, y - .01, WHITE); plate(.165, .052, .008, y - .018, LIME, .028); plate(.075, .011, -.13, y - .013, FRAME, .01, .004); plate(.055, .009, -.18, y - .013, GREY, .008, .004)
    H = empty(who + 'h', R, (0, .02, 1.10)); H.rotation_euler = tuple(math.radians(a) for a in head); G = empty(who + 'g', H, (0, -.02, -1.10))
    K = Skin(*iso(lambda P: head_sdf(P, f), (-.6, -.6, 1.0), (.6, .1, 2.25), .02))
    hv, ht = hair(who); soft(mesh('hair', hv, ht, HAIRN if f else HAIR, G), 2, .4)
    keep = {}
    def talk(op=0., wide=0., happy=.5):
        [bpy.data.objects.remove(o, do_unlink=True) for o in keep.get('m', [])]; n0 = set(col.objects)
        v, t, tint, idx = face(who, op, wide, happy); o = soft(mesh('head', v, t, [SK, CAV], G, True, tint, idx), 2, .4)
        if op > .06: ym = -head_front(0, 1.33); wd = .118 + .022 * wide; blob((0, ym + .030, 1.344), (wd * .86, .034, .012 + .022 * min(1, op * 2.2)), TEETH, G); op > .3 and blob((0, ym + .055, 1.338 - .018 - .105 * op + .010), (wd * .62, .05, .032), TONGUE, G)
        else: tube([K.at(x * (.112 + .020 * happy), 1.316 - .010 * happy + (.008 + .046 * happy) * (abs(x) ** 2.0), .003)[0] for x in (-1, -.72, -.36, 0, .36, .72, 1)], [.007, .0125, .0145, .015, .0145, .0125, .007], LINE, G)
        keep['m'] = [o for o in col.objects if o not in n0]
    def eyes(look=0., blink=0., brow=0.):
        [bpy.data.objects.remove(o, do_unlink=True) for o in keep.get('e', [])]; n0 = set(col.objects)
        for s in (-1, 1):
            ex = s * .180; p, n = K.at(ex, 1.615); e = blob(p + n * .002, (.057, .024, .074 * max(.12, 1 - blink)), EYE, G, rot=(0, 0, math.atan2(n.x, -n.y))); g = K.at(ex + .018 + look * .01, 1.642, .024)[0]
            if blink < .5: blob(g, (.0145, .006, .0165), GLINT, G, seg=20, rings=10); blob(K.at(ex - .020, 1.582, .0225)[0], (.007, .003, .008), GLINT, G, seg=14, rings=8)
            bz = 1.805 + brow * .03; tube([K.at(s * x, bz + dz, .004)[0] for x, dz in ((.075, -.012), (.12, .006), (.18, .018), (.245, .010), (.295, -.014))], [.007, .0125, .0135, .011, .004], HAIR, G)
            if f: tube([K.at(s * x, 1.615 + dz * (1 - 1.1 * blink), .010 + (.012 if x > .24 else 0))[0] for x, dz in ((.108, .036), (.140, .072), (.185, .086), (.230, .068), (.262, .046), (.284, .050))], [.005, .011, .0135, .0135, .010, .002], LASH, G)
            else:
                pts = [Vector((ex + .160 * math.cos(a), min(K.at(ex + .160 * math.cos(a), 1.612 + .160 * math.sin(a), .045)[0][1], -.40), 1.612 + .160 * math.sin(a))) for a in [2 * math.pi * i / 24 for i in range(24)]]; ys = [p[1] for p in pts]; ym = sum(ys) / 24; pts = [Vector((p[0], ym + (p[0] - ex) * s * .26, p[2])) for p in pts]; tube(pts, .0175, FRAME, G, True); tube([(s * .333, ym + .040, 1.630), (s * .43, -.30, 1.640), (s * .515, -.12, 1.640), (s * .535, .03, 1.625)], .0125, FRAME, G); yb = ym
        keep['e'] = [o for o in col.objects if o not in n0]; return yb if not f else 0
    talk(op, wide, happy); yb = eyes(look, blink, brow)
    if not f: tube([(-.034, yb - .046, 1.632), (-.012, yb - .056, 1.645), (.012, yb - .056, 1.645), (.034, yb - .046, 1.632)], .014, FRAME, G)
    else: v, t = iso(tail, (-.25, .25, .70), (.62, 1.08, 2.25), .018); soft(mesh('tail', v, t, HAIRN, G), 2, .4); tube([(.04 + .115 * math.cos(a), .575 + .03 * math.sin(a), 1.965 + .115 * math.sin(a)) for a in [2 * math.pi * i / 14 for i in range(14)]], .032, LIME, G, True); [blob((s * .548, .0, 1.425), (.020, .020, .020), GOLD, G, seg=20, rings=12) for s in (-1, 1)]
    return dict(R=R, H=H, talk=talk, eyes=eyes, pose=pose)
def area(loc, tgt, size, power, color): d = bpy.data.lights.new('a', 'AREA'); d.energy = power; d.size = size; d.color = lin(color)[:3]; o = link(bpy.data.objects.new('a', d)); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def studio(c=(0, 0, 1.3)):
    area((-2.6, -4.2, 3.4), c, 2.6, 225, '#FFF0DC'); area((3.6, -3.6, 1.5), c, 2.8, 62, '#DCE8FF'); area((3.0, 2.6, 3.2), c, 1.4, 90, '#FFE3BC'); area((-3.4, 2.2, 2.4), c, 1.4, 40, '#FFF3E0'); w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background'].inputs; b[0].default_value = lin('#EDE4D8'); b[1].default_value = .32
cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam
def look(loc, tgt, lens): cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens
def setup(w, h, spp, transparent=True):
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; c = sc.cycles; c.device = 'CPU'; c.samples = spp; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 0; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.exposure = .1; r.film_transparent = transparent; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
