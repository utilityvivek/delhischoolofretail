# Selling Without Pressure, "Suggesting the Right Product": every shot.   python swp2.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'suggest-the-right-product'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def table(y=-1.15, d=1.1, w=6.): box('ct', (w, d, .09), (0, y, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at): HX, HN = (-.66, .60, -.28), (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22)); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
def stand(name, file, w, h, loc, tilt=-10, yaw=0): g = empty(name); turn_(g, loc, yaw); c = card(name, w, h, picture(name, file, .6), g, .010, .012); c.rotation_euler = (math.radians(tilt), 0, 0); c.location = (0, 0, h / 2 * math.cos(math.radians(tilt))); return c
NK = 'nikhilstaff'; MO = 'mohan'
LOOK[MO] = dict(f=0, skin=0, hair='short', haircolor='#77757A', stache=1, fit='shirt', top='#4A6288', trim='#3C5174', leg='#1F2A3D', shoe='#15171C', tie='#1B2436', watch=1)
def guard(loc, yaw, arms=('down', 'down'), **k): # Mohan ji: uniform, cap, name plate
    a = person(MO, loc, yaw, arms=arms, **k); G = [c for c in a['H'].children if c.type == 'EMPTY'][0]; m = M('capm', '#22304A', .75, sheen=.35, bumps=CLOTH)
    c = lathe('cap', [(.535, 1.915), (.550, 1.925), (.550, 2.06), (.655, 2.19), (.660, 2.225), (.60, 2.275), (.38, 2.36), (0, 2.39)], m, G, 72); c.scale = (1, .96, 1); b = lathe('capb', [(.552, 1.918), (.560, 1.925), (.560, 2.045), (.552, 2.052)], M('capb', '#10131A', .3, .4), G, 72); b.scale = (1, .96, 1); disc(G, (0, -.598, 2.135), (0, -1, .25), .066, .02, GOLD)
    V = []; n = 24
    for r, z in ((.52, 1.945), (.64, 1.915), (.755, 1.865)):
        for i in range(n + 1): t = math.radians(-62 + 124 * i / n); q = .52 + (r - .52) * math.cos(t * 1.42) ** .7 if abs(t * 1.42) < math.pi / 2 else .52; V.append((q * math.sin(t), -q * .96 * math.cos(t), 1.945 - (1.945 - z) * (q - .52) / max(1e-6, r - .52) if r > .52 else z))
    o = mesh('visor', V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(2) for i in range(n)], M('visor', '#0D0E11', .18, .7), G); q = o.modifiers.new('so', 'SOLIDIFY'); q.thickness = .022
    plate(a['R'], .175, .05, .40, -.305, picture('secb', 'secb', .35, .3), r=.012, th=.06, uv=True, x0=.315); return a
