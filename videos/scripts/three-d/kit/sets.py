# The 3D kit, part 2: the store, the billing counter and everything on it. Counter top at z = -0.5; 1 unit is about 36 cm of prop
TOP = -.5
def box(name, size, loc, m, bevel=.012, parent=None, seg=3):
    x, y, z = [q / 2 for q in size]; o = mesh(name, [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, parent, False); o.location = loc
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg; o.data.polygons.foreach_set('use_smooth', [True] * 6)
    return o
def card(name, w, h, m, parent=None, th=.012, r=.03): # stands up, picture towards -y
    n = 6; pts = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)): pts += [(cx + r * math.cos(math.radians(a0 + 90 * i / n)), cz + r * math.sin(math.radians(a0 + 90 * i / n))) for i in range(n + 1)]
    k = len(pts); o = mesh(name, [(x, -th / 2, z) for x, z in pts] + [(x, th / 2, z) for x, z in pts], [tuple(range(k)), tuple(range(k, 2 * k))[::-1]] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m, parent, False); l = o.data.uv_layers.new(name='UVMap'); U = [(x / w + .5, z / h + .5) for x, z in pts] * 2; [setattr(l.data[i], 'uv', U[o.data.loops[i].vertex_index]) for i in range(len(o.data.loops))]; return o
def screen(name, file, k=.75): m = picture(name, file, .25, .3); N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; i = [q for q in N if q.type == 'TEX_IMAGE'][0]; L.new(i.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = k; return m
def swap(m, file): [setattr(q, 'image', bpy.data.images.load(S + f'tex/{file}.png', check_existing=True)) for q in m.node_tree.nodes if q.type == 'TEX_IMAGE']
def oak(name='oak', a='#9F7549', b_='#D3AE82', base='#C39A6E'):
    if name in MATS: return MATS[name]
    m = mat(name, base, .46, .10); N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; c = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.7, 9, 9); t = N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 3.2; t.inputs['Detail'].default_value = 8; t.inputs['Distortion'].default_value = .5; r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[0].color = lin(a); r.color_ramp.elements[1].position = .72; r.color_ramp.elements[1].color = lin(b_); L.new(c.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], t.inputs['Vector']); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .10; q.inputs['Distance'].default_value = .01; L.new(t.outputs[0], q.inputs['Height']); L.new(q.outputs[0], b.inputs['Normal']); MATS[name] = m; return m
OAK = oak(); INK = M('ink', '#1B1D23', .42, .15); WALL = M('wall', '#CFC1AB', .88, bumps=((9, 9, 9, .10, .02),)); DARK = M('dark', '#24262C', .5, .1); PALE = M('pale', '#E9E5DB', .55, .1); BLACK = M('black', '#0D0E11', .3, .4); LAMP = M('lamp', '#C98A3A', .35, metal=.7); GLOWM = M('glowm', '#FFDFA8', .5); glow(GLOWM, 9)
BLUE, SAGE, CLAY, CREAM = M('blue', '#7F98B4', .3, .35), M('sage', '#93A78F', .3, .35), M('clay', '#C58A69', .3, .35), M('cream', '#E9E0CF', .3, .35)
def turn_(o, loc, yaw=0, tilt=0): o.location = loc; o.rotation_euler = (math.radians(tilt), 0, math.radians(yaw)); return o
def lathe(name, prof, m, parent=None, n=40): return mesh(name, [(r * math.cos(a), r * math.sin(a), z) for r, z in prof for a in [2 * math.pi * i / n for i in range(n)]], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(prof) - 1) for j in range(n)] + [tuple(range((len(prof) - 1) * n, len(prof) * n))], m, parent)
EXP = 3.4; PROF = [(.255, .125, 0), (.292, .158, .012), (.306, .172, .05), (.31, .176, .12), (.31, .176, 1.12), (.305, .173, 1.22), (.285, .163, 1.31), (.235, .145, 1.385), (.17, .125, 1.43), (.128, .115, 1.455), (.118, .114, 1.50)]
def bottle(name, body, front, parent=None, back=None, lod=1):
    g = link(bpy.data.objects.new(name, None), parent); n = 56; sup = lambda w, d, z: [(math.copysign(abs(math.cos(a)) ** (2 / EXP), math.cos(a)) * w, math.copysign(abs(math.sin(a)) ** (2 / EXP), math.sin(a)) * d, z) for a in [2 * math.pi * i / n for i in range(n)]]; b = mesh(name + 'b', sum([sup(*p) for p in PROF], []), [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(PROF) - 1) for j in range(n)] + [tuple(range(n))[::-1]], body, g); s = b.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = lod
    for side, m in ((-1, front), (1, back)):
        if not m: continue
        nx, nz, w, z0, z1 = 28, 6, .245, .17, .985; V, UV = [], []
        for k in range(nz + 1):
            for q in range(nx + 1): x = -w + 2 * w * q / nx; y = .1768 * (1 - abs(x / .3108) ** EXP) ** (1 / EXP) + .0016; V.append((x * (1 if side < 0 else -1), side * y, z0 + (z1 - z0) * k / nz)); UV.append((q / nx, k / nz))
        o = mesh(name + 'l', V, [(k * (nx + 1) + q, k * (nx + 1) + q + 1, (k + 1) * (nx + 1) + q + 1, (k + 1) * (nx + 1) + q) for k in range(nz) for q in range(nx)], m, g, True); l = o.data.uv_layers.new(name='UVMap'); [setattr(l.data[i], 'uv', UV[o.data.loops[i].vertex_index]) for i in range(len(o.data.loops))]
    lathe(name + 'c', [(.122, 1.47), (.142, 1.475), (.146, 1.49), (.146, 1.74), (.14, 1.758), (.12, 1.766)], INK, g, 48); return g
