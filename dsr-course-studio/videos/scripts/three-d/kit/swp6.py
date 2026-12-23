# Selling Without Pressure, "Helping Customers Who Are Comparing": every shot.   python swp6.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get('SHOTS', HERE + '/shots') + '/'
DRAFT = sys.argv[1] == 'draft'; SLUG = 'customers-who-compare'; ID = sys.argv[3]; ONLY = sys.argv[4].split(',') if len(sys.argv) > 4 else None; os.makedirs(OUT + 'draft', exist_ok=True)
for q in ('people', 'sets', 'camera'): exec(open(f'{HERE}/{q}.py').read())
GOODS = 'electronics'   # a speaker is sold in an electronics store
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
NK = 'nikhilstaff'; SU = 'sunita'; SJ = 'sharmaji'; SB = 'sbeta'; KI = 'kiran'; CH = 'chota'
LOOK[SU] = {**LOOK['maa'], 'skin': 2, 'haircolor': '#5E5852', 'glasses': 1, 'top': '#6E4560', 'trim': '#D9B27A', 'print_': '#C9A0B4', 'dupatta': '#E8D8DC', 'leg': '#EDE4DA', 'bangles': ['#D9A441', '#6E2F4A', '#D9A441']}   # Sunita ji, as in kit/swp4.py
LOOK[SB] = dict(f=0, skin=0, hair='grey', haircolor='#140D0B', stache=1, glasses=1, fit='shirt', top='#A9BDD0', trim='#BACBDA', leg='#2B3445', shoe='#15171C', tie='#7E2D3A', watch=1)   # Sharma ji's son: his father, 35 years younger
LOOK[KI] = dict(f=1, skin=2, hair='bun', fit='polo', top='#7A2E3A', trim='#934754', leg='#2B2E36', shoe='#15171C', ears=1, watch=1)   # Sunita ji's daughter; she works in the store opposite: a maroon uniform, no lime
LOOK[CH] = dict(f=0, child=1, skin=2, hair='side', haircolor='#140D0B', glasses=1, fit='shirt', top='#F1F0EA', trim='#E4E2DA', leg='#3B4357', shoe='#15171C', knot='#2F4A7A')   # Nikhil, 9, in his school uniform
def necktie(a, c): # a child's school tie, as in kit/swp5.py
    b = next(o for o in a['R'].children if o.name.startswith('body')); B = Skin([tuple(v.co) for v in b.data.vertices], [tuple(f.vertices) for f in b.data.polygons]); T = M('tie' + c, c, .5, sheen=.3); n = 26; V = []
    for i in range(n + 1):
        z = .775 - .80 * i / n; w = float(np.interp(z, (-.025, .09, .58, .775), (.004, .088, .058, .040)))
        for x in (-1, -.5, 0, .5, 1): V.append((x * w, min(B.at(x * w, z, .040)[0][1], float(np.interp(z, (.50, .66), (0, -.318)))) - .010 * (1 - abs(x)), z))
    o = mesh('tie', V, [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(n) for j in range(4)], T, a['R']); o.modifiers.new('so', 'SOLIDIFY').thickness = .014; blob((0, -.318, .805), (.066, .046, .062), T, a['R'])
def boy(who, loc, yaw, k=.66, h=1.38, **q): # a child of about 9, as in kit/swp5.py, with neatly combed hair
    a = person(who, (loc[0], loc[1], FLOOR + loc[2] - FLOOR * k), yaw, k, **q); a['H'].scale = (h,) * 3; black(); necktie(a, LOOK[who]['knot']); return a
