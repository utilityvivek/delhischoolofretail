# Kit file for "Show It Safely" (Jewellery: Sell With Trust, lesson 7). python3 jew7.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "show-it-safely"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit"): exec(open(f"{HERE}/{q}.py").read())
def mohc(): close_('mohan', ('smile', 'calm', 'stern', 'warm', 'sad'), z=1.50)
def pock(): # the pocket of the uniform, and what looks out of it
    s = S_(); L = LOOK['mohan']; C_ = M('pkc', L['top'], .9, sheen=.3, bumps=CLOTH); D = M('pkd', '#2B3F66', .8); box('pk1', (6, .4, 5), (0, .2, .2), C_, .10); g = empty('pkt', None, (0, 0, -.06)); box('pk2', (1.50, .036, 1.50), (0, -.118, -.50), C_, .016, g, 5); box('pk3', (1.51, .052, .15), (0, -.118, .185), C_, .022, g, 5); [box('pk4', (.05, .11, 1.50), (q * .725, -.055, -.50), C_, .012, g) for q in (-1, 1)]; [tube([(q * .69, -.139, -1.2), (q * .69, -.139, .08)], .005, D, g, res=4) for q in (-1, 1)]; tube([(-.72, -.147, .125), (.72, -.147, .125)], .005, D, g, res=4); r = ring7(None, .37, (.06, -.046, .40), k=.115); r.rotation_euler = (0, math.radians(13), 0)
    c = card('sec', .84, .236, picture('sec', 'jw7_sec', .7), None, .012, .03); c.location = (-1.24, -.022, .46)
    [spk(p, r_, None, 8) for p, r_ in (((.36, -.30, 1.06), .11), ((-.10, -.30, .92), .065))]; area((-2.4, -3.0, 3.0), (0, 0, .4), 1.8, 190, '#FFEBD0'); area((2.6, -2.4, 1.4), (0, 0, .2), 1.8, 70, '#EAF0FF'); world(.40); look((0, -4.6, .60), (0, 0, .30), 45, (0, -.1, .7), 4); s.background(1920); s.run(ONLY)
def rct7(): # it lies on his open hand
    s = S_(); counter_(); H, N = (-.99, -.05, .10), (.08, .34, -.94); h = handrig('mohan', 'open', H, N, -1, bend=(.0, .04, .18)); k = 2.5; h.scale = (k,) * 3; h.location = (.92, -1.05, .10); m = axes(H, N, -1); p = Vector(np.array((.105, .0, -.052)) @ m.T) * k + h.location; r = ring7(None, .235, (p[0], p[1], p[2] + .235), k=.13); r.rotation_euler = (math.radians(-4), 0, math.radians(8)); [spk(q, z, None, 8) for q, z in (((p[0] + .22, p[1] - .4, p[2] + .66), .10), ((p[0] - .16, p[1] - .4, p[2] + .50), .06))]; look((0, -4.6, .95), (.12, -1.0, .30), 50, tuple(p), 4); s.background(1920); s.run(ONLY)
def saleM1(): two_('nikhilstaff', 'mohanp', ('smile', 'warm', 'calm', 'worry'), ('smile', 'warm', 'calm', 'up'), lambda: tray_((0, -.70, TOP), 4, 2, k=.50), ('down', 'offer'), ('clasp', 'clasp'), (True, True))
def nikc(): staff_('nikhilstaff', ('smile', 'warm', 'calm', 'worry', 'sad', 'up'))
def mohp(): close_('mohanp', ('smile', 'calm', 'warm', 'up'))
def tr2(): # two open trays at the same time: too much to watch
    s = S_(); counter_(); a, _, _ = tray_((-.74, -.72, TOP), 4, 2, k=.86, yaw=5); b, _, _ = tray_((.74, -.72, TOP), 4, 2, k=.86, yaw=-5); look((0, -4.1, 1.75), (0, -.75, -.28), 43, (0, -.9, -.4), 4); s.background(1920); k = kids(b); s.state('one', s.all(), lambda: (setattr(s, 'gone', set(k)), setattr(a, 'location', (0, -.74, TOP)), setattr(a, 'rotation_euler', (0, 0, 0)), setattr(a, 'scale', (1.06,) * 3))); s.run(ONLY)