# ---- shoes: toe towards +x, about 29 cm long, standing on z = 0
def shoe(c, sole, th, parent=None, inside='#2A2C32', lace='#F4F2EC', heel=None, tape=False, rough=.5):
    g = empty('shoe_', parent); D2 = lambda P: smin(smin(cone(P * (1, 1, 0), (-.285, 0, 0), (-.05, -.004, 0), .108, .102), cone(P * (1, 1, 0), (-.05, -.004, 0), (.185, .010, 0), .102, .138), .05), cone(P * (1, 1, 0), (.185, .010, 0), (.275, .016, 0), .138, .118), .05)
    H = lambda x: np.interp(x, (-.42, -.34, -.24, -.12, -.02, .08, .18, .28, .36, .42), (.275, .290, .262, .235, .225, .190, .148, .122, .100, .06))
    def up(P):
        z = P[..., 2] - th; h = H(P[..., 0]); t = np.clip(z / h, 0, 1.2); d = smax(D2(P) + .006 + .050 * t ** 2.2, z - h, .055); d = smax(d, -z - .01, .01); return smax(d, -ell(P, (-.205, 0, th + .30), (.158, .066, .205)), .018)
    v, f = iso(up, (-.45, -.19, 0), (.45, .19, th + .36), .0075); ce = v[f].mean(1); idx = np.zeros(len(f)); thr = (np.abs(ce[:, 1]) < .040) & (ce[:, 0] > -.06) & (ce[:, 0] < .150) & (ce[:, 2] > th + .10); idx[thr] = 1; inn = (((ce[:, 0] + .205) / .166) ** 2 + (ce[:, 1] / .074) ** 2 < 1) & (ce[:, 2] < th + H(ce[:, 0]) - .012) & (ce[:, 2] > th + .06); idx[inn] = 1; heel and idx.__setitem__((ce[:, 0] < -.345) & (ce[:, 2] > th + .13), 2)
    m = M('sh' + c, c, rough, .12, bumps=((40, 40, 40, .06, .006),)); soft(mesh('upper', v, f, [m, M('shi' + inside, inside, .8), M('shh' + (heel or c), heel or c, .5)], g, idx=idx), 2, .4); T = BVHTree.FromPolygons([tuple(p) for p in v], [tuple(int(i) for i in q) for q in f]); top = lambda x, y, o=.006: (lambda h: h[0] + h[1] * o if h[0] else Vector((x, y, th + .2)))(T.ray_cast(Vector((x, y, 2)), Vector((0, 0, -1))))
    so = lambda P: smax(D2(P) - .010, np.abs(P[..., 2] - th / 2) - th / 2, .014); v2, f2 = iso(so, (-.45, -.20, -.02), (.45, .20, th + .02), .0085); soft(mesh('sole_', v2, f2, M('sso' + sole, sole, .6), g), 1, .3)
    if th > .06: gr = lambda P: np.maximum(np.abs(D2(P) - .010) - .0035, np.abs(P[..., 2] - th * .42) - .006); v3, f3 = iso(gr, (-.45, -.20, th * .42 - .02), (.45, .20, th * .42 + .02), .004); mesh('groove', v3, f3, M('gv', '#8E939C', .6), g)
    LM = M('lc' + lace, lace, .75); tg = blob((-.070, 0, th + .222), (.072, .052, .020), M('shi' + inside, inside, .8), g, rot=(0, math.radians(26), 0))
    for i in range(5): x = -.035 + .040 * i; tube([top(x, y, .007 + .004 * (abs(y) < .03)) for y in (-.066, -.034, 0, .034, .066)], .0085, LM, g, res=3); i < 4 and [tube([top(x + .040 * k, s * (.060 - .120 * k), .012) for k in (0, .33, .66, 1)], .0075, LM, g, res=3) for s in (-1, 1)]
    [tube([top(-.035, 0, .012), top(-.045, s * .045, .030), top(-.02, s * .085, .022), top(.02, s * .050, .020), top(-.030, 0, .014)], .0075, LM, g, res=3) for s in (-1, 1)]
    if tape: tp = lambda P: np.maximum(np.minimum(up(P), so(P)) - .007, np.abs(P[..., 0] - .235 + .18 * P[..., 1]) - .055); v4, f4 = iso(tp, (.05, -.22, -.03), (.42, .22, th + .30), .007); mesh('tape', v4, f4, M('tapem', '#C9BFA8', .7, bumps=((90, 90, 90, .25, .01),)), g)
    return g
KIND = dict(white=dict(c='#F1EFE8', sole='#D3B386', th=.040, inside='#CFCBC0', lace='#FFFFFF', heel='#7F98B4'), black=dict(c='#1F2126', sole='#4A4E57', th=.092, inside='#33363D', lace='#17181C', rough=.38), grey=dict(c='#7B8492', sole='#E4E1D8', th=.085, inside='#4B515C', lace='#E9E6DD'), old=dict(c='#34322F', sole='#5B554C', th=.046, inside='#55504A', lace='#4A4641', rough=.85))
def pairof(kind, loc, yaw=0, k=1., gap=.175, taped=False, parent=None): # two shoes side by side
    g = empty('pair', parent); turn_(g, loc, yaw); g.scale = (k,) * 3
    for s in (-1, 1): q = shoe(**KIND[kind], parent=g, tape=taped and s < 0); q.location = (.03 * (s < 0), s * gap, 0); q.scale = (1, s, 1); q.rotation_euler = (0, 0, math.radians(-3 * s))
    return g
