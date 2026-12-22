# the store behind the characters: shelves, folded shirts, kurtas, lamps, the framed DSR poster. Same scale and camera as people3d.py
import os, sys
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/scene.py').read().split("# ---------- the shelf")[0])
def rack(x0, x1, y, zs, depth=1.5, back=True):
    [box('sh', (x1 - x0, depth, .09), ((x0 + x1) / 2, y, z), OAK) for z in zs]; back and box('bk', (x1 - x0 + .16, .08, zs[-1] - zs[0] + 1.9), ((x0 + x1) / 2, y + depth / 2 + .02, (zs[0] + zs[-1]) / 2 + .7), WALL2, .01)
    for x in (x0 - .05, x1 + .05): box('post', (.10, depth, zs[-1] - zs[0] + 2.0), (x, y, (zs[0] + zs[-1]) / 2 + .7), INK)
    [box('rl', (x1 - x0, .03, .26), ((x0 + x1) / 2, y - depth / 2 - .015, z - .11), INK, .006) for z in zs]
WALL2 = mat('wall2', '#CFC3B0', .85); FLOOR = mat('floor', '#CDBBA2', .32, .10, bump=(1.2, .05)); CEIL = mat('ceil', '#EFE9DE', .9); NAVY = mat('navy', '#3C567E', .85); SKY = mat('sky', '#8FA9C6', .85); TERRA = mat('terra', '#C4623F', .85); GREEN = mat('green', '#5E7F6B', .85); GOLDW = mat('goldw', '#D9A441', .8); LAMP = mat('lamp', '#C98A3A', .35, metal=.7); GLOW = mat('glow', '#FFE7BD', .5); b = GLOW.node_tree.nodes['Principled BSDF'].inputs; b['Emission Color'].default_value = lin('#FFDFA8'); b['Emission Strength'].default_value = 9
POSTER = paper('poster', 'poster', rough=.35); SIGN = paper('sign', 'sign', rough=.4); Z0 = -5.4
mesh('fl', [(-16, -4, Z0), (16, -4, Z0), (16, 18, Z0), (-16, 18, Z0)], [(0, 1, 2, 3)], FLOOR); box('wall', (32, .2, 14), (0, 16.1, 1), WALL, 0); box('ce', (32, 24, .2), (0, 7, 6.6), CEIL, 0)
def framed(w, h, loc, m): f = box('fr', (w + .22, .12, h + .22), loc, mat('oakf', '#A87C50', .45), .02); c = card('ps', w, h, m); c.location = (loc[0], loc[1] - .07, loc[2]); return f
framed(2.05, 2.64, (0, 15.9, 2.55), POSTER)
# left: daily needs, bottles in tidy rows
G = {}
def bott(x, y, z, m, fr, k=.60):
    key = m.name
    if key not in G: G[key] = bottle('b' + key, m, fr, INK, lod=0); G[key].location = (0, 0, -60)
    e = link(bpy.data.objects.new('i', None)); e.location = (x, y, z); e.scale = (k,) * 3
    for c in G[key].children: q = link(bpy.data.objects.new('i', c.data), e); [setattr(q.modifiers.new('s', 'SUBSURF'), 'render_levels', 1) for _ in ([1] if c.name.endswith('b') else [])]