def black(): b = MATS['hm#140D0B'].node_tree.nodes['Principled BSDF'].inputs; b['Roughness'].default_value = .60; b['Sheen Weight'].default_value = 0.   # young, black hair: without this it shines grey
# ---- the things
def speaker(loc=(0, 0, 0), yaw=0, k=1., parent=None): # the portable speaker of this lesson: 1.0 wide, .66 high without its handle
    g = empty('spk', parent); turn_(g, loc, yaw); g.scale = (k,) * 3; T = M('spt', '#1F6A74', .72, sheen=.3, bumps=CLOTH); ST = M('sps', '#C6CAD0', .22, .3, metal=1.); GD = M('spg', '#C9A24B', .25, .3, metal=1.); D = M('spd', '#1B1E25', .55, bumps=((90, 90, 90, .25, .02),))
    box('sp1', (1.0, .38, .60), (0, 0, .345), T, .085, g, 7); box('sp2', (.90, .02, .50), (0, -.188, .345), D, .050, g, 5); [blob((sx * .36, sy * .11, .022), (.045, .045, .024), BLACK, g, seg=20, rings=10) for sx in (-1, 1) for sy in (-1, 1)]
    for sx in (-1, 1):
        cuff(g, (sx * .235, -.204, .345), (0, -1, 0), .176, .030, ST, .018, 72); o = lathe('sp3', [(.172, .0), (.165, .012), (.150, .010), (.075, -.045), (.066, -.030), (.045, -.006), (0, .002)], D, g, 64); o.rotation_euler = (math.radians(90), 0, 0); o.location = (sx * .235, -.204, .345); d = lathe('sp4', [(.066, -.030), (.052, -.004), (.028, .010), (0, .014)], GD, g, 48); d.rotation_euler = (math.radians(90), 0, 0); d.location = (sx * .235, -.206, .345)
        c = [(sx * .235 + .160 * math.cos(a), -.214, .345 + .160 * math.sin(a)) for a in [2 * math.pi * i / 60 for i in range(60)]]; tube(c, .0085, M('spl', '#4A4A46', .4), g, True, res=3)   # the ring that lights up: material 'spl'
    lathe('sp5', [(0, 0), (.052, 0), (.052, .030), (.044, .038), (0, .038)], GD, g, 48).location = (.33, 0, .645); [lathe('sp6', [(0, 0), (.030, 0), (.030, .014), (.024, .020), (0, .020)], ST, g, 32).__setattr__('location', (x, 0, .645)) for x in (-.33, -.23)]
    W_ = M('sph', '#A8713F', .55, sheen=.2); tube([(-.415, 0, .60), (-.418, 0, .76), (-.36, 0, .845), (-.18, 0, .875), (.18, 0, .875), (.36, 0, .845), (.418, 0, .76), (.415, 0, .60)], .030, W_, g, res=8); [blob((sx * .415, 0, .615), (.052, .046, .050), GD, g, seg=24, rings=12) for sx in (-1, 1)]; return g
def spk_on(k=1.): b = MATS['spl'].node_tree.nodes['Principled BSDF'].inputs; b['Base Color'].default_value = lin('#FFC766'); b['Emission Color'].default_value = lin('#FFC766'); b['Emission Strength'].default_value = 3.2 * k
def trophy(loc, k=1., kind=0, yaw=0): # a cup with two handles (0), a cricket trophy (1), a star (2)
    g = empty('tro'); turn_(g, loc, yaw); g.scale = (k,) * 3; G_ = M('trg', '#E8B44A', .20, .4, metal=1.); D = M('trb', '#24160F', .35, .5); box('tr0', (.36, .36, .17), (0, 0, .085), D, .014, g); box('tr1', (.27, .27, .05), (0, 0, .192), G_, .010, g); box('tr2', (.22, .012, .09), (0, -.184, .088), G_, .006, g)
    if kind == 0:
        lathe('tr3', [(0, .215)] + sm([(.105, .220), (.050, .265), (.034, .340), (.060, .410), (.150, .490), (.205, .620), (.218, .780), (.236, .860)]) + [(.218, .860), (.196, .790), (.10, .640), (0, .620)], G_, g, 72); [tube([(s * .212, 0, .790), (s * .300, 0, .815), (s * .345, 0, .735), (s * .300, 0, .610), (s * .175, 0, .535)], .021, G_, g, res=8) for s in (-1, 1)]
    if kind == 1:
        lathe('tr4', [(0, .215), (.095, .220), (.045, .255), (.036, .330), (.075, .360), (0, .365)], G_, g, 56); b = empty('trb', g, (.02, 0, .36)); b.rotation_euler = (0, math.radians(-16), 0); box('tr5', (.150, .060, .46), (0, 0, .235), G_, .024, b, 4); tube([(0, 0, .45), (0, 0, .68)], .026, M('trh', '#8E2A1C', .6), b, res=4); blob((-.150, -.030, .455), (.092, .092, .092), M('trr', '#B5362E', .35, .4), g); tube([(-.150 + .093 * math.cos(a) * .35, -.030 - .093 * math.cos(a) * .937, .455 + .093 * math.sin(a)) for a in [2 * math.pi * i / 24 for i in range(24)]], .006, WHITE, g, True, res=2)
    if kind == 2:
        lathe('tr6', [(0, .215), (.095, .220), (.040, .260), (.030, .470), (.050, .500), (0, .505)], G_, g, 56); P = [(r * math.sin(a), .720 + r * math.cos(a)) for i in range(10) for r, a in [(.250 if i % 2 == 0 else .112, math.pi * i / 5)]]; n = 10; o = mesh('tr7', [(x, -.045, z) for x, z in P] + [(x, .045, z) for x, z in P] + [(0, -.085, .72), (0, .085, .72)], [(i, (i + 1) % n, 2 * n) for i in range(n)] + [(n + (i + 1) % n, n + i, 2 * n + 1) for i in range(n)] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], G_, g, False)
    return g
