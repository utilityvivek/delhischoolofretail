# A shelf, bottles, price tags and a hand in 3D, for the premium look. Needs: pip install bpy scikit-image (in its own venv).
# First: node labels.mjs, then python hand.py, then python layers.py <samples> <width> <jobs>. Everything lands in ./work (not in git).
import bpy, os, sys, math, numpy as np
from mathutils import Vector
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'work') + '/'
lin = lambda h: tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]) + (1,)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection
def link(o, parent=None): col.objects.link(o); o.parent = parent; return o
def mat(name, color, rough=.5, coat=0., sss=0., metal=0., bump=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin(color); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .12
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.12, .05, .03); b.inputs['Subsurface Scale'].default_value = .5
    if bump:
        N, L = m.node_tree.nodes, m.node_tree.links; t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = bump[0]; t.inputs['Detail'].default_value = 4; q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = bump[1]; q.inputs['Distance'].default_value = .02; L.new(t.outputs[0], q.inputs['Height']); L.new(q.outputs[0], b.inputs['Normal'])
    return m
def wood():
    m = mat('oak', '#C39A6E', .48, .08); N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.55, 7, 7); a = N.new('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 3.2; a.inputs['Detail'].default_value = 9; a.inputs['Distortion'].default_value = .5; r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[0].color = lin('#9F7549'); r.color_ramp.elements[1].position = .72; r.color_ramp.elements[1].color = lin('#D3AE82')
    L.new(c.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], a.inputs['Vector']); L.new(a.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .12; q.inputs['Distance'].default_value = .02; L.new(a.outputs[0], q.inputs['Height']); L.new(q.outputs[0], b.inputs['Normal']); return m
def paper(name, a, b=None, rough=.55, coat=.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N['Principled BSDF']; p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = coat; ia = N.new('ShaderNodeTexImage'); ib = N.new('ShaderNodeTexImage'); ia.name, ib.name = 'A', 'B'; ia.image = bpy.data.images.load(S + f'tex/{a}.png', check_existing=True); ib.image = bpy.data.images.load(S + f'tex/{b or a}.png', check_existing=True)
    uv = N.new('ShaderNodeUVMap'); sx = N.new('ShaderNodeSeparateXYZ'); lt = N.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.name = 'P'; lt.inputs[1].default_value = 0; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(uv.outputs[0], sx.inputs[0]); L.new(sx.outputs[0], lt.inputs[0]); L.new(lt.outputs[0], mx.inputs[0]); L.new(ia.outputs[0], mx.inputs[6]); L.new(ib.outputs[0], mx.inputs[7]); L.new(mx.outputs[2], p.inputs['Base Color']); return m
def mesh(name, v, f, m, parent=None, smooth=True, uv=None):
    d = bpy.data.meshes.new(name); d.from_pydata([tuple(map(float, q)) for q in v], [], [tuple(map(int, q)) for q in f]); d.update(); d.materials.append(m)
    if smooth: d.polygons.foreach_set('use_smooth', [True] * len(d.polygons))
    if uv is not None: l = d.uv_layers.new(name='UVMap'); [setattr(l.data[i], 'uv', uv[d.loops[i].vertex_index]) for i in range(len(d.loops))]
    return link(bpy.data.objects.new(name, d), parent)
def box(name, size, loc, m, bevel=.012, parent=None):
    x, y, z = [q / 2 for q in size]; v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]; o = mesh(name, v, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, parent, False); o.location = loc
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; o.data.polygons.foreach_set('use_smooth', [True] * 6)
    return o
def card(name, w, h, m, parent=None, th=.012, r=.03):
    n = 6; pts = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)): pts += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cz + r * math.sin(math.radians(a0 + 90 * i / n))) for i in range(n + 1)]
    k = len(pts); v = [(x, -th / 2, z) for x, z in pts] + [(x, th / 2, z) for x, z in pts]; f = [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, (i + 1) % k + k, i + k) for i in range(k)]; uv = [(x / w + .5, z / h + .5) for x, _, z in v]; o = mesh(name, v, f, m, parent, False, uv); return o