def shoebox(loc, yaw=0, k=1., lid=True, inside=True): # returns the box and its lid
    g = empty('sbx'); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('sbm', '#C9A57C', .8); W, D, H = 1.06, .72, .36; box('b0', (W, D, .015), (0, 0, .008), m, .003, g); [box('b1', (W, .015, H), (0, s * D / 2, H / 2), m, .003, g) for s in (-1, 1)]; [box('b2', (.015, D, H), (s * W / 2, 0, H / 2), m, .003, g) for s in (-1, 1)]; c = card('boxl', .62, .227, picture('boxl', 'boxl', .6), g, .004, .008); c.location = (-.10, -D / 2 - .012, .145)
    if inside:
        t = M('tissue', '#F7F5EE', .9, bumps=((7, 7, 7, .8, .06),)); rnd = np.random.RandomState(3); [blob((rnd.uniform(-.42, .42), rnd.uniform(-.21, .21), .04), (.14, .11, .05), t, g, rot=tuple(rnd.uniform(-.4, .4, 3)), seg=20, rings=12) for _ in range(16)]
        for s in (-1, 1): q = shoe(**KIND['white'], parent=g); q.location = (.02 * s, s * .175, .035); q.rotation_euler = (math.radians(8 * s), 0, math.radians(0 if s > 0 else 180)); q.scale = (1.06, s, 1.)
    l = empty('sbl', g); l.location = (0, 0, H + .012); lm = M('sblm', '#1E2027', .6, .1); box('l0', (W + .05, D + .05, .015), (0, 0, .02), lm, .004, l); [box('l1', (W + .05, .014, .10), (0, s * (D + .05) / 2, -.025), lm, .003, l) for s in (-1, 1)]; [box('l2', (.014, D + .05, .10), (s * (W + .05) / 2, 0, -.025), lm, .003, l) for s in (-1, 1)]; [bpy.data.objects.remove(o, do_unlink=True) for o in kids(l)[::-1]] if not lid else None; return g, (l if lid else None)
# ---- close-ups
def sbox(): # every morning, at his home
    s = S_(); box('hw', (12, .1, 8), (0, 1.0, 1.0), M('hwm', '#B9C6C0', .9)); box('ct', (8, 2.8, .09), (0, -.7, TOP - .045), oak('oakm', '#8A6444', '#B08660', '#9E7550'), .015); g, l = shoebox((-.05, -1.0, TOP), 7); l.parent = None; h = handrig(MO, 'pinch', (-.90, .30, -.22), (-.10, .25, .95), -1, bend=(.0, .05, .25)); T = Vector((.50, -1.22, TOP + .40)); aim(h, 'pinch', (-.90, .30, -.22), (-.10, .25, .95), -1, T); bpy.context.view_layer.update(); mw = g.matrix_world.copy(); l.parent = h; l.matrix_parent_inverse = h.matrix_world.inverted() if False else __import__('mathutils').Matrix.Translation(-h.location) ; l.matrix_basis = mw @ __import__('mathutils').Matrix.Translation((0, 0, .372))
    area((-2.6, -1.4, 2.0), (0, -.9, -.3), 1.2, 92, '#FFE9C4'); area((2.2, -2.4, 1.2), (0, -.9, -.3), 1.6, 20, '#CFE0FF'); world(.34, '#DDE6EE'); look((.10, -3.25, 1.62), (.0, -.95, -.27), 46, (0, -1.1, -.2), 6.); s.background(1920); s.thing('lid', h, sharp=True, full=True); s.run(ONLY)
def whitep(): # the best seller on its stand
    s = S_(); back(poster=1.75); counter(); box('st', (1.35, .62, .16), (-.02, -1.05, TOP + .08), M('stw', '#EFEBE1', .5, .1), .03); pairof('white', (-.05, -1.05, TOP + .16), 205, 1.25, .155); stand('bests', 'bests', .56, .308, (.98, -1.20, TOP), -12, -8); desk((0, -1.1, -.1), .72); look((.10, -3.9, .42), (.12, -1.0, -.12), 44, (0, -1.15, -.1), 2.4); s.background(1920); s.run(ONLY)