def bat(loc, lean=0): g = empty('bat'); g.location = loc; g.rotation_euler = (math.radians(-9), math.radians(lean), 0); g.scale = (1.62,) * 3; box('bt1', (.25, .10, 1.05), (0, 0, .55), oak('btw', '#D9B98A', '#EBD2A6', '#E2C596'), .040, g, 4); tube([(0, 0, 1.04), (0, 0, 1.52)], .042, M('bth', '#B5362E', .7), g, res=4); return g
# ---- the places
WL = lambda: M('hw6', '#C4C9A6', .92); NB = lambda: M('nb6', '#2B4950', .85)
def shelf6(x0, x1, y, z, k=1.): box('nsh', (x1 - x0, .60 * k, .07 * k), ((x0 + x1) / 2, y, z - .035 * k), OAK, .012)
def home6(): # Nikhil's childhood home in the evening: a real opening in the wall, and behind it the neighbour's trophies
    y = 2.4; X0, X1, Z0, Z1 = .30, 2.95, .10, 2.02; [box('hw', (x1 - x0, .16, z1 - z0), ((x0 + x1) / 2, y, (z0 + z1) / 2), WL(), 0) for x0, x1, z0, z1 in ((-9, X0, FLOOR, 6), (X1, 9, FLOOR, 6), (X0, X1, FLOOR, Z0), (X0, X1, Z1, 6))]
    fm = M('hwf', '#8A5A36', .5); [box('hwf', q, p, fm, .012) for q, p in (((X1 - X0 + .22, .26, .11), ((X0 + X1) / 2, y - .02, Z1 + .05)), ((X1 - X0 + .34, .40, .10), ((X0 + X1) / 2, y - .08, Z0 - .05)), ((.11, .26, Z1 - Z0), (X0 - .05, y - .02, (Z0 + Z1) / 2)), ((.11, .26, Z1 - Z0), (X1 + .05, y - .02, (Z0 + Z1) / 2)))]
    box('nbw', (14, .1, 9), (2.4, 6.6, 1.2), NB(), 0); shelf6(-.2, 5.2, 6.25, .42, 1.3); shelf6(-.2, 5.2, 6.25, 1.62, 1.3); [trophy((x, 6.20, .43), q, t) for x, q, t in ((.72, 1.06, 0), (1.32, .96, 2), (1.92, 1.10, 1), (2.52, 1.02, 0), (3.12, 1.06, 2), (3.70, 1.0, 0))]; [trophy((x, 6.20, 1.63), q, t) for x, q, t in ((.75, .98, 2), (1.36, 1.02, 0), (1.98, .98, 0), (2.60, 1.0, 1), (3.22, 1.02, 0), (3.80, 1.0, 2))]
    area((2.2, 3.6, 3.4), (2.3, 6.3, 1.0), 1.6, 190, '#FFDDA0'); mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y, FLOOR), (-15, y, FLOOR)], [(0, 1, 2, 3)], oak('oakh', '#8A6444', '#B08660', '#9E7550'), None, False); area((-3.4, -3.2, 3.8), (0, 0, 0), 2.4, 150, '#FFE3C0'); world(.30, '#DAD9CC')
