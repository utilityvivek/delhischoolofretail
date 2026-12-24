# Kit file for "Large Purchases" (Jewellery: Sell With Trust, lesson 6). python3 jew6.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "large-purchases"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit"): exec(open(f"{HERE}/{q}.py").read())
def money(g, up=4): # bundles of notes, laid in layers of two that fill the neck of the can and stand out of it: 3 x 50,000, 5 x 20,000 and 5 x 10,000 are three lakh rupees
    r = np.random.RandomState(5); L_ = []; k = .80; V = iter((100, 100, 200, 100, 200, 200, 500, 100, 200, 500, 100, 200, 500))
    for n in range(3 + up):
        a = (14, 98, 6, 104, 22, 86, 40)[n]; z = .970 + .0665 * n; one = n == 2 + up
        for d in ((0,) if one else (-.079, .079)): t = math.radians(a + 90); b = bundle((d * math.cos(t) + r.uniform(-.006, .006), d * math.sin(t) + r.uniform(-.006, .006), z), k, 0, next(V)); b.parent = g; b.rotation_euler = (0, 0, math.radians(a + r.uniform(-4, 4) + (9 if n > 3 else 0))); L_ += kids(b)
    return L_
def can6(): # a milk can on a jewellery counter
    s = S_(); counter_(); g, L_ = can_((-.06, -.92, TOP), 1.12, 8); lid = kids(L_); m = money(g); s.gone = set(m); haar_((1.12, -.82, TOP), 'heavy', 1.02, -12); look((0, -4.9, 1.05), (.10, -1.0, .36), 45, (0, -1.3, .4), 4); s.background(1920); e = empty('lpos')
    s.state('o', s.all(), lambda: (setattr(s, 'gone', set()), L_.location.__setitem__(slice(0, 3), (-.80, .06, .02)), setattr(L_, 'rotation_euler', (0, 0, .4)), bpy.context.view_layer.update())); s.run(ONLY)
def note6(): # three lakh rupees, looked at from above
    s = S_(); counter_(); g, L_ = can_((-.10, -.85, TOP - .55), 1.35, 8, lid=False); money(g); look((0, -3.6, 2.35), (-.05, -.95, .72), 52, (0, -1.0, 1.0), 4); s.background(1920); s.run(ONLY)
def dai6(): # his dairy, early in the morning
    s = S_(); sky('#FBE3BE', 1.0); ground('#B99B6C'); box('shw', (9.5, .3, 5.2), (-1.8, 7.2, .1), M('shw', '#D9C3A0', .95), .04); box('shr', (10.6, 3.6, .16), (-1.8, 6.2, 2.85), M('shr', '#8A5A3A', .9), .03).rotation_euler = (math.radians(-9), 0, 0); [box('shp', (.20, .20, 5.0), (x, 4.7, .1), oak('oakd', '#5E3E2A', '#7C563C', '#6E4A33'), .03) for x in (-6.2, -2.0, 2.4)]; box('shd', (1.7, .1, 3.2), (.6, 7.02, FLOOR + 1.6), M('shd', '#5B6E7A', .8), .02)
    [blob((x, 5.6, FLOOR + .35 + z), (.95, .7, .55), M('hay', '#D9B35A', .95, bumps=((30, 30, 30, .8, .05),)), None, seg=28, rings=16) for x, z in ((-4.6, 0), (-3.7, .1), (-4.2, .62))]; tree(5.0, 8.0, 1.6, 1.5); bush(4.2, 5.6, .9, 0)
    cow_((-1.30, 1.10, FLOOR), 8, 1.62); [can_((x, y, FLOOR), .98, a) for x, y, a in ((2.15, -.10, 10), (2.95, .45, -20))]; sunlight((0, 0, .4), 1.05); look((0, -10.2, .72), (.18, 0, -.24), 42, (0, 0, 0), 1.6); s.background(1920); s.run(ONLY)