def oldsh(): # his old shoes, by the gate
    s = S_(); box('fl2', (14, 9, .09), (0, .5, TOP - .045), M('fst', '#B9AF9F', .45, .12, bumps=((5, 5, 5, .06, .02),)), 0); [box('jn', (14, .012, .004), (0, y, TOP), M('jnm', '#8F8678', .7), 0) for y in (-1.9, -.2, 1.5)]; box('wl2', (14, .1, 4), (0, 2.2, 1.4), M('wl2', '#8A8F98', .7)); pairof('old', (.0, -1.0, TOP), 214, 1.2, .19, taped=True)
    X, N = (.82, .30, -.38), (.30, .10, .94); h = handrig(MO, 'pinch', X, N, 1, bend=(.0, .1, .30)); aim(h, 'pinch', X, N, 1, (-.36, -1.13, TOP + .30)); area((-1.8, -1.9, 1.9), (0, -1, -.3), 1.2, 74, '#FFEED6'); area((2.2, -2.0, 1.2), (0, -1, -.3), 1.6, 26, '#CFE0FF'); world(.34, '#E3E6EA'); C = [o for o in s.all() if o not in set(kids(h))]; look((.0, -3.15, 1.10), (.0, -.98, -.30), 47, (0, -1.1, -.3), 5.); s.background(1920); s.thing('hand', h, sharp=True, full=True); s.run(ONLY)
def givebx(): # Nikhil hands her the box
    s = S_(); storefloor(-3); desk((0, -1.1, .1), 1.); world(.36); look((.0, -3.6, .35), (.03, -1.1, .02), 54, (0, -1.3, .1), .9); g, l = shoebox((0, 0, 0), -8, .86, inside=False); X, N = (.86, .05, .10), (-.10, -.55, .85); h = handrig(NK, 'hold', X, N, 1, bend=(.0, .1, .30)); h.location = (-.655, -1.42, .02); g.parent = h; g.location = Vector((.14, -1.15, -.16)) - h.location; s.background(1280); s.thing('bx', h, sharp=True, full=True); s.run(ONLY)
def qcard(): # the two questions
    s = S_(); topdown(); c = lay(card('qc', 1.06, .8673, picture('qc', 'qc0', .7), None, .004, .010), 0, -1.02, .004, -1.5); pairof('white', (-.98, -.86, TOP), 70, .72); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); s.background(1920); states(s, [c], 'qc', q1='qc1', q2='qc2'); s.run(ONLY)
def opts(): # two options, one recommendation
    s = S_(); back(poster=None); counter(); box('st', (2.9, .62, .40), (0, -.95, TOP + .20), M('stw', '#EFEBE1', .5, .1), .03); a = pairof('grey', (-.70, -.95, TOP + .40), 208, 1.12, .155); b = pairof('black', (.72, -.95, TOP + .40), -28, 1.12, .155); p = stand('opa', 'opa0', .74, .407, (-.70, -1.45, TOP), -16, 3); q = stand('opb', 'opb0', .74, .407, (.72, -1.45, TOP), -16, -3); desk((0, -1.1, -.1), .85); look((.0, -4.4, .85), (.0, -1.05, .02), 44, (0, -1.25, -.2), 3.2); s.gone = set(kids(a) + kids(b) + [p, q]); s.background(1920)
    s.state('one', kids(a) + [p], lambda: setattr(s, 'gone', set(kids(b) + [q]))); s.state('two', kids(a) + kids(b) + [p, q], lambda: setattr(s, 'gone', set())); s.state('rec', [q], lambda: swap(MATS['opb'], 'opb1')); s.run(ONLY)
def work3(): # the practice
    s = S_(); topdown(); c = lay(card('wk', 1.06, .8673, picture('wk', 'wk0', .7), None, .004, .006), 0, -1.02, .004, 1.5); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 48); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'wk', w1='wk1', w2='wk2', w3='wk3', w6='wk6', w9='wk9'); s.thing('pen', penhand(NK, (.14, -.92)), catch=C, full=True); s.run(ONLY)