def table6(d=1.2): box('ct', (12, d, .09), (0, -1.0, TOP - .045), oak('oakh', '#8A6444', '#B08660', '#9E7550'), .02)
def chota(): # little Nikhil at his table; behind him, the neighbour's trophies
    s = S_(); home6(); studio((0, 0, .5), .85); table6(1.0); bat((-1.78, 1.92, FLOOR), 7); a = boy(CH, (-.62, .05, 0), 7); a['look'] = .1; c = card('rc', .50, .60, picture('rc1', 'rc1', .7), None, .006, .008); lay(c, -.45, -1.12, .006, 8); look((0, -8.2, 1.00), (.18, 0, .42), 60, (-.45, -.3, .3), 5.0); s.background(1920); s.person(a, False, ('calm', 'sad', 'worry', 'warm')); s.run(ONLY)
def cups(): # the neighbour's shelf. We never see his face
    s = S_(); box('nbw', (14, .1, 9), (0, .42, .6), NB(), 0); shelf6(-4, 4, -.30, TOP, 1.); box('nse', (8, .03, .20), (0, -.61, TOP - .12), M('nse', '#5A3A24', .5), .008); box('nsu', (8, .50, .07), (0, .10, 1.36), OAK, .012); [trophy((x, .06, 1.395), .9, t) for x, t in ((-1.7, 0), (-.9, 2), (-.1, 0), (.7, 1), (1.5, 0))]
    p = card('phn', 1.32, .22, picture('phn6', 'phn6', .5), None, .012, .02); p.location = (-.06, -.635, TOP - .12); f = empty('ph'); turn_(f, (-.14, -.36, TOP), 0); box('phw', (.68, .05, .80), (0, 0, .40), GOLD, .014, f); c = card('phc', .58, .696, picture('phf', 'phf', .45, .2), f); c.location = (0, -.034, .40); f.rotation_euler = (math.radians(-6), 0, 0)
    trophy((-1.45, -.30, TOP), 1.02, 0, 8); trophy((-.80, -.28, TOP), .96, 2, 4); trophy((.56, -.28, TOP), 1.02, 0, -4); t = trophy((1.27, -.34, TOP), 1.08, 1, -10); area((-1.9, -2.6, 2.4), (0, -.3, .1), 1.1, 105, '#FFE2AE'); area((2.4, -2.2, 1.2), (0, -.3, 0), 1.5, 34, '#CFE0FF'); area((0, -2.4, .2), (0, -.3, -.1), 1.4, 22, '#FFF0D6'); world(.42, '#E8DCC4')
    look((-.10, -4.4, .30), (-.10, -.4, .08), 41, (0, -.45, .1), 3.4); s.background(1920); s.gone = set(kids(t)); s.state('c1', [o for o in s.all()], lambda: setattr(s, 'gone', set())); s.run(ONLY)
def rcard(): # two report cards, side by side: the same picture as cmps
    s = S_(); home6(); table6(1.7); area((-1.7, -2.5, 2.1), (0, -1.0, 0), 1.2, 62, '#FFF0D8'); area((2.0, -2.6, 1.0), (0, -1.0, 0), 1.5, 22, '#DCE8FF'); a = stand('rca', 'rc1', .78, .936, (-.58, -1.0, TOP), -9, 5); b = stand('rcb', 'rc2_0', .78, .936, (.58, -1.0, TOP), -9, -5); look((.02, -4.5, .62), (.02, -1.03, -.02), 42, (0, -1.15, .0), 3.2); s.background(1920); s.gone = {b}; s.state('r2', s.all(), lambda: setattr(s, 'gone', set())); s.state('hl', [b], lambda: (setattr(s, 'gone', set()), swap(MATS['rcb'], 'rc2_1'))); s.run(ONLY)
