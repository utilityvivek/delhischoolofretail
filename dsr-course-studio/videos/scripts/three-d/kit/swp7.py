# Selling Without Pressure, "Helping Customers Decide: Soft Closing": every shot.   python swp7.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'soft-closing'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
GOODS = 'jewellery'   # an engagement ring is sold in a jewellery store
def draftstate(s, only=None, run=Shot.run): # ST=<state> with a draft: that state; without it: the set as the background shows it
    if s.draft:
        st = os.environ.get('ST'); [l[3]() for l in s.layers if l[0] == 'state' and l[1] == st]; s.id += '-' + st if st else ''
        for o in s.gone: o.hide_render = True
        T_ = [kids(l[2]) for l in s.layers if l[0] == 'thing']; st and st != 'hand' and [setattr(o, 'hide_render', True) for q in T_ for o in q]
    run(s, only)
Shot.run = draftstate
def S_(W=1920): return Shot(SLUG, ID, 4 if DRAFT else 12, 640 if DRAFT else W, DRAFT)
def back(**k): behind(**k); area((0, -1.2, 5.6), (0, 3.2, 1.2), 5, 260, '#FFEFD8', 2.5); world(.34)
def lay(o, x, y, z=.004, yaw=0): return turn_(o, (x, y, TOP + z), yaw, -90)
def topdown(k=1.): counter(-2.2, 2.2, -2.6, .4); area((-1.5, -1.0, 1.7), (0, -1.1, TOP), 1.0, 40 * k, '#FFF1DC'); area((1.6, -2.2, 1.2), (0, -1.1, TOP), 1.4, 16, '#DCE8FF'); world(.42 * k)
def states(s, objs, mat_, **files): [s.state(n, objs, (lambda f=f: swap(MATS[mat_], f))) for n, f in files.items()]
def penhand(who, at, HX=(-.66, .60, -.28), length=1.3): HN = (.10, -.12, .95); m = axes(HX, HN, -1); pt = tip('pen'); ax = unit((-.62, .10, .78)); h = handrig(who, 'pen', HX, HN, -1, bend=(.0, .0, .22), length=length); pn = pen(h); pn.rotation_quaternion = Vector(ax @ m.T).to_track_quat('Z', 'Y'); pn.location = Vector((pt - ax * .135) @ m.T); h.location = Vector((at[0], at[1], TOP + .012)) - Vector(pn.location); return h
def clockhands(g, HX=(-.66, .60, -.28), HN=(.10, -.12, .95), bend=(0, 0, .22), at=.10): # the watch on a writing hand is seen from close by: ten past ten
    A = -np.array(unit(np.array(unit(HX)) + np.array(bend))); o = np.array(unit(np.array(HN) - A * (np.array(HN) @ A))); v = np.cross(o, A); c = A * at + o * .113
    for deg, l, r in ((-55, .028, .0042), (62, .040, .0032)): d = A * math.cos(math.radians(deg)) + v * math.sin(math.radians(deg)); tube([tuple(c - d * .006), tuple(c + d * l)], [r, r], INK, g)
    return g
def stand(name, file, w, h, loc, tilt=-10, yaw=0): g = empty(name); turn_(g, loc, yaw); c = card(name, w, h, picture(name, file, .6), g, .010, .012); c.rotation_euler = (math.radians(tilt), 0, 0); c.location = (0, 0, h / 2 * math.cos(math.radians(tilt))); return c
def counter_(): back(poster=None); counter(); desk((0, -1.1, -.1), .85)
def sm(P, n=6): # a smooth line through the points of a profile
    Q = []
    for i in range(len(P) - 1):
        a, b, c, d = [np.array(P[max(0, min(len(P) - 1, j))], float) for j in (i - 1, i, i + 1, i + 2)]
        for q in range(n): u = q / n; Q.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    return Q + [tuple(P[-1])]
RH = 'rohit'; AJ = 'arjun'; SN = 'snehan'
LOOK[SN] = {**LOOK['sneha'], 'top': '#5F9AA0', 'trim': '#4D858B', 'leg': '#4D858B', 'shoe': '#EDEBE4', 'loose': 1}   # Sneha in her hospital uniform, as in kit/swp5.py
def namebadge(a, x=.250, z=.590): # as in kit/swp5.py
    b = next(o for o in a['R'].children if o.name.startswith('body')); B = Skin([tuple(v.co) for v in b.data.vertices], [tuple(f.vertices) for f in b.data.polygons]); y = min(B.at(x + dx, z + dz, .030)[0][1] for dx in (-.14, 0, .14) for dz in (-.04, .04)); plate(a['R'], .150, .045, z, y, picture('snb', 'snb', .4, .2), r=.010, th=.034, uv=True, x0=x)