STOCK = {}
def stock(x, y, z, kind, k=.60, yaw=0):
    m, f = [(SAGE, 'frontC'), (BLUE, 'front'), (CLAY, 'frontW'), (CREAM, 'frontC')][kind % 4]; key = kind % 4
    if key not in STOCK: STOCK[key] = bottle(f'st{key}', m, picture('l' + f, f, .55, .15), lod=0); STOCK[key].location = (0, 0, -60)
    e = link(bpy.data.objects.new('i', None)); e.location = (x, y, z); e.scale = (k,) * 3; e.rotation_euler = (0, 0, math.radians(yaw))
    for c in STOCK[key].children: q = link(bpy.data.objects.new('i', c.data), e); s = q.modifiers.new('s', 'SUBSURF') if c.name.startswith(f'st{key}b') else None; s and setattr(s, 'render_levels', 1)
def framed(w, h, loc, m, frame='oakf'): box('fr', (w + .16, .10, h + .16), loc, M(frame, '#A87C50', .45), .02); c = card('ps', w, h, m); c.location = (loc[0], loc[1] - .06, loc[2])
def lamp(x, y, z): box('cord', (.03, .03, 3), (x, y, z + 1.9), INK, 0); o = lathe('lm', [(.46, .0), (.16, .36), (.10, .42)], LAMP); o.location = (x, y, z); b = blob((x, y, z + .05), (.30, .30, .22), GLOWM, None, seg=24, rings=12)
def rack(x0, x1, y, zs, depth=1.4):
    [box('sh', (x1 - x0, depth, .09), ((x0 + x1) / 2, y, z), OAK) for z in zs]; box('bk', (x1 - x0 + .16, .08, zs[-1] - zs[0] + 1.9), ((x0 + x1) / 2, y + depth / 2 + .02, (zs[0] + zs[-1]) / 2 + .7), WALL, .01); [box('post', (.10, depth, zs[-1] - zs[0] + 2.0), (x, y, (zs[0] + zs[-1]) / 2 + .7), INK) for x in (x0 - .05, x1 + .05)]; [box('rl', (x1 - x0, .03, .26), ((x0 + x1) / 2, y - depth / 2 - .015, z - .11), INK, .006) for z in zs]
def bag(x, y, z, c, k=1.):
    m = M('bag' + c, c, .8); e = empty('bag', None, (x, y, z)); e.scale = (k,) * 3; box('b', (.62, .26, .78), (0, 0, .39), m, .012, e); [tube([(-.13, s * .10, .77), (-.12, s * .10, .93), (0, s * .10, .985), (.12, s * .10, .93), (.13, s * .10, .77)], .012, m, e, res=3) for s in (-1, 1)]; c2 = card('lg', .24, .24, LIME, e, .006, .06); c2.location = (0, -.134, .40)
