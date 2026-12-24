# Kit file for "Gold in Plain Words" (Jewellery: Sell With Trust, lesson 1). python3 jew1.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "gold-in-plain-words"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit"): exec(open(f"{HERE}/{q}.py").read())
# ---- at home
RD = ((.62, -.62, 1.02), (-.34, -.30, .89), (.80, -.50, .20), 'pinch')   # a ring between two fingers, beside the face
def ringheld(a, P=RD, s=1, R=.070): p = tipof(P, s); g = ring7(a['R'], R, tuple(p + np.array((0, 0, R * .96))), k=.17); g.rotation_euler = (0, 0, math.radians(20 * s)); return g
def buar(): # Bua ji reads the ring
    s = S_(); homef(); studio((0, 0, 1.4)); a = folk('bua', (.02, 0, 0), -7, arms=('down', RD)); ringheld(a); a['look'] = .9; look((0, -8.6, 1.42), (.10, 0, 1.40), 92, (.1, -.6, 1.5), 1.1); s.background(1280); s.person(a, True, ('calm', 'ask', 'up', 'stern')); s.run(ONLY)
def band(): # what is written inside the ring
    s = S_(); topt(); lay(box('tcl', (2.6, 1.9, .02), (0, 0, 0), M('tcl', '#7C2438', .92, sheen=.5, bumps=CLOTH), .008), 0, -1.0, .010, 4).rotation_euler = (0, 0, math.radians(4)); band_((0, -1.0, TOP + .02), .46, .28, .072, 'jw1_750', 101, stone=-122); look((.06, -2.95, 1.00), (-.03, -1.0, TOP + .025), 51, (0, -.60, TOP + .14), 5.6); s.background(1920); s.run(ONLY)
def famh(): # four people, and nobody says a word
    s = S_(); homef(3.0); studio((0, 0, 1.0), 1.05); P = [folk('gopal', (-2.25, .55, 0), 20, full=True), folk('savitri', (-.80, .75, 0), 9, full=True, arms=('clasp', 'clasp')), folk('meenal', (.72, .72, 0), -8, full=True), folk('nandini', (2.10, .30, 0), -20, full=True, arms=('clasp', 'clasp'))]; look((0, -10.4, 1.25), (-.02, 0, .80), 50, (0, .2, 1.4), 1.6); s.background(1920); [s.person(p, False, ('smile', m)) for p, m in zip(P, ('worry', 'worry', 'calm', 'sad'))]; s.run(ONLY)
def nanh(): close_('nandini', ('warm', 'calm', 'sad', 'smile'), place=homef, speak=False)
def buac(): close_('bua', ('calm', 'warm', 'smile', 'sad', 'up'), place=homef)
def gift(): # the box, and her father's letter
    s = S_(); topt(); l = lay(card('ltr', 1.02, .714, picture('ltr', 'jw1_let', .8), None, .006, .008), .56, -1.04, .004, -6); g = rbox('#8E2F3A', .92, None, (-.52, -.92, TOP), 14); ring7(g, .150, (0, 0, .425), k=.13); look((.05, -3.1, 1.10), (.08, -.98, TOP + .21), 43, (-.4, -1.0, TOP + .3), 5); s.background(1920); s.run(ONLY)
def nanp(): # her father calls in the evening
    s = S_(); homef(); studio((0, 0, 1.3), .70); a = folk('nandini', (.10, 0, 0), -11, arms=(EAR, 'down')); holdphone(a, EAR, 'm8_t'); look((0, -8.6, 1.42), (.06, 0, 1.38), 92, (.1, -.45, 1.5), 1.1); s.background(1280); s.person(a, False, ('smile', 'warm', 'sad')); s.run(ONLY)
