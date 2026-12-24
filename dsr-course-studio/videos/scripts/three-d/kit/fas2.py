# Fashion: Fitting Room to Billing, "Fit and Size Without Embarrassment": every shot.   python fas2.py <draft|full> <threads> <shot> [parts]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); THREADS = int(sys.argv[2]); OUT = os.environ.get("SHOTS", HERE + "/shots") + "/"
DRAFT = sys.argv[1] == "draft"; SLUG = "fit-and-size"; ID = sys.argv[3]; ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None; os.makedirs(OUT + "draft", exist_ok=True)
for q in ("people", "sets", "camera", "swpkit", "eiskit", "faskit"): exec(open(f"{HERE}/{q}.py").read())
RI, RO, KA = "ritu", "rohit", "kavita"
def neck_(kind='vis', band='#E0B565'): # the inside of a neck, seen from above, with its band
    sheet_(kind, a=.028); B = cloth(band); tube([(1.15 * math.cos(t), -.10 + .62 * math.sin(t), TOP + .125) for t in np.linspace(math.pi * 1.06, math.pi * 1.94, 40)], .055, B, None, res=8)
def woven(k, x, y, yaw=0, w=.46, z=.115): return lay(card('wl' + k, w, w * .767, picture('fs2_' + k, 'fs2_' + k, .6), None, .008, .012), x, y, z, yaw)
def snp(): # she cuts the size label out
    s = S_(); topdown(.95); neck_(); l0 = woven('xl', 0, -.90); a = empty('A'); q = scissors((.60, -.92, TOP + .17), 84, 1.12, 24); h = handrig(KA, 'hold', (-.94, .30, -.10), (.10, .10, 1), -1, bend=(.0, .0, .14), length=1.4); h.scale = (1.12,) * 3; h.location = (1.30, -1.04, TOP + .27); l1 = woven('xl', -.10, -1.20, -13); q2 = scissors((.72, -.92, TOP + .17), 84, 1.12, 3); look((.0, -2.05, 1.30), (.14, -1.00, TOP), 38); s.background(1920); s.gone = KS(l1, q2); s.state('c', s.all(), lambda: setattr(s, 'gone', KS(l0, q))); s.run(ONLY)
def lbm(): # many labels, all cut out
    s = S_(); topdown(); [woven(k, x, y, w, .44, .008 + .006 * i) for i, (k, x, y, w) in enumerate((('l', -.66, -.86, 14), ('xl', -.14, -.76, -9), ('42', .42, -.84, 12), ('xxl', -.42, -1.24, -16), ('m', .16, -1.20, 7), ('xl', .70, -1.24, -12)))]; look((.0, -1.98, 1.36), (.0, -1.04, TOP), 39); s.background(1920); s.run(ONLY)
def bil(): # at the counter: the label is still there, the scissors stay where they are
    s = S_(); topdown(.95); neck_(); woven('xl', -.10, -.90); scissors((.74, -1.02, TOP + .14), 62, 1.05, 3); look((.0, -2.05, 1.30), (.14, -1.00, TOP), 38); s.background(1920); s.run(ONLY)
def kavc(): close_(KA, ('calm', 'sad', 'worry', 'ask', 'warm', 'smile'), place=cab_)
def kavs(): close_(KA, ('warm', 'calm', 'smile'))
def ritc(): close_(RI, ('warm', 'worry', 'calm', 'smile'), place=cab_, z=1.44)
def rohf(): staff_(RO, ('smile', 'warm', 'calm', 'worry', 'sad'), poster=None)
def saleK(): two_(RI, KA, ('warm', 'worry', 'calm', 'smile'), ('calm', 'sad', 'warm', 'smile', 'worry'), place=cabs_, al=('down', 'down'), ar=('down', 'clasp'), tgt=.86, dx=1.36, lens=60)
def saleR(): two_(RO, KA, ('warm', 'smile', 'calm'), ('calm', 'warm', 'smile'), place=cabs_, al=('down', 'explain'), ar=('down', 'clasp'), tgt=.86, dx=1.36, lens=60)
def turn(): # the whole store looks
    s = S_(); fstore(); P = [folk(w, (x, y, 0), yaw, full=True) for w, x, y, yaw in (('sunita', -1.15, .3, 30), ('joshi', .62, .55, 24), ('anjali', 2.38, .25, 20))]; [p.__setitem__('look', .9) for p in P]; look((.62, -10.2, 1.45), (.62, 0, .98), 60, (.6, -.3, 1.3), 1.5); s.background(1920); [s.person(p, False, ('ask', 'worry')) for p in P]; s.run(ONLY)
