# Kit file for "Clean Testers, Clean Hands" (Beauty: Match, Don't Push, lesson 4). python3 bea4.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "clean-testers-clean-hands"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit", "beakit"): exec(open(f"{HERE}/{q}.py").read())
PRINT = (.98, 2.575, -.62)   # where the small hand touched the glass
def door_(lit): # the glass door of the store: lit; or in the dark, with or without the small hand
    s = S_(); doorway_()
    if lit: studio((0, 1.0, .6), 1.25); area((0, -1.4, 4.4), (0, 2.4, .4), 5, 330, '#FFF0DC', 2.4); world(.40)
    p = palm_(PRINT, 1.05, 'y', 8); s.gone = set(kids(p)); look((0, -8.2, .55), (.18, 2.0, .02), 40, (0, 2.4, 0), 4.)
    if not lit: night_(1.15); area((0, 6.2, 4.4), (0, 8.6, .4), 3, 60, '#6E86C8', 2.)
    s.background(1920); lit or showing(s, None, g=set()); s.run(ONLY)
def drkL(): door_(True)
def drkD(): door_(False)
def gls(): # the small hand on the glass, close
    s = S_(); doorway_(); palm_(PRINT, 1.05, 'y', 8); night_(1.15); area((0, 6.2, 4.4), (0, 8.6, .4), 3, 60, '#6E86C8', 2.); look((.55, -5.4, .05), (.92, 2.5, -.50), 92, (.9, 2.58, -.6), 3.); s.background(1920); s.run(ONLY)
def blue_(poster=-1.05): back(poster=poster); night_(1.35, True)
def ritd(): one_('ritu', ('ask', 'worry', 'sad', 'calm', 'smile', 'warm'), blue_, z=1.50, x=.14, yaw=-9)
LAMPH = ((.480, -.640, .080), (-.42, -.86, .25), (.88, -.44, .05), 'fist')   # the blue lamp, upright in his hand
def vikd(): one_('vikram', ('calm', 'warm', 'stern', 'smile'), lambda: blue_(1.25), z=1.12, x=-.10, yaw=9, lens=76, arms=('down', LAMPH), hold=lambda a: uvlamp(a, LAMPH))
def capL(): # in the morning: harmless training powder on the cap of one tester
    s = S_(); counter_(.95); g = lipt((-.10, -1.02, TOP), '#B5303C', 1.95, cap=True); [lipt((x, -.62, TOP), c, 1.5) for x, c in ((-1.05, '#D9707A'), (.98, '#8E3B46'), (1.52, '#C75B62'))]; h = toolhand('vikram', (.07, -1.06, TOP + .90), powbrush, back=.42); rnd = np.random.RandomState(3); PW = M('pwd', '#FBF8F2', .95); [blob((-.10 + .1420 * math.sin(a), -1.02 - .1420 * math.cos(a), TOP + z), (r, .004, r * 1.2), PW, None, rot=(0, 0, a), seg=10, rings=6) for a, z, r in ((rnd.uniform(-1.2, 1.2), .905 - .30 * rnd.rand() ** 1.8, .004 + .010 * rnd.rand() ** 2) for i in range(70))]
    look((0, -4.7, .74), (.06, -1.0, .13), 52, (0, -1.1, .3), 3.4); s.background(1920); s.thing('hand', h); s.run(ONLY)
def capD(): # the same cap in the blue light
    s = S_(); counter_(.95); g = lipt((-.10, -1.02, TOP), '#B5303C', 1.95, cap=True); [lipt((x, -.62, TOP), c, 1.5) for x, c in ((-1.05, '#D9707A'), (.98, '#8E3B46'), (1.52, '#C75B62'))]; P = capmarks(g); night_(1.3); look((0, -4.7, .74), (.06, -1.0, .13), 52, (0, -1.1, .3), 3.4); s.gone = set(P); s.background(1920); showing(s, None, g=set()); s.run(ONLY)
def trl(): # the whole day in blue light: the cap, the billing counter, the cup of tea
    s = S_(); counter_(.95); g, q = tstand((-.86, -.92, TOP), .78, 8); A_ = capmarks(q); pos((.42, -.66, TOP), -4, 'pos_b0', .74); B_ = kids(palm_((.36, -1.30, TOP + .004), 1.02, 'z', -8)); cup((1.22, -1.06, TOP), '#F1EDE2', 1.75); C_ = cupmarks((1.22, -1.06, TOP), 1.75); night_(1.35); look((0, -4.8, .92), (.04, -1.0, -.02), 43, (0, -1.1, 0), 3.2)
    s.gone = set(A_ + B_ + C_); s.background(1920); showing(s, None, a=set(B_ + C_), b=set(C_), c=set()); s.run(ONLY)