EXP = 3.4
def ring(w, d, z, n=56): return [(math.copysign(abs(math.cos(a)) ** (2 / EXP), math.cos(a)) * w, math.copysign(abs(math.sin(a)) ** (2 / EXP), math.sin(a)) * d, z) for a in [2 * math.pi * i / n for i in range(n)]]
PROF = [(.255, .125, 0), (.292, .158, .012), (.306, .172, .05), (.31, .176, .12), (.31, .176, 1.12), (.305, .173, 1.22), (.285, .163, 1.31), (.235, .145, 1.385), (.17, .125, 1.43), (.128, .115, 1.455), (.118, .114, 1.50)]
def bottle(name, body, front, cap, parent=None, back=None, lod=1):
    g = link(bpy.data.objects.new(name, None), parent); n = 56; v = sum([ring(*p, n=n) for p in PROF], []); f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(PROF) - 1) for j in range(n)] + [tuple(range(n))[::-1]]; b = mesh(name + 'b', v, f, body, g); s = b.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = lod
    for side, m in ((-1, front), (1, back)):
        if not m: continue
        nx, nz, w, z0, z1 = 28, 6, .245, .17, .985; V, UV = [], []
        for k in range(nz + 1):
            for q in range(nx + 1): x = -w + 2 * w * q / nx; y = .1768 * (1 - abs(x / .3108) ** EXP) ** (1 / EXP) + .0016; V.append((x * (1 if side < 0 else -1), side * y, z0 + (z1 - z0) * k / nz)); UV.append((q / nx, k / nz))
        F = [(k * (nx + 1) + q, k * (nx + 1) + q + 1, (k + 1) * (nx + 1) + q + 1, (k + 1) * (nx + 1) + q) for k in range(nz) for q in range(nx)]; mesh(name + 'l', V, F, m, g, True, UV)
    cp = [(.122, 1.47), (.142, 1.475), (.146, 1.49), (.146, 1.74), (.14, 1.758), (.12, 1.766)]; k = 72; V = [((r + (.0032 * math.cos(24 * a) if 1.48 < z < 1.75 else 0)) * math.cos(a), (r + (.0032 * math.cos(24 * a) if 1.48 < z < 1.75 else 0)) * math.sin(a), z) for r, z in cp for a in [2 * math.pi * i / k for i in range(k)]]; F = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(len(cp) - 1) for j in range(k)] + [tuple(range((len(cp) - 1) * k, len(cp) * k))]; mesh(name + 'c', V, F, cap, g); return g

# ---------- materials
INK = mat('ink', '#1B1D23', .42, .15); OAK = wood(); WALL = mat('wall', '#DDD6CA', .85, bump=(9, .12)); BLUE = mat('blue', '#7F98B4', .3, .35); SAGE = mat('sage', '#93A78F', .3, .35); CLAY = mat('clay', '#C58A69', .3, .35); CREAM = mat('cream', '#E9E0CF', .3, .35); SKIN = mat('skin', '#8F6348', .5, .05); NAIL = mat('nail', '#B08068', .3, .3); GOLD = mat('gold', '#D2A24A', .25, metal=1); DIAL = mat('dial', '#F7F5EE', .3, .5); STRAP = mat('strap', '#2A2320', .55)
FRONT = paper('front', 'front', coat=.15); BACK = paper('back', 'back0', 'back1', coat=.15); TAG = paper('tag', 'tag0', 'tag1'); TAGS = paper('tags', 'tagS'); TAGW = paper('tagw', 'tagW'); FC = paper('fc', 'frontC', coat=.15); FW = paper('fw', 'frontW', coat=.15)
# ---------- the shelf
box('shelf', (9, 1.35, .10), (0, .02, -.05), OAK); box('top', (9, 1.35, .10), (0, .02, 2.32), OAK); box('low', (9, 1.35, .10), (0, .02, -2.45), OAK); box('back', (12, .06, 8), (0, .74, 0), WALL, 0)
RT = -.12
for z in (0, 2.37): rail = box('rail', (9, .035, .47), (0, -.688, z - .235), INK, .008); rail.rotation_euler = (RT, 0, 0)
def tag(x, m, z=0): t = card('tagc', .98, .431, m); t.location = (x, -.72, z - .232); t.rotation_euler = (RT, 0, 0); return t
TG = tag(0, TAG); tag(-2.22, TAGS); tag(2.22, TAGW); tag(-1.2, TAGW, 2.37); tag(1.2, TAGS, 2.37)
row = [(-2.96, SAGE), (-2.22, SAGE), (-1.48, SAGE), (-.74, BLUE), (0, BLUE), (.74, BLUE), (1.48, CLAY), (2.22, CLAY), (2.96, CLAY)]; FR = {SAGE.name: FC, BLUE.name: FRONT, CLAY.name: FW}; HERO = None
for i, (x, m) in enumerate(row):
    b = bottle(f'r{i}', m, FR[m.name], INK, lod=1); b.location = (x, -.30, 0); b.rotation_euler = (0, 0, math.radians([1.5, -1, .8, -1.2, 0, 1.4, -.7, 1, -1.5][i])); c = bottle(f'q{i}', m, FR[m.name], INK, lod=0); c.location = (x + .02, .28, 0)
    if x == 0: HERO = b
    if i == 5: GAP = [b, c] # the place beside it is empty, so the hand has room