FC = paper('fc', 'frontC'); FW = paper('fw', 'frontW'); KINDS = [(SAGE, FC), (BLUE, FRONT), (CLAY, FW), (CREAM, FC)]
rack(-7.6, -1.95, 9.2, (-4.6, -3.0, -1.4, .2, 1.8, 3.4))
for i, z in enumerate((-3.0, -1.4, .2, 1.8, 3.4)):
    for j in range(13): m, f = KINDS[(j // 3 + i) % 4]; bott(-7.35 + j * .435, 8.85, z + .045, m, f, .62)
s = box('sg', (2.9, .1, .78), (-4.6, 8.3, 5.35), INK, .02); c = card('sgc', 2.8, .72, SIGN); c.location = (-4.6, 8.24, 5.35)
# right: a rail of kurtas and a table of folded shirts
def kurta(x, y, z, m, yaw):
    pr = [(-.62, 0), (-.80, -.55), (-.58, -.72), (-.50, -.50), (-.58, -2.5), (.58, -2.5), (.50, -.50), (.58, -.72), (.80, -.55), (.62, 0), (.18, .12), (0, .0), (-.18, .12)]; n = len(pr); o = mesh('k', [(a, -.07, b) for a, b in pr] + [(a, .07, b) for a, b in pr], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], m, None, False); o.location = (x, y, z); o.rotation_euler = (0, 0, math.radians(yaw)); w = o.modifiers.new('b', 'BEVEL'); w.width = .05; w.segments = 3; return o
[kurta(2.15 + i * .42, 9.6 + .05 * (i % 2), 2.9, [TERRA, NAVY, GREEN, GOLDW][(i // 3) % 4], 58) for i in range(13)]
rl = box('rail', (6.2, .09, .09), (4.6, 9.6, 3.22), INK, .03); [box('leg', (.09, .09, 8.7), (x, 9.6, -1.1), INK, .02) for x in (1.55, 7.7)]
box('tb', (3.6, 1.8, .12), (.0, 12.2, -1.5), OAK); [box('tl', (.12, .12, 3.9), (x, 12.2, -3.5), INK, .02) for x in (-1.7, 1.7)]
for i, m in enumerate((NAVY, SKY, TERRA)): [box('fold', (.96, 1.1, .17), (-1.12 + i * 1.12, 12.0, -1.33 + .185 * k), m, .07) for k in range(5 - i % 2)]
for x in (-5.2, -1.75, 1.75, 5.2):
    box('cord', (.03, .03, 2.1), (x, 11.0, 5.05), INK, 0); V = [((r) * math.cos(a), (r) * math.sin(a), z) for r, z in ((.10, .42), (.16, .36), (.46, .0), (.44, 0)) for a in [2 * math.pi * i / 40 for i in range(40)]]; o = mesh('lm', V, [(i * 40 + j, i * 40 + (j + 1) % 40, (i + 1) * 40 + (j + 1) % 40, (i + 1) * 40 + j) for i in range(3) for j in range(40)], LAMP); o.location = (x, 11.0, 3.62); V = [(.30 * math.sin(p) * math.cos(a), .30 * math.sin(p) * math.sin(a), .22 * math.cos(p)) for p in [math.pi * i / 10 for i in range(11)] for a in [2 * math.pi * j / 24 for j in range(24)]]; o = mesh('bl', V, [(i * 24 + j, (i + 1) * 24 + j, (i + 1) * 24 + (j + 1) % 24, i * 24 + (j + 1) % 24) for i in range(10) for j in range(24)], GLOW); o.location = (x, 11.0, 3.66)
def area(loc, tgt, size, power, color, sy=None):
    d = bpy.data.lights.new('a', 'AREA'); d.energy = power; d.size = size; d.color = lin(color)[:3]
    if sy: d.shape = 'RECTANGLE'; d.size_y = sy
    o = link(bpy.data.objects.new('a', d)); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
area((-3, 2, 6.2), (-2, 10, 0), 6, 900, '#FFEFD8', 4); area((5, 3, 5.5), (4, 10, 0), 5, 520, '#FFF3E2', 4); area((0, 13, 6.3), (0, 15.9, 2.0), 5, 260, '#FFE3B8', 1.)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = lin('#EFE6D8'); w.node_tree.nodes['Background'].inputs[1].default_value = .35
cam = link(bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))); sc.camera = cam
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/scene.py').read().split("lerp = lambda")[1].split("if __name__")[0].join(["lerp = lambda", ""]))
if __name__ == '__main__':
    import time; out, W, spp, stop, tx, tz, lens = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), *map(float, sys.argv[4:8]); setup(W, round(W * 9 / 16), spp); cam.location = (0, -8.6, 1.42); cam.rotation_euler = (Vector((tx, 0, tz)) - Vector(cam.location)).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = lens; cam.data.dof.use_dof = stop > 0; cam.data.dof.focus_distance = 8.6; cam.data.dof.aperture_fstop = max(stop, .1); sc.view_settings.exposure = .15; t = time.time(); sc.render.filepath = out; bpy.ops.render.render(write_still=True); print('RENDER', round(time.time() - t, 1))