# ---- the gate
def gate_(ev=False, y=2.6): # the glass doors of the mall
    k = .55 if ev else 1.; st = M('gst', '#A79C8B' if not ev else '#5E6072', .8, bumps=((7, 7, 7, .10, .02),)); [box('gw', (6, .4, 9), (s * 5.35, y, 1.5), st, .02) for s in (-1, 1)]; box('gt', (4.8, .4, 3), (0, y, 4.55), st, .02); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, 12, FLOOR), (-15, 12, FLOOR)], [(0, 1, 2, 3)], M('gfl', '#B9AF9F', .35, .15), None, False); box('gbk', (12, .1, 9), (0, y + 5, 1.5), M('gbk', '#E9D3A8', .9)); glow(MATS['gbk'], .55 if ev else .32)
    fr = M('gfr', '#23262E', .35, .4); [box('gd', (.09, .10, 5.5), (x, y - .02, .30), fr, .015) for x in (-2.33, -.06, .06, 2.33)]; [box('gd', (4.75, .10, .10), (0, y - .02, z), fr, .015) for z in (3.0, -2.38)]; [box('gh', (.05, .10, 1.1), (x, y - .14, .45), STEEL, .02) for x in (-.26, .26)]; [box('gsh', (1.5, .5, .06), (x, y + 3.6, z), OAK) for x in (-1.35, 1.35) for z in (-.3, .7, 1.7)]; [stock(x + .22 * i - .5, y + 3.55, z + .03, i % 4, .42) for x in (-1.35, 1.35) for z in (-.3, .7, 1.7) for i in range(5)]
    box('gbr', (1.36, .08, .42), (0, y - .20, 2.26), INK, .02); c = card('gbc', 1.30, .3345, picture('gatebd', 'gatebd', .4)); c.location = (0, y - .25, 2.26)
    for x in (-3.15, 3.15): lathe('pot', [(.30, 0), (.40, .8), (.36, .8), (.30, .7)], INK, None, 40).location = (x, y - .75, FLOOR); [blob((x + .22 * math.cos(i * 2.4), y - .75 + .18 * math.sin(i * 2.4), FLOOR + 1.0 + .15 * i), (.27, .25, .30), M('leaf', '#5E7F6B', .7, bumps=((14, 14, 14, .8, .06),)), None, seg=24, rings=16) for i in range(10)]
    area((0, y + 2.2, 4.6), (0, y + 4, 1), 3, 420, '#FFE3B0', 2); area((-3, -3.5, 5.6), (0, y, .8), 4, 260 * k, '#FFE7C8' if not ev else '#FFB987', 2.5); world(.36 * (1. if not ev else .62), '#E3E8EE' if not ev else '#8296D6')
def g2(ev):
    s = S_(); gate_(ev); studio((0, 0, 1.3), 1.0 if not ev else .58); a = person(NK, (-1.02, 0, 0), 26); b = guard((1.04, 0, -.02), -24); a['look'] = .3; b['look'] = -.3; look((0, -8.9, 1.42), (.02, 0, 1.16), 62, (0, -.4, 1.4), 1.8); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile', 'worry', 'sad')); s.person(b, True, ('warm', 'calm', 'smile', 'sad')); s.run(ONLY)
def gate(): g2(False)
def gateev(): g2(True)
def mohanc(): # Mohan ji, close
    s = S_(); gate_(); studio((0, 0, 1.4)); a = guard((.10, 0, 0), -11); look((0, -8.6, 1.52), (.07, 0, 1.44), 94, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('warm', 'calm', 'sad', 'smile')); s.run(ONLY)
def moev(): # Mohan ji in the evening
    s = S_(); gate_(True); studio((0, 0, 1.4), .60); a = guard((.10, 0, 0), -11); look((0, -8.6, 1.52), (.07, 0, 1.44), 94, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile')); s.run(ONLY)
def nikg(): # Nikhil at the gate, close
    s = S_(); gate_(); studio((0, 0, 1.4)); a = person(NK, (-.10, 0, 0), 11); look((0, -8.6, 1.45), (-.07, 0, 1.42), 98, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'worry', 'sad')); s.run(ONLY)