def behind(y=3.4, poster=0., clock=None, cx=2.1, shelves=True, sign=None): # the wall behind the cashier
    box('w', (30, .2, 16), (0, y + .1, 1.5), WALL, 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False)
    if poster is not None: framed(1.36, 1.75, (poster, y - .06, 1.86), picture('poster', 'poster', .4))
    if clock: lathe_ = cuff(None, (cx, y - .10, 2.25), (0, -1, 0), .40, .12, INK, .05); d = disc(None, (cx, y - .06, 2.25), (0, -1, 0), .40, .02, WHITE); c = card('ck', .76, .76, picture('clk' + clock, 'clk' + clock, .4), None, .01, .379); c.location = (cx, y - .13, 2.25)
    if sign is not None: box('sg', (1.75, .08, .47), (sign, y - .10, 3.05), INK, .02); c = card('sgc', 1.7, .437, picture('billing', 'billing', .4)); c.location = (sign, y - .15, 3.05)
    if shelves:
        for x0, x1 in ((-4.6, -1.35), (1.35, 4.6)):
            for z in (.02, 1.02) if x0 > 0 or True else (): box('ws', (x1 - x0, .62, .08), ((x0 + x1) / 2, y - .32, z), OAK)
            for i in range(5):
                xx = x0 + .36 + i * .64
                if (i + (x0 > 0)) % 3 == 2: bag(xx, y - .32, .06, ['#D8C6A6', '#24262C'][i % 2], .82)
                else: [stock(xx - .12 + .27 * j, y - .34, .06, i + (x0 > 0) * 2, .40) for j in range(2)]
                if not (clock and abs(xx - cx) < .9) and not (poster is not None and abs(xx - poster) < 1.2): [stock(xx - .12 + .27 * j, y - .34, 1.06, i + 1 + (x0 > 0), .40) for j in range(2)]