def sneha(loc, yaw, **k): a = person(SN, loc, yaw, **k); namebadge(a); return a
# ---- the things
def RG(): m = M('rgd', '#F0BE66', .24, .4, metal=1.); glow(m, .13); return m
def gem(parent, loc, r): # a cut stone: every face has its own brightness, so it sparkles and never gets noisy
    cs = ('#FFFFFF', '#D3E9F5', '#9FC6DB', '#F3FAFD', '#7FAFCB'); ms = [M('gm%d' % i, c, .08, 1.) for i, c in enumerate(cs)]; [glow(m, q) for m, q in zip(ms, (.75, .42, .22, .60, .14))]; n = 8
    T = [(.56 * r * math.cos(a), .56 * r * math.sin(a), .40 * r) for a in [2 * math.pi * (i + .5) / n for i in range(n)]]; U = [(r * math.cos(a), r * math.sin(a), .02 * r) for a in [math.pi * i / n for i in range(2 * n)]]; W = [(.62 * r * math.cos(a), .62 * r * math.sin(a), -.42 * r) for a in [2 * math.pi * (i + .5) / n for i in range(n)]]; V = T + U + W + [(0, 0, -.80 * r)]
    F, I = [tuple(range(n))], [0]
    for i in range(n):
        j = (i + 1) % n; a, b, c, d = n + 2 * i, n + 2 * i + 1, n + (2 * i + 2) % (2 * n), 3 * n + i; F += [(i, a, b), (i, b, c), (i, c, j), (a, d, b), (b, d, c), (d, 3 * n + j, c), (d, 4 * n, 3 * n + j)]; I += [(1 + i) % 5, (3 + i * 2) % 5, (i * 3) % 5, (2 + i) % 5, (4 + i * 3) % 5, (1 + i * 2) % 5, (2 + i * 3) % 5]
    o = mesh('gem', V, F, ms, parent, False, idx=np.array(I)); o.location = loc; return o
def ring7(parent=None, R=.30, loc=(0, 0, 0), k=.115): # the engagement ring: it stands in the x-z plane, its stone on top; R = the middle of its band
    g = empty('rng', parent, loc); t = R * k; G_ = RG(); tube([(R * math.cos(a), 0, R * math.sin(a)) for a in [2 * math.pi * i / 48 for i in range(48)]], t, G_, g, True, res=8); s = R * .47; z = R + t * .8 + s * .62
    tube([(0, 0, R + t * .2), (0, 0, R + t * 1.6)], s * .30, G_, g, res=6); [tube([(s * .18 * math.cos(a), s * .18 * math.sin(a), R + t * .7), (s * .80 * math.cos(a), s * .80 * math.sin(a), z - s * .22), (s * .97 * math.cos(a), s * .97 * math.sin(a), z + s * .02), (s * .84 * math.cos(a), s * .84 * math.sin(a), z + s * .20)], s * .085, G_, g, res=5) for a in [math.pi / 4 + math.pi / 2 * i for i in range(4)]]; m = gem(g, (0, 0, z), s); m.rotation_euler = (math.radians(-20), 0, math.radians(9))
    [blob((sx * R * math.sin(math.radians(q)), -t * .55, R * math.cos(math.radians(q))), (t * .60,) * 3, M('gm3', '#F3FAFD', .08, 1.), g, seg=14, rings=8) for sx in (-1, 1) for q in (31, 41, 51)]; return g
def spark(parent, loc, r, turn=0): # a glint: a thin four-pointed star
    m = M('spk7', '#FFFFFF', .5); glow(m, 9); V = []; k = 8
    for i in range(k): a = math.pi * 2 * i / k + math.radians(turn); q = r * (1 if i % 4 == 0 else .62) if i % 2 == 0 else r * .075; V.append((q * math.sin(a), 0, q * math.cos(a)))
    o = mesh('spk', V + [(0, -.004, 0)], [(i, (i + 1) % k, k) for i in range(k)], m, parent, False); o.location = loc; return o
def pad7(loc, w=1.0, d=.62, h=.26, yaw=0): # the velvet stand with its slot
    g = empty('pd7'); turn_(g, loc, yaw); P = M('jgpl', '#5E3444', .9, sheen=.5); box('pd1', (w, d, h), (0, 0, h / 2), P, .075, g, 7); box('pd2', (w * .66, .050, .012), (0, 0, h + .002), M('pd2', '#2B141D', .95), .003, g); box('pd3', (w + .012, d + .012, .040), (0, 0, .030), RG(), .012, g); return g