[setattr(bottle(f'd{i}', m, FR[m.name], INK, lod=0), 'location', (x, -.25, -2.4)) for i, (x, m) in enumerate(row)]
# ---------- the hand with the bottle it holds
HOLD = link(bpy.data.objects.new('hold', None)); PICK = bottle('pick', BLUE, FRONT, INK, HOLD, BACK, 2); H = link(bpy.data.objects.new('hand', None), HOLD); g = np.load(S + 'grip.npz'); hm = mesh('grip', g['v'], g['f'][:, ::-1], SKIN, H); sm = hm.modifiers.new('sm', 'SMOOTH'); sm.factor = .5; sm.iterations = 4
def disc(name, c, d, r, h, m, parent, n=48):
    d = Vector(d).normalized(); q = d.to_track_quat('Z', 'Y'); V = [q @ Vector((r * k * math.cos(a), r * k * math.sin(a), z)) + Vector(c) for k, z in ((.0, 0), (1, 0), (1, h * .8), (.93, h), (0, h)) for a in [2 * math.pi * i / n for i in range(n)]]; F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(4) for j in range(n)]; return mesh(name, V, F, m, parent)
def nail(c, d, up, parent, s=1.): # a small shallow shell on a fingertip
    d, up = Vector(d).normalized(), Vector(up).normalized(); sx = d.cross(up).normalized(); up = sx.cross(d); V, F, n, k = [], [], 14, 7
    for i in range(k + 1):
        for j in range(n): a = 2 * math.pi * j / n; r = i / k; u, w = r * math.cos(a), r * math.sin(a); V.append(Vector(c) + d * u * .062 * s + sx * w * .05 * s + up * (.017 * (1 - .75 * r * r)) * s)
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k) for j in range(n)]; return mesh('nail', V, F, NAIL, parent)
nail((.205, -.337, 1.012), (-.16, .012, .09), (.1, -1, .16), H, 1.0)
wr, wd = Vector((.912, -.646, -.03)), Vector((.62, -1.59, -1.49)).normalized(); V = []; q = wd.to_track_quat('Z', 'Y')
V = [q @ Vector(((.172 + e) * math.cos(a), (.172 + e) * math.sin(a), z)) + wr for z, e in ((-.07, -.004), (-.06, .008), (.06, .012), (.07, 0)) for a in [2 * math.pi * i / 56 for i in range(56)]]; mesh('strap', V, [(i * 56 + j, i * 56 + (j + 1) % 56, (i + 1) * 56 + (j + 1) % 56, (i + 1) * 56 + j) for i in range(3) for j in range(56)], STRAP, H)
out = Vector((-.35, -.75, .75)); out = (out - wd * out.dot(wd)).normalized(); disc('case', wr + out * .165, out, .135, .05, GOLD, H); disc('dial', wr + out * .212, out, .115, .006, DIAL, H)
for ang, ln in ((60, .075), (-50, .055)):
    q2 = out.to_track_quat('Z', 'Y'); a = math.radians(ang); d = q2 @ Vector((math.cos(a), math.sin(a), 0)); s = d.cross(out) * .006; c = wr + out * .220; mesh('h', [c - s, c + s, c + s + d * ln, c - s + d * ln], [(0, 1, 2, 3)], INK, H, False)
