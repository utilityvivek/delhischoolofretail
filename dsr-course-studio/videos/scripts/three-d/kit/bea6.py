# Kit file for "What You Can't Say" (Beauty: Match, Don't Push, lesson 6). python3 bea6.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"; DRAFT = sys.argv[1] == "draft"; SLUG = "what-you-cant-say"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit", "jewkit", "beakit"): exec(open(f"{HERE}/{q}.py").read())
C6 = '#E3F0F6'; LC = '#2F6F8F'
def cream6(loc, k=1., yaw=0, **q): return jarc(loc, 'be6_crm', k, yaw, C6, name='j6', lc=LC, **q)
def cal(): # seven crosses; a hand with a red marker
    global pen
    s = S_(); topdown(.92); c = lay(card('kl', 1.50, .90, picture('kl', 'be6_k4', .7), None, .004, .006), 0, -1.02, .004, 1.0); p0 = pen; pen = lambda parent, m=None: p0(parent, M('mrk', '#C22F28', .35, .4)); h = penhand('khushi', (-.627, -1.147), length=2.8); look((.0, -1.94, 1.36), (.0, -1.06, TOP), 45); bpy.context.view_layer.update(); s.m['pts'].update({n: s.xy(Vector((x, y, TOP + .004))) for n, x, y in (('tip', -.627, -1.147), ('p5', -.532, -1.242), ('p6', -.180, -1.242), ('p7', .170, -1.242), ('p8', .520, -1.240))}); s.background(1920); states(s, [c], 'kl', a='be6_k5', b='be6_k6', c='be6_k7', d='be6_k7r'); s.thing('hand', h); s.run(ONLY); widething(s, 'hand', ONLY)
def room(): one_('khushi', ('sad', 'worry', 'calm'), kroom, z=1.12, lens=68, x=.75, tx=.02, yaw=-24, speak=False, width=1920, look_=-.35)   # she waits for the eighth day
def mir(): # the eighth day: her face in the mirror
    def fr(s, a):
        g = empty('mfr'); g.location = (.07, -5.0, 1.375); W, H = 1.20, .70; m = oak('oakm6', '#C99A66', '#E8C08C', '#DBAE78'); [box('mf', q, p, m, .035, g, 4) for q, p in (((W + .40, .10, .20), (0, 0, H / 2 + .10)), ((W + .40, .10, .20), (0, 0, -H / 2 - .10)), ((.20, .10, H + .1), (-W / 2 - .10, 0, 0)), ((.20, .10, H + .1), (W / 2 + .10, 0, 0)))]; s.thing('mframe', g, full=True)
    one_('khushi', ('sad', 'worry', 'calm'), lambda: kroom(1.25), z=1.40, lens=94, yaw=3, speak=False, extra=fr)
def khut(): close_('khushit', ('sad', 'worry'), speak=False)   # tears, that day in the store
def khuc(): close_('khushi', ('sad', 'ask', 'worry', 'calm', 'warm', 'smile'))
def khul(): close_('khushio', ('smile', 'warm', 'calm'))   # weeks later
def two1(): two_('kajal', 'khushi', ('warm', 'smile', 'calm', 'worry', 'sad'), ('sad', 'worry', 'calm', 'warm'), None, ('counter', 'offer'), ('clasp', 'clasp'), hold=lambda a, b: jarc((.74, -.93, .285), 'be6_crm', .62, -14, C6, True, 'j6h', a['R'], lc=LC), tgt=.92, lens=58, dx=1.40)
def ent(): two_('kajal', 'khushi', ('worry', 'sad', 'calm', 'warm'), ('sad', 'worry', 'calm', 'warm'), None, ('counter', 'counter'), ('down', 'down'), tgt=.92, lens=58, dx=1.40)
def two5(): two_('kajal', 'khushio', ('smile', 'warm', 'calm'), ('smile', 'warm', 'calm'), None, ('counter', 'counter'), ('clasp', 'clasp'), tgt=.92, lens=58, dx=1.40)
def inv(): paper_('be6_inv', 1.30, .91)
def jarl(): # a little every day: the jar gets emptier
    s = S_(); back(poster=None); counter(y0=-3.0); desk((0, -1.1, -.1), .95); g = jarc((-.62, -1.05, TOP), 'be6_crm', 1.72, 4, C6, False, 'j6', None, None, lc=LC, deep=True); lathe('jin', [(.2435, .338), (.2435, .032), (0, .032)], M('jin', '#8FB4C2', .5, .2), g, 72); L = []
    for i, z in enumerate((.315, .225, .135, .045)): o = lathe('lv%d' % i, sm([(0, z + .010), (.10, z + .020), (.19, z + .006), (.244, z)], 4)[::-1], M('jcf6', '#FFF1D6', .45, .3), g, 60); L.append(o)
    C = [stand('dy%d' % i, 'be6_t%d' % (2 * i + 1), .86, .553, (.88, -.98, TOP), -26, -8, .7) for i in range(4)]; look((0, -3.35, 2.75), (.10, -1.0, -.10), 46, (-.5, -1.2, .1), 3.6); s.background(1920); s.gone = set(L[1:]) | KS(*[c.parent for c in C[1:]]); K = lambda i: {L[j] for j in range(4) if j != i} | KS(*[C[j].parent for j in range(4) if j != i]); [s.state('abc'[i - 1], L + [c for c in C], (lambda i=i: setgone6(s, K(i)))) for i in (1, 2, 3)]; s.run(ONLY)