def rbox(c, k=1., parent=None, loc=(0, 0, 0), yaw=0, open_=1): # a ring box, open: velvet outside, cream inside; returns the box and its slot
    g = empty('rbx', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; m = M('rbv' + c, c, .80, sheen=.55, bumps=CLOTH); i = M('rbi', '#F2EADB', .9, sheen=.4); G_ = RG(); box('rb1', (.62, .56, .30), (0, 0, .15), m, .055, g, 6); box('rb2', (.632, .572, .022), (0, 0, .292), G_, .008, g); l = empty('rbl', g, (0, .27, .235)); l.rotation_euler = (math.radians(-14 if open_ else 90), 0, 0)
    if open_: box('rb3', (.62, .20, .56), (0, .06, .29), m, .055, l, 6); box('rb4', (.52, .012, .46), (0, -.044, .29), i, .02, l); box('rb5', (.54, .48, .030), (0, 0, .300), i, .012, g); box('rb6', (.40, .040, .010), (0, 0, .318), M('rb6', '#B9A98C', .9), .003, g)
    else: box('rb3', (.62, .56, .20), (0, 0, .41), m, .055, g, 6)
    return g
def cup7(loc, cold=True, k=1., yaw=0, parent=None): # a coffee to take away: cold in a clear cup with ice, hot in a paper cup with a lid
    g = empty('cp7', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; W_ = M('cpw', '#F4EFE4', .5, .1)
    if cold:
        lathe('cc1', [(0, .012), (.170, .012), (.196, .25), (.222, .50), (0, .50)], M('ccf', '#8A5A3A', .28, .5), g, 64); lathe('cc2', [(.2225, .50), (.231, .60), (.236, .64), (.250, .650), (.250, .672), (.236, .680)], M('ccp', '#E9F1F3', .10, .8), g, 64); lathe('cc3', [(0, .502), (.219, .502), (.226, .590), (0, .592)], M('ccm', '#D9B48C', .35, .5), g, 64)
        [box('ic', (.115, .115, .115), (x, y, .600 + dz), M('ice', '#F4FBFF', .08, 1.), .020, g, 4).__setattr__('rotation_euler', (a, a * 1.7, a * .6)) for x, y, dz, a in ((-.10, -.07, 0, .5), (.07, -.11, .015, 1.1), (.02, .06, .02, 2.0), (-.05, .12, 0, .2), (.13, .05, -.01, 2.6))]; tube([(.05, .02, .35), (.10, .03, .72), (.150, .04, 1.02)], .017, M('strw', '#C2453A', .4), g, res=5)
        s = card('ccs', .20, .20, picture('cfl' + str(int(k * 100)), 'cflogo', .6), g, .002, .099); s.location = (0, -.212, .30); s.rotation_euler = (math.radians(-6), 0, 0)
    else:
        lathe('ch1', [(0, .006), (.150, .006), (.156, .012), (.206, .54), (0, .54)], W_, g, 64); lathe('ch2', [(.163, .13), (.172, .135), (.199, .40), (.190, .405)], M('chs', '#A87446', .85, bumps=((60, 4, 60, .25, .02),)), g, 64); lathe('ch3', [(.212, .530), (.218, .545), (.214, .575), (.186, .600), (.180, .622), (0, .622)], M('chl', '#2B1D17', .35, .3), g, 64); s = card('chs', .19, .19, picture('cfl' + str(int(k * 100)), 'cflogo', .6), g, .002, .094); s.location = (0, -.196, .275); s.rotation_euler = (math.radians(-4), 0, 0)
    return g
def seg7(shape, i, u, x, n, side): # a point on the first part of a finger, where a ring sits, in the axes of the room: point, direction of the finger, back of the finger
    X, Y, l, r = FB[i]; p = HP[shape]; a = math.radians(p[0][i][0]); w = math.radians(p[1][i]); d = np.array((math.cos(a) * math.cos(w), math.cos(a) * math.sin(w), -math.sin(a))); o = np.array((math.sin(a) * math.cos(w), math.sin(a) * math.sin(w), math.cos(a))); m = axes(x, n, side); return (np.array((X, Y, .004)) + d * l * .44 * u) @ m.T, d @ m.T, o @ m.T, r
def wear(h, shape, i, x, n, side, u=.80): # puts the ring on a finger of a hand
    q, d, o, r = seg7(shape, i, u, x, n, side); g = ring7(h, r * 1.29, k=.165); z = Vector(o); y = Vector(d); xx = y.cross(z); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = __import__('mathutils').Matrix((xx, y, z)).transposed().to_quaternion(); g.location = q; return g
# ---- the places
def cafe(y=3.0): # the coffee counter of the mall, seen from behind the counter: the corridor, a warm sign, two hanging lamps
    box('cw', (30, .2, 16), (0, y + 2.6, 1.5), M('cfw', '#D9CDBB', .9), 0); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y + 3, FLOOR), (-15, y + 3, FLOOR)], [(0, 1, 2, 3)], M('mfl', '#D8D1C4', .16, .4), None, False); WD = oak('cfo', '#6E4A30', '#8E6242', '#7D5539')
    [box('cg', (3.1, .10, 3.9), (x, y + 2.45, .35), M('cgl%d' % i, c, .25, .4), .02) for i, (x, c) in enumerate(((-3.9, '#B9C7CB'), (0, '#C9BFA9'), (3.9, '#B9C7CB')))]; [box('cgf', (.16, .16, 4.4), (x, y + 2.38, .2), M('cgf', '#3A404B', .4, .3), .01) for x in (-5.6, -2.1, 1.9, 5.6)]; box('cgs', (13, .22, .75), (0, y + 2.30, 2.75), M('cgs', '#3A404B', .4, .3), .02)
    [(lathe('ptc', [(0, 0), (.36, 0), (.42, .30), (.40, .62), (0, .62)], M('ptc', '#A65B3A', .8), None, 40).__setattr__('location', (x, y + .9, FLOOR)), [tube([(x, y + .9, FLOOR + .6), (x + .30 * math.cos(a), y + .9 + .30 * math.sin(a), FLOOR + 1.7), (x + .78 * math.cos(a), y + .9 + .5 * math.sin(a), FLOOR + 2.0 + .25 * math.sin(3 * a))], [.05, .11, .012], M('lf%d' % (i % 2), ('#4E7A4C', '#6B9560')[i % 2], .6), None, res=3) for i, a in enumerate([2 * math.pi * j / 11 for j in range(11)])]) for x in (-2.75, 3.05)]
    [(box('tbt', (1.5, 1.2, .08), (x, y + .3, FLOOR + 1.62), WD, .02), box('tbl', (.10, .10, 1.6), (x, y + .3, FLOOR + .8), INK, .01)) for x in (-1.25, 1.55)]; [lamp(x, 1.5, 2.75) for x in (-1.45, 1.65)]; area((0, .8, 5.2), (0, y + 2, .8), 5, 430, '#FFF1DC', 3.); world(.40, '#EFE7DA')