def nikb(): # he turns round, and the trays stay open
    s = S_(); world(.36); floor_(-3.6); studio((0, 0, 1.3), 1.05); box('ctb', (8, 1.5, .10), (0, -1.75, .28), oak('oakt', '#A87C50', '#C79A6B', '#B98B5C'), .03); [box('ctc', (8, 1.42, 2.4), (0, -1.72, -.98), INK, .02)]; a = backneck(folk('nikhilstaff', (-.35, .55, 0), 172, arms=('down', 'down'), full=True)); tray_((-1.05, -1.85, .335), 4, 2, k=1.02, yaw=6); tray_((1.10, -1.85, .335), 4, 2, k=1.02, yaw=-6); look((0, -7.4, 2.05), (0, 0, .82), 52, (0, -1.6, .4), 2.4); s.background(1920); s.run(ONLY)
def tray1(): # in the evening one ring is missing
    s = S_(); topdown(1.0); g, R_, _ = tray_((-.02, -1.02, TOP), 5, 3, k=1.0); look((-.02, -2.85, 1.62), (-.02, -1.03, TOP + .05), 42); s.background(1920); k = kids(R_[8]); s.state('m', s.all(), lambda: setattr(s, 'gone', set(k))); s.run(ONLY)
def sus7(): # he thinks of every customer of the day
    s = S_(); floor_(-3.5); studio((0, 0, 1.2), 1.15); W = (('sharmaji', -2.55, 14, ('down', 'down')), ('kavita', -.86, 5, ('clasp', 'clasp')), ('raghav', .86, -5, ('down', 'down')), ('sunita', 2.55, -14, ('clasp', 'clasp'))); P = [folk(w, (x, .30, 0), y, arms=a, full=True) for w, x, y, a in W]; look((0, -10.4, 1.45), (0, 0, 1.24), 44, (0, .2, 1.5), 1.5); s.background(1920); [s.person(p, False, ('smile', 'worry')) for p in P]
    G_ = [sign_('sq%d' % i, 'jw7_q', .72, .68, (x, .30, 2.98), -y / 3) for i, (_, x, y, _) in enumerate(W)]; A_ = [o for g in G_ for o in kids(g)]; s.gone = set(A_); [s.state('q%d' % (i + 1), [o for o in kids(g) if not o.name.startswith('tube')], lambda g=g: setattr(s, 'gone', set(A_) - set(kids(g)))) for i, g in enumerate(G_)]; s.run(ONLY)
def cnt7(): cardset(('jw7_c1', 'jw7_c2'), .98, 1.10, 'ab', .08, 42, h=.893)
def tray3(): # three out, three back
    s = S_(); counter_(); t, R_, _ = tray_((0, -.42, TOP), 5, 1, gone=(1, 2, 3), k=1.05); pad = box('pd3', (2.3, .66, .06), (0, -1.06, TOP + .03), M('jgvl', '#EFE7D8', .9, sheen=.4), .03); G_ = []; X_ = (-.72, 0, .72)
    for i, x in enumerate(X_): e = empty('rr%d' % i, None, (x, -1.06, TOP + .06 + .190)); ring7(e, .175, k=.13); G_.append(kids(e))
    N_ = []
    for i, x in enumerate(X_): n = empty('nn%d' % i, None, (x, -1.20, TOP + .84)); c = card('nm%d' % i, .26, .26, picture('nm%d' % i, 'jw7_n%d' % (i + 1), .6), n, .014, .055); c.rotation_euler = (math.radians(-10), 0, 0); N_.append(kids(n))
    al = [o for q in N_ for o in q]; s.gone = set(al); look((0, -4.3, 1.42), (0, -.82, -.02), 46, (0, -1.1, -.2), 4); s.background(1920); [s.state('abc'[i], q, lambda i=i: setattr(s, 'gone', set(al) - set(N_[i]))) for i, q in enumerate(N_)]; s.run(ONLY)