def boxn(): # and the box is closed
    s = S_(); topt(.8); g = rbox('#8E2F3A', 1.25, None, (0, -.98, TOP), 10); ring7(g, .140, (0, 0, .352), k=.13); L_ = [o for o in g.children if o.name.startswith('rbl')][0]; deeplid(L_, '#8E2F3A'); K = kids(L_)
    look((.0, -3.3, .98), (.0, -.96, TOP + .36), 50, (0, -1.0, TOP + .3), 5); s.background(1920)
    def f(u): L_.rotation_euler = (math.radians(-14 + 103 * u), 0, 0)
    s.seq('lid', K, 10, f, more=lambda u: [(-1.05, -.6, TOP), (1.05, -.6, TOP), (-1.05, -1.75, TOP), (1.05, -1.75, TOP)]); s.run(ONLY)
def ringon(): # the ring is back on her finger; Bua ji holds her hand
    s = S_(); homef(2.4); studio((0, -.6, .3), .9); world(.36); H, N = (-1, -.10, -.06), (.02, -.72, .70); h = handrig('nandini', 'relax', H, N, 1, bend=(.0, .10, .16)); h.location = (.66, -1.0, .13); h.scale = (1.75,) * 3; wear(h, 'relax', 2, H, N, 1); q = h.matrix_basis @ Vector(seg7('relax', 2, .8, H, N, 1)[0])
    X, M_ = (.98, -.16, .10), (.06, .62, -.78); b = handrig('bua', 'relax', X, M_, -1, bend=(.0, .0, -.16)); b.scale = (1.75,) * 3; b.location = (-.66, -.93, -.22); spk((q[0] + .03, q[1] - .26, q[2] + .17), .085); look((0, -4.3, .62), (-.02, -1.0, .02), 54, (q[0], q[1], q[2]), 2.6); s.background(1920); s.run(ONLY)
def buak(): # she explains it to everybody
    s = S_(); homef(); studio((0, 0, 1.2)); table_(-1.05, 1.0); g, L_ = ladbox((0, -1.02, TOP + .10), k=.90); g.rotation_euler = (math.radians(26), 0, 0); a = folk('bua', (0, .05, 0), 0, arms=('explain', 'offer')); look((0, -8.8, 1.75), (0, -.2, .66), 58, (0, -.45, 1.4), 1.6); s.background(1920); s.person(a, True, ('smile', 'up', 'warm')); s.run(ONLY)
def ladh(): # and now there are 23
    s = S_(); topt(); g, L_ = ladbox((-.02, -1.02, TOP), k=.97, yaw=3); hold = L_[15]; H, N = (-.30, .72, -.62), (-.30, .42, .86); h = handrig('meenal', 'pinch', H, N, -1, bend=(.05, .0, .12)); h.scale = (1.16,) * 3; t = Vector(tip('pinch') @ axes(H, N, -1).T) * 1.16; p = Vector((.40, -1.52, TOP + .62)); h.location = p - t; b = laddoo(tuple(p + Vector((-.02, .06, -.095))), .127, LDM()); new = set(kids(h)) | {b}; s.gone = new
    s.state('m', kids(g) + kids(h) + [b], lambda: setattr(s, 'gone', set(kids(hold)))); look((0, -3.05, 1.62), (.02, -1.06, TOP + .02), 50); s.background(1920); s.run(ONLY)