def cafecounter(d=1.2): box('ct', (12, d, .09), (0, -1.0, TOP - .045), oak('cfo', '#6E4A30', '#8E6242', '#7D5539'), .02); box('cf', (12, d - .1, 2.0), (0, -1.0, TOP - 1.09), M('cfd', '#2A1E18', .6), .02)
def tree(x, y, z, k=1., seed=0): # a round tree
    rnd = np.random.default_rng(seed); tube([(x, y, FLOOR), (x + .05 * k, y, z - .6 * k)], [.13 * k, .09 * k], M('trk', '#7A5236', .9), None, res=4); [blob((x + a * k, y + b * k, z + c * k), (r * k,) * 3, M('tre%d' % (i % 3), ('#5E8F55', '#7BAA62', '#4F7F52')[i % 3], .95, sheen=.3, bumps=((9, 9, 9, .55, .10),)), None, seg=28, rings=16) for i, (a, b, c, r) in enumerate([(0, 0, 0, .92), (-.62, -.1, -.25, .62), (.64, -.05, -.18, .66), (.1, -.2, .60, .62), (-.30, .2, .35, .60)])]
def garden(y=0.): # outside the hospital, early in the morning: a bench, trees, the building in the first sun
    S0 = M('sky7', '#F7D9B4', 1.); glow(S0, .85); box('sky', (60, .1, 40), (0, 22 + y, 6), S0, 0); sun = M('sun7', '#FFF3CF', 1.); glow(sun, 3.2); disc(None, (-6.4, 21 + y, 5.0), (0, -1, 0), 1.5, .05, sun)
    B_ = M('hbl', '#EDE6DA', .85); box('hb1', (11, 4, 11), (6.6, 15 + y, 2.6), B_, .05); W_ = M('hbw', '#8FB4C0', .25, .5); [box('hbw', (1.25, .1, 1.15), (2.45 + 1.95 * i, 12.96 + y, z), W_, .02) for i in range(5) for z in (-.55, 1.35, 5.15)]; c = card('hsg', 3.45, .598, picture('hsg', 'hsg', .6)); c.location = (4.38, 12.90 + y, 3.36); box('hsb', (3.57, .10, .72), (4.38, 12.97 + y, 3.36), M('hsb', '#2F6F76', .5), .02)
    mesh('gr', [(-40, -14, FLOOR), (40, -14, FLOOR), (40, 24 + y, FLOOR), (-40, 24 + y, FLOOR)], [(0, 1, 2, 3)], M('grs', '#8FAE6C', .95, sheen=.3, bumps=((14, 14, 14, .5, .05),)), None, False); box('pth', (60, 3.2, .04), (0, -.2, FLOOR + .02), M('pth', '#D9CDB8', .9, bumps=((6, 6, 6, .2, .02),)), .01); [tree(*q) for q in ((-5.4, 9.5 + y, 1.9, 1.9, 1), (-2.7, 12.5 + y, 1.1, 1.5, 2), (9.9, 9.0 + y, 1.2, 1.7, 3), (-8.6, 12 + y, 2.6, 2.3, 4))]; [blob((x, 5.4 + y, FLOOR + .5), (1.1, .7, .78), M('tre%d' % (i % 3), ('#5E8F55', '#7BAA62', '#4F7F52')[i % 3], .95, sheen=.3, bumps=((9, 9, 9, .55, .10),)), None, seg=28, rings=16) for i, x in enumerate((-6.6, -4.9, -3.3, -1.6, .1, 1.7, 3.4, 5.1, 6.7))]