LOOK['joshi'] = dict(f=0, skin=1, hair='side', haircolor='#ECE9E2', glasses=1, fit='jacket', top='#8C7A55', trim='#7A6A49', inner='#F2EEE2', leg='#5E584B', shoe='#5A3B2A', watch=1)
def tape(): # where the tape goes: chest, waist, hip
    s = S_(); floor_(-3.2); studio((0, 0, .6), .95); g = dressform((.95, .1, .80), 1.0); T_ = {k: formtape(g, z) for k, z in (('chest', .30), ('waist', -.17), ('hip', -.80))}; look((.95, -8.6, 1.15), (.95, 0, .86), 58, (.95, -.4, .9), 1.8); s.background(1920); s.gone = KS(*T_.values()); showing(s, None, **{k: KS(*[o for q, o in T_.items() if q != k]) for k in T_}); s.run(ONLY)
def ins(): # the inner length, measured on trousers that fit
    s = S_(); topdown(); g = trousers((.0, -1.02, TOP + .01), .60); g.rotation_euler = (0, 0, math.radians(90)); e = empty('T', g); tapeband([(.075 + .12 * u, .20 - 1.45 * u, .112) for u in np.linspace(0, 1, 12)], .085, (.996, .083, 0), e, -1.); look((.0, -1.98, 1.36), (.0, -1.03, TOP), 40); s.background(1920); s.gone = KS(e); s.state('t', s.all(), lambda: setattr(s, 'gone', set())); s.run(ONLY)
def wrt(): s = S_(); topdown(); c = lay(card('pl', 1.25, .82, picture('pl', 'fs2_w0', .7), None, .004, .006), -.12, -1.00, .004, 1.5); h = penhand(RI, (.42, -1.13)); look((.0, -1.94, 1.36), (.0, -1.06, TOP), 45); s.background(1920); states(s, [c], 'pl', w='fs2_w1'); s.thing('hand', h); s.run(ONLY)
def k3(): # three brands, three labels, one customer
    s = S_(); floor_(-3.2); studio((0, 0, .6), 1.0); tube([(-3.4, 0, 2.62), (3.4, 0, 2.62)], .045, GOLD, None, res=8); Q = []; m = []
    for x, c, f in ((-1.55, '#3E7C93', 'M'), (0, '#C8963A', 'L'), (1.55, '#8E3B46', 'XL')): e = empty('kq'); g = kurtah((x, 0, 2.38), c, 1.0); g.parent = e; t = card('kt' + f, .54, .733, picture('kt' + f, f'fs2_t{f}0', .6), e, .014, .03); t.location = (x + .02, -.17, .86); tube([(x + .02, -.14, 1.20), (x + .02, -.10, 1.62)], .008, INK, e, res=3); Q.append(e); m.append((f, t))
    look((0, -8.8, 1.2), (0, 0, 1.18), 56, (0, -.3, 1.1), 1.8); s.background(1920); s.gone = KS(*Q); showing(s, None, a=KS(*Q[1:]), b=KS(Q[2]), c=set()); [s.state('f%d' % (i + 1), s.all(), (lambda i=i: (setattr(s, 'gone', set()), [swap(MATS['kt' + f], 'fs2_t%s1' % f) for f, t in m[:i + 1]]))) for i in range(3)]; s.run(ONLY)
def chart(): cardset(['fs2_ca', 'fs2_cb', 'fs2_cc'], w=.88, gap=.96)
def plan(): paper_('fs2_p0', p1='fs2_p2', p2='fs2_p5')
{f.__name__: f for f in (snp, lbm, bil, kavc, kavs, ritc, rohf, saleK, saleR, turn, tape, ins, wrt, k3, chart, plan)}[ID]()