def feet(): # evening: he stands in his new shoes
    s = S_(); gate_(True); a = guard((0, 0, 0), -8, full=True); [bpy.data.objects.remove(o, do_unlink=True) for o in kids(a['R']) if o.name.split('.')[0] in ('shoe', 'sole')]
    for i, sd in enumerate((-1, 1)): q = shoe(**KIND['black'], parent=a['R']); q.location = (sd * .225, -.10, FLOOR); q.rotation_euler = (0, 0, math.radians(-90 + 6 * sd)); q.scale = (.92, .92 * sd, .92)
    area((-1.8, -2.6, -.6), (0, -.2, FLOOR), 1.2, 60, '#FFCF9A'); area((2.2, -2.2, -.9), (0, -.2, FLOOR), 1.4, 20, '#B9CCFF'); look((.35, -4.3, FLOOR + .85), (.0, -.1, FLOOR + .38), 58, (0, -.4, FLOOR + .1), 2.); s.background(1920); s.run(ONLY)
# ---- the store
def shoeshelf(): [box('ws', (3.2, .66, .08), (x, 3.08, z), OAK) for x in (-2.75, 2.75) for z in (.30, 1.52)]; [pairof(KN[(i + (z > 1)) % 3], (x, 3.02, z + .04), 215 if x < 0 else -35, .92, .155) for z in (.30, 1.52) for i, x in enumerate((-3.55, -2.45, 2.45, 3.55))]
KN = ('white', 'black', 'grey')
def shoea(): # in front of the shoes
    s = S_(); behind(shelves=False, poster=0.); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34); shoeshelf(); studio((0, 0, 1.3), 1.05); a = person(NK, (-1.02, 0, 0), 26); b = person('anjali', (1.02, 0, -.10), -24, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -8.8, 1.42), (.02, 0, 1.16), 63, (0, -.4, 1.4), 1.6); s.background(1280); s.person(a, True, ('warm', 'calm', 'smile')); s.person(b, True, ('warm', 'calm', 'smile', 'sad')); s.run(ONLY)
def anj(): # Anjali, close
    s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person('anjali', (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.38), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'warm', 'sad', 'smile', 'worry')); s.run(ONLY)
def meets(): # the box is back
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (1.25, 5., .09), (0, 1.2, TOP - .045), OAK, .015); box('cf', (1.12, 4.9, 2.0), (0, 1.2, TOP - 1.09), INK, .02); box('cl', (1.13, 4.91, .05), (0, 1.2, TOP - .30), LIME, 0); shoebox((0, -.80, TOP), 0, .98, inside=False); a = person(NK, (-1.38, .1, 0), 38); b = person('anjali', (1.38, .1, -.10), -36, arms=('clasp', 'clasp')); a['look'] = .3; b['look'] = -.3; look((0, -10.2, 1.35), (.0, 0, .86), 64, (0, -.4, 1.2), 1.3); s.background(1280); s.person(a, True, ('calm', 'warm', 'smile')); s.person(b, True, ('calm', 'sad', 'warm', 'smile')); s.run(ONLY)
def serves(): # Nikhil shows his favourite
    s = S_(); back(poster=-1.7); counter(); studio((0, 0, 1.1), 1.1); area((0, -5, 3.2), (0, -1.2, -.6), 3, 60, '#FFF3E0'); pairof('white', (-1.22, -1.12, TOP), 215, 1.05, .155); stand('bests', 'bests', .52, .286, (1.12, -1.20, TOP), -12, -8); a = person(NK, (.05, 0, 0), 3, arms=('counter', 'counter')); look((0, -8.8, 1.42), (.05, 0, .78), 54, (0, -.5, 1.2), 1.8); s.background(1280); s.person(a, True, ('warm', 'calm', 'smile'), seqs={'g': (12, lambda k: a['pose'](None, None, 0, k, None, 'explain'))}); s.run(ONLY)
{f.__name__: f for f in (sbox, whitep, oldsh, givebx, qcard, opts, work3, gate, gateev, mohanc, moev, nikg, feet, shoea, anj, meets, serves)}[ID]()