def bench(y=.62, z=-.30): # its back: two boards behind the people
    WD = oak('bnw', '#8A5F3C', '#B5855A', '#A06F48'); [box('bn', (6.4, .10, .30), (0, y, z + q), WD, .025) for q in (0, .40)]; [box('bnl', (.12, .16, 2.9), (x, y + .10, z - .95), INK, .02) for x in (-2.7, 2.7)]
def sunlight(c=(0, 0, 1.2), k=1.): area((c[0] - 3.4, c[1] - 3.4, c[2] + 1.9), c, 2.0, 285 * k, '#FFDDAE'); area((c[0] + 3.6, c[1] - 3.6, c[2] + .6), c, 2.8, 88 * k, '#DDE9FF'); area((c[0] - 2.2, c[1] + 3.0, c[2] + 2.0), c, 1.4, 170 * k, '#FFD79C'); area((c[0] + 3.0, c[1] + 2.4, c[2] + 1.6), c, 1.4, 60 * k, '#FFE9C8'); world(.46, '#EFE3D4')
# ---- the ring in the store
def ringt(): # the ring on its velvet stand. The picture is the evening (Arjun); 'mo' the morning (Sneha); 'eg', 'mg' the same without the ring; 'eh', 'mh' a glint
    s = S_(); back(poster=None); counter(); L_ = []; L_.append(area((-1.7, -2.3, 2.2), (0, -1.1, -.1), 1.2, 58, '#FFD9A0')); L_.append(area((2.0, -2.5, 1.1), (0, -1.1, -.1), 1.6, 15, '#CFDDFF')); L_.append(area((.6, 1.1, 1.7), (0, -1.1, -.1), 1.2, 30, '#FFE1B4'))
    pad7((-.30, -.98, TOP), 1.12, .66, .28, 6); c = stand('ers', 'ers', .96, .32, (.86, -.86, TOP), -14, -9); r = ring7(None, .285, (-.30, -.98, TOP + .28 + .150)); r.rotation_euler = (0, 0, math.radians(14)); sp = spark(None, (-.325, -1.22, TOP + .850), .150, 8)
    X, N = (-.90, .22, -.34), (-.20, .30, .93); h = handrig(AJ, 'pinch', X, N, -1, bend=(.0, .05, .22), length=1.5); h.scale = (2.35,) * 3; P = Vector(tip('pinch') @ axes(X, N, -1).T) * 2.35; r2 = ring7(None, .285, (-.30, -.98, TOP + .28 + .150)); r2.rotation_euler = (0, 0, math.radians(14)); h.location = Vector((-.30 + .245, -1.02, TOP + .28 + .150 + .175)) - P; bpy.context.view_layer.update(); mw = r2.matrix_world.copy(); r2.parent = h; r2.matrix_parent_inverse = h.matrix_world.inverted(); r2.matrix_world = mw
    def lit(day): [setattr(o.data, 'energy', e) or setattr(o.data, 'color', lin(q)[:3]) for o, e, q in zip(L_, (92, 30, 34) if day else (58, 15, 30), ('#FFF6E6', '#E2ECFF', '#FFF4E0') if day else ('#FFD9A0', '#CFDDFF', '#FFE1B4'))]; b = sc.world.node_tree.nodes['Background'].inputs; b[1].default_value = .46 if day else .27; b[0].default_value = lin('#E9EEF2' if day else '#EADBC6')
    lit(0); C = [o for o in s.all() if o not in set(kids(h))]; look((.10, -4.3, .52), (.10, -1.0, .02), 45, (-.28, -1.05, .0), 3.0); s.background(1920); K = lambda *q: set(sum([kids(o) for o in q], [])); s.gone = K(sp)
    f = lambda day, gone, g=0: (lambda: (lit(day), setattr(s, 'gone', (K(r) if gone else set()) | (set() if g else K(sp)))))
    s.thing('put', h, {'e': lambda: setattr(s, 'gone', K(r2, sp))}, catch=C, sharp=True, full=True); s.state('eg', C, f(0, 1)); s.state('eh', [r, sp], f(0, 0, 1)); s.state('mo', C, f(1, 0)); s.state('mg', C, f(1, 1)); s.state('mh', [r, sp], f(1, 0, 1)); s.run(ONLY)