def mallfront(): # across the corridor of the mall: another store, not ours: navy, no lime, no poster
    y = 3.0; box('mw', (26, .3, 4.0), (0, y, 5.35), M('mlw', '#E6E0D4', .8), 0); box('sgb', (13, .20, 1.10), (0, y - .20, 3.04), M('sgnb', '#24406B', .35, .3), .02); c = card('sgn', 6.0, .92, picture('sgn6', 'sgn6', .4)); c.location = (.10, y - .325, 3.04); fr = M('mfr', '#3A404B', .35, .4)
    [box('mfr', (.12, .22, 5.0), (x, y - .10, FLOOR + 2.4), fr, .01) for x in (-6.2, -1.62, 1.75, 6.4)]; box('mbs', (4.5, .22, .5), (-3.9, y - .10, FLOOR + .25), fr, .01); box('mbs', (4.5, .22, .5), (4.05, y - .10, FLOOR + .25), fr, .01)
    box('ow', (24, .2, 9), (0, y + 4.6, 1.2), M('owm', '#A9B9C5', .9), 0); [box('os', (22, .62, .08), (0, y + 4.1, z), PALE) for z in (-1.2, .15, 1.45)]; [egoods((-6.6 + i * 1.02, y + 4.05, z + .04), i * 3 + j, 1.5) for j, z in enumerate((-1.2, .15, 1.45)) for i in range(14)]; box('wd', (4.2, 1.3, .9), (-3.9, y + .9, FLOOR + .95), PALE, .02); tvset((-3.95, y + .9, FLOOR + 1.42), 2.7, 'tvA', 0, True); box('wd', (4.2, 1.3, .9), (4.05, y + .9, FLOOR + .95), PALE, .02); tvset((4.1, y + .9, FLOOR + 1.42), 2.7, 'tvC', 0, True)
    mesh('fl', [(-15, -14, FLOOR), (15, -14, FLOOR), (15, y + 5, FLOOR), (-15, y + 5, FLOOR)], [(0, 1, 2, 3)], M('mfl', '#D8D1C4', .16, .4), None, False); [box('mtl', (26, .03, .004), (0, y - 1.3 - 1.7 * i, FLOOR + .003), M('mtl', '#BDB5A6', .5), 0) for i in range(5)]
    area((0, y + 2.4, 3.6), (0, y + 4.4, .6), 5, 420, '#EAF2FF', 2.2); area((0, -1.4, 5.4), (0, y, 2.4), 5, 260, '#FFF4E4', 2.); world(.42, '#E6E8EA')
def beti(): # Sunita ji's daughter, in front of the store opposite. She waves
    s = S_(); mallfront(); studio((0, 0, 1.2), 1.0); a = person(KI, (-.10, 0, -.10), 4); w = .55; p = lambda q: ((w + .20, -.40, 1.00), (q, -.12, 1), (0, 1, .1), 'open')
    def fn(k): # the hand goes up, then waves three times
        if k <= .34: u = k / .34; u = u * u * (3 - 2 * u); a['pose'](None, None, 0, u, None, p(.10))
        else: q = .10 + .40 * math.sin((k - .34) / .66 * math.pi * 3) * (1 if k < .95 else .6); a['pose'](None, p(q))
    [box('door', (1.0, .5, 9), (x, -4.6, 1), M('dr6', '#1A1C22', .6), .02) for x in (-2.62, 2.80)]
    os.environ.get('ST') == 'w' and fn(.45); look((0, -9.4, 1.42), (.02, 0, 1.22), 53, (0, -.4, 1.2), 2.6); s.background(1920); s.person(a, False, ('warm', 'smile'), seqs={'w': (36, fn)}); s.run(ONLY)