P = link(bpy.data.objects.new('pointer', None)); g = np.load(S + 'point.npz'); pm = mesh('pointm', g['v'], g['f'][:, ::-1], SKIN, P); sm = pm.modifiers.new('sm', 'SMOOTH'); sm.factor = .5; sm.iterations = 4; nail((-.135, -.128, -.028), (.2, .01, .06), (-.1, -1, .25), P, .92)
# ---------- light: one big soft window from the left, a gentle fill, a strip under the shelf above
def area(loc, tgt, size, power, color, sy=None):
    d = bpy.data.lights.new('a', 'AREA'); d.energy = power; d.size = size; d.color = lin(color)[:3]
    if sy: d.shape = 'RECTANGLE'; d.size_y = sy
    o = link(bpy.data.objects.new('a', d)); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
area((-4.6, -5.2, 4.6), (.2, -.3, .5), 3.2, 620, '#FFF1DC'); area((5.2, -4.5, 1.6), (.2, -.3, .4), 3.5, 150, '#DCE8FF'); area((0, -.30, 2.25), (0, -.22, 0), 8, 60, '#FFE2B8', .12); area((1.5, -7, -1.5), (.2, -.5, .3), 4, 60, '#FFFFFF')
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = lin('#E9E4DC'); w.node_tree.nodes['Background'].inputs[1].default_value = .28
cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam; cam.data.dof.use_dof = True; cam.data.dof.aperture_blades = 0
def look(loc, tgt, lens, f, focus=None): cam.location = loc; d = Vector(tgt) - Vector(loc); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens; cam.data.dof.focus_distance = (Vector(focus or tgt) - Vector(loc)).length; cam.data.dof.aperture_fstop = f
# ---------- the film (seconds)
c01 = lambda v: max(0., min(1., v)); sm3 = lambda v: c01(v) ** 2 * (3 - 2 * c01(v)); sm5 = lambda v: c01(v) ** 3 * (c01(v) * (c01(v) * 6 - 15) + 10); mixv = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b)); img = lambda n: bpy.data.images.load(S + f'tex/{n}.png', check_existing=True)
def lines(m, a, b, p): n = m.node_tree.nodes; n['A'].image, n['B'].image = img(a), img(b); n['P'].inputs[1].default_value = p
def show(o, v): o.hide_render = not v; [show(c, v) for c in o.children]
def hold(loc, yaw, tx=0., ty=0.): HOLD.location = loc; HOLD.rotation_euler = (math.radians(tx), math.radians(ty), math.radians(yaw))
CUTS = (4.62, 8.45, 10.72, 13.35, 18.35)
def set_time(t):
    show(P, False); b = 0.006 * math.sin(t * 1.7); PICK.rotation_euler = (0, 0, math.pi)
    lines(TAG, 'tag1', 'tag2', 0) if t > CUTS[1] else lines(TAG, 'tag0', 'tag1', sm3((t - 5.0) / .45)); lines(BACK, 'back1', 'back2', 0) if t > CUTS[1] else lines(BACK, 'back0', 'back1', sm3((t - 5.35) / .45))
    if t < CUTS[0]: # the shelf; a hand comes in and takes one bottle
        k = sm5((t + .6) / 4.6); look(mixv((-1.5, -7.4, 1.55), (.18, -5.2, 1.05), k), mixv((-.35, -.4, .72), (.12, -.5, .60), k), 50, .55, (0, -.5, .7))
        g = sm5((t - 2.2) / 1.0); up = sm5((t - 3.35) / 1.2); PICK.rotation_euler = (0, 0, 0); show(HERO, False); show(HOLD, True); hold(mixv((0, -.30, 0), (.10, -1.05, .30), up), 5 * up, -4 * up, 2 * up); H.location = mixv((1.5, -1.5, -1.5), (0, 0, 0), g); H.rotation_euler = (0, 0, math.radians(-16 * (1 - g))); show(H, t > 2.15); show(PICK, True); return
    show(HERO, False); show(HOLD, True); H.location = (0, 0, 0); H.rotation_euler = (0, 0, 0)
    if t < CUTS[1]: # tag and bottle side by side: is the name the same?
        k = (t - CUTS[0]) / 3.9; hold((.80, -1.42, -.86 + b), -7 + 2 * k, -5, 3); look(mixv((.18, -4.75, .42), (.22, -4.35, .30), k), (.34, -.95, -.06), 58, 1.7, (.3, -1.1, .0))
    elif t < CUTS[2]: # Rs 199, close
        k = (t - CUTS[1]) / 2.3; lines(TAG, 'tag1', 'tag2', sm3((t - 9.55) / .55)); hold((1.05, -1.5, -.7 + b), -7, -5, 3); look(mixv((-.42, -2.55, -.02), (-.16, -2.30, -.08), k), mixv((-.06, -.72, -.235), (-.03, -.72, -.235), k), 62, .9, (-.05, -.73, -.24))
    elif t < CUTS[3]: # MRP 189, close
        k = (t - CUTS[2]) / 2.6; lines(TAG, 'tag2', 'tag2', 1); lines(BACK, 'back1', 'back2', sm3((t - 11.85) / .55)); hold((.55, -1.6, -.75 + b), lerp(-16, -5, sm5(k * 1.3)), -5, 2); look(mixv((.36, -4.05, -.05), (.44, -3.75, -.12), k), (.55, -1.78, -.19), 68, .8, (.5, -1.79, -.2))
    else: # both numbers in one picture
        lines(TAG, 'tag2', 'tag2', 1); lines(BACK, 'back2', 'back2', 1); k = (t - CUTS[3]) / 5.0
        if t < CUTS[4]: hold((.86, -1.42, -.92 + b), -9 + 2 * k, -5, 3); p = sm5((t - 14.1) / .8) * (1 - sm5((t - 16.7) / .8)); show(P, p > .01); P.location = mixv((-1.4, -1.6, -1.6), (-.50, -.80, -.40), p); look(mixv((.10, -4.9, .30), (.14, -4.55, .22), k), (.30, -.95, -.16), 56, 1.7, (.2, -1.1, -.2))
        else: k = sm5((t - CUTS[4]) / 2.9); hold(mixv((.95, -1.35, -.80 + b), (1.02, -1.25, -.62 + b), k), -10, -5, 3); look(mixv((.15, -5.1, .55), (-.15, -6.6, 1.15), k), mixv((.30, -.9, .05), (.18, -.7, .42), k), 52, .8, (.3, -1.1, .1))
lerp = lambda a, b, t: a + (b - a) * t
def setup(w, h, spp):
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; c = sc.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.use_light_tree = True; c.denoising_prefilter = 'FAST'; c.sample_clamp_indirect = 4; c.transmission_bounces = 0; c.volume_bounces = 0; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True; sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.exposure = .28; r.image_settings.file_format = 'PNG'; r.film_transparent = False
if __name__ == '__main__':
    import time; a = sys.argv[1:]; out, w, h, spp = a[0], int(a[1]), int(a[2]), int(a[3]); setup(w, h, spp)
    for x in a[4:]:
        q = time.time(); set_time(float(x)); sc.render.filepath = f'{out}/t{float(x):07.3f}.png'; bpy.ops.render.render(write_still=True); print(f'frame {x}: {time.time() - q:.1f}s', flush=True)