def ringS(): # her hand, and the ring that fits
    s = S_(); back(poster=None); studio((0, -.6, .2), .62); X, N = (-.86, .06, .50), (.10, -1., .20); h = handrig(SN, 'flat', X, N, 1, bend=(-.05, .10, .10), length=1.7); h.scale = (3.3,) * 3; g = wear(h, 'flat', 2, X, N, 1); h.location = (.72, -.9, -.52); sp = spark(None, (0, 0, 0), .115, 10); bpy.context.view_layer.update(); q = g.matrix_world @ Vector((0, 0, FB[2][3] * 1.27 * 1.75)); sp.location = (q.x - .035, q.y - .20, q.z + .035)
    look((.0, -4.6, .35), (.0, -.8, .12), 46, (0, -1.0, .1), 2.4); s.background(1920); s.gone = {sp}; s.state('g', kids(g) + [sp], lambda: setattr(s, 'gone', set())); s.run(ONLY)
def bigq(): # one big question: the ring disappears behind it
    s = S_(); counter_(); pad7((0, -.62, TOP), .90, .55, .24, 0); r = ring7(None, .23, (0, -.62, TOP + .24 + .12)); a = stand('bgq', 'bgq', 2.10, 1.35, (0, -1.02, TOP), -8, 0); look((0, -4.7, .74), (0, -1.0, .12), 40, (0, -1.0, .1), 3.2); s.background(1920); s.gone = {a}; s.state('big', s.all(), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def qcards(): # three small questions
    s = S_(); counter_(); C = [stand('sq' + n, 'sq' + n + '0', .90, .70, (x, -1.0, TOP), -12, w) for n, x, w in (('a', -1.00, 7), ('b', 0, 0), ('c', 1.00, -7))]; look((0, -4.6, .66), (0, -1.02, -.03), 39, (0, -1.1, -.1), 3.2); s.background(1920)
    for i, n in enumerate('abc'): s.state(f'k{i + 1}', s.all(), lambda i=i: [swap(MATS['sq' + q], 'sq' + q + str(int(j == i))) for j, q in enumerate('abc')])
    s.run(ONLY)
def boxes(): # the ring, a red box and a blue box
    s = S_(); counter_(); pad7((0, -.80, TOP), .80, .55, .24, 0); r = ring7(None, .225, (0, -.80, TOP + .24 + .120)); a = rbox('#A32B2F', 1.18, None, (-1.04, -1.0, TOP), 12); b = rbox('#24508F', 1.18, None, (1.04, -1.0, TOP), -12); r2 = ring7(b, .185, (0, 0, .318 + .100)); LM = [box('lm7', (.90, .84, .016), (x, -1.0, TOP + .008), LIME, .006) for x in (-1.04, 1.04)]; [setattr(o, 'rotation_euler', (0, 0, math.radians(w))) for o, w in zip(LM, (12, -12))]; sp = spark(None, (1.00, -1.26, TOP + .885), .130, 8)
    look((0, -4.7, .92), (0, -1.0, .02), 41, (0, -1.1, .0), 3.2); K = lambda *q: set(sum([kids(o) for o in q], [])); s.background(1920); s.gone = K(r2, *LM, sp); s.state('hr', kids(a) + [LM[0]], lambda: setattr(s, 'gone', K(r2, LM[1], sp))); s.state('hb', kids(b) + [LM[1]], lambda: setattr(s, 'gone', K(r2, LM[0], sp))); s.state('in', s.all(), lambda: setattr(s, 'gone', K(r, *LM, sp))); s.state('ing', kids(r2) + [sp], lambda: setattr(s, 'gone', K(r, *LM))); s.run(ONLY)
def plan(): # the practice
    s = S_(); topdown(); c = lay(card('wk', 1.10, .90, picture('wk', 'wk7_0', .7), None, .004, .006), 0, -1.02, .004, -1.2); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); s.background(1920); states(s, [c], 'wk', p1='wk7_1', p2='wk7_2', p3='wk7_3'); s.run(ONLY)