def hndg(): # her hand, in the blue light
    s = S_(); back(poster=None); h = handrig('ritu', 'open', (-.16, -.04, 1), (.10, 1, .08), 1, bend=(.10, 0, -.35)); h.scale = (1.55,) * 3; h.location = (.10, -1.30, -.02); bpy.context.view_layer.update(); o = max((q for q in kids(h) if q.type == 'MESH'), key=lambda q: len(q.data.vertices)); w = o.matrix_world; B = Skin([tuple(w @ v.co) for v in o.data.vertices], [tuple(f.vertices) for f in o.data.polygons]); s.hand = B
    P = []
    for x, z, r, l in HD: p, n = B.at(x, z, .002); b = blob(p, (r, .006, l), glm_(), None, seg=20, rings=10); b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = (-Vector(n)).to_track_quat('Y', 'Z'); P.append(b)
    night_(1.5, True); s.gone = set(P); look((0, -4.9, .50), (0, -1.2, .42), 58, (0, -1.3, .4), 3.); s.background(1920); showing(s, None, g=set()); s.run(ONLY)
HD = ((-.198, .555, .030, .046), (-.078, .645, .032, .048), (.064, .640, .032, .048), (.196, .525, .028, .042), (-.292, .215, .034, .036), (.045, .225, .078, .070), (.115, .100, .058, .052), (-.055, .305, .046, .040))   # where the powder is: finger tips and palm
LIPH = ((.330, -.760, .960), (-.52, .22, .72), (.62, .55, .30), 'pinch')
def liphold(a, P=LIPH, s=1, k=.80, **q): t = tipof(P, s); g = lipt((0, 0, 0), '#B5303C', k, parent=a['R'], **q); m = Vector((.035 * s, -.515, 1.330)); ax = (m - Vector(t)); ax.normalize(); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = ax.to_track_quat('Z', 'Y'); g.location = m - ax * (.405 * k); return g
def cust(): two_('ritu', 'meera', ('worry', 'sad', 'calm'), ('calm', 'smile', 'warm'), lambda: tstand((-.05, -.60, TOP), .62, 4), ('counter', 'down'), ('down', LIPH), (False, False), hold=lambda a, b: liphold(b), tgt=1.02, lens=66, dx=1.24)
def pih(): # noon: Pihu and her mother at the glass door
    s = S_(); doorway_(); studio((0, 0, .8), 1.15); area((0, -1.4, 4.4), (0, 2.4, .4), 5, 260, '#FFF0DC', 2.4); world(.40); a = folk('kavita', (-.62, .35, 0), 10, full=True); b = child((.86, .10, 0), -12, arms=('down', 'down')); look((0, -10.2, .90), (.12, 0, .22), 46, (0, -.2, .2), 2.); s.background(1920); s.person(a, False, ('smile', 'warm')); s.person(b, False, ('smile', 'warm', 'calm')); s.run(ONLY)
def tof(): # only one toffee
    s = S_(); back(poster=None); studio((0, -1, .3), .8); X, N_ = (.80, .16, -.44), (.40, -.22, .86); a = handrig('ritu', 'pinch', X, N_, 1, bend=(0, 0, .22)); a.location = (-.60, -1.18, .60); a.scale = (1.15,) * 3; q = Vector(tip('pinch') @ axes(X, N_, 1).T) * 1.15; toffee(tuple(Vector(a.location) + q + Vector((.03, -.02, -.05))), 1.45, 14); b = handrig('pihu', 'open', (-.92, -.10, .16), (.04, .66, -.74), 1, bend=(0, 0, -.20)); b.location = (.58, -1.20, -.02); b.scale = (.86,) * 3; look((0, -5.2, .80), (-.02, -1.2, .22), 62, (0, -1.2, .2), 3.); s.background(1920); s.run(ONLY)