def spk(): # the speaker on the counter, its price beside it; a finger switches it on
    s = S_(); counter_(); speaker((-.16, -.86, TOP), 7, 1.28); c = stand('tgs', 'tg2499', .52, .26, (.90, -1.16, TOP), -14, -9); X, N = (-.42, .52, -.70), (-.30, .55, .62); h = handrig(NK, 'point', X, N, -1, bend=(.05, .05, .30)); aim(h, 'point', X, N, -1, (.262, -.905, TOP + .885)); C = [o for o in s.all() if o not in set(kids(h))]
    look((.05, -4.4, .74), (.05, -1.0, -.02), 43, (0, -1.10, .0), 3.2); s.background(1920); s.thing('press', h, sharp=True, full=True); s.state('on', C, lambda: spk_on(.22)); s.state('on2', C, lambda: spk_on(1.1)); s.run(ONLY)
def cmps(): # the price here, and the price on her phone: the same picture as rcard
    s = S_(); counter_(); speaker((-1.03, -.80, TOP), 12, .84); c = stand('yah', 'yah6_0', .76, .642, (-.17, -1.12, TOP), -11, 3); h = handrig(SU, 'grip', (-1, .08, .12), (0, 1, .05), -1, bend=(.30, .1, .8)); h.scale = (1.80,) * 3; h.location = (1.07, -1.52, -.02); ph, p = phone('onl6_0', h); ph.location = (-.175, -.085, .045)
    look((.0, -4.5, .64), (.0, -1.05, .05), 40, (0, -1.35, .0), 3.2); s.background(1920); s.state('hl', [p], lambda: swap(MATS['phs'], 'onl6_1')); s.state('plus', [c], lambda: (swap(MATS['phs'], 'onl6_0'), swap(MATS['yah'], 'yah6_1'))); s.run(ONLY)
def say2(): # what we do not say, what we say
    s = S_(); counter_(); a = stand('sya', 'sA0', 1.10, .836, (-.62, -1.0, TOP), -11, 5); b = stand('syb', 'sB0', 1.10, .836, (.62, -1.0, TOP), -11, -5); look((0, -4.6, .66), (0, -1.02, -.03), 41, (0, -1.1, -.1), 3.2); s.background(1920); s.gone = {b}; s.state('no', [a], lambda: (setattr(s, 'gone', {b}), swap(MATS['sya'], 'sA1'))); s.state('b', s.all(), lambda: (setattr(s, 'gone', set()), swap(MATS['sya'], 'sA1'), swap(MATS['syb'], 'sB0'))); s.state('yes', [b], lambda: (setattr(s, 'gone', set()), swap(MATS['sya'], 'sA1'), swap(MATS['syb'], 'sB1'))); s.run(ONLY)
def notb(): # his three reasons
    s = S_(); topdown(.95); c = lay(card('nbk', 1.10, .90, picture('nbk', 'nb6_0', .7), None, .010, .010), 0, -1.02, .006, 1.2); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); C = [o for o in s.all()]; s.background(1920); states(s, [c], 'nbk', n1='nb6_1', n2='nb6_2', nq='nb6_q', n3='nb6_3'); s.thing('pen', clockhands(penhand(NK, (.40, -.86), length=2.6)), catch=C, full=True); todo = ONLY or ['bg', 'n1', 'n2', 'nq', 'n3', 'pen']
    a = [p for p in todo if p != 'pen']; a and s.run(a); 'pen' in todo and (setattr(cam.data, 'shift_x', .52), s.run(['pen'])) # the window of the camera moves to the right: the same hand, but with its whole arm, so it can write along a line and is never cut off
def plan(): # the practice
    s = S_(); topdown(); c = lay(card('wk', 1.10, .90, picture('wk', 'wk6_0', .7), None, .004, .006), 0, -1.02, .004, -1.2); look((.0, -1.94, 1.30), (.0, -1.06, TOP), 47); s.background(1920); states(s, [c], 'wk', p1='wk6_1', p2='wk6_2', p3='wk6_3', p4='wk6_4'); s.run(ONLY)