def storefloor(y=0.): # the shop, seen from the counter; y moves it
    Z0 = -5.4; box('wl', (34, .2, 15), (0, 16.1 + y, 1), WALL, 0); box('ce', (34, 26, .2), (0, 7 + y, 6.6), M('ceil', '#EFE9DE', .9), 0); mesh('fl', [(-17, -8 + y, Z0), (17, -8 + y, Z0), (17, 18 + y, Z0), (-17, 18 + y, Z0)], [(0, 1, 2, 3)], M('floor', '#C9B69C', .35, .10), None, False); framed(2.05, 2.64, (0, 15.9 + y, 2.55), picture('poster', 'poster', .4)); rack(-7.6, -1.95, 9.2 + y, (-4.6, -3.0, -1.4, .2, 1.8, 3.4))
    [stock(-7.35 + j * .435, 8.85 + y, z + .045, j // 3 + i, .62) for i, z in enumerate((-3.0, -1.4, .2, 1.8, 3.4)) for j in range(13)]; cs = [cloth(c) for c in ('#B0573A', '#3C567E', '#5E7F6B', '#C8973C')]
    def kurta(x, yy, z, m, yaw): pr = [(-.62, 0), (-.80, -.55), (-.58, -.72), (-.50, -.50), (-.58, -2.5), (.58, -2.5), (.50, -.50), (.58, -.72), (.80, -.55), (.62, 0), (.18, .12), (0, .0), (-.18, .12)]; n = len(pr); o = mesh('k', [(a, -.07, b) for a, b in pr] + [(a, .07, b) for a, b in pr], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], m, None, False); turn_(o, (x, yy, z), yaw); w = o.modifiers.new('b', 'BEVEL'); w.width = .05; w.segments = 3
    [kurta(2.15 + i * .42, 9.6 + .05 * (i % 2) + y, 2.9, cs[(i // 3) % 4], 58) for i in range(13)]; box('rail', (6.2, .09, .09), (4.6, 9.6 + y, 3.22), INK, .03); [box('leg', (.09, .09, 8.7), (x, 9.6 + y, -1.1), INK, .02) for x in (1.55, 7.7)]; box('tb', (3.6, 1.8, .12), (.0, 12.2 + y, -1.5), OAK); [box('fold', (.96, 1.1, .17), (-1.12 + i * 1.12, 12.0 + y, -1.33 + .185 * k), cs[(i * 3 + 1) % 4], .07) for i in range(3) for k in range(5 - i % 2)]; [lamp(x, 11.0 + y, 3.62) for x in (-5.2, -1.75, 1.75, 5.2)]
    area((-3, 2 + y, 6.2), (-2, 10 + y, 0), 6, 900, '#FFEFD8', 4); area((5, 3 + y, 5.5), (4, 10 + y, 0), 5, 520, '#FFF3E2', 4); area((0, 13 + y, 6.3), (0, 15.9 + y, 2.0), 5, 260, '#FFE3B8', 1.)
def counter(x0=-5., x1=5., y0=-1.62, y1=-.60): box('ct', (x1 - x0, y1 - y0, .09), ((x0 + x1) / 2, (y0 + y1) / 2, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .015); box('cf', (x1 - x0 - .1, y1 - y0 - .16, 1.75), ((x0 + x1) / 2, (y0 + y1) / 2, TOP - .97), INK, .02); box('cl', (x1 - x0 - .1, .012, .05), ((x0 + x1) / 2, y0 + .078, TOP - .30), LIME, 0)
# ---------------------------------------------------------------- things on the counter
def qr_stand(loc, yaw=0, tilt=-12, fake=True, parent=None, base=True):
    g = empty('qr', parent); turn_(g, loc, yaw); p = empty('qrp', g, (0, 0, .385)); p.rotation_euler = (math.radians(tilt), 0, 0); a = card('acr', .545, .765, M('acr', '#DCE6EA', .08, .8), p, .020, .03); f = card('qrc', .50, .722, picture('qr_store', 'qr_store', .4, .5), p, .004, .012); f.location = (0, -.013, 0); st = None
    if base: box('bs', (.545, .24, .022), (0, .02, .011), M('acr', '#DCE6EA', .08, .8), .006, g)
    if fake: st = sticker(p); peel(st, 0)
    return g, p, st
SW, SH, SZ = .392, .464, -.030
def sticker(parent, nx=36, nz=42):
    m = picture('qr_fake', 'qr_fake', .55); N, L = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; i = [q for q in N if q.type == 'TEX_IMAGE'][0]; geo = N.new('ShaderNodeNewGeometry'); mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[7].default_value = lin('#D9D3C2'); L.new(geo.outputs['Backfacing'], mx.inputs[0]); L.new(i.outputs[0], mx.inputs[6]); L.new(mx.outputs[2], b.inputs['Base Color'])
    G = [(-SW / 2 + SW * q / nx, -SH / 2 + SH * k / nz) for k in range(nz + 1) for q in range(nx + 1)]; o = mesh('stk', [(x, 0, z) for x, z in G], [(k * (nx + 1) + q, k * (nx + 1) + q + 1, (k + 1) * (nx + 1) + q + 1, (k + 1) * (nx + 1) + q) for k in range(nz) for q in range(nx)], m, parent, True); l = o.data.uv_layers.new(name='UVMap'); [setattr(l.data[i], 'uv', (G[o.data.loops[i].vertex_index][0] / SW + .5, G[o.data.loops[i].vertex_index][1] / SH + .5)) for i in range(len(o.data.loops))]; o['grid'] = [c for p in G for c in p]; return o
def peel(o, k, r=.055, d=(.62, .78)): # rolls the sticker off from the corner that d points to; returns where that corner is
    G = np.array(o['grid']).reshape(-1, 2); d = unit(d); s = G @ d; hi, lo = s.max(), s.min(); L = hi - (hi - lo + .02) * k; e = np.maximum(s - L, 0); a = np.minimum(e / r, math.pi * .86); ex = np.maximum(e - r * math.pi * .86, 0); ns = L + r * np.sin(a) + ex * math.cos(math.pi * .86); h = r * (1 - np.cos(a)) + ex * math.sin(math.pi * .86); ds = np.where(e > 0, ns - s, 0); P = np.c_[G[:, 0] + d[0] * ds, -.0185 - np.where(e > 0, h, 0), G[:, 1] + SZ + d[1] * ds]; o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); o.data.update(); return P[int(np.argmax(s))]
def sound_box(loc, yaw=0, on=False, parent=None):
    g = empty('sb', parent); turn_(g, loc, yaw); box('sbb', (.40, .24, .44), (0, 0, .225), PALE, .045, g, 6); f = card('sbs', .30, .14, screen('sbs', 'sb1' if on else 'sb0', 1.2 if on else .1), g, .008, .015); f.location = (0, -.123, .315); c = card('sbl', .28, .062, picture('sbl', 'sbl', .5), g, .004, .008); c.location = (0, -.122, .195); [disc(g, (-.10 + .04 * i, -.120, .075 + .035 * j), (0, -1, 0), .010, .003, DARK, 12) for i in range(6) for j in range(3)]; led = box('led', (.30, .012, .014), (0, -.121, .418), M('led', '#33363D', .3), .005, g); return g, f, led
def sound_on(on): swap(MATS['sbs'], 'sb1' if on else 'sb0'); MATS['sbs'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.3 if on else .1; b = MATS['led'].node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = lin('#B9EA2B' if on else '#33363D'); b['Emission Color'].default_value = lin('#B9EA2B'); b['Emission Strength'].default_value = 3. if on else 0
def pos(loc, yaw=0, file='pos_b0', k=1., parent=None): g = empty('pos', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; box('pb', (1.24, .07, .82), (0, 0, .66), BLACK, .03, g, 5); c = card('ps', 1.16, .725, screen('posm', file, .55), g, .006, .012); c.location = (0, -.038, .67); box('pn', (.16, .09, .30), (0, .06, .20), DARK, .02, g); box('pf', (.46, .34, .03), (0, .05, .015), DARK, .012, g); return g, c
def printer(loc, yaw=0): g = empty('pr'); turn_(g, loc, yaw); box('prb', (.50, .50, .36), (0, 0, .18), DARK, .045, g, 6); box('prs', (.40, .035, .012), (0, -.05, .362), BLACK, .003, g); box('prt', (.44, .26, .02), (0, -.16, .362), BLACK, .008, g); box('prl', (.05, .012, .018), (.17, -.252, .28), LIME, .004, g); return g
def slip(g, n=30): # the paper that comes out of the printer
    W, H = .37, .656; G = [(-W / 2 + W * q / 6, H * k / n) for k in range(n + 1) for q in range(7)]; o = mesh('slip', [(x, 0, z) for x, z in G], [(k * 7 + q, k * 7 + q + 1, (k + 1) * 7 + q + 1, (k + 1) * 7 + q) for k in range(n) for q in range(6)], picture('slip', 'slip', .7), g, True); l = o.data.uv_layers.new(name='UVMap'); [setattr(l.data[i], 'uv', (G[o.data.loops[i].vertex_index][0] / W + .5, G[o.data.loops[i].vertex_index][1] / H)) for i in range(len(o.data.loops))]; o['grid'] = [c for p in G for c in p]; o['H'] = H; return o
def feed(o, k): G = np.array(o['grid']).reshape(-1, 2); up = G[:, 1] - o['H'] * (1 - k); u = np.maximum(up, 0); P = np.c_[G[:, 0], -.05 + .30 * u ** 2, .355 + np.where(up > 0, u * (1 - .18 * u), up)]; o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); o.data.update()
def scanner(loc, yaw=0): g = empty('sc'); turn_(g, loc, yaw); lathe('scb', [(.20, 0), (.20, .03), (.06, .05), (.045, .28), (.06, .33)], DARK, g); h = empty('sch', g, (0, 0, .46)); h.rotation_euler = (math.radians(12), 0, 0); box('scx', (.42, .30, .34), (0, 0, 0), DARK, .07, h, 6); w = card('scw', .31, .21, M('scw', '#2A0A0C', .1, .8), h, .006, .03); w.location = (0, -.152, .01); return g, h
def note(v, parent=None, th=.004, w=.44): h = w * .44; o = card(f'n{v}', w, h, picture(f'n{v}', f'n{v}', .75), parent, th, .006); return o
def notes(v, n, loc, yaw=0): # a neat pile lying flat
    g = empty('pile'); turn_(g, loc, yaw); rnd = np.random.RandomState(v + n)
    for i in range(n): o = note(v, g); o.rotation_euler = (math.radians(-90), 0, math.radians(rnd.uniform(-2.4, 2.4))); o.location = (rnd.uniform(-.006, .006), rnd.uniform(-.006, .006), .004 + .0062 * i)
    return g
def coins(loc, n=7):
    rnd = np.random.RandomState(5); m = [M('coin1', '#B9BCC2', .28, metal=1), M('coin2', '#C9A24B', .3, metal=1)]
    for i in range(n): a = i * 2.4; c = disc(None, (loc[0] + .085 * math.sqrt(i) * math.cos(a), loc[1] + .085 * math.sqrt(i) * math.sin(a), loc[2] + .001 + .014 * (i % 2)), (rnd.uniform(-.05, .05), rnd.uniform(-.05, .05), 1), .062 if i % 2 else .054, .013, m[i % 2])
def phone(file, parent=None): g = empty('phone', parent); box('phb', (.252, .030, .522), (0, 0, 0), BLACK, .014, g, 5).modifiers['b'].width = .0145; c = card('phs', .236, .495, screen('phs', file, .8), g, .003, .020); c.location = (0, -.0165, 0); return g, c
def pen(parent, m=None): # its point is at 0, it leans along (.35, .25, .9)
    q = Vector((.42, .20, .88)).to_track_quat('Z', 'Y'); g = empty('pen', parent); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = q; lathe('p1', [(.003, 0), (.012, .035), (.020, .06), (.020, .50), (.016, .52)], m or M('penb', '#1F4FA3', .3, .4), g, 24); lathe('p2', [(.0215, .30), (.0215, .53), (.014, .545)], INK, g, 24); return g
def forearm(rig, L, x, bend=(0, 0, 0), length=1.3, side=-1): # the arm behind a hand whose wrist is at 0 and whose fingers point along x
    b = -unit(np.array(unit(x)) + np.array(bend)); A = np.array(b); pts = [np.array(q) * length for q in (0 * A, .12 * A, .45 * A, A)]; tube([tuple(q) for q in pts], [.074, .082, .100, .125], skin2(L), rig); ax = Vector(b)
    if L['fit'] in ('kurti', 'jacket', 'shirt', 'kurta'): c = A * .30; fn = lambda P: smax(cone(P, c, A * length, .115, .165), (c - P) @ A, .012); q = np.array((c, A * length)); v, t = iso(fn, tuple(q.min(0) - .2), tuple(q.max(0) + .2), .012); soft(mesh('slv', v, t, fabric(L), rig), 3); cuff(rig, tuple(c + A * .05), ax, .121, .075, cloth(L['trim'])); at = .17
    else: at = .10
    if L.get('watch') and side < 0: cuff(rig, tuple(A * at), ax, .086, .050, STRAP, .010); return at, A
    if L.get('bangles'): [cuff(rig, tuple(A * (at + .034 * i)), ax, .089, .018, M('bg' + c, c, .25, metal=.7 if c == '#D9A441' else 0, coat=.4), .012) for i, c in enumerate(L['bangles'])]
    return at, A
def handrig(who, shape, x, n, side=-1, bend=(0, 0, 0), step=.0072, length=1.3): # a hand on its own, for close-ups: move the empty it returns
    L = LOOK[who]; g = empty('hr'); put_hand(shape, (0, 0, 0), x, n, side, skin2(L), nail_(L), g, step, along=-unit(np.array(unit(x)) + np.array(bend))); r = forearm(g, L, x, bend, length, side)
    if L.get('watch') and side < 0: at, A = r; o = unit(np.array(n, float) - A * (np.array(n, float) @ A)); disc(g, tuple(A * at + o * .088), tuple(o), .064, .022, GOLD); disc(g, tuple(A * at + o * .1095), tuple(o), .054, .003, DIAL)
    return g
def studio(c=(0, 0, 1.3), k=1.): area((c[0] - 2.6, c[1] - 4.2, c[2] + 2.1), c, 2.6, 225 * k, '#FFF0DC'); area((c[0] + 3.6, c[1] - 3.6, c[2] + .2), c, 2.8, 62 * k, '#DCE8FF'); area((c[0] + 3.0, c[1] + 2.6, c[2] + 1.9), c, 1.4, 90 * k, '#FFE3BC'); area((c[0] - 3.4, c[1] + 2.2, c[2] + 1.1), c, 1.4, 40 * k, '#FFF3E0')
def desk(c=(0, -1.1, -.4), k=1.): area((c[0] - 1.7, c[1] - 1.2, c[2] + 2.3), c, 1.3, 62 * k, '#FFF1DC'); area((c[0] + 2.0, c[1] - 1.4, c[2] + 1.2), c, 1.6, 20 * k, '#DCE8FF'); area((c[0] + .6, c[1] + 2.2, c[2] + 1.8), c, 1.2, 30 * k, '#FFE8C8')