PT = ((.300, -.600, .500), (-.40, -.35, .85), (.30, -.92, .10), 'pinch')
def pihc(): # Pihu says thank you
    s = S_(); back(poster=None); studio((0, 0, .1), .85); a = child((.06, 0, 0), -8, arms=('down', PT)); p = tipof(PT); toffee((p[0] - .02, p[1] - .05, p[2] + .05), 1.45, 20, parent=a['R']); look((0, -8.6, .02), (.04, 0, -.20), 100, (0, -.3, 0), 1.2); s.background(1280); s.person(a, True, ('smile', 'warm', 'calm')); s.run(ONLY)
def arr_(x, z=.06, c='#17191E'): m = M('arr' + c, c, .5); box('ar1', (.20, .05, .055), (x - .06, -1.0, z), m, .008); o = lathe('ar2', [(0, 0), (.095, 0), (0, .16)], m, None, 3) if False else mesh('ar2', [(x + .03, -1.025, z - .10), (x + .03, -1.025, z + .10), (x + .19, -1.025, z), (x + .03, -.975, z - .10), (x + .03, -.975, z + .10), (x + .19, -.975, z)], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], m, None, False); return [bpy.data.objects[o.name]] + [q for q in bpy.data.objects if q.name.startswith('ar1') and abs(q.location.x - (x - .06)) < .01]
def pth(): # from one customer straight to the next
    s = S_(); counter_(); a = stand('pa', 'be4_c1', .86, 1.018, (-1.10, -.95, TOP), -8, 3); b = stand('pb', 'be4_c2', .86, 1.018, (1.10, -.95, TOP), -8, -3); g = lipt((0, -1.0, TOP), '#B5303C', 2.05, used=True); x1 = arr_(-.42); x2 = arr_(.36); look((0, -4.7, .74), (0, -1.0, .06), 42, (0, -1.0, .3), 3.4); s.background(1920); K = lambda *q: set(sum([kids(o) for o in q], [])); s.gone = K(a.parent, b.parent, g) | set(x1 + x2); showing(s, None, a=K(b.parent, g) | set(x1 + x2), b=K(b.parent) | set(x2), c=set()); s.run(ONLY)
def vikn(): staff_('vikram', ('warm', 'calm', 'smile', 'stern', 'worry', 'ask'), z=1.40, poster=1.25)
AP = (POSE(.55)['offer'][0], POSE(.55)['offer'][1], POSE(.55)['offer'][2], 'pinch')
def apheld(a, s=1): p = tipof(AP, s); g = lipbrush(a['R']); g.rotation_euler = (math.radians(14), math.radians(-10 * s), 0); g.location = (p[0], p[1] + .02, p[2] - .30); return g
def two4(): two_('ritu', 'meera', ('warm', 'smile', 'calm', 'worry'), ('calm', 'smile', 'warm'), lambda: (tstand((-.10, -.60, TOP), .62, 4), fbrushes((.50, -.95, TOP), .72)), ('counter', AP), ('clasp', 'clasp'), hold=lambda a, b: apheld(a), tgt=.92, lens=58, dx=1.40)
def app(): # a fresh applicator for every customer
    s = S_(); counter_(.95); fbrushes((-1.02, -.95, TOP), 1.55); g = lipt((.24, -1.02, TOP), '#B5303C', 1.95); h = toolhand('ritu', (.33, -1.10, TOP + .80), lambda p: lipbrush(p, '#C04A55'), back=.42); s.gone = set(kids(h)); look((0, -4.7, .74), (.10, -1.0, .10), 46, (0, -1.1, .2), 3.4); s.background(1920); s.state('a', kids(h), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def nol(): cardset(('be4_nl', 'be4_ne'), .98, 1.16, 'ab', .11, 44, h=1.16)
def wsh(): # clean hands before every customer
    LOOK['ritu'] = {**LOOK['ritu'], 'watch': None}; s = S_(); back(poster=None); sink_()
    for sd, at, X, N in ((-1, (.50, -.90, TOP + .40), (-.94, .02, -.04), (.10, -.42, .90)), (1, (-.52, -.80, TOP + .30), (.94, -.04, .02), (.05, -.50, .86))): h = handrig('ritu', 'relax', X, N, sd, bend=(0, .10, .30), length=1.6); h.scale = (1.55,) * 3; h.location = at
    fo = M('foam', '#FFFFFF', .7, sheen=.5); rnd = np.random.default_rng(3); [blob((.0 + a * .30, -.98 + b * .16, TOP + .50 + c * .06), (r, r, r * .8), fo, None, seg=14, rings=8) for a, b, c, r in [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(.022, .050)) for _ in range(34)]]
    water = M('wat', '#DCEFF6', .05, .6, sheen=0); tube([(0, -.80, TOP + 1.00), (0, -.81, TOP + .62)], .030, water, None, res=8)
    studio((0, -.8, .6), 1.0); look((0, -4.6, 1.30), (.06, -.9, .20), 47, (0, -.95, .3), 2.8); s.background(1920); s.run(ONLY)