def bago(): # "aaj hi": the box goes into the bag
    s = S_(); counter_(); m = M('sbxm', '#E8EEF0', .55, .2); g, f = paperbag((.52, -.98, TOP), -7, .98, .46, .56); a = pack('sbx6', .82, .638, .34, m); turn_(a, (-.62, -.98, TOP), 9); b = pack('sbx6', .82, .638, .34, m); turn_(b, (.52, -.99, TOP + .25), -7); look((.0, -4.5, .74), (.0, -1.0, -.02), 41, (0, -1.15, -.1), 3.2); s.background(1920); s.gone = set(kids(b)); s.state('in', s.all(), lambda: setattr(s, 'gone', set(kids(a)))); s.run(ONLY)
# ---- the people in the store
def two6(who, m1, m2): # Nikhil and a customer, the speaker between them
    s = S_(); storefloor(-3.5); studio((0, 0, 1.2), 1.1); world(.36); box('ct', (1.45, 5., .09), (0, 1.2, TOP - .045), OAK, .015); box('cf', (1.32, 4.9, 2.0), (0, 1.2, TOP - 1.09), INK, .02); box('cl', (1.33, 4.91, .05), (0, 1.2, TOP - .30), LIME, 0); area((0, -4.4, 1.6), (0, -.8, -.3), 1.2, 26, '#FFF3E0'); speaker((0, -.80, TOP), 0, .84)
    a = person(NK, (-1.52, .1, 0), 38, full=True); b = person(who, (1.52, .1, -.10 if LOOK[who]['f'] else -.02), -36, arms=('clasp', 'clasp'), full=True); who == SB and black(); a['look'] = .3; b['look'] = -.3; look((0, -10.2, 1.35), (.0, 0, .84), 62, (0, -.4, 1.2), 1.3); s.background(1280); s.person(a, True, m1); s.person(b, True, m2); s.run(ONLY)
def saleN(): two6(SU, ('calm', 'sad', 'worry', 'warm'), ('calm', 'warm', 'smile'))
def saleY(): two6(SB, ('warm', 'calm', 'smile'), ('calm', 'warm', 'smile'))
def close_(who, moods): s = S_(); storefloor(-3); studio((0, 0, 1.4)); world(.34); a = person(who, (.10, 0, 0), -11); who == SB and black(); look((0, -8.6, 1.42), (.07, 0, 1.38), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, moods); s.run(ONLY)
def sonc(): close_(SB, ('calm', 'warm', 'smile'))
def sharma(): close_(SJ, ('warm', 'calm', 'sad'))   # his face comes from sell-benefits-not-features/sharma; only bg is new
def nik_(moods): s = S_(); back(poster=-1.05); studio((0, 0, 1.4)); a = person(NK, (.14, 0, 0), -9); look((0, -8.6, 1.45), (.10, 0, 1.44), 100, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, True, moods); s.run(ONLY)
def nik(): nik_(('calm', 'warm', 'ask', 'smile', 'sad', 'worry'))
def niks(): nik_(('sad', 'worry'))   # his face comes from add-ons-that-help/niks; only bg is new
def trio(): # what Nikhil sees: the new customer, and at the end his father beside him
    s = S_(); storefloor(-3.2); studio((0, 0, 1.2), 1.05); world(.36); box('ct', (12, 1.40, .09), (0, -1.05, TOP - .045), oak('oakt', '#B58F64', '#CDA97C', '#C19B6E'), .02); box('cf', (12, 1.28, 2.0), (0, -1.05, TOP - 1.09), INK, .02); desk((0, -1.1, -.1), .5); speaker((.20, -1.10, TOP), -8, .92)
    b = person(SJ, (1.06, .42, 0), -11, arms=('down', 'down')); a = person(SB, (-.78, 0, 0), 8, arms=('counter', 'down')); black(); b['look'] = -.35; look((0, -9.4, 1.42), (.10, 0, .90), 56, (0, -.4, 1.2), 1.6); s.background(1920); s.person(b, False, ('warm', 'smile')); s.person(a, True, ('calm', 'warm', 'smile')); s.run(ONLY)
{f.__name__: f for f in (chota, cups, rcard, beti, spk, cmps, say2, notb, plan, bago, saleN, saleY, sonc, sharma, nik, niks, trio)}[ID]()