# ---- in the store
def ringpad(x=-.10, y=-.90): pad7((x, y, TOP), .46, .30, .13, 8); return ring7(None, .115, (x, y, TOP + .235), k=.13)
def saleN(): two_('dev', 'nandini', ('smile', 'calm', 'worry', 'warm'), ('smile', 'ask', 'calm', 'warm'), ringpad, ('down', 'offer'), ('clasp', 'clasp'), (False, False))
def nans(): close_('nandini', ('ask', 'warm', 'calm', 'smile'))
def devc(): staff_('dev', ('calm', 'smile', 'worry', 'sad', 'warm', 'ask'))
def buas(): close_('bua', ('ask', 'stern', 'calm', 'smile', 'warm', 'worry'))
def saleB(): two_('dev', 'bua', ('worry', 'calm', 'warm', 'smile'), ('stern', 'calm', 'ask', 'smile'), lambda: ladbox((.02, -.62, TOP), k=.62), ('down', 'explain'), ('hips', 'offer'), (True, True))
def lad(): # 24 laddoos: sweets, all gold, 22 and 2, 18 and 6
    s = S_(); topdown(); g, L_ = ladbox((-.29, -1.02, TOP), k=.90); C = {n: lay(card('ck' + n, .52, .755, picture('ck' + n, 'jw1_k' + n, .7), None, .006, .02), .87, -1.02, .004, -2) for n in ('24', '22', '18')}; o = [x for x in L_]; sw = [x.data.materials[0] for x in o]; look((.05, -3.02, 1.62), (.03, -1.04, TOP + .02), 41); s.background(1920); K = {n: set(kids(c)) for n, c in C.items()}; A_ = set().union(*K.values()); s.gone = set(A_)
    def st_(n): return lambda: (paint(o[:int(n)], RG()), paint(o[int(n):], M('lds', '#B9C0C7', .24, .4, metal=1.)), setattr(s, 'gone', A_ - K[n]))
    [s.state('g' + n, o + kids(C[n]), st_(n)) for n in ('24', '22', '18')]; s.run(ONLY)
def dots(): # 1000 parts, 916 of them gold
    s = S_(); counter_(); e = empty('bde', None, (0, -.86, TOP)); e.rotation_euler = (math.radians(-8), 0, 0); box('bdd', (2.12, .05, 1.74), (0, .02, .87), oak('oaks', '#7A4E33', '#9A6A48', '#8A5C3D'), .03, e, 5); a = stand('dt', 'jw1_d1000', 1.95, 1.274, (0, -.90, TOP + .06), -8, 0, .7); b = stand('dh', 'jw1_dt0', 1.95, .299, (0, -.710, TOP + 1.345), -8, 0, .7); look((0, -4.7, .90), (0, -.9, .37), 45, (0, -1.0, .3), 4); s.background(1920); s.state('b', [a, b], lambda: (swap(MATS['dt'], 'jw1_d916'), swap(MATS['dh'], 'jw1_dt1'))); s.run(ONLY)