# ---- the people in the store
def two7(who, m1, m2): # Rohit and a customer, the ring between them
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (1.45, 5., .09), (0, 1.2, TOP - .045), OAK, .015); box('cf', (1.32, 4.9, 2.0), (0, 1.2, TOP - 1.09), INK, .02); box('cl', (1.33, 4.91, .05), (0, 1.2, TOP - .30), LIME, 0); area((0, -4.4, 1.6), (0, -.8, -.3), 1.2, 26, '#FFF3E0'); pad7((0, -.80, TOP), .74, .46, .22, 0); ring7(None, .165, (0, -.80, TOP + .22 + .085))
    a = person(RH, (-1.52, .1, 0), 38, full=True); b = sneha((1.52, .1, -.10), -36, arms=('clasp', 'clasp'), full=True) if who == SN else person(who, (1.52, .1, -.02), -36, arms=('clasp', 'clasp'), full=True); a['look'] = .3; b['look'] = -.3; look((0, -10.2, 1.35), (.0, 0, .84), 62, (0, -.4, 1.2), 1.3); s.background(1280); s.person(a, True, m1); s.person(b, True, m2); s.run(ONLY)
def saleA(): two7(AJ, ('calm', 'warm', 'smile', 'ask'), ('calm', 'warm', 'worry', 'smile'))
def saleS(): two7(SN, ('calm', 'warm', 'ask'), ('warm', 'calm', 'sad'))
def close_(who, moods): s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = sneha((.10, 0, 0), -11) if who == SN else person(who, (.10, 0, 0), -11); look((0, -8.6, 1.42), (.07, 0, 1.28 if who == SN else 1.38), 93 if who == SN else 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, moods); s.run(ONLY)
def arjc(): close_(AJ, ('calm', 'worry', 'warm'))   # his face comes from its-too-expensive/arjc; only bg is new
def snej(): close_(SN, ('warm', 'calm', 'sad', 'smile'))
def rohc(): s = S_(); back(poster=-1.05); studio((0, 0, 1.4)); a = person(RH, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.44), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('warm', 'calm', 'smile', 'worry')); s.run(ONLY)   # his face comes from upselling-without-pushing/rohc; only bg is new
# ---- the coffee counter
def cofa(): s = S_(); cafe(); studio((0, 0, 1.4)); a = person(RH, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.44), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('warm', 'calm', 'smile', 'worry')); s.run(ONLY)   # the same face as rohc; only bg is new
def cofh(): # the coffee is in his hand
    s = S_(); cafe(); studio((0, 0, 1.0), 1.05); cafecounter(1.0); P = ((.42, -.60, .06), (-.93, -.22, .10), (.12, .97, .06), 'grip'); a = person(RH, (.06, .05, 0), -6, arms=('down', P)); c = cup7((.215, -.80, -.20), True, .80, 4, a['R']); a['look'] = -.2; a['down'] = .5; look((0, -8.8, 1.30), (.04, 0, .92), 60, (0, -.5, 1.2), 1.6); s.background(1920); s.person(a, False, ('calm', 'ask', 'warm', 'smile')); s.run(ONLY)
def cofm(): # the menu
    s = S_(); box('cw', (30, .2, 16), (0, 1.6, 1.5), M('cfw2', '#7C5A44', .9), 0); g = empty('mn'); f = card('cfm', 3.0, 1.8, picture('cfm', 'cfm', .6), g, .03, .02); box('cfb', (3.16, .10, 1.96), (0, .06, 0), oak('cfo', '#6E4A30', '#8E6242', '#7D5539'), .02, g); g.location = (.05, 1.30, .62); [lamp(x, .7, 1.62) for x in (-1.25, 1.35)]; cafecounter(1.2); cup7((1.52, -.92, TOP), False, .9, -8); cup7((-1.62, -.92, TOP), True, .9, 10); area((-1.6, -2.8, 2.4), (0, .6, .5), 1.6, 120, '#FFEBCB'); area((2.2, -2.8, 1.2), (0, 0, .2), 1.8, 40, '#E4ECFF'); world(.40, '#EFE3D4'); look((0, -5.0, .62), (.0, 0, .42), 38, (0, 1.2, .6), 3.6); s.background(1920); s.run(ONLY)