def dip(): # no double dipping
    s = S_(); counter_(.95); jarc((-.80, -.98, TOP), 'be2_msk', 1.45, 6, '#F2D3CF', False); h = toolhand('ritu', (-.58, -1.02, TOP + .60), lambda p: lipbrush(p, '#C04A55'), back=.42, length=3.0); c = stand('dd', 'be4_dd', 1.36, .490, (.72, -1.36, TOP), -12, -4, .7); look((0, -4.7, .84), (.14, -1.0, .10), 45, (0, -1.1, .2), 3.4); s.gone = set(kids(c.parent)); s.background(1920); s.thing('hand', h); showing(s, None, a=set()); s.run(ONLY); widething(s, 'hand', ONLY)
def dat(): # the opening date, on the day it is opened
    s = S_(); topdown(); lathe('dl1', sm([(1.02, -.30), (1.02, -.06), (.98, 0), (0, 0)][::-1], 1) if False else [(0, 0), (.99, 0), (1.03, -.03), (1.03, -.34)][::-1], M('bgg', '#D8B06A', .25, .4, metal=.9), None, 110).location = (0, -1.02, TOP + .34); c = lay(card('stk', 1.10, .697, picture('stk', 'be4_d0', .75), None, .004, .02), 0, -1.02, .345, 3); h = penhand('ritu', (-.394, -.948), length=2.8); h.location.z += .345; look((.0, -2.15, 1.62), (.02, -1.04, TOP + .30), 47); bpy.context.view_layer.update(); s.m['pts']['tip'] = s.xy(Vector((-.394, -.948, TOP + .357))); s.background(1920); states(s, [c], 'stk', a='be4_d1'); s.thing('hand', h); s.run(ONLY); widething(s, 'hand', ONLY)
def rem(): # used on the skin: off the stand, at once
    s = S_(); counter_(.95); g, q = tstand((-.50, -.95, TOP), 1.10, 4, cap0=False, date=False); c = stand('rm', 'be4_rm', 1.06, .424, (.98, -1.30, TOP), -12, -6, .7); look((0, -4.7, .84), (.10, -1.0, -.02), 45, (0, -1.1, .1), 3.4); L_ = set(kids(q)); s.gone = set(kids(c.parent)); s.background(1920); showing(s, None, a=set(kids(c.parent)) | L_, b=L_); s.run(ONLY)
def stn(): # a clean stand; a date on every tester
    s = S_(); counter_(.95); g, q = tstand((0, -.95, TOP), 1.42, 0, cap0=False, date=True); D_ = {o for o in kids(g) if o.name.startswith('disc') and o.data.materials and o.data.materials[0].name.startswith('dst')}; look((0, -4.7, .84), (0, -1.0, .0), 45, (0, -1.1, .1), 3.4); s.gone = set(D_); s.background(1920); showing(s, None, a=set()); s.run(ONLY)
def prac(): paper_('be4_p0', a='be4_p1', b='be4_p2')
VB = ((.400, -.660, .430), (-.62, -.42, .55), (.30, -.55, .75), 'pinch')
def vikp(): # one week later: the same powder, secretly
    def hold(a): t = tipof(VB); g = powbrush(a['R']); g.rotation_euler = (math.radians(150), math.radians(24), 0); g.location = (t[0] - .16, t[1] - .16, t[2] + .30) if False else (t[0] - .12, t[1] - .12, t[2] - .36); g.rotation_euler = (math.radians(-14), math.radians(18), 0)
    staff_('vikram', ('smile', 'warm', 'calm'), z=1.16, poster=1.25, arms=('down', VB), lens=78, hold=hold, speak=False)
{f.__name__: f for f in (drkL, drkD, gls, ritd, vikd, capL, capD, trl, hndg, cust, pih, tof, pihc, pth, vikn, two4, app, nol, wsh, dip, dat, rem, stn, prac, vikp)}[ID]()