def setgone6(s, g): s.gone = g
def rul(): # a cosmetic, and a treatment
    s = S_(); counter_(.95); c = stand('r6', 'be6_r0', 2.20, 1.207, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .74), (0, -1.0, .13), 44, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'r6', a='be6_r1', b='be6_r2'); s.run(ONLY)
def clm(): # three claims, three honest lines
    s = S_(); counter_(.95); c = stand('x6', 'be6_x0', 2.26, 1.13, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .74), (0, -1.0, .11), 44, (0, -1.0, .3), 3.2); s.background(1920); states(s, [c], 'x6', a='be6_x1', b='be6_h1', c='be6_x2', d='be6_h2', e='be6_x3', f='be6_h3'); s.run(ONLY)
def pat(): # a little cream on the inner arm, seven to ten days
    s = S_(); back(poster=None); counter(y0=-3.0, y1=.12); desk((0, -1.1, -.1), .95); H, N = (-.95, .20, .02), (.02, .06, -1.); h = handrig('khushi', 'relax', H, N, -1, bend=(.0, .05, .05), length=1.9); h.scale = (1.35,) * 3; h.location = (-.30, -1.28, TOP + .13); [blob((.200 + dx, -1.411 + dy, TOP + .211 + dz), (r_, r_ * .74, .017), M('dab', '#FFFDF8', .4, .3, sss=.3), None, rot=(0, math.radians(4), math.radians(-15 + 20 * i)), seg=30, rings=18) for i, (dx, dy, dz, r_) in enumerate(((0, 0, 0, .062), (.040, .004, -.002, .046), (-.036, -.006, .001, .043), (.006, .010, .009, .036)))]; c = stand('pa', 'be6_a0', 1.42, .723, (.06, -.36, TOP), -24, 0, .7); look((.0, -3.3, 1.35), (.05, -.86, TOP + .27), 45, (0, -1.1, TOP + .1), 3); s.background(1920); states(s, [c], 'pa', a='be6_a4', b='be6_a7', c='be6_a10'); s.run(ONLY)
def doc(): # a skin problem: not a product, a doctor
    s = S_(); counter_(.95); c = stand('dr', 'be6_dr', 2.20, 1.04, (0, -.95, TOP), -8, 0, .7); look((0, -4.7, .74), (0, -1.0, .07), 44, (0, -1.0, .3), 3.2); s.background(1920); s.run(ONLY)
def prac(): paper_('be6_p0', a='be6_p1', b='be6_p2', c='be6_p3')
def out(): # seven days later: outside, and she doesn't even notice
    s = S_(); day_(); HINT[0] = (.62, .10, -1.); a, fn = walker('khushio', (0, 0, 0), 24); a['talk'](.55, .1, 0.); a['eyes'](.10, 0., .15, 0.); look((0, -10.4, 1.25), (.05, 0, .62), 50, (0, -.4, 1.0), 1.8); s.background(1920); K = lambda *q: kids(a["R"]); s.seq('walk', K(), 8, fn, K); s.run(ONLY)
def doc2(): two_('doctor', 'khushio', ('warm', 'calm', 'smile'), ('calm', 'warm', 'smile'), None, ('counter', 'explain'), ('clasp', 'clasp'), (False, False), place=clinic, tgt=.98, lens=60, dx=1.30)
def party(): # everybody looks at the cake
    s = S_(); bday_(); box('btb', (3.0, 1.5, .12), (0, -1.05, -.62), M('btc', '#FBF3E6', .9, sheen=.4, bumps=CLOTH), .05); box('btd', (2.96, 1.46, 1.9), (0, -1.05, -1.60), M('btc', '#FBF3E6', .9), .04); cake((0, -1.05, -.56), .60); F = candles_((0, -1.05, .245), 5, .085, 1.); m = M('bpl', '#E9E2D4', .4, .3); [lathe('bp', [(0, 0), (.20, 0), (.235, .02), (.20, .012), (0, .012)], m, None, 48).__setattr__('location', (x, -1.45, -.555)) for x in (-1.0, 1.0)]
    P = [('frn2', -2.50, .0), ('khuship', -1.26, .30), ('frnd', .0, .42), ('frn3', 1.26, .30), ('frn4', 2.50, .0)]; A = [folk(w, (x, y, 0), -12 * x, full=True) for w, x, y in P]
    for a, (w, x, y) in zip(A, P): a['talk'](.85 if w != 'frnd' else 1., .12, 0.); a['eyes'](-.45 * x, 0., .12, 0., 1.6); a['H'].rotation_euler = (math.radians(10), 0, math.radians(-3 * x))
    q0 = POSES6['namaste']
    def clap(u): # they clap for her
        for i, a in enumerate(A):
            if P[i][0] == 'frnd': continue
            d = .13 * abs(math.sin(math.pi * (u + .15 * i))); R = ((.052 + d, -.600, .070), (-.30, -.42, .86), (.94, -.30, .10), 'flat'); a['pose'](R, R)
    clap(0.); look((0, -10.2, 1.60), (0, 0, .62), 51, (0, -.4, .9), 2.2); s.background(1920); s.seq('clap', [o for a in A for o in kids(a['R'])], 6, clap, lambda *q: [o for a in A for o in kids(a['R'])]); s.run(ONLY)
POSES6 = {'namaste': None}
{f.__name__: f for f in (cal, room, mir, khut, khuc, khul, two1, ent, two5, inv, jarl, rul, clm, pat, doc, prac, out, doc2, party)}[ID]()