def tagk(file, x, y=-.98, w=.36, yaw=0, name=None): return stand(name or 'tg' + file, file, w, w * 560 / 620, (x, y, TOP), -10, yaw, .7)
def oval(R=.34): g = empty('ov'); tube([(R * math.cos(t), 0, R * math.sin(t) + R) for t in [2 * math.pi * i / 72 for i in range(72)]], R * .13, RG(), g, True, res=10); return g, lambda u: (setattr(g, 'scale', (1 + .20 * u, 1, 1 - .30 * u)), (2 * R + R * .13) * (1 - .30 * u))[1]   # a ring that gives way under a finger: returns its height
def soft24(): # pure gold is soft; with some other metal it stays round
    s = S_(); counter_(); (g, z1), (g2, z2) = oval(), oval(); g.location = (-.66, -1.12, TOP + .046); g2.location = (.70, -1.12, TOP + .046); tagk('jw1_c24', -1.30, -1.0, .56, 8); tagk('jw1_c18', 1.34, -1.0, .56, -8); X, N = (.16, .16, -.97), (.55, -.80, -.02); hs = [handrig('dev', 'point', X, N, -1, bend=(.10, .0, .0)) for _ in range(2)]; [setattr(h, 'scale', (1.25,) * 3) for h in hs]; t = Vector(tip('point') @ axes(X, N, -1).T) * 1.25
    def f(u): hs[0].location = Vector((-.66, -1.12, TOP + .046 + z1(u) + .010)) - t; bpy.context.view_layer.update()
    hs[1].location = Vector((.70, -1.12, TOP + .046 + z2(0) + .010)) - t; f(0); look((0, -5.0, .62), (.01, -1.0, .13), 41, (0, -1.1, .1), 4); s.background(1920); s.gone = set(kids(hs[1])); s.seq('p', kids(g) + kids(hs[0]), 10, f); s.state('h', kids(hs[1]) + kids(g2), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def ringd(): # the diamond, held by strong claws
    s = S_(); counter_(); g = ring7(pad7((0, -1.05, TOP), .92, .54, .22, 0), .37, (0, 0, .22 + .29), k=.12); [spk((x, y, z), r, None, 9) for x, y, z, r in ((.13, -1.36, .60, .10), (-.15, -1.33, .52, .06))]; look((.0, -4.3, .92), (0, -1.0, .19), 60, (0, -1.2, .6), 4); s.background(1920); s.run(ONLY)
def coin(loc, r=.15, tilt=0, yaw=0): g = empty('cn'); turn_(g, loc, yaw, tilt); G_ = RG(); disc(g, (0, 0, 0), (0, 0, 1), r, .035, G_, 64); torus(g, r * .86, .008, G_, (0, 0, .034), res=5); return g
def bar_(loc, yaw=0, k=1.): g = empty('gb'); turn_(g, loc, yaw); g.scale = (k,) * 3; box('gb1', (.62, .34, .11), (0, 0, .055), RG(), .035, g, 6); box('gb2', (.42, .18, .012), (0, 0, .112), RG(), .020, g); return g
def k24(): s = S_(); counter_(); tagk('jw1_c24', -.62, -.95, .86, 5); bar_((.52, -1.12, TOP), -14, 1.12); bar_((.52, -1.12, TOP + .124), 8, 1.12); [coin((1.05 + .02 * (i % 2), -1.22, TOP + .037 * i), .17) for i in range(5)]; coin((1.30, -1.36, TOP + .165), .17, 72, -22); look((0, -4.7, .74), (.16, -1.0, -.04), 46, (0, -1.1, .1), 4); s.background(1920); s.run(ONLY)
def k22(): s = S_(); counter_(); tagk('jw1_c23', -1.22, -.95, .74, 6); tagk('jw1_c22', -.38, -.95, .74, 2); [bangle_((.42 + .058 * i, -1.10, TOP + .270), .235, .021, rot=(90, 0, 72)) for i in range(4)]; haar_((1.24, -1.02, TOP), 'mid', 1.22, -8); look((0, -4.7, .74), (.06, -1.0, .0), 40, (0, -1.1, .1), 4); s.background(1920); s.run(ONLY)
def k18(): s = S_(); counter_(); tagk('jw1_c20', -1.18, -.95, .74, 6); tagk('jw1_c18', -.34, -.95, .74, 2); ring7(pad7((.92, -1.08, TOP), .72, .44, .20, -8), .24, (0, 0, .20 + .19), k=.13); spk((1.04, -1.34, .30), .065); look((0, -4.7, .74), (-.06, -1.0, .0), 43, (0, -1.1, .1), 4); s.background(1920); s.run(ONLY)
def k14(): s = S_(); counter_(); tagk('jw1_c14', -.58, -.95, .86, 5); haar_((.62, -1.02, TOP), 'light', 1.18, -4); jgoods((1.34, -1.10, TOP), 2, 1.30, -10); look((0, -4.7, .74), (.20, -1.0, .02), 44, (0, -1.1, .1), 4); s.background(1920); s.run(ONLY)
def say1(): s = S_(); counter_(); stand('say', 'jw1_say', 1.86, 1.066, (0, -.95, TOP), -9, 0, .7); look((0, -4.7, .80), (0, -.95, .06), 50, (0, -1.0, .1), 4); s.background(1920); s.run(ONLY)
def plan(): paper_('jw1_p0', a='jw1_p1', b='jw1_p2')
{f.__name__: f for f in (buar, band, famh, nanh, buac, gift, nanp, boxn, ringon, buak, ladh, saleN, nans, devc, buas, saleB, lad, dots, soft24, ringd, k24, k22, k18, k14, say1, plan)}[ID]()