def cups7(): # hot or cold; then regular or large
    s = S_(); cafe(1.2); cafecounter(1.3); desk((0, -1.1, -.1), .95); a = cup7((-.62, -.92, TOP), False, 1.42, 4); b = cup7((.62, -.92, TOP), True, 1.42, -4); a2 = cup7((-.62, -.92, TOP), True, 1.12, 4); b2 = cup7((.62, -.92, TOP), True, 1.56, -4); st = set(steam((-.62, -.92, TOP + .90), 18, .60, 3, k=.10, drift=-.10)); T_ = {n: stand('cf' + n, f'cf_{n}0', .72, .267, (x, -1.36, TOP), -16, 0) for n, x in (('hot', -.62), ('cold', .62), ('reg', -.62), ('lrg', .62))}
    look((0, -4.7, .86), (0, -1.0, .10), 41, (0, -1.05, .1), 3.2); K = lambda *q: set(sum([kids(o) for o in q], [])); G1 = K(a2, b2, T_['reg'], T_['lrg']); G2 = K(a, b, T_['hot'], T_['cold']) | st; f = lambda g, on: (lambda: (setattr(s, 'gone', g), [swap(MATS['cf' + n], f'cf_{n}{int(n == on)}') for n in T_])); s.background(1920); s.gone = G1; s.state('hot', [T_['hot']], f(G1, 'hot')); s.state('cold', [T_['cold']], f(G1, 'cold')); s.state('sz', s.all(), f(G2, '')); s.state('reg', [T_['reg']], f(G2, 'reg')); s.run(ONLY)
# ---- outside the hospital, in the morning
def ben2(): # they sit side by side
    s = S_(); garden(); bench(); sunlight((0, 0, 1.1), .95); a = person(AJ, (-.98, 0, 0), 17, arms=('clasp', 'clasp')); b = sneha((.98, 0, -.06), -16, arms=('clasp', 'clasp')); a['look'] = .45; b['look'] = -.45; look((0, -9.6, 1.36), (.02, 0, .98), 64, (0, -.4, 1.2), 1.5); s.background(1920); s.person(a, True, ('calm', 'warm', 'worry', 'smile')); s.person(b, True, ('warm', 'calm', 'sad', 'smile')); s.run(ONLY)
def benA(): s = S_(); garden(); bench(); sunlight((0, 0, 1.4)); a = person(AJ, (-.10, 0, 0), 12); a['look'] = .3; look((0, -8.6, 1.42), (-.07, 0, 1.38), 100, (-.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'worry', 'warm', 'smile')); s.run(ONLY)
def benS(): s = S_(); garden(); bench(); sunlight((0, 0, 1.4)); a = sneha((.10, 0, 0), -12); a['look'] = -.3; look((0, -8.6, 1.42), (.07, 0, 1.28), 93, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, ('warm', 'calm', 'sad', 'smile')); s.run(ONLY)
def benB(): # the blue box in his hand
    s = S_(); garden(-2.); sunlight((0, -.6, .3), .62); X, N = (-.92, -.10, .12), (.06, .12, -1.); h = handrig(AJ, 'open', X, N, 1, bend=(.0, .0, -.30), length=1.7); h.scale = (2.7,) * 3; h.location = (.98, -.72, -.42); at_ = (.42, -.80, -.215); a = rbox('#24508F', 1.16, None, at_, -10, 0); b = rbox('#24508F', 1.16, None, at_, -10, 1); r = ring7(b, .185, (0, 0, .318 + .100)); sp = spark(None, (.375, -1.10, .575), .125, 8); K = lambda *q: set(sum([kids(o) for o in q], []))
    look((.05, -4.6, .72), (.05, -.8, .10), 44, (.3, -.95, .2), 2.4); s.background(1920); s.gone = K(b, sp); s.state('open', s.all(), lambda: setattr(s, 'gone', K(a, sp))); s.state('g', kids(r) + [sp], lambda: setattr(s, 'gone', K(a))); s.run(ONLY)
{f.__name__: f for f in (ringt, ringS, bigq, qcards, boxes, plan, saleA, saleS, arjc, snej, rohc, cofa, cofh, cofm, cups7, ben2, benA, benS, benB)}[ID]()