def back3(): # and back in the tray, counted again
    s = S_(); counter_(); t, R_, _ = tray_((0, -1.05, TOP), 5, 1, gone=(0, 4), k=1.45); N_ = []
    for i in range(3): x = (i - 1) * .36 * 1.45; n = empty('nn%d' % i, None, (x, -1.36, TOP + .92)); c = card('nm%d' % i, .28, .28, picture('nm%d' % i, 'jw7_n%d' % (i + 1), .6), n, .014, .060); c.rotation_euler = (math.radians(-10), 0, 0); N_.append(kids(n))
    al = [o for q in N_ for o in q]; s.gone = set(al); look((0, -4.6, 1.42), (0, -1.05, .02), 46, (0, -1.2, -.2), 4); s.background(1920); [s.state('abc'[i], q, lambda i=i: setattr(s, 'gone', set(al) - set(N_[i]))) for i, q in enumerate(N_)]; s.run(ONLY)
def lock(): # the lid closes and the key turns
    s = S_(); counter_(); g, R_, L_ = tray_((0, -.98, TOP), 4, 1, k=1.30, yaw=0, lid='open'); f = lambda u: (setattr(L_, 'rotation_euler', (math.radians(-96 * (1 - u)), 0, 0)), bpy.context.view_layer.update()); look((0, -4.6, 1.55), (0, -1.0, .0), 46, (0, -1.3, -.1), 4); s.background(1920); s.seq('lid', kids(L_), 12, f, lambda u: [(x, y, TOP) for x in (-1.75, 1.75) for y in (-2.0, .2)]); f(1); K_ = key_((0, -1.70, -.01), 1.15, 0, 0); K_.rotation_euler = (math.radians(100), 0, 0); s.gone = set(kids(K_)); s.state('k', kids(K_), lambda: (f(1), setattr(s, 'gone', set()))); s.run(ONLY)
def two7(): two_('nikhilstaff', 'dev', ('smile', 'calm', 'warm'), ('calm', 'smile', 'warm'), lambda: haar_((0, -.66, TOP), 'heavy', .86), ('down', 'offer'), ('write', 'down') if False else ('clasp', 'clasp'), (False, False))
def plan(): paper_('jw7_p0', w=1.42, h=.871, a='jw7_p1', b='jw7_p2', c='jw7_p3', d='jw7_p4')
def wat7(): # the tray is locked, and the water is here
    s = S_(); counter_(); tray_((-.42, -.96, TOP), 4, 1, k=1.12, yaw=5, lid='shut'); glass_((.98, -1.10, TOP), 1.22); look((0, -4.6, 1.35), (.04, -1.0, -.04), 46, (0, -1.3, -.1), 4); s.background(1920); s.run(ONLY)
def last7(): # one ring for Anjali
    s = S_(); counter_(); g, R_, L_ = tray_((-.62, -.86, TOP), 3, 1, gone=(1,), k=.95, yaw=8, lid='shut'); ring7(rbox('#5A3140', 1.15, None, (.72, -1.05, TOP), -8), .150, (0, 0, .425), k=.13); [spk(p, r, None, 8) for p, r in (((.94, -1.45, .42), .10), ((.52, -1.45, .22), .06))]; look((0, -4.5, 1.02), (.10, -1.0, .06), 50, (.6, -1.2, 0), 4); s.background(1920); s.run(ONLY)
{f.__name__: f for f in (mohc, pock, rct7, saleM1, nikc, mohp, tr2, nikb, tray1, sus7, cnt7, tray3, back3, lock, two7, plan, wat7, last7)}[ID]()