def gopc(): close_('gopal', ('smile', 'calm', 'worry', 'sad', 'warm', 'ask'))
def devc(): staff_('dev', ('smile', 'worry', 'calm', 'warm', 'sad'))
def harc(): staff_('harpreet', ('calm', 'stern', 'smile', 'warm'), z=1.46)
def small_can(x=.34, y=-.62): return can_((x, y, TOP), .52, 10)
def saleG(): two_('dev', 'gopal', ('smile', 'worry', 'calm', 'warm'), ('smile', 'calm', 'worry', 'warm'), lambda: (small_can(.24), haar_((-.36, -.66, TOP), 'heavy', .70)), ('down', 'offer'), ('clasp', 'clasp'), (True, True))
def saleH(): two_('harpreet', 'gopal', ('calm', 'stern', 'warm', 'smile'), ('calm', 'worry', 'sad', 'warm'), lambda: (small_can(.24), haar_((-.36, -.66, TOP), 'heavy', .70)), ('clasp', 'clasp'), ('clasp', 'clasp'), (True, True), tgt=.90, lens=60)
def saleG2(): two_('dev', 'gopal', ('smile', 'calm', 'warm'), ('smile', 'calm', 'warm'), lambda: haar_((-.02, -.66, TOP), 'heavy', .80), ('down', 'offer'), ('clasp', 'clasp'), (True, True))
def haar6(): s = S_(); counter_(); haar_((0, -1.0, TOP), 'heavy', 1.75); [spk(p, r, None, 7) for p, r in (((.22, -1.50, .26), .10), ((-.26, -1.50, .10), .06))]; look((0, -4.6, .72), (0, -1.0, .08), 56, (0, -1.3, .1), 4); s.background(1920); s.run(ONLY)
def bil2(): # one necklace, two bills
    s = S_(); counter_(); a = stand('b1', 'jw6_b1', .92, 1.130, (-1.02, -1.10, TOP), -9, 5, .7); b = stand('b2', 'jw6_b2', .92, 1.130, (1.02, -1.10, TOP), -9, -5, .7); haar_((0, -.86, TOP), 'heavy', 1.16); k = kids(b.parent); C_ = M('crs', '#D8392B', .5, .2); ks = []
    for q in (-1, 1): X_ = empty('cx%d' % q, None, (q * 1.02, -1.36, .04)); X_.rotation_euler = (math.radians(-9), 0, 0); [setattr(box('cxb', (1.05, .045, .125), (0, 0, 0), C_, .03, X_, 5), 'rotation_euler', (0, math.radians(45 * w), 0)) for w in (-1, 1)]; ks += kids(X_)
    s.gone = set(k + ks); look((0, -4.9, .86), (0, -1.0, .06), 43, (0, -1.1, .1), 4); s.background(1920); s.state('b', s.all(), lambda: setattr(s, 'gone', set(ks))); s.state('x', s.all(), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def rul6(): paper_('jw6_r0', w=1.42, h=.909, a='jw6_r1', b='jw6_r2', c='jw6_r3')
def pen6(): cardset(('jw6_m1', 'jw6_m2'), 1.14, 1.26, 'ab', .02, 42, h=.7093)
def ask6(): s = S_(); counter_(); c = stand('say', 'jw6_q', 1.86, .942, (0, -.95, TOP), -9, 0, .7); look((0, -4.7, .74), (0, -.95, .01), 52, (0, -1.0, .1), 4); s.background(1920); states(s, [c], 'say', a='jw6_u0', b='jw6_u1'); s.run(ONLY)
def opt6(): cardset(('jw6_o1', 'jw6_o2', 'jw6_o3'), .84, .92, 'abc', .09, 40, h=.915)
def mgr6(): cardset(('jw6_g1', 'jw6_g2', 'jw6_g3'), .84, .92, 'abc', .09, 40, h=.915)
def pan6(): # the bill, the PAN card, and the form
    s = S_(); counter_(); a = stand('ga', 'jw6_big', .98, .675, (-.98, -1.0, TOP), -9, 4, .7); gp = empty('gbp'); turn_(gp, (.60, -1.0, TOP), -3); b = card('gb', 1.18, .7473, picture('gb', 'jw6_pan', .4), gp, .010, .050); b.rotation_euler = (math.radians(-9), 0, 0); b.location = (0, 0, .7473 / 2 * math.cos(math.radians(9))); f = stand('gf', 'jw6_frm', .92, 1.0836, (.60, -1.0, TOP), -9, -3, .7); kb, kf = kids(b.parent), kids(f.parent); s.gone = set(kb + kf); look((0, -4.8, .84), (-.12, -1.0, .05), 47, (0, -1.1, .1), 4); s.background(1920); s.state('p', s.all(), lambda: setattr(s, 'gone', set(kf))); s.state('f', s.all(), lambda: setattr(s, 'gone', set(kb))); s.run(ONLY)
def plan(): paper_('jw6_p0', w=1.42, h=.871, a='jw6_p1', b='jw6_p2', c='jw6_p3')
def chq6(): # his first cheque, with his full name
    s = S_(); topdown(1.08); W_, H_ = 1.72, .769; X_, Y_ = -.06, -.98; c = lay(card('pl', W_, H_, picture('pl', 'jw6_h0', .7), None, .004, .006), X_, Y_, .004, 0); at = lambda px, py: (X_ + (px / 1700 - .5) * W_, Y_ + (.5 - py / 760) * H_); h = penhand('gopal', at(1010, 560)); L0 = h.location.copy(); hk = kids(h); d = lambda px: Vector((at(px, 560)[0] - at(1010, 560)[0], 0, 0)); look((-.02, -2.35, 1.36), (-.02, -1.02, TOP), 43); s.background(1920); mv = lambda f, px, off=False: (setattr(s, 'gone', set(hk) if off else set()), swap(MATS['pl'], f), setattr(h, 'location', L0 + d(px)), bpy.context.view_layer.update())
    s.state('a', hk + [c], lambda: mv('jw6_h1', 1330)); s.state('b', hk + [c], lambda: mv('jw6_h2', 1640)); s.state('e', hk + [c], lambda: mv('jw6_h2', 1640, True)); s.run(ONLY)
{f.__name__: f for f in (can6, note6, dai6, gopc, devc, harc, saleG, saleH, saleG2, haar6, bil2, rul6, pen6, ask6, opt6, mgr6, pan6, plan, chq6)}[ID]()
